# hletrd/Qwen3.8-27B-Tensix-BFP4

## Resumen
Qwen3.8-27B-Tensix-BFP4 es una version cuantizada en bloque (block floating point) del modelo multimodal Qwen3.8-27B, publicada por el usuario hletrd para su ejecucion en aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo base es un transformer causal denso de 27.000 millones de parametros con codificador de vision, disenado para tareas de codigo, trabajo profesional, investigacion y agentes de larga duracion. Esta variante empaqueta los pesos de atencion, DeltaNet y MLP en formato `bfloat4_b` (4 bits en bloque), dejando el LM head en `bfloat8_b` y el resto en `bf16`, lo que reduce el tamano empaquetado a 19,414 GB frente a los 32,770 GB de la variante BFP8.

Su relevancia radica en que permite desplegar un modelo de 27B con capacidad de vision y razonamiento sobre hardware NPU de Tenstorrent, con una perdida de calidad media de KL de 0,02894 (frente a 0,00074 en BFP8). El repositorio incluye pesos ya empaquetados y utilidades para desempaquetar a BF16 mediante `tensix-bfp-gptq`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de vision y capas Gated DeltaNet (atencion lineal) |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (la version hospedada en Qwen Cloud anuncia 1M, no confirmado en este repositorio) |
| Tipos de cuantizacion | `bfloat4_b` (atencion, DeltaNet, MLP), `bfloat8_b` (LM head), `bf16` (resto); variante BFP8 completa en `bfloat8_b` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado para Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento
El modelo base Qwen3.8-27B es un transformer causal denso con 64 capas, dimension oculta de 5120 y embedding de tokens de 248.320 (con padding). Su layout de capas es 16 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), combinando atencion lineal (Gated DeltaNet con 48 cabezas lineales para V y 16 para QK) con atencion gated estandar. Incluye un codificador de vision nativo para entender imagenes y videos.

La cuantizacion a BFP4 aplica `bfloat4_b` a las matrices de atencion, DeltaNet y MLP, manteniendo el LM head en `bfloat8_b` y el resto en `bf16`. El proceso se realiza con la herramienta `tensix-bfp-gptq`, que empaqueta los pesos para su ejecucion en TT-NN (version 0.83.0) y permite desempaquetar de vuelta a BF16. Los datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no se detallan en la informacion disponible.

## Capacidades
- Generacion de texto y razonamiento con control flexible de "thinking mode" (activado por defecto, desactivable por peticion) y ajuste de profundidad mediante `reasoning_effort`.
- Comprension de imagenes y videos nativa (image-text-to-text), incluyendo diagramas STEM, documentos y videos de hasta una hora.
- Generacion de codigo y tareas de trabajo profesional e investigacion.
- Ejecucion de agentes autonomos y tareas de multiples pasos con manejo de retroalimentacion del entorno.
- Soporte de tool calling y function calling (heredado del modelo base, aunque no se detalla en la model card).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- **Atencion al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con contexto largo y, al ser multimodal, procesar capturas de pantalla o documentos adjuntos por el usuario. Su thinking mode permite razonar antes de responder en consultas complejas.
- **Generacion de codigo en produccion**: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion de errores, con la ventaja de ejecutarse sobre NPU Tenstorrent de bajo consumo.
- **Analisis de documentos tecnicos**: al entender imagenes y diagramas STEM, es adecuado para extraer informacion de planos, graficos y documentacion tecnica escaneada.
- **Agentes autonomos de larga duracion**: su capacidad de planificacion y manejo de retroalimentacion del entorno lo hace apto para tareas multi-paso como investigacion web, automatizacion de flujos o gestion de incidencias.
- **Procesamiento de video**: puede analizar videos de hasta una hora para resumen, extraccion de eventos o generacion de subtitulos, gracias a su codificador de vision nativo.
- **Asistente de investigacion**: para sintesis de literatura, analisis de figuras y generacion de informes tecnicos con razonamiento ajustable segun la complejidad.
- **Despliegue en edge/on-premise**: la version BFP4 empaquetada (19,4 GB) permite ejecutar el modelo en hardware Tenstorrent Blackhole o Wormhole con consumo moderado (77,8 W en 1 chip, 231,6 W en 4 chips), ideal para entornos con restricciones de energia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye metricas de rendimiento de inferencia en Tenstorrent Blackhole (TT-QuietBox 2, batch 1, decode trazado simple, MTP desactivado):

