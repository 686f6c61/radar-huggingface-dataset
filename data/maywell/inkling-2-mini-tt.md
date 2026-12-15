# maywell/Inkling-2-Mini-TT

## Resumen

Inkling-2-Mini-TT es un checkpoint convertido del modelo Inkling-2-Mini de Thinking Machines Lab, publicado por el usuario maywell para ejecutarse en una única tarjeta Tenstorrent Blackhole p150a. El repositorio no contiene pesos nuevos: los pesos originales (cuantizados en NVFP4 y MXFP8) se descomprimen a BF16 con Transformers en CPU y se reparten en un fichero safetensors por capa, sin modificar nada más. El puerto completo (kernels, tests y servidor) vive en el repositorio GitHub inkling-tt.

La relevancia de esta ficha radica en que es un caso poco habitual de port de un modelo MoE a aceleradores no-GPU (Tenstorrent Blackhole) con métricas de rendimiento medidas: 18,2 ms/token en decodificación con batch 1 (54,9 tokens/s), y 15,8-16,1 ms/token en código y matemáticas usando decodificación especulativa con el drafter oficial DSpark. El contexto soportado es de 32.768 tokens y la precisión es BF16 en densas, atención y KV cache, con expertos enrutados en BFP8_B.

El modelo base es un MoE de Thinking Machines Lab bajo licencia Apache-2.0. El tamaño del repositorio es de 52,8 GB y el checkpoint convertido ocupa 53 GB en `hf_sd/`. La conversión es reproducible mediante un script y listas de hashes SHA256 incluidas en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); número de capas y dimensiones no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Original: NVFP4 y MXFP8; convertido: BF16 en densas, atención y KV cache, BFP8_B en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos, heredada del modelo base) y Apache-2.0 para el conversor, hashes y model card |
| Formato de pesos | safetensors, un fichero por capa (`hf_sd/`); `vision.safetensors` contiene la torre de visión no usada y puede omitirse |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un transformer con mezcla de expertos (MoE) desarrollado por Thinking Machines Lab. La model card del port no detalla el número de capas, dimensiones ocultas, número de expertos ni tokens de entrenamiento; esos datos deben consultarse en la ficha del modelo base. El checkpoint original se distribuye en NVFP4 y MXFP8, y el conversor los descomprime a BF16 cargando el modelo con Transformers en CPU (unos 60 GB de RAM y pocos minutos).

La innovación técnica destacable de este port es la decodificación especulativa greedy con el drafter oficial DSpark (`mtp.safetensors`), que es sin pérdida y mejora especialmente código y matemáticas (de 18,2 ms/token a 15,8-16,1 ms/token). Los formatos de dispositivo (expertos BFP8_B, tiles) se empaquetan en el momento de carga del modelo, por lo que no se distribuye caché de tensores TT y los shards convertidos no dependen de la versión de tt-metal. La concordancia con la implementación de referencia en HF (BF16, CPU) es de 380/384 en top-1 y 384/384 en top-5.

## Capacidades

