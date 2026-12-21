# Atlas3D/Qwen3.8-27B-atlas-11g-ingine

## Resumen

Qwen3.8-27B-atlas-11g-ingine es un checkpoint cuantizado de Qwen3.8-27B publicado por Atlas3D, orientado exclusivamente a inferencia de texto con el motor propio `atlas-ingine`. Se deriva del checkpoint NVFP4 de NVIDIA (nvidia/Qwen3.8-27B-NVFP4) y aplica una estrategia de cuantizacion elastica mixta denominada ATLAS3 (3,5 bits por peso) combinada con NVFP4, sin capas ATLAS2 ni FP8. El resultado ocupa 12,18 GB en tres shards de safetensors.

Su relevancia practica es el ahorro de memoria: el autor reporta 7,42 GiB menos de pico de VRAM a 4K de contexto frente a la referencia NVFP4 sobre una V100 (12,00 GiB frente a 19,42 GiB). El modelo conserva la ventana configurada de 262.144 tokens del Qwen3.8-27B original, aunque el autor advierte que esa cifra no garantiza contexto utilizable en una GPU concreta. Es una opcion para quienes necesitan ejecutar un modelo de 27B en GPUs de 12-16 GB y pueden evaluar el impacto de la compresion en sus propios prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (tags: qwen3_5, qwen3.8), cuantizacion elastica ATLAS3 + NVFP4 |
| Parametros totales | 27B (heredados del modelo base; recuento de parametros sin verificar en el repo) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens configurados; mediciones del autor a 4K |
| Tipos de cuantizacion | ATLAS3 (3,5 b/w) en todas las capas MLP y atencion en capas 2-61; NVFP4 en atencion de capas 0, 1, 62 y 63, embed_tokens y lm_head; sin ATLAS2 ni FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 12.182.467.884 bytes, 11,35 GiB en disco) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen3.8-27B de Qwen, obtenida a partir del checkpoint NVFP4 de NVIDIA mediante la herramienta `tools/quantize_elastic_qwen38.py`. La asignacion de precision de la variante `atlas-11g` es pura ATLAS3 + NVFP4: todas las capas feed-forward usan ATLAS3 a 3,5 bits por peso, la atencion de las capas 2-61 usa ATLAS3, la atencion de las capas frontera (0, 1, 62 y 63) usa NVFP4, y `embed_tokens` y `lm_head` usan NVFP4. No hay capas ATLAS2 (2,5 bits) ni FP8.

Se trata de un checkpoint solo de texto: aunque `config.json` hereda ajustes de ModelOpt y de vision, los shards omiten los tensores de vision (`visual`) y de prediccion multi-token (`mtp`). No se dispone de informacion sobre el proceso de entrenamiento original (tokens, composicion del dataset, RLHF/DPO); los datos de cuantizacion son los unicos documentados. Como verificacion de calidad, el autor reporta que, con un prompt de 139 tokens y los mismos tokens precedentes en cada paso, el pack y la fuente NVFP4 de NVIDIA eligieron el mismo siguiente token en 25 de 32 posiciones.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B (no hay evaluacion especifica publicada para este checkpoint cuantizado).
- Capacidades multilingues: no disponibles en la informacion del repositorio.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision y prediccion multi-token: excluidas explicitamente en este checkpoint (tensores `visual` y `mtp` omitidos).
- Verificacion de integridad: el repo incluye `SHA256SUMS` (17 archivos) y el motor `atlas-ingine` aplica comprobaciones `PinnedVerified` sobre config, tokenizer, plantilla de chat y shards.

## Casos de uso

