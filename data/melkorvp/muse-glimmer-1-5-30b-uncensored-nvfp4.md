# melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4

## Resumen
Muse Glimmer 1.5 30B Uncensored NVFP4 es una cuantizacion en formato NVFP4 (mixed precision de NVIDIA ModelOpt) del modelo multimodal OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado del checkpoint de Meta entrenado con quantization-aware training. El build lo publica el usuario melkorvp e integra la edicion de abliteracion (eliminacion de la direccion de rechazo) directamente en los pesos cuantizados, en lugar de aplicarla en tiempo de ejecucion. El modelo tiene 29,78 mil millones de parametros (28,54 B empaquetados en 4 bits y 1,24 B en mayor precision), un pipeline image-text-to-text y una huella en disco de 17,44 GB frente a los 59,55 GB del release BF16 de Meta. Es relevante porque demuestra que es posible hornear una edicion de pesos (abliteration) sobre un checkpoint NVFP4 sin degradar la cuantizacion, usando redondeo por descenso de coordenadas restringido a la proyeccion sobre el vector de abliteracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision + 52 capas de texto con atencion y MLP); arquitectura interna de Muse Glimmer 1.5 no detallada en la informacion disponible |
| Parametros totales | 29,78 B (28,54 B empaquetados en 4 bits + 1,24 B en mayor precision) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 mixed precision (ModelOpt): codigos E2M1 de 4 bits, escalas por bloque de 16 en FP8 E4M3 y escala tensorial FP32; bits efectivos por parametro: 4,68 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye USAGE_POLICY.md de Meta sin cambios) |
| Formato de pesos | safetensors (5 shards: model-00001-of-00005 a model-00005-of-00005), dtypes uint8, float8_e4m3fn, float32 y bfloat16 |

