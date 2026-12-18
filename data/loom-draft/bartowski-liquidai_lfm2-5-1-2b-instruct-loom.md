# loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom

## Resumen

`loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` y una tarjeta `model.json` generados con `loom-port` (commit `c78994a957`) a partir del checkpoint GGUF sin modificar `bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF`, en concreto la cuantizacion `Q4_K_M`. El modelo subyacente es LiquidAI LFM2.5-1.2B-Instruct, un modelo de 1.200 millones de parametros orientado a instrucciones y despliegue en dispositivos de borde.

La relevancia de esta publicacion es de infraestructura: demuestra la ejecucion de un GGUF de 1.2B sobre GPU AMD Strix Halo mediante el stack `hrx-loom`, con un servidor compatible con la API OpenAI (`/v1/chat/completions`) y mediciones comparativas frente a llama.cpp ROCm. Es un artefacto en estado de borrador (draft runtime), por lo que requiere compilar `loom-serve` desde un commit concreto de `loom-port` en lugar de usar la version publicada de `hrx-loom` 0.3.0 o Lemonade.

La licencia declarada es MIT y el repositorio acumula 47 descargas y 0 likes en el momento de la consulta. No se dispone de informacion sobre idiomas soportados ni sobre el pipeline en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI LFM2.5-1.2B-Instruct; pesos en formato GGUF) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`LiquidAI_LFM2.5-1.2B-Instruct-Q4_K_M.gguf`) empaquetado como programas `.loom` + `model.json` |
| Modelo base | `bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF` |
| Runtime objetivo | AMD Loom (`hrx-loom` / `loom-serve`), GPU AMD Strix Halo |
| Concurrencia | 1 peticion concurrente |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| API expuesta | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo subyacente ni su proceso de entrenamiento: no hay datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa. Lo unico verificable es que se trata de un checkpoint GGUF de 1.2B en cuantizacion Q4_K_M, empaquetado sin modificar para el runtime Loom.

El aporte tecnico del paquete es la generacion de kernels y programas `.loom` mediante `loom-port` (sin LLM en el bucle), construidos contra `ROCm/hrx-system` `4804a0259e` con backports del runtime. El servidor `loom-serve` acepta opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elastico). No se indica soporte de decodificacion especulativa: la model card marca "n/a" porque el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Hasta 4.096 tokens de salida por respuesta (limite del preset).
- Concurrencia limitada a 1 peticion simultanea.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: no aplicable segun la model card.
- Razonamiento con esfuerzo configurable: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en GPU AMD Strix Halo: el modelo expone `/v1/chat/completions` con contexto de 40.960 tokens, adecuado para un asistente de escritorio con historial largo en un equipo con GPU integrada de gran ancho de memoria.
- Prototipado de aplicaciones compatibles con OpenAI: al mantener el esquema de la API de OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080` y sustituir el backend en pruebas sin cambiar el codigo de la aplicacion.
- Procesado de documentos de hasta 32k tokens: los datos de prefill muestran 10.246,4 tok/s en documentos de 8k y 3.266,9 tok/s en 32k, lo que permite resumir o extraer informacion de documentos largos en inferencia local.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm `b1410` en el mismo runner y con los mismos prompts, por lo que sirve como banco de pruebas para medir el rendimiento de Loom en Strix Halo.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su integracion en productos propietarios, siempre que se respeten las condiciones del modelo base.
- Inferencia de baja latencia en un solo flujo: con 227,3 tok/s de decodificacion en prompt corto, es viable para generacion interactiva de respuestas cortas en local.
- Canal de chat de un solo usuario en herramientas de desarrollo: la concurrencia de 1 peticion encaja con un asistente personal integrado en un IDE o terminal, no con un servicio multiusuario.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D01, limite de 85 W, Linux) el 2026-12-17, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts. Valores medianos de 6 sesiones; margen frente al mejor llama.cpp calculado como `(Loom / max(ROCm, Vulkan) - 1) x 100`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 227,3 | -4 % |
| Decode tok/s, contexto 2k | 217,6 | -3 % |
| Decode tok/s, contexto 32k | 125,1 | -21 % |
| Prefill tok/s, documento 1k | 9.778,7 | +25 % |
| Prefill tok/s, documento 2k | 9.479,6 | +19 % |
| Prefill tok/s, documento 8k | 10.246,4 | +42 % |
| Prefill tok/s, documento 16k | 7.602,4 | +26 % |
| Prefill tok/s, documento 32k | 3.266,9 | -34 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

Notas de metodologia: sin decodificacion especulativa en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con espera activa y el preset del paquete; sin barrido de ajuste en ninguno. El roofline no se calculo.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_M de 1.2B ocupa del orden de 1 GB de pesos, pero la model card no publica la huella total del pool de memoria.
- GPU objetivo: AMD Strix Halo (mediciones realizadas en AMD DevLab Dispatch runners con limite de 85 W).
- Compatibilidad con GPU consumer: no disponible; el paquete esta orientado a `amdgpu://` via `hrx-loom` y no se documenta soporte para NVIDIA ni para GPUs AMD de escritorio discretas.
- Opciones de despliegue: `loom-serve` (compilado desde `loom-port` commit `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade mediante `lemonade pull loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom`. La version publicada de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas todavia, segun la model card.
- Latencia y throughput: 227,3 tok/s de decode en prompt corto, 217,6 tok/s a 2k de contexto, 125,1 tok/s a 32k; prefill entre 3.266,9 y 10.246,4 tok/s segun longitud del documento.
- Memoria: opcion `--pool_backing=fixed` para reservar el pool por adelantado; `completion_spin_ns=4294967295` para espera activa (mayor uso de CPU).
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento |
|---|---|---|---|---|---|
| `loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom` | 1.2B | 40.960 tokens | MIT | `.loom` + `model.json`, runtime AMD Loom | 227,3 tok/s decode (Strix Halo, Q4_K_M) |
| `bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF` | 1.2B | no disponible en la informacion | no disponible en la informacion | GGUF, llama.cpp / motores compatibles | Referencia frente a la que se mide el paquete Loom |
| llama.cpp ROCm `b1410` con el mismo GGUF | 1.2B | 65.536 tokens configurados (`-c 65536`) | no disponible en la informacion | GGUF, llama.cpp | Decode y prefill de referencia; Loom gana en prefill de 1k-16k y pierde en decode a 32k y prefill a 32k |

La comparativa se limita al mismo checkpoint y a su ejecucion en dos motores; no se dispone de datos de otros modelos de 1.2B en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de `loom-port` `c78994a957` y requieren compilar `loom-serve` desde ese commit; `hrx-loom` 0.3.0 y Lemonade no pueden servirlos todavia.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay garantia publicada de equivalencia numerica frente a llama.cpp.
- Concurrencia de 1 peticion: no apto para cargas multiusuario sin escalado horizontal.
- Tool calling y muestreo: estado "no determinado"; no se debe asumir soporte de function calling en produccion.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo.
- Rendimiento inferior a llama.cpp en decode con contexto de 32k (-21 %) y en prefill de 32k (-34 %).
- Sin datos de sesgos, alucinacion ni cobertura idiomatica en la informacion disponible.
- Licencia MIT declarada en el paquete, pero no se detalla la licencia del modelo base en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Hardware restringido a AMD Strix Halo con el stack `hrx-loom`; no se documenta portabilidad a otras GPU.
- El uso de `completion_spin_ns=4294967295` incrementa el consumo de CPU durante la inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/bartowski-LiquidAI_LFM2.5-1.2B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/LiquidAI_LFM2.5-1.2B-Instruct-GGUF
- Runtime hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/49987081175
