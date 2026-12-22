# nari-labs/Qwen4-35B-A3B-NariQ-GGUF

## Resumen

NariQ Qwen4-35B-A3B es una cuantización GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por nari-labs. Se trata de una cuantización extrema de 2,51 bits por peso (bpw) mediante trellis quantization, calibrada sobre trazas de agentes de programación y texto general, que reduce el peso en GPU un 84 % frente a BF16 manteniendo resultados dentro del ruido de muestreo en cinco benchmarks.

El modelo está orientado a inferencia en hardware de consumo: con todos los pesos en GPU ocupa 10,84 GB, y junto con el Engram Q8 en RAM permite ejecutar una sesión de 128K de contexto bajo un límite de 12 GiB de VRAM. La cuantización se acompaña de SealKV, una técnica de cuantización de la caché KV a 4 bits para los tokens antiguos, y de un fork de llama.cpp (nari-llama.cpp) que expone una API compatible con OpenAI y con el endpoint /v1/messages de Claude Code.

El repositorio incluye tres ficheros GGUF: el modelo principal NariQ (11,86 GB), la tabla de lookup Engram Q8 (21,76 GB) y un proyector de visión F16 opcional (0,90 GB). La licencia es Apache 2.0. Los metadatos del Hub indican 13.941.335.440 parámetros de pesos completos y un tamaño total de repo de 34,7 GB. No se dispone de información sobre el número de parámetros activos ni sobre la arquitectura interna del modelo base en la documentación proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen4-35B-A3B; MoE según la nomenclatura A3B, no confirmado en la documentación) |
| Parametros totales | 13.941.335.440 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K (sesión de 128K soportada con el perfil y fork indicados) |
| Tipos de cuantizacion | NariQ 2,51 bpw (trellis quantization) para pesos; SealKV 4 bits para caché KV; Q8 Engram; F16 proyector de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11,86 GB principal + 21,76 GB Engram Q8 + 0,90 GB proyector visión) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B en la documentación proporcionada (transformer, MoE, datos de entrenamiento, número de tokens, composición del dataset, RLHF/DPO). La denominación A3B sugiere un modelo de mezcla de expertos con aproximadamente 3B de parámetros activos, pero este dato no está confirmado explícitamente en la información disponible.

La innovación técnica documentada reside en la cuantización: NariQ aplica trellis quantization con calibración sobre trazas de agentes de programación y texto general, logrando 2,51 bits por peso en GPU. SealKV mantiene los primeros 128 tokens y los tokens recientes en BF16, mientras que las claves y valores más antiguos se cuantizan a 4 bits con reajuste de escalas para reducir el error. El repositorio incluye además un Engram Q8 (tabla de lookup de n-gramas en RAM) y un proyector de visión F16 opcional. La inferencia se realiza mediante el fork nari-llama.cpp, que soporta CUDA compute capabilities 8.6, 8.9 y 9.0.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas: evaluado en AIME 2026, GPQA Diamond y MGSM.
- Programación y agentes de código: evaluado en DeepSWE v1.1 y Terminal-Bench 2.1, con tag coding-agent.
- Soporte de agentes multi-paso y sesiones de terminal (Terminal-Bench con 72 tareas × 3 intentos).
- Capacidades de visión mediante el proyector F16 opcional (perfil de visión).
- API compatible con OpenAI en http://127.0.0.1:8080/v1 y endpoint /v1/messages para Claude Code.
- Contexto largo de 128K con cuantización SealKV de la caché KV.
- Capacidades multilingües: no disponible (sin datos de idiomas en la model card; MGSM evalúa razonamiento matemático multilingüe).

## Casos de uso

- Agentes de programación autónomos: el modelo está calibrado sobre trazas de agentes de programación y obtiene 59,29 % en DeepSWE v1.1 y 84,26 % en Terminal-Bench 2.1, por lo que es adecuado para tareas de edición de código y resolución de problemas en terminal con múltiples pasos.
- Integración con Claude Code: el fork nari-llama.cpp expone el endpoint /v1/messages, lo que permite usar el modelo como backend local de Claude Code en una estación de trabajo con 12 GB de VRAM.
- Asistente de código en local para desarrolladores: con 10,84 GB de pesos en GPU y el Engram en RAM, se puede ejecutar en una GPU de consumo de 12 GB sin depender de servicios en la nube.
- Sesiones de contexto largo (128K): útil para analizar repositorios completos, documentos extensos o conversaciones multi-turno largas gracias a SealKV, que mantiene los tokens recientes en BF16 y comprime los antiguos a 4 bits.
- Razonamiento matemático y científico: con 92,92 % en AIME 2026, 84,47 % en GPQA Diamond y 92,44 % en MGSM, es apto para asistencia en problemas de matemáticas y preguntas de nivel graduado.
- Despliegue con API compatible con OpenAI: el servidor local en http://127.0.0.1:8080/v1 permite conectar aplicaciones existentes que usen el cliente OpenAI sin cambios de código.
- Análisis de imágenes con el perfil de visión: el proyector F16 opcional (0,90 GB) habilita tareas de visión en el mismo entorno de inferencia.

