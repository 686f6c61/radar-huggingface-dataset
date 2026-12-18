# IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4

## Resumen

IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4 es una cuantizacion NVFP4 (W4A16) del modelo multimodal mistralai/Mistral-Small-3.2-24B-Instruct-2506, desarrollada por IteraCompute. El modelo base es un transformer de 24B parametros con arquitectura Mistral3ForConditionalGeneration (40 capas en el backbone de lenguaje y 24 capas en la torre de vision Pixtral), con tokenizer nativo Tekken v7 y soporte de function calling. La cuantizacion reduce el checkpoint de 44,73 GiB en BF16 a 14,96 GiB, una reduccion del 66,5%, manteniendo el 100% de los tensores sensibles en BF16 nativo.

El principal atractivo de esta variante es que permite desplegar un modelo multimodal de 24B en una unica GPU consumer de 16-24 GB (RTX 5090, RTX 4090 o L4), algo inviable con el checkpoint BF16 original que requiere 48 GB o mas. La cuantizacion se aplica exclusivamente a las 280 proyecciones lineales elegibles mediante NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque, preservando intactos los 218 tensores de la torre de vision Pixtral, el proyector multimodal, los embeddings, el lm_head y las RMSNorms. El modelo se distribuye bajo licencia Apache-2.0 y esta orientado a despliegue con vLLM en hardware NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer con torre de vision Pixtral) |
| Parametros totales | 24B (modelo base); recuento de parametros del checkpoint cuantizado no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 E2M1 W4A16 con group_size=16, escalas FP8-E4M3 por bloque y weight_global_scale FP32; modulos sensibles en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, 4 shards, 1145 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 24B parametros con un backbone de lenguaje de 40 capas y una torre de vision Pixtral de 24 capas (218 tensores de vision). Utiliza el tokenizer nativo Tekken v7 (tekken.json) con embeddings y lm_head sin atar (131K entradas). El checkpoint cuantizado conserva en BF16 nativo todos los subsistemas sensibles: la torre de vision completa, el multi_modal_projector, el patch_merger, los embeddings, el lm_head y las RMSNorms, mientras que las 280 proyecciones lineales elegibles se cuantizan a NVFP4 (11,65 GiB) con escalas FP8-E4M3 por bloque de 16 elementos y una escala global FP32 por peso. Los 3,32 GiB restantes corresponden a modulos preservados en BF16/FP32.

La cuantizacion se realizo mediante un proceso reproducible de streaming quantization sobre el commit fijado 95a6d26c4bfb886c58daf9d3f7332c857cb27b43 del modelo base, con validacion estructural previa (validate_artifact.py), sumas SHA256 exactas y un fichero quantization-run.json. El SQNR medio de las proyecciones lineales es de 20,453 dB (minimo 20,42 dB), con un RMSE aproximado del 9,49%. No se dispone de informacion sobre el entrenamiento del modelo base (datos, tokens, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto multimodal: acepta entradas de imagen y texto (pipeline image-text-to-text) para razonamiento sobre documentos, graficos e imagenes.
- Razonamiento y comprension visual: la torre de vision Pixtral se mantiene en BF16 nativo para preservar la calidad en tareas de documentos y charts.
- Function calling: el modelo base soporta llamadas a funciones y herramientas.
- Capacidades multilingues: ingles, chino y multilingue.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base Mistral-Small-3.2-24B-Instruct-2506 (no se detallan metricas en la informacion disponible).
- Modo instruct: orientado a instrucciones y conversacion multi-turno.
- No se mencionan capacidades de audio ni modo thinking en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede procesar capturas de pantalla, facturas o documentos enviados por el usuario junto con texto, manteniendo conversaciones multi-turno. La preservacion en BF16 de la torre de vision garantiza calidad en la lectura de documentos.
- Extraccion de informacion de documentos: procesamiento de imagenes de formularios, graficos y tablas para extraer datos estructurados, con function calling para devolver JSON validado.
- Despliegue en una unica GPU consumer: al ocupar 14,96 GiB, cabe en una RTX 4090 o RTX 5090 de 24 GB, lo que permite servir el modelo en estaciones de trabajo sin GPU de datacenter.
- Generacion de codigo asistida con contexto visual: el modelo puede recibir diagramas de arquitectura o capturas de errores y generar codigo o diagnosticos, integrable en pipelines de desarrollo.
- Analisis de imagenes medicas o tecnicas de baja criticidad: clasificacion y descripcion de imagenes en entornos con presupuesto de VRAM limitado, aprovechando la torre de vision intacta.
- Agentes con tool calling: integracion en flujos agenticos donde el modelo decide llamadas a funciones y procesa resultados, con soporte de multi-step reasoning heredado del modelo base.
- Prototipado e investigacion: evaluacion rapida de un modelo multimodal de 24B en hardware consumer para experimentos de vision-lenguaje sin necesidad de cluster.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad reportada es el SQNR medio de las proyecciones lineales cuantizadas (20,453 dB, minimo 20,42 dB, RMSE aproximado del 9,49%), que mide la fidelidad de la cuantizacion respecto al checkpoint BF16, no el rendimiento en tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 15-16 GB solo para pesos (14,96 GiB); con overhead de KV cache y activaciones, se recomienda una GPU de 24 GB para contexto moderado.
- GPU recomendadas: NVIDIA RTX 5090 (Blackwell, soporte nativo NVFP4), RTX 4090 (via kernels compatibles), L4; el modelo esta etiquetado como orientado a Blackwell.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 5090 de 24 GB, y en GPUs de 16 GB con contexto reducido.
- Opciones de despliegue: vLLM (libreria declarada, con soporte compressed-tensors); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa MXFP4: el hermano Mistral-Small-3.2-24B-Instruct-2506-MXFP4 ocupa 14,32 GiB (-68,0%) y esta orientado a Blackwell, Marlin y AMD ROCm, con SQNR de 18,963 dB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4 | 24B (base) | no disponible | NVFP4 W4A16 + BF16 vision | 14,96 GiB | Apache-2.0 | SQNR 20,453 dB; orientado a Blackwell |
| IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4 | 24B (base) | no disponible | MXFP4 | 14,32 GiB | Apache-2.0 | SQNR 18,963 dB; compatible Blackwell/Marlin/ROCm |
| mistralai/Mistral-Small-3.2-24B-Instruct-2506 (BF16) | 24B | no disponible | BF16 | 44,73 GiB | Apache-2.0 | Referencia sin cuantizar; requiere 48 GB+ |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision (SQNR medio 20,453 dB, RMSE aproximado del 9,49%); puede degradar tareas sensibles a precision numerica frente al BF16.
- El soporte NVFP4 esta orientado a hardware NVIDIA Blackwell; en GPUs anteriores puede requerir kernels compatibles o no funcionar de forma optima.
- El checkpoint cuantizado no incluye datos de evaluacion en benchmarks de tareas; no hay evidencia publicada de su rendimiento en MMLU, HumanEval u otros.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- La longitud de contexto no se especifica en la informacion proporcionada; conviene consultar la model card del modelo base.
- El recuento de parametros del checkpoint cuantizado no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base y las dependencias de vLLM y compressed-tensors.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Hermano MXFP4: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4
- Coleccion de cuantizaciones FP4: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
