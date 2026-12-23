# lly0571/Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16

## Resumen
Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16 es una conversión comunitaria del checkpoint NVFP4 oficial de Meta Superintelligence Labs (Muse-Glimmer-1.5-30B-NVFP4), publicada por el usuario lly0571. El cambio principal respecto al original es que el codificador de visión pasa de una mezcla MXFP8/NVFP4 a FP16 mediante un reescalado de residuos sin entrenamiento, mientras que los pesos NVFP4 del modelo de lenguaje se mantienen intactos. El objetivo es poder ejecutar el encoder visual en GPUs Turing (SM75), como la Tesla T10, que no soportan los formatos de cuantización nativos del checkpoint original. Es relevante porque permite desplegar un modelo multimodal de 30B con razonamiento en hardware antiguo, separando encoder y decodificador en servidores independientes con vLLM.

El modelo es multimodal de tipo image-text-to-text y está orientado a conversación con imágenes, con modo de razonamiento ("xhigh reasoning") y soporte de tool calling. El repo ocupa 23.4 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de visión + backbone de lenguaje); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 809.472 tokens por petición en la configuración de ejemplo (con `--max-model-len auto`) |
| Tipos de cuantizacion | NVFP4 en el backbone de lenguaje; FP16 en el vision encoder; el checkpoint base NVFP4 está cuantizado con ModelOpt (QAT) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards 1-4 reutilizables del original, shard 5 sustituido) |

## Arquitectura y entrenamiento
La arquitectura combina un codificador de visión (50 bloques, con `ln_pre`, `attn.proj` y `mlp.fc2`) con un backbone de lenguaje de 30B cuantizado en NVFP4 mediante cuantización consciente del entrenamiento (QAT) con ModelOpt. La conversión comunitaria aplica un reescalado de residuos sin entrenamiento: tras desquantizar los pesos del encoder visual, multiplica por 1/8 los pesos y sesgos de `ln_pre` y de cada `attn.proj` y `mlp.fc2` en los 50 bloques. Esto evita el desbordamiento en FP16 que se producía en `mlp.fc2` del último bloque (magnitud máxima medida en BF16 de 194.560, frente al límite FP16 de 65.504). El LayerNorm final cancela en gran medida la escala común, sin necesidad de datos de entrenamiento ni recorte de activaciones.

El checkpoint base de Meta está diseñado para GPUs NVIDIA Blackwell y usa el vision encoder cuantizado original. La versión de lly0571 habilita el encoder en FP16 para Turing (SM75). No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto y razonamiento multimodal (modo de razonamiento "xhigh").
- Comprensión de imágenes: entrada image-text-to-text, con soporte de hasta 4 imágenes por prompt en la configuración de ejemplo (vídeo deshabilitado).
- Localización visual punto-en-caja (Screenspot pro), con precisión de 71,66% en este checkpoint.
- Tool calling y function calling (parsers `muse_glimmer`, `--enable-auto-tool-choice`).
- Razonamiento multi-paso y agentes (parser de razonamiento `muse_glimmer`).
- Decodificación especulativa con método `dflash` y 7 tokens especulativos (configuración de ejemplo).
- Servido desagregado encoder/prefill/decode (E+PD) mediante `ECExampleConnector`.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Localización de elementos en interfaces (UI grounding): el modelo alcanza 71,66% en Screenspot pro con razonamiento xhigh, por lo que es útil para agentes que deben hacer clic en elementos concretos de capturas de pantalla.
- Agentes de automatización de escritorio: combinando tool calling y razonamiento multi-paso, el modelo puede planificar acciones sobre interfaces visuales y emitir llamadas a herramientas.
- Atención al cliente multimodal: el modelo procesa conversaciones multi-turno con imágenes adjuntas (hasta 4 por prompt) y un contexto de hasta 809.472 tokens por petición en la configuración de ejemplo.
- Despliegue en hardware legado: la separación encoder (Tesla T10, 6.480 MiB de VRAM) y decodificador (RTX 4080 SUPER 32GB) permite reutilizar GPUs Turing para el encoder y reservar GPUs más modernas para el LLM.
- Servido desagregado de alto rendimiento: con vLLM y `ECExampleConnector`, se pueden escalar encoder y decoder por separado según la carga de imágenes.
- Generación de código asistida por capturas: el modelo puede recibir capturas de errores o interfaces y generar explicaciones o parches, apoyado en tool calling para integrarse en pipelines.
- Análisis documental con imágenes: extracción de información de capturas y documentos mediante prompts multimodales con razonamiento.

