# IteraCompute/IteraCoder-4B-v3-FP8

## Resumen

IteraCoder-4B-v3-FP8 es la version cuantizada en FP8 con bloques de 128x128 del modelo IteraCoder-4B-v3 de IteraCompute, un modelo de 4.659.865.088 parametros (~4,66 B) orientado a generacion de codigo y uso de herramientas, derivado a su vez de Qwen/Qwen3.5-4B. Segun el autor, la cuantizacion reduce el peso a 5,36 GiB (un 38,2 % menos que en BF16) con una calidad de cuantizacion de 31,55 dB de SQNR y un 75,00 % de Pass@1. Se publica bajo licencia Apache 2.0 con pesos en safetensors y soporte explicito para vLLM y SGLang.

El modelo esta etiquetado en el Hub con la tarea image-text-to-text, lo que indica que conserva la torre de vision del modelo base Qwen3.5-4B, aunque la model card apenas documenta el entrenamiento multimodal. Su relevancia practica radica en que ofrece un modelo de codigo de ~4,7 B en formato FP8 listo para inferencia en vLLM, con un pie de peso de 5,8 GB en el repositorio. El repositorio tiene 0 descargas y 0 likes en la fecha de creacion (23 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3.5 (metadato `qwen3_5`); no se detalla si es densa o MoE |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 con cuantizacion por bloques 128x128 (weight-only/blockwise) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,8 GB; peso reportado de 5,36 GiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 (campo `qwen3_5` en los metadatos) con 4.659.865.088 parametros y una torre de vision declarada al heredar la tarea `image-text-to-text` del base Qwen/Qwen3.5-4B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas ni si el modelo es denso o mezcla de expertos; los parametros activos quedan como no disponible.

En cuanto al entrenamiento, la model card enlaza la pipeline de IteraCoder de tres etapas: rsLoRA+ SFT, seguida de ORPO y de RLVR con GRPO en linea (mencionada como "Online GRPO-RLVR" en el repositorio `iteracoder-4b-adaptive`). No se detallan volumen de tokens, composicion del dataset ni datos de RLHF/DPO. La innovacion destacada de esta variante es la cuantizacion blockwise 128x128 a FP8, que reduce el peso un 38,2 % frente a BF16 manteniendo 31,55 dB de SQNR y un 75,00 % de Pass@1 segun los datos del autor. No se especifican tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de codigo y razonamiento tipo Pass@1, con 75,00 % de Pass@1 reportado por el autor.
- Soporte de uso de herramientas (tool-use) declarado en los tags del modelo.
- Modo conversacional (tag `conversational`).
- Capacidades multimodales de imagen a texto (etiqueta `image-text-to-text`), presumiblemente heredadas del base Qwen3.5-4B; el alcance exacto no esta documentado.
- Soporte para inferencia eficiente en vLLM y SGLang (tags y comando de despliegue).
- Compatible con endpoints (tag `endpoints_compatible`).
- No se confirma soporte de agentes, math o capacidades de audio en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en produccion: el modelo puede servirse con `vllm serve` y atender peticiones de generacion de codigo con un pie de memoria de unos 5,4 GiB, encajando en GPUs de 8-16 GB y en despliegues contenerizados.
- Asistente de programacion con uso de herramientas: el soporte de tool-use permite conectarlo a un ejecutor de codigo o a una API de terminal para tareas de edicion y test a partir de la salida del modelo.
- Agentes locales para desarrolladores: al ser un modelo de ~4,7 B en FP8 y licencia Apache 2.0, puede integrarse en un flujo multi-paso (planificacion, escritura de parches, ejecucion de tests) con requisitos de hardware modestos.
- Revision de codigo en CI/CD: como modelo pequeno y rapido, puede incorporarse a pipelines para generar resumenes de pull requests, detectar errores de sintaxis o producir descripciones de cambios, con el FP8 reduciendo el coste de inferencia.
- Generacion de codigo asistida por imagen: dada la tarea image-text-to-text, puede emplearse para transcribir capturas de codigo o diagramas en esbozos de implementacion, aunque los detalles de rendimiento multimodal no estan documentados.
- Educacion y tutoria de programacion: el modelo puede explicar fragmentos de codigo y resolver problemas de algoritmos, con la ventaja de poder desplegarse en una GPU consumer.
- Chat conversacional con contexto de reprogramacion: tag `conversational` y compatibilidad con endpoints permiten exponerlo como un asistente de coding en una API OpenAI-compatible.

## Benchmarks y rendimiento

| Benchmark | IteraCoder-4B-v3-FP8 |
|---|---|
| Pass@1 | 75,00 % |
| SQNR de cuantizacion | 31,55 dB |
| Reduccion de peso vs BF16 | -38,2 % |

No se han publicado resultados detallados de benchmarks tipo MMLU, HumanEval ni GSM8K en la informacion disponible; solo se reporta el Pass@1 global del 75,00 %. No se han publicado numeros para comparar de forma directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso del modelo es de 5,36 GiB en FP8, por lo que se necesita al menos 8 GB de VRAM para cargarlo con overhead de ejecucion (el autor menciona que el base de 4B v2 en GGUF cabe en 4 GB, pero este FP8 no).
- GPU recomendadas: vLLM con `--gpu-memory-utilization 0.90` y `--dtype bfloat16` sugiere GPUs de datacenter (A100, H100, L40S) para servidor; para uso individual encaja en RTX 4090 o RTX 3090 de 24 GB con holgura.
- Compatibilidad con GPU consumer: si cabe en GPUs de 8-16 GB (RTX 4070, RTX 4080, RTX 3090, RTX 4090) siempre que se gestione el pico de memoria del runtime; el repo tambien tiene una variante GGUF de 4B v2 de 2,62 GiB para 4 GB.
- Opciones de despliegue: vLLM y SGLang (soportados de forma nativa por los tags y el comando del README); transformers tambien es compatible. No se indica soporte oficial de Ollama ni llama.cpp para este FP8.
- Latencia y throughput: no disponible; no se publican medidas de tokens/s ni tiempo de respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-4B-v3-FP8 | ~4,66 B | no disponible | 75,00 % Pass@1, 31,55 dB SQNR | Apache 2.0 | Hugging Face; vLLM/SGLang |
| IteraCoder-4B-v2 | no disponible | no disponible | 69,4 % Pass@1 (+13,9 pp), 2,58x mas rapido |稷 Apache 2.0 | Hugging Face; GGUF 2,62 GiB |
| IteraCoder-9B-v2 | no disponible | no disponible | 91,7 % Pass@1, 91,7 % SWE, 83,3 % Math | Apache 2.0 | Hugging Face; GGUF 5,43 GiB |
| IteraCoder-27B-v3 | no disponible | no disponible | 86,1 % Pass@1, 75,0 % SWE, 91,7 % Math | Apache 2.0 | Hugging Face; GGUF 15,84 GiB |

Nota: los valores de la comparativa proceden de la tabla de la model card del autor; las cifras de Pass@1 no son directamente comparables si las tareas de evaluacion difieren.

## Limitaciones y advertencias

- Sesgos: no hay informacion sobre sesgos conocidos; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, que no se documentan en el material disponible.
- Riesgo de alucinacion: como modelo de 4,7 B con RLVR puede presentar alucinacion de APIs o sintaxis de librerias no existentes; no se reportan tasas de alucinacion ni evaluaciones de robustez.
- Contexto: la longitud de contexto no esta documentada, por lo que no se puede planificar su uso en conversaciones o codebases de contexto largo sin validarlo previamente.
- Idiomas: los idiomas soportados figuran como no disponibles; no se garantiza cobertura multilingue mas alla de lo heredado del base.
- Licencia: Apache 2.0 permite uso comercial, pero se desconoce si la cuantizacion FP8 o la pipeline ORPO/GRPO imponen condiciones adicionales no documentadas.
- Modo multimodal: aunque el pipeline es image-text-to-text, no se documenta el entrenamiento ni el rendimiento de vision; conviene validarla con casos reales antes de usar esta capacidad.
- Cuantizacion: la perdida de calidad frente a BF16 no se cuantifica con benchmarks por tarea; el SQNR de 31,55 dB es una metrica de compresion, no de rendimiento en codigo.
- Despliegue: el README solo documenta vLLM; SGLang y otros motores se citan en tags sin instrucciones, por lo que pueden requerir ajustes y no esta garantizado su funcionamiento out-of-the-box.
- Estado del repositorio: 0 descargas y 0 likes, lo que sugiere un lanzamiento reciente sin validacion comunitaria; conviene verificar la integridad de los pesos y su compatibilidad con transformers/vLLM de la version en uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v3-FP8
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-4B-v3
- Modelo Qwen3.5-4B original: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion IteraCoder Adaptive Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Cuantizaciones NVFP4/MXFP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Hub de la organizacion: https://huggingface.co/IteraCompute
- Repositorio de la pipeline de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Repositorio del modelo adaptativo 4B: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de skills de agente: https://github.com/IteraCompute/agent-skills-mcp
- Plataforma y API de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de la API: https://iteracompute.com/docs.html
