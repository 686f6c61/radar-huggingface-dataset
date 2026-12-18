# AiAF/NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-GGUF es la distribucion en formato GGUF del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario AiAF. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7.000 millones de parametros activos por token (segun el sufijo A7B), disenado para tareas de image-text-to-text y conversacion. La ficha incluye cuantizacion MXFP4_MOE del modelo de texto, una torre de vision en BF16 (mmproj) y un modelo borrador MTP en BF16 para decodificacion especulativa.

La relevancia de esta publicacion radica en que permite ejecutar un modelo MoE de ~95B parametros en hardware con alrededor de 60 GB de memoria mediante llama.cpp, manteniendo los expertos enrutados en su formato nativo MXFP4 (4 bits E2M1 con escalas de bloque E8M0). El contexto de entrenamiento registrado en los metadatos es de 1.048.576 tokens, con atencion dispersa (sparse attention) de NemoChonk soportada en llama.cpp.

La licencia es Mistral 5 Ecosystem Open-Weight License, una licencia "other" con atribucion a Mistral (2026). No se dispone de informacion sobre idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); vision tower de 30 capas |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7.000 millones (segun sufijo A7B; no confirmado en la model card) |
| Longitud de contexto | 1.048.576 tokens (contexto de entrenamiento en metadatos GGUF) |
| Tipos de cuantizacion | MXFP4_MOE (4.4847 BPW); torre de vision y MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp); archivos: MXFP4_MOE 53.38 GB, mmproj BF16 3.38 GB, MTP BF16 5.11 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con expertos enrutados almacenados nativamente en MXFP4 (4 bits E2M1 con escalas de bloque E8M0). La cuantizacion MXFP4_MOE conserva los expertos enrutados en su formato nativo y cuantiza el resto de matrices elegibles a Q8_0, manteniendo tensores pequenos y 1D en F32/F16. El resultado son 1048 tensores con un total de 50.891 MiB (53,38 GB) y 4,4847 BPW; 72 de los 1048 tensores usaron la politica de fallback estandar. No se empleo matriz de importancia para esta cuantizacion, y la conversion se realizo desde el checkpoint original de Mistral, no desde otro GGUF.

El componente multimodal es una torre de vision de 30 capas (NemoChonk vision encoder) con un patch merger, adaptador de lenguaje, normalizacion pre-proyector y embedding `[IMG_BREAK]`, convertida como proyector PIXTRAL en BF16 (277 tensores). Adicionalmente se distribuye un modelo borrador MTP (Multi-Token Prediction) en BF16 con 29 tensores (una capa MoE MTP mas tokenizer, embeddings y salida), pensado para decodificacion especulativa con `--spec-type draft-mtp`. La conversion se hizo con llama.cpp commit `858a5fe92`, usando el soporte de NemoChonk introducido en el PR #35028. No se dispone de datos sobre volumen de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multirrondo con contexto muy largo (hasta 1.048.576 tokens segun metadatos).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision mmproj.
- Razonamiento y generacion de codigo: no hay datos especificos en la model card, pero el modelo base es de proposito general.
- Decodificacion especulativa con el modelo borrador MTP incluido, que acelera la generacion.
- Atencion dispersa (sparse attention) de NemoChonk para operar con contextos extensos.
- Capacidades multilingues: no disponible (no se listan idiomas en los metadatos).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multiturno con contexto largo gracias a su ventana de hasta 1.048.576 tokens, manteniendo el historial completo sin truncar.
- Analisis de documentos e imagenes: al combinar la torre de vision mmproj con el modelo de texto, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Asistentes de codigo en pipelines de CI/CD: su naturaleza MoE con ~7B parametros activos permite respuestas rapidas y un coste de inferencia contenido para tareas de generacion y revision de codigo.
- Investigacion con contextos largos: la atencion dispersa y la ventana de 1M tokens lo hacen adecuado para analisis de libros completos, repositorios o series temporales de texto.
- Despliegue en servidores con GPU de 60-80 GB: la cuantizacion MXFP4_MOE reduce el modelo a 53,38 GB, permitiendo servirlo en una sola GPU A100 80GB o H100 con llama-server.
- Prototipado multimodal en local: la combinacion de GGUF con llama.cpp permite probar capacidades image-text-to-text en entornos sin infraestructura cloud.
- Generacion acelerada con decodificacion especulativa: el modelo borrador MTP permite reducir latencia en aplicaciones interactivas donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 53,38 GB para el modelo MXFP4_MOE, mas 3,38 GB para la torre de vision (si se usa) y 5,11 GB para el borrador MTP (si se usa decodificacion especulativa). Con `-ctk q8_0 -ctv q8_0` y contexto de 1M tokens, las caches KV e indexer anaden unos 5,7 GB.
- GPU recomendadas: A100 80GB, H100 80GB o superiores para ejecutar el modelo completo en una sola GPU. En configuraciones multi-GPU, repartir con `-ngl 99`.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090) en la configuracion MXFP4_MOE completa; requeriria cuantizaciones adicionales no publicadas o descarga a CPU/RAM.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli) con soporte NemoChonk desde el commit `858a5fe92`; compatible con `-hf` para descarga directa y con `--jinja` para plantillas de chat.
- Latencia y throughput: no disponibles. La decodificacion especulativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 3`) esta pensada para reducir latencia, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF, este) | 95B totales / ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / ~7B activos | 1.048.576 | Mistral 5 Ecosystem Open-Weight | Checkpoint original en HF |
| Modelos MoE de ~100B comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; el modelo hereda los sesgos del checkpoint base de Mistral.
- Riesgo de alucinacion: no evaluado en esta publicacion; como todo modelo generativo, puede producir contenido incorrecto, especialmente en contextos muy largos.
- Limitaciones de contexto: aunque los metadatos registran 1.048.576 tokens, la model card advierte que la operacion con 1M tokens debe validarse en el hardware del usuario; los archivos de referencia se validaron con `-c 2048 -np 1`.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License (licencia "other"); es necesario revisar el archivo LICENSE.md para conocer las condiciones de uso comercial y atribucion a Mistral.
- Advertencia de configuracion: si se omite `-c`, llama.cpp puede intentar reservar una asignacion de contexto mucho mayor de la necesaria; se recomienda fijar el contexto explicitamente.
- La cuantizacion MXFP4_MOE no uso matriz de importancia, lo que puede afectar la calidad frente a cuantizaciones calibradas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion reciente (creada el 2026-12-18).
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue mas alla del ingles sin datos del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/AiAF/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de soporte NemoChonk en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Licencia: LICENSE.md en el repositorio