## Benchmarks y rendimiento

| Benchmark | BF16 | NariQ |
|---|---:|---:|
| DeepSWE v1.1 | 61,06 % (69/113) | 59,29 % (67/113) |
| Terminal-Bench 2.1 (sin deadline de agente, 72 tareas × 3 intentos) | 81,48 % (176/216) | 84,26 % (182/216) |
| AIME 2026 | 94,17 % (226/240) | 92,92 % (223/240) |
| GPQA Diamond | 85,73 % (679/792) | 84,47 % (669/792) |
| MGSM | 92,36 % (2540/2750) | 92,44 % (2542/2750) |

Los resultados de NariQ se sitúan dentro del ruido de muestreo respecto a BF16 en los cinco benchmarks, con una reducción del 84 % en memoria de pesos en GPU.

## Requisitos de hardware

- VRAM para inferencia: 10,84 GB de pesos en GPU con el GGUF NariQ de 2,51 bpw; el Engram Q8 (21,76 GB) reside en RAM; los embeddings de entrada en BF16 van en RAM.
- RAM recomendada: 32 GiB.
- Disco: 36 GB libres (los dos GGUF de texto suman 33,62 GB).
- GPU: se ha probado una sesión de 128K bajo un límite de 12 GiB de VRAM; las tarjetas físicas de 12 GB no estaban probadas según la model card. Se soportan CUDA compute capabilities 8.6, 8.9 y 9.0 (por ejemplo, RTX 30/40 y A100/H100 respectivamente).
- Cabe en GPU de consumo: sí, en el perfil de 12 GiB de VRAM documentado.
- Opciones de despliegue: fork nari-llama.cpp (servidor con API compatible con OpenAI y /v1/messages), llama.cpp; el lanzador se ejecuta con uv y requiere Linux x86-64 con AVX2, driver NVIDIA 580+ y uv.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nari-labs/Qwen4-35B-A3B-NariQ-GGUF | 13,94 B (metadatos Hub) | 128K | Ver tabla de benchmarks | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | no disponible | no disponible | DeepSWE 61,06 %; Terminal-Bench 81,48 %; AIME 94,17 %; GPQA 85,73 %; MGSM 92,36 % | no disponible | Hugging Face |
| Otras cuantizaciones GGUF de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa disponible es con el modelo base en BF16, del que NariQ se diferencia por una reducción del 84 % en memoria de pesos en GPU con diferencias dentro del ruido de muestreo en los cinco benchmarks evaluados. No se dispone de datos de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,51 bpw introduce una degradación pequeña pero medible en algunos benchmarks (DeepSWE 59,29 % frente a 61,06 %; AIME 92,92 % frente a 94,17 %; GPQA 84,47 % frente a 85,73 %), aunque dentro del ruido de muestreo.
- Las tarjetas físicas de 12 GB no estaban probadas según la model card; el perfil de 12 GiB se validó bajo un límite de VRAM, no en hardware físico de 12 GB.
- Requiere Linux x86-64 con AVX2, driver NVIDIA 580+ y uv; no se documenta soporte para otros sistemas operativos.
- Es necesario cerrar otras aplicaciones que usen la GPU antes de iniciar la sesión de 128K.
- La cuantización SealKV mantiene los primeros 128 tokens y los recientes en BF16 y comprime el resto a 4 bits, lo que puede afectar a la precisión en contextos muy largos.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B tiene una licencia no especificada en la información disponible; conviene verificar las condiciones del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/nari-labs/Qwen4-35B-A3B-NariQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork nari-llama.cpp: https://github.com/nari-labs/nari-llama.cpp
- llama.cpp: https://github.com/ggml-org/llama.cpp
- SealKV: https://github.com/Dao-AILab/sealkv-kv-quant-inference
- Paper de trellis quantization: https://arxiv.org/abs/2406.11235
- Guía de ejecución (RUNNING.md): https://huggingface.co/nari-labs/Qwen4-35B-A3B-NariQ-GGUF/blob/main/RUNNING.md
- Checksums: https://huggingface.co/nari-labs/Qwen4-35B-A3B-NariQ-GGUF/blob/main/SHA256SUMS