- Despliegue de un modelo de 27B en GPUs de 12-16 GB: la cuantizacion ATLAS3 + NVFP4 reduce el peso a 11,35 GiB en disco, permitiendo cargar el modelo en tarjetas donde el checkpoint NVFP4 original (19,42 GiB de pico en V100) no cabe.
- Servicio de chat compatible con OpenAI: `ingine-serve` expone un endpoint local en `127.0.0.1:8003` que se puede consultar con clientes compatibles con la API de OpenAI, adecuado para prototipos de asistente conversacional en una sola GPU.
- Evaluacion comparativa de compresion: el pack esta pensado para que el usuario mida el efecto de la compresion en sus propios prompts; sirve para experimentos controlados de calidad frente al modelo NVFP4 de NVIDIA.
- Inferencia en hardware Volta (V100): el build `legacy-fp16` con CUDA 12.9 permite ejecutar el modelo en V100 (`sm_70`), un escenario donde las variantes FP8/NVFP4 nativas no son viables.
- Pipelines de generacion de texto por lotes con `ingine-bench`: el binario de benchmarking incluido permite medir throughput y VRAM pico antes de subir el contexto de 4K a 8K o mas.
- Entornos con requisitos de trazabilidad: la combinacion de `SHA256SUMS` y la verificacion `PinnedVerified` del motor encaja en despliegues donde hay que auditar la integridad de los pesos antes de servir trafico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la coincidencia de siguiente token con la fuente NVFP4 de NVIDIA: 25 de 32 posiciones con un prompt de 139 tokens. El autor indica que no se incluyen logs crudos, ni comparacion con los pesos BF16 originales, ni resultados de tareas de contexto largo.

## Requisitos de hardware

- VRAM estimada: 11,35 GiB de pesos en disco; el autor reporta 12,00 GiB de pico a 4K de contexto en una Tesla V100-PCIE-32GB. El objetivo de 12-16 GB no ha sido probado segun la model card.
- GPU recomendadas: NVIDIA Volta V100 (`sm_70`, build `legacy-fp16` con CUDA 12.9); el repo indica arquitecturas Ampere, Ada, Hopper y Blackwell (RTX 30/40/50, A100, H100, PRO 6000) con `CMAKE_CUDA_ARCHITECTURES="86;89;120a"` ajustable a la tarjeta.
- GPU de consumo: teoricamente encaja en tarjetas de 12-16 GB, pero el autor advierte que ese rango no esta verificado y que hay que comprobar la VRAM libre tras driver y escritorio.
- Opciones de despliegue: exclusivamente `atlas-ingine` (rama `main` con soporte ATLAS3 y `PinnedVerified`); los binarios `ingine-serve` (servidor compatible con OpenAI) e `ingine-bench` se compilan con CMake y Ninja. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las mediciones del autor carecen de revision fijada del motor y no incluyen datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Qwen3.8-27B-atlas-11g-ingine | 27B | 262.144 configurados (medido a 4K) | ATLAS3 + NVFP4, safetensors, 12,18 GB | Apache-2.0 | Hugging Face, motor `atlas-ingine` |
| nvidia/Qwen3.8-27B-NVFP4 | 27B | No disponible | NVFP4, safetensors; 19,42 GiB de pico en V100 a 4K | No disponible | Hugging Face |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pesos originales (BF16 segun la model card) | No disponible | Hugging Face |

El pack `atlas-11g` es el mas pequeno de los tres packs Qwen3.8-27B mencionados por el autor para una sola GPU, con un ahorro reportado de 7,42 GiB de pico frente al NVFP4 de NVIDIA, a cambio de requerir un motor especifico y de no incluir comparacion con los pesos BF16.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; no hay evaluacion de calidad frente a BF16 ni frente al NVFP4 de NVIDIA.
- Contexto: la ventana configurada de 262.144 tokens no garantiza contexto utilizable en una GPU concreta; las mediciones solo cubren 4K y el ejemplo de 8K no esta medido.
- Licencia: Apache-2.0 en el repo, pero la licencia del modelo base Qwen3.8-27B no figura en la informacion disponible; conviene verificarla antes de uso comercial.
- Dependencia de motor: solo funciona con `atlas-ingine` (rama `main`), un motor no estandar; no hay soporte documentado en ecosistemas habituales como vLLM o llama.cpp.
- Verificacion de integridad: `SHA256SUMS` contiene una entrada antigua de `README.md`; hay que omitirla con `grep -v` y esperar 17 archivos en `OK`.
- Sin vision ni prediccion multi-token: los tensores `visual` y `mtp` estan excluidos aunque `config.json` los referencie.
- Reproducibilidad: las mediciones del autor no tienen revision fijada del motor ni logs crudos, y el rango de 12-16 GB esta sin probar.
- Adopcion: 291 descargas y 0 likes en el momento de la consulta; es un proyecto de nicho con validacion externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Atlas3D/Qwen3.8-27B-atlas-11g-ingine
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-NVFP4
- Motor atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