## Benchmarks y rendimiento

| Benchmark | Este checkpoint | Checkpoint de Meta |
|---|---:|---:|
| Screenspot pro (Original) | 71,66% | 72,6% |

Ambas puntuaciones miden precisión punto-en-caja de extremo a extremo con razonamiento xhigh y sin herramientas, con un intento por captura y un prompt personalizado, usando encoder en Tesla T10 y decoder en RTX 4080 SUPER 32GB.

Además, en 24 imágenes reservadas el encoder alcanzó una similitud coseno media de 0,984770 frente a una desquantización BF16 del mismo checkpoint (mínimo por imagen de 0,961700). Los 53.712 tokens visuales de salida en 156 imágenes fueron finitos, con una magnitud máxima de activación monitorizada de 24.944.

## Requisitos de hardware
- VRAM del encoder (FP16, Tesla T10): 6.480 MiB (6,33 GiB) observados tras el warmup.
- VRAM del backbone LLM (NVFP4, RTX 4080 SUPER 32GB): 10,59 GiB de caché KV (809.714 tokens); el repo completo ocupa 23,4 GB.
- GPU recomendadas: encoder en Tesla T10 (SM75) o superior; backbone en GPU con soporte NVFP4 (Blackwell) o, según la configuración de ejemplo, RTX 4080 SUPER 32GB.
- Cabe en GPU consumer: sí, el backbone en una RTX 4080 SUPER de 32GB; el encoder en una Tesla T10.
- Opciones de despliegue: vLLM (nightly con PRs #75696 y #76016), con servido desagregado E+PD mediante `ECExampleConnector` y proxy `disagg_epd_proxy.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16 (este) | 30B | hasta 809.472 tokens por petición (config. ejemplo) | Apache 2.0 | Encoder FP16 para Turing; Screenspot pro 71,66% |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | 30B | no disponible | Apache 2.0 | Encoder cuantizado original para Blackwell; Screenspot pro 72,6% |
| Otros modelos de la colección Muse Glimmer 1.5 | no disponible | no disponible | Apache 2.0 | Variantes en la colección de Meta |

## Limitaciones y advertencias
- Las comprobaciones de similitud y de activaciones cubren solo imágenes fijas y no establecen precisión downstream.
- El reescalado 1/8 es una corrección sin entrenamiento; puede introducir diferencias numéricas frente al checkpoint original (Screenspot pro baja de 72,6% a 71,66%).
- El checkpoint base está pensado para GPUs Blackwell; el uso en Turing requiere la configuración desagregada de vLLM y PRs específicos (#75696, #76016), lo que implica dependencia de versiones nightly.
- El vídeo está deshabilitado en la configuración de ejemplo (`"video":{"count":0}`) y el límite es de 4 imágenes por prompt.
- Idiomas soportados no disponibles.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base de Meta.

## Enlaces
- Hugging Face: https://huggingface.co/lly0571/Muse-Glimmer-1.5-30B-NVFP4-ViT-FP16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- PR vLLM #75696: https://github.com/vllm-project/vllm/pull/75696
- PR vLLM #76016: https://github.com/vllm-project/vllm/pull/76016
- Papers referenciados: arxiv:2504.13181 y arxiv:2609.19969
