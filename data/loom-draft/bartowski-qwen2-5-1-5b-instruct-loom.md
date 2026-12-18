# loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (`.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `bartowski/Qwen2.5-1.5B-Instruct-GGUF`, en su cuantizacion `Q4_K_M`. El paquete lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (sin intervencion de un LLM en el proceso), apuntando a hardware AMD concreto: el Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

El modelo subyacente es Qwen2.5-1.5B-Instruct, un transformer denso de 1.500 millones de parametros de la familia Qwen2.5, con licencia MIT y entrenado para seguir instrucciones. Su relevancia aqui es operativa: permite servir un modelo de 1,5B en GPU AMD de gama de consumo mediante el runtime Loom, con mediciones de rendimiento publicadas frente a llama.cpp ROCm.

El paquete se publica como runtime en borrador ("draft runtime"): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y es necesario compilar `loom-serve` desde el commit concreto de `loom-port` indicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5, familia Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (contexto evaluado en los benchmarks del paquete; el preset de llama.cpp usa `-c 65536`) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponibles en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); checkpoint de origen `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` |
| Modelo base | bartowski/Qwen2.5-1.5B-Instruct-GGUF |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); AMD Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |
| Runtime | Loom (`loom-serve`, `loom-fetch`), hrx-loom 0.3.0 o build desde `loom-port` c78994a957 |
| Descargas / likes | 72 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-17 |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: es el GGUF `Qwen2.5-1.5B-Instruct-Q4_K_M.gguf` de bartowski, empaquetado con `loom-port` en un formato que Loom puede servir. La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct, un transformer denso de 1,5B parametros con atencion causal estandar y entrenamiento de ajuste por instrucciones. La cuantizacion Q4_K_M reduce el peso del modelo a aproximadamente 1 GB, lo que permite cargarlo holgado en los 16 GB de las GPU objetivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base: esos datos no aparecen en la informacion proporcionada. La innovacion tecnica relevante de este paquete no esta en la arquitectura, sino en el runtime: `loom-port` genera los programas Loom y la tarjeta `model.json` de forma automatica, y el rendimiento medido incluye opciones de servido como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay cabezal MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa figura como no aplicable en las mediciones.

## Capacidades