## Arquitectura y entrenamiento
El checkpoint base es el release NVFP4 de Meta (`meta-models/Muse-Glimmer-1.5-30B-NVFP4`, commit `10be8b0abc62ea899ac715f7d9ad29517b203604`), entrenado con quantization-aware training y con soporte nativo previsto en vLLM (PR #75696) y SGLang (PR #59492). Sobre el se aplica la edicion de abliteracion de OpenUncensored, que modifica `self_attn.o_proj` y `mlp.down_proj` en las 52 capas de texto mediante `W' = (I - s·v·vᵀ)W` con `s = 1.0` y `|v| = 1`, usando los vectores de `abliteration_edit.safetensors` (commit `c3dfca9ffb81`).

El proceso por matriz editada consiste en desquantizar el peso NVFP4 a FP32, aplicar la edicion y recuantizar con el calculo de escalas canonico de ModelOpt, empleando un redondeo por descenso de coordenadas restringido a la proyeccion sobre `v` (λ = 20, 1 pasada). El motivo es que el redondeo al vecino mas cercano reintroduce entre un 25 % y un 75 % de la proyeccion original sobre `v`; con la restriccion, el residuo `|vᵀW|` tras recuantizar promedia un 1,0 % (o_proj) y un 1,7 % (down_proj) de la proyeccion sin editar, comparable al residuo del modelo BF16 sin censura (0,8–1,2 %). El error de peso frente a los pesos editados ideales promedia un 2,8 % (o_proj) y un 3,5 % (down_proj). El resto de tensores (q/k/v/gate_proj, gate/up_proj, embeddings, lm_head, torre de vision, normas y `input_scale`) son identicos byte a byte al release NVFP4 de Meta.

## Capacidades
- Generacion de texto conversacional en formato multi-turno (tag `conversational`).
- Procesamiento multimodal de entrada: pipeline `image-text-to-text`, con torre de vision incluida en el checkpoint.
- Razonamiento y generacion de codigo: no hay evaluaciones publicadas en la informacion disponible que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo "uncensored": la edicion de abliteracion reduce la tendencia a rechazar peticiones, aunque no se han publicado evaluaciones de refusal en este build.

## Casos de uso
- Despliegue multimodal en produccion con VRAM limitada: al ocupar 17,44 GB en disco frente a 59,55 GB del BF16, permite servir un modelo de 30 B con vision en GPUs de 24 GB o 48 GB usando kernels NVFP4 (vLLM o SGLang con soporte nativo).
- Analisis de imagenes con descripcion textual: la torre de vision permite tareas de image captioning, extraccion de informacion de documentos o clasificacion visual combinadas con generacion de texto.
- Investigacion sobre alineacion y seguridad: el checkpoint sirve como referencia reproducible para estudiar el efecto de la abliteracion en pesos cuantizados a 4 bits, con verificación de residuos y checksums incluidos.
- Evaluacion de metodos de cuantizacion: el build documenta el impacto del redondeo restringido sobre la direccion editada, util para comparar tecnicas de requantizacion de pesos editados.
- Asistentes conversacionales sin filtros de rechazo: orientado a aplicaciones donde se requiere baja tasa de negativa a responder, con la advertencia de que no hay evaluaciones de calidad publicadas.
- Prototipado en entornos con presupuesto de memoria: al no requerir codigo personalizado (mismo runtime que el checkpoint NVFP4 de Meta), se puede integrar directamente en pipelines existentes de transformers, vLLM o SGLang.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que este build solo ha sido verificado en el espacio de pesos ("weight-space verified only") y que no se realizaron evaluaciones de refusal ni de MMLU.

## Requisitos de hardware
- VRAM estimada para inferencia: el payload de pesos cargado es de 16,21 GiB (17,40 GB); habria que sumar la memoria de activaciones, KV cache y buffers de runtime, no cuantificada en la informacion disponible.
- GPU recomendadas: no disponible; el formato NVFP4 requiere soporte de kernels especificos (ModelOpt NVFP4 mixed precision), con soporte nativo en vLLM (PR #75696) y SGLang (PR #59492).
- Cabe en GPU de consumo: no confirmado en la informacion disponible; el tamano de pesos (16,21 GiB) es compatible con GPUs de 24 GB, pero la compatibilidad de kernels NVFP4 en GPUs consumer no se detalla.
- Opciones de despliegue: transformers (libreria declarada), vLLM y SGLang con soporte de Muse Glimmer 1.5. No se menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-NVFP4 (este) | 29,78 B | no disponible | NVFP4, 17,44 GB | Apache 2.0 | Abliteracion integrada en pesos cuantizados |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible en la informacion | Checkpoint base de Meta, sin edicion |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | no disponible | no disponible | BF16, 59,55 GB | no disponible en la informacion | Version sin cuantizar con edicion de abliteracion |
| Muse-Glimmer-1.5-30B (BF16, Meta) | no disponible | no disponible | BF16, 59,55 GB | no disponible en la informacion | Release original de Meta |

## Limitaciones y advertencias
- No se han realizado evaluaciones de refusal ni de MMLU; la calidad del modelo tras la abliteracion y la cuantizacion no esta verificada empiricamente.
- La edicion de abliteracion puede degradar capacidades generales del modelo; no hay datos publicados que cuantifiquen esa perdida.
- El residuo de la direccion de abliteracion tras recuantizar es de media un 1,0–1,7 % (maximo 4,2 %), por lo que la eliminacion no es total.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados y longitud de contexto no declarados.
- El uso comercial esta permitido por la licencia Apache 2.0, pero se incluye sin cambios el USAGE_POLICY.md de Meta, cuyas condiciones deben revisarse.
- El formato NVFP4 exige hardware y kernels compatibles; no se garantiza su funcionamiento en todas las GPUs.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (19 de diciembre de 2026), por lo que carece de validacion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/melkorvp/Muse-Glimmer-1.5-30B-Uncensored-NVFP4
- Modelo base sin cuantizar: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Checkpoint NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Guia de inicio de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR de vLLM con soporte nativo: PR #75696 (sin URL directa en la informacion disponible)
- PR de SGLang con soporte nativo: PR #59492 (sin URL directa en la informacion disponible)
