# loom-draft/unsloth-Qwen3.5-122B-A10B-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-122B-A10B-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen3.5-122B-A10B-UD-IQ3_S.gguf` de Unsloth, derivado del modelo Qwen3.5-122B-A10B. No es un modelo entrenado desde cero: es una conversión generada con la herramienta `loom-port` (sin intervención de un LLM en el proceso) que produce programas `.loom` y una tarjeta `model.json` para servir el GGUF sin modificar en hardware AMD, en concreto los runners Strix Halo.

La relevancia de este repositorio es de infraestructura más que de investigación: permite ejecutar un modelo de mezcla de expertos de 122B parámetros totales (con 10B activos por token, según el nombre del checkpoint) en un APU Strix Halo mediante el stack Loom/ROCm, con una API compatible con OpenAI. El autor advierte de que se trata de un runtime en borrador: los programas se generaron contra una revisión concreta de ROCm/hrx-system y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos sin recompilar `loom-serve`.

El contexto máximo por petición declarado en la tarjeta es de 40.960 tokens, con una sola petición concurrente y un límite de salida de 4.096 tokens en el preset. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según el nombre del checkpoint base Qwen3.5-122B-A10B; no se detalla en la tarjeta) |
| Parametros totales | 122B (según el nombre del checkpoint base) |
| Parametros activos | 10B (según el nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por petición (límite del runtime Loom) |
| Tipos de cuantizacion | GGUF UD-IQ3_S (unsloth dynamic IQ3_S) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` |

Otros datos del repositorio: pipeline declarado `image-text-to-text`, 109 descargas, 0 likes, tamaño del repositorio 0,0 GB (el paquete no incluye los pesos), creado el 2026-12-17 y actualizado el 2026-12-20.

## Arquitectura y entrenamiento

La tarjeta no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Lo que sí se documenta es la arquitectura del paquete de despliegue: `loom-port` genera kernels y programas `.loom` a partir del GGUF original sin modificarlo, dirigidos a AMD Strix Halo sobre ROCm/hrx-system. El paquete se sirve con `loom-serve` (o vía Lemonade) exponiendo un endpoint `/v1/chat/completions` de estilo OpenAI.

En cuanto a innovaciones del runtime, la tarjeta menciona el ajuste `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo), y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica. La decodificación especulativa no está disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni métodos de alineación (RLHF/DPO).

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con salida máxima de 4.096 tokens (límite del preset).
- Concurrencia de 1 petición simultánea.
- Tool calling: no determinado en la tarjeta.
- Razonamiento / modo thinking: no determinado en la tarjeta; el campo "reasoning effort" figura como no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete está pensado para ejecutar el GGUF IQ3_S de 122B en un único dispositivo AMD con el stack Loom, sin GPU discreta de gran VRAM; es el escenario principal para el que se publica.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite sustituir una API remota por una local en clientes que ya hablan el protocolo OpenAI, con `model: "Qwen/Qwen3.5-122B-A10B"`.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición se pueden pasar documentos extensos en una sola llamada, aunque el rendimiento de prefill medido (92-100 tok/s) condiciona la latencia en documentos de 8k-32k tokens.
- Evaluación comparativa de runtimes: el repositorio incluye benchmarks frente a llama.cpp ROCm sobre el mismo GGUF y el mismo runner, útil para decidir entre motores en hardware AMD.
- Prototipado de integraciones con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3.5-122B-A10B-loom` permite incorporar el modelo a flujos que ya usan Lemonade, una vez que la versión publicada soporte la revisión del runtime.
- Investigación sobre cuantización dinámica de modelos MoE grandes: el checkpoint UD-IQ3_S de Unsloth permite estudiar la degradación de un MoE de 122B a ~3 bits por parámetro en hardware de consumo.

## Benchmarks y rendimiento

Rendimiento medido frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) en runners AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. Valores de Loom y margen frente al mejor llama.cpp (ROCm o Vulkan):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 27,9 | -4 % |
| Decode tok/s, contexto 2k | 25,8 | -10 % |
| Decode tok/s, contexto 32k | 12,6 | -52 % |
| Prefill tok/s, documento 1k | 100,3 | -75 % |
| Prefill tok/s, documento 2k | 99,5 | -76 % |
| Prefill tok/s, documento 8k | 97,2 | -77 % |
| Prefill tok/s, documento 16k | 95,7 | -76 % |
| Prefill tok/s, documento 32k | 92,4 | -75 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología resumida: mediana de 3 sesiones (cada sesión, mediana de sus muestras), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajustes en ninguno de los dos motores, sin drafting en ninguna fila, y argumentos de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`. Medición del 2026-12-20 en un runner X2-LA03-S04-D07. No se calculó el techo roofline.

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el GGUF es UD-IQ3_S de un modelo de 122B parámetros, lo que en la práctica implica decenas de GB de memoria, pero la tarjeta no publica una cifra.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- GPU consumer: el paquete está orientado a Strix Halo; no hay datos de ejecución en RTX 4090, A100 ni H100, y el runtime Loom es específico de AMD/ROCm.
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o compilación desde el commit `85a695125d` de loom-port con Bazel), Lemonade (`lemonade pull`), y `loom-fetch` para descargar el paquete desde Hugging Face.
- Latencia y throughput: 27,9 tok/s de decode en prompt corto, 12,6 tok/s a 32k de contexto, y 92-100 tok/s de prefill según longitud del documento, en Strix Halo a 85 W.
- Concurrencia: 1 petición simultánea; la fila de 4 streams quedó sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-122B-A10B-loom | 122B totales / 10B activos (MoE) | 40.960 tokens (runtime Loom) | MIT | Paquete `.loom` para AMD Loom |
| unsloth/Qwen3.5-122B-A10B-GGUF | 122B totales / 10B activos (MoE) | según el modelo base (no disponible) | MIT (heredada) | GGUF para llama.cpp y otros motores |
| Qwen3.5-122B-A10B (upstream) | 122B totales / 10B activos (MoE) | no disponible | MIT (según el paquete) | Pesos originales; incluye entrada de imagen |

La diferencia clave frente al GGUF de Unsloth es el motor: el paquete Loom añade kernels y un servidor propios para AMD, con rendimiento inferior a llama.cpp ROCm en prefill (-75 %) y en decode a contexto largo (-52 %), pero con una API compatible con OpenAI integrada. Frente al modelo upstream, Loom no soporta la entrada de imagen. No hay datos de benchmarks de calidad para comparar capacidades.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron contra ROCm/hrx-system `cffb8e5e85` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Rendimiento inferior a llama.cpp ROCm en prefill (hasta -77 %) y en decode con contexto largo (-52 % a 32k tokens).
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Sin soporte de imagen en Loom, pese a que el modelo upstream sí la tiene.
- Concurrencia limitada a 1 petición; la medición con 4 streams no se realizó.
- Tool calling, modo thinking y muestreo figuran como "no determinado" en la tarjeta.
- Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia": no hay verificación publicada de que la salida coincida con la referencia de llama.cpp ni con la matemática exacta del modelo.
- El repositorio no incluye los pesos (0,0 GB); hay que descargarlos aparte con `loom-fetch` o Lemonade.
- Sesgos y riesgo de alucinación del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT declarada en el paquete; conviene verificar la licencia del checkpoint base antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-122B-A10B-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Qwen3.5-122B-A10B-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50674327190
- `info.json` con throughput y fuentes de medición: incluido en el repositorio de Hugging Face