- Generacion de texto y seguimiento de instrucciones (modelo Instruct).
- Razonamiento de nivel conversacional y matematicas basicas, limitado por el tamano de 1,5B.
- Generacion de codigo y explicaciones tecnicas sencillas.
- Conversacion multi-turno mediante la API compatible con OpenAI de `loom-serve` (`/v1/chat/completions`).
- Soporte de contexto largo: los benchmarks del paquete evaluan decodificacion tras contextos de ~2k y ~32k tokens, y el preset de llama.cpp usa 65.536 tokens de ventana.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling, modo de razonamiento con etiquetas think ni uso como agente multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con Ryzen AI Max+ 395 o Radeon RX 9070: el paquete se sirve con `loom-serve` y expone una API compatible con OpenAI, de modo que cualquier cliente que hable con la API de chat puede conectarse sin cambios. Es adecuado porque el modelo cabe en 16 GB con cuantizacion Q4_K_M y el runtime esta optimizado para ese hardware.
- Procesamiento de documentos largos en local: con ventana de 32k tokens evaluada, el modelo puede resumir o responder preguntas sobre documentos extensos sin salir de la GPU. El prefill a 32k se mide en 382,4 tok/s en Strix Halo, por lo que es viable aunque mas lento que en llama.cpp.
- Prototipado de aplicaciones de IA en estaciones AMD: desarrolladores que quieran validar prompts, flujos de chat o integraciones antes de pasar a un modelo mayor pueden usar este paquete como banco de pruebas con latencias conocidas.
- Generacion de codigo y explicaciones en entornos de desarrollo sin conexion: el modelo puede autocompletar fragmentos, explicar funciones o redactar scripts sencillos en una maquina local, con la ventaja de la licencia MIT para uso comercial.
- Clasificacion y extraccion de texto por lotes: con 166,9 tok/s de decodificacion en contexto corto, es adecuado para tareas de etiquetado, extraccion de entidades o reescritura de textos en volumen sobre una unica GPU.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm b1410 con la misma maquina y los mismos prompts, lo que lo convierte en una referencia util para medir el rendimiento de Loom en hardware AMD antes de adoptarlo en produccion.
- Chat de bajo consumo en portatiles o mini-PC con Strix Halo: al limitar el presupuesto de memoria a 15 GB (`--memory_bytes=15000000000`) en las gfx1201, el modelo se integra en un perfil de servido acotado que deja margen para otras cargas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en Strix Halo (gfx1151), a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF, runner y prompts (mediana de 6 sesiones; margen dentro de +-3 % se considera empate):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 166,9 | +6 % |
| Decode tok/s, contexto 2k | 158,6 | +4 % |
| Decode tok/s, contexto 32k | 73,9 | -20 % |
| Prefill tok/s, documento 1k | 4246,2 | -28 % |
| Prefill tok/s, documento 2k | 3246,8 | -45 % |
| Prefill tok/s, documento 8k | 1393,9 | -71 % |
| Prefill tok/s, documento 16k | 742,4 | -81 % |
| Prefill tok/s, documento 32k | 382,4 | -87 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: Loom se sirve con el preset del paquete y espera activa; llama.cpp usa `-ngl 99 -cram 0 -c 65536 -np 1`. La seccion de Radeon gfx1201 16 GB aparece truncada en la informacion proporcionada, por lo que no hay cifras para esa GPU. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para los pesos Q4_K_M, mas memoria de estado y pools; el preset de gfx1201 16 GB fija un presupuesto de servido de 15.000.000.000 bytes (`--memory_bytes=15000000000`), con slabs de estado de 4 MiB y de pesos de 64 MiB.
- GPU soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- Cabe en GPU de consumo: si, en las Radeon gfx1201 de 16 GB y en el APU Strix Halo; no hay datos para otras GPU.
- Opciones de despliegue: `loom-serve` y `loom-fetch` (hrx-loom 0.3.0 o build desde `loom-port` c78994a957) y Lemonade (`lemonade pull loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom`), aunque el autor advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas en borrador.
- Latencia y throughput: 166,9 tok/s de decodificacion en contexto corto y 4246,2 tok/s de prefill con documento de 1k en Strix Halo a 85 W; en contexto de 32k, la decodificacion cae a 73,9 tok/s.
- Compilacion alternativa: `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve` desde el commit de `loom-port` indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (este paquete Loom) | 1.5B | 32k evaluados (preset 65k) | MIT | Paquete Loom para GPU AMD gfx1151/gfx1201 |
| bartowski/Qwen2.5-1.5B-Instruct-GGUF | 1.5B | igual (mismo checkpoint) | MIT | GGUF para llama.cpp y derivados |
| Qwen2.5-3B-Instruct | 3B | 32k | Qwen (no MIT) | GGUF, safetensors y otros |
| Llama 3.2 1B Instruct | 1.2B | 128k | Llama 3.2 Community License | GGUF, safetensors |

La comparativa se limita a datos de catalogo: no hay resultados de benchmarks de calidad en la informacion proporcionada para contrastar este paquete con las alternativas. Frente al GGUF original, la diferencia es el runtime y las mediciones de rendimiento; frente a modelos mayores, la ventaja es el consumo de memoria y la ligereza, a costa de capacidad de razonamiento.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Rendimiento inferior a llama.cpp en prefill con contextos largos (hasta -87 % a 32k) y en decodificacion a 32k (-20 %), segun las propias mediciones del autor.
- Tamano de 1,5B: capacidad limitada de razonamiento, matematicas y codigo complejo; riesgo de alucinacion en tareas que exigen conocimiento factual amplio.
- Sin datos publicados de sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Licencia MIT en el paquete y en el modelo base: permite uso comercial, pero conviene verificar los terminos del checkpoint original de Qwen2.5 y del GGUF de bartowski.
- Hardware muy especifico: el paquete esta generado para Strix Halo y Radeon gfx1201 de 16 GB; no hay garantia de funcionamiento en otras GPU AMD o en NVIDIA.
- La seccion de rendimiento para gfx1201 esta truncada en la informacion disponible, por lo que no se pueden confirmar cifras en esa GPU.
- Los benchmarks del autor comparan con llama.cpp ROCm b1410 y sin barrido de ajuste en ninguno de los dos motores; los margenes dentro de +-3 % se consideran empate.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-1.5B-Instruct-loom
- Checkpoint base GGUF: https://huggingface.co/bartowski/Qwen2.5-1.5B-Instruct-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50002306630): https://github.com/loom-fun/loom-port/actions/runs/50002306630