- Generación de texto en modo chat y completions mediante API compatible con OpenAI.
- Razonamiento expuesto como `reasoning_content` en las respuestas del servidor.
- Mejora notable en código y matemáticas con decodificación especulativa (`--mtp`).
- Contexto de 32.768 tokens para conversaciones y documentos largos.
- Sin soporte de visión en el port: `vision.safetensors` existe pero no se usa.
- Sin soporte de logprobs ni de parseo de tool calls en el servidor incluido.
- Una sola secuencia a la vez (batch 1).
- Capacidades multilingües no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre hardware Tenstorrent: el modelo con `--mtp` alcanza 15,8-16,1 ms/token en código, lo que permite integrarlo en un flujo de autocompletado o revisión de parches sin depender de GPUs NVIDIA.
- Razonamiento matemático paso a paso: el modo thinking expuesto en `reasoning_content` y la mejora con decodificación especulativa lo hacen adecuado para resolver problemas de varios pasos en un entorno aislado.
- Chat multi-turno con contexto largo: los 32.768 tokens permiten mantener conversaciones extensas o analizar documentos de decenas de miles de tokens en una sola petición.
- Despliegue en entornos con requisitos de soberanía o proveedor no-NVIDIA: al ejecutarse en Blackhole p150a con imagen Docker `ghcr.io/stablefluffy/inkling-tt:0.1.1`, encaja en infraestructura Tenstorrent.
- Servicio interno de generación de texto: el servidor habla la API de chat y completions de OpenAI, por lo que se puede conectar a clientes existentes sin adaptadores.
- Evaluación y reproducción de ports: el repositorio incluye script de conversión y listas de hashes SHA256, útil para validar pipelines de conversión de checkpoints cuantizados a BF16.
- Prototipado de inferencia MoE en aceleradores no-GPU: sirve como referencia para medir latencia (18,2 ms/token) y time to first token (0,13 s en prompt corto, 3,7 s a 7,8k tokens) en Blackhole.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decode, batch 1 | 18,2 ms/token (54,9 tokens/s) |
| Decode con `--mtp` en código y matemáticas | 15,8-16,1 ms/token |
| Time to first token, prompt corto | 0,13 s |
| Time to first token, 7,8k tokens | 3,7 s |
| Concordancia con HF BF16 CPU | 380/384 top-1; 384/384 top-5 |

Medido en una p150a con las 14 columnas Tensix habilitadas y límite de placa de 380 W. Las tarjetas p150a de serie (12 columnas) son compatibles pero no se han probado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Acelerador Tenstorrent Blackhole p150a; se recomienda la configuración de 14 columnas Tensix (la de serie, 12 columnas, no está probada).
- Límite de placa de 380 W en las mediciones publicadas.
- Repositorio y checkpoint convertido: 52,8 GB y 53 GB respectivamente en disco.
- Conversión en CPU: unos 60 GB de RAM y pocos minutos.
- Despliegue mediante Docker con `--privileged`, acceso a `/dev/tenstorrent` y montaje de `/dev/hugepages-1G`; imagen `ghcr.io/stablefluffy/inkling-tt:0.1.1`.
- Primer arranque: compilación de kernels de unos cuatro minutos.
- No cabe en GPU de consumo: el port está orientado exclusivamente a Tenstorrent Blackhole; no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 54,9 tokens/s en batch 1; latencia de 18,2 ms/token en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-TT (este) | no disponible (MoE) | 32.768 | Apache-2.0 | Tenstorrent Blackhole p150a |
| Inkling-2-Mini (base) | no disponible (MoE) | no disponible | Apache-2.0 | HF, pesos NVFP4/MXFP8 |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos de la misma categoría en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Una sola secuencia a la vez: no hay batching concurrente en el servidor incluido.
- Solo texto: la torre de visión no se usa en este port.
- Sin logprobs ni parseo de tool calls en el servidor.
- El servidor no tiene autenticación; debe exponerse solo en local o detrás de un proxy.
- Las limitaciones y notas de seguridad del modelo base Inkling-2-Mini aplican íntegramente.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos no documentados en la información disponible.
- Idiomas soportados no disponibles.
- Restricciones de licencia: Apache-2.0 con la Acceptable Use Policy de Thinking Machines Lab para los pesos; el conversor y los hashes son Apache-2.0.
- Los hashes de conversión solo son válidos para las versiones indicadas (torch 2.15.0, transformers 5.24.0, safetensors 0.8.0, revisión `b85c3cfa615fc413cc9af3379f491b963f3b586a`); otras versiones pueden producir bytes distintos aunque correctos y requieren ejecutar los tests de paridad del port.
- Las tarjetas p150a de serie (12 columnas) son compatibles pero no están probadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maywell/Inkling-2-Mini-TT
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del port: https://github.com/StableFluffy/inkling-tt
- Benchmarks: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/benchmarks.md
- Hardware: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/hardware.md
- Precisión: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/precision.md
- Servidor: https://github.com/StableFluffy/inkling-tt/blob/v0.1.1/docs/serving.md
- Imagen Docker: `ghcr.io/stablefluffy/inkling-tt:0.1.1`
- Política de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