| Folder | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.007,73 | 21,26 | 18,08 | 21,93 | 77,8 | 3,550 |
| `bfp4-packed/` | 2 | 1.600,89 | 31,92 | 31,42 | 33,60 | 142,9 | 4,251 |
| `bfp4-packed/` | 4 | 2.231,02 | 51,56 | 48,89 | 48,45 | 231,6 | 4,781 |
| `bfp8-packed/` | 4 | 2.054,60 | 38,72 | 38,07 | 38,53 | 252,9 | 6,564 |

Tambien se reporta la perdida media de KL frente al modelo base: 0,02894 para BFP4 y 0,00074 para BFP8. La coincidencia greedy-32 en 1 y 2 chips es 32/32 con PCC por capa >= 0,999978.

## Requisitos de hardware
- **VRAM/espacio de pesos**: 19,414 GB empaquetado en BFP4; 32,770 GB en BFP8. Al desempaquetar a BF16 el requisito aumenta proporcionalmente (no se indica cifra exacta).
- **GPU recomendadas**: el formato esta disenado para NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2). No se indica compatibilidad con GPU NVIDIA/AMD en la informacion disponible.
- **Consumer GPU**: no disponible; el empaquetado Tensix no es directamente ejecutable en GPU de consumo.
- **Opciones de despliegue**: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels` sobre TT-NN 0.83.0. El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- **Latencia y throughput**: segun la tabla anterior, entre 21,26 y 51,56 tokens/s en `tg128` segun numero de chips, con 1.007,73 a 2.231,02 tokens/s en `pp512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Tensix-BFP4 | 27B | no disponible | Si (imagen y video) | Apache 2.0 | Hugging Face (82 descargas) |
| Qwen3.8-27B (base) | 27B | no disponible (1M en Qwen Cloud) | Si | Apache 2.0 | Hugging Face / Qwen Cloud |
| Qwen3.8-27B-Tensix-BFP8 | 27B | no disponible | Si | Apache 2.0 | Hugging Face (mismo repo) |

No se dispone de datos de benchmarks de calidad para comparar con modelos de otros fabricantes.

## Limitaciones y advertencias
- La cuantizacion BFP4 introduce una perdida de calidad medible (KL medio 0,02894 frente a 0,00074 en BFP8); para tareas sensibles a precision puede ser preferible la variante BFP8.
- El formato empaquetado Tensix no es ejecutable directamente con Transformers, vLLM o llama.cpp; requiere `tensix-runner` y hardware Tenstorrent, o bien desempaquetar a BF16 con `tensix-bfp-gptq`.
- No se detallan sesgos conocidos, idiomas soportados ni riesgos de alucinacion en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` por las modificaciones introducidas respecto al modelo base.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.
- El contexto maximo no esta confirmado en este repositorio; la cifra de 1M corresponde a la version hospedada en Qwen Cloud.

## Enlaces
- Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3.8-27b-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Qwen Cloud (Qwen3.8-27B Overview): https://www.qwencloud.com/models/qwen3.8-27b
- BENCHMARKS.md: https://huggingface.co/hletrd/Qwen3.8-27B-Tensix-BFP4/blob/main/BENCHMARKS.md
- Upstream README: https://huggingface.co/Qwen/Qwen3.8-27B/blob/37561816e66b5b9153b1b64c10968c18c1e6f4a0/README.md
