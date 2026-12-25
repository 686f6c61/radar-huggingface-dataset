# ibyteohdear/Sulphur-3-I-fuse-twin-turbo-raw

## Resumen

Sulphur-3-I-fuse-twin-turbo-raw es un modelo de difusion para generacion de video a partir de texto e imagen, publicado por el usuario ibyteohdear y derivado del modelo base multimodalart/MiniMax-H3-Pruned, a su vez de la familia MiniMax H3. El repositorio se distribuye en formato diffusers con pesos safetensors y una tuberia personalizada (custom_code) que orquesta codificadores de texto, VAE de video, VAE de audio y un modulo de denoising modular del espacio de trabajo MiniMax H3.

El modelo esta etiquetado como text-to-video, image-to-video y audio-video, con lo que cubre generacion de clips a partir de prompt, animacion de imagenes fijas y sincronizacion de pista de audio en la misma tuberia. Los metadatos del Hub declaran aproximadamente 20.111 millones de parametros de pesos completos y un tamano de repositorio de 80,5 GB, lo que lo situa en la gama alta de los modelos de difusion de video y condiciona fuertemente los requisitos de hardware.

Su relevancia actual radica en que es un fine-tune reciente (creado y actualizado en diciembre de 2026) sobre un modelo podado de MiniMax H3, que incorpora en la propia model card una tuberia de inferencia completa con cuantizacion torchao (int8 y float8 weight-only), carga de codificadores Qwen3-VL de 4B, 8B o 32B en 4 bits, y una implementacion de bloques modulares para preparar latentes, timesteps, layout y denoising. La ficha debe leerse con cautela: el modelo esta marcado como not-for-all-audiences y no declara licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion modular sobre MiniMax H3 (AutoModel de diffusers) con VAE de video AutoencoderKLMiniMaxH3, VAE de audio AutoencoderKLMiniMaxH3Audio y codificador de texto Qwen3-VL (segun la tuberia de la model card) |
| Parametros totales | 20.111.462.920 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; depende del codificador de texto utilizado (Qwen3-VL) |
| Tipos de cuantizacion | no especificados para los pesos del modelo; la tuberia de la model card aplica cuantizacion int8 y float8 weight-only via torchao a modulos del pipeline, y usa el codificador de texto en 4 bits (bnb nf4) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato diffusers) |

## Arquitectura y entrenamiento

La model card describe una tuberia de difusion modular con bloques secuenciales (`SequentialPipelineBlocks` y `ModularPipelineBlocks`) en la que se encadenan: configuracion inicial (`MiniMaxH3SetupStep`), codificacion de texto (`MiniMaxH3TextEncoderStep`), preparacion de latentes y layout (`MiniMaxH3PrepareLatentsStep`, `MiniMaxH3PrepareLayoutStep`), fijacion de timesteps (`MiniMaxH3SetTimestepsStep`), denoising (`MiniMaxH3DenoiseStep`), codificacion de fotogramas clave con VAE (`MiniMaxH3AutoKeyframeVaeEncoderStep`) y decodificacion (`MiniMaxH3DecodeStep`). El resultado se exporta con `encode_video`, lo que confirma que el modelo genera video y audio en una misma pasada.

El codificador de texto se instancia con `Qwen3VLForConditionalGeneration` (Qwen3-VL), con variantes de 4B, 8B o 32B segun los flags `CLIP` y `B4` del script, y en la configuracion por defecto se descarga un Qwen3-VL-32B en 4 bits (repositorio `ibyteohdear/qwen3_vl_32b_bnb_nf4_v2`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni sobre el proceso de poda de MiniMax-H3-Pruned del que deriva. El tag `10eros` y `not-for-all-audiences` indica que el ajuste puede contener datos o prompts para adultos, aunque no se describe el proceso de fine-tune. La arquitectura concreta de los bloques de denoising internos (transformer de difusion, atencion espacial-temporal, etc.) no se detalla en la model card y aparece solo como codigo importado desde una rama de diffusers externa (`ibyteohdear/diffusers`).

## Capacidades

- Generacion de video a partir de texto (text-to-video) con prompts descriptivos.
- Generacion de video a partir de imagen (image-to-video), incluyendo codificacion de fotogramas clave mediante `MiniMaxH3AutoKeyframeVaeEncoderStep`.
- Generacion conjunta de video y audio (audio-video), con un VAE de audio dedicado (`AutoencoderKLMiniMaxH3Audio`).
- Condicionamiento por codificador de texto multimodal Qwen3-VL, lo que en principio permite prompts de texto e imagen.
- Tuberia modular configurable: pasos de preparacion de layout y latentes, fijacion de timesteps y decodificacion por bloques.
- Expo de cuantizacion weight-only (int8 y float8) para reducir huella de memoria en inferencia.
- Integracion con Hugging Face Spaces (soporte `spaces` y `SPACES_ZERO_GPU`) y con almacenamiento en `/dev/shm`.
- No se documentan capacidades de tool calling, function calling, agentes, multilingues mas alla del codificador usado, ni modo de razonamiento.

## Casos de uso

- Generacion de videos cortos para redes sociales: a partir de un prompt de texto o una imagen fija, el pipeline produce clips con audio, lo que evita tener que sincronizar manualmente pista de sonido y video.
- Animacion de imagenes de producto: usar image-to-video para generar clips breves de producto a partir de una fotografia, con el codificador de fotogramas clave (`MiniMaxH3AutoKeyframeVaeEncoderStep`) permitiendo fijar la imagen inicial y mantener coherencia de marca.
- Text-to-video con locucion o musica: la combinacion de VAE de video y VAE de audio en el mismo pipeline permite generar anuncios o intros con pista de audio generada conjuntamente, reduciendo el numero de procesos externos.
- Prototipado de storyboards: generar tomas rapidas a partir de descripciones para validar escenas antes de pasar a una produccion con modelos de mayor calidad.
- Creacion de contenido de archivo para datos sinteticos: generar clips etiquetados a partir de prompts para entrenar modelos de vision o de video.
- Investigacion en difusion de video: al ser una tuberia modular con bloques separados, sirve como referencia para experimentar con cambios en el codificador de texto (cambiando entre Qwen3-VL 4B, 8B y 32B en 4 bits), en la cuantizacion o en los pasos de denoising.
- Demo interactiva en Hugging Face Spaces: el script detecta el entorno `SPACES_ZERO_GPU` y usa `/dev/shm` para el almacenamiento temporal, lo que permite desplegarlo como demo con GPU Zero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de evaluacion comparativa ni metricas de FVD, CLIP score, sincronizacion audio-video u otras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 20,1 miles de millones de parametros en pesos completos, la inferencia en fp16 requiere del orden de 40 GB solo para pesos del modelo de difusion, mas los VAE de video y audio y el codificador Qwen3-VL-32B en 4 bits (que anade varios GB). Se recomienda planificar al menos 48-80 GB para una ejecucion sin cuantizar.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para pesos completos; con cuantizacion int8/float8 weight-only via torchao y el codificador de texto en 4 bits, podria reducirse a GPUs de 24-48 GB (por ejemplo A6000, L40S o RTX 4090 24GB), aunque no hay cifras verificadas en la informacion.
- Posibilidad de ejecucion en GPU de gama de consumo: no confirmada; el codigo contempla cuantizacion weight-only y un codificador de texto de 4B/8B en variantes `CLIP`/`B4`, lo que sugiere que el autor busca reducir huella, pero no se documentan resultados en consumer GPU.
- Opciones de despliegue: el pipeline usa diffusers modular con una rama personalizada descargada desde `ibyteohdear/diffusers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion).
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio ocupa 80,5 GB, por lo que se necesita ese espacio en disco mas el espacio de descarga de la rama de diffusers y del codificador de texto.

## Comparativa con modelos similares

No se dispone de datos de benchmark ni de especificaciones verificadas de los modelos comparables en la informacion proporcionada, por lo que la comparativa numerica no esta disponible. Se ofrecen como referencias de la misma categoria los siguientes modelos, sin cifras de rendimiento confirmadas en esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sulphur-3-I-fuse-twin-turbo-raw | 20,11 B pesos totales | no disponible | no disponible | Hugging Face (repo 80,5 GB) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| MiniMax H3 (familia original) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos de difusion de video open source | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se declara licencia. Antes de cualquier uso comercial o redistribution hay que consultar al autor, ya que la ausencia de licencia impide asumir permisos.
- Etiquetado `not-for-all-audiences` y `10eros`: el modelo puede generar contenido para adultos o inapropiado; debe aplicarse filtrado y politicas de uso en produccion.
- La model card depende de una rama personalizada de diffusers (`ibyteohdear/diffusers`) y de un codificador de texto alojado por el mismo autor (`ibyteohdear/qwen3_vl_32b_bnb_nf4_v2`), ademas de versiones `abliterated` de Qwen3-VL; esto anade riesgo de suministro, de reproducibilidad y de seguridad (los modelos abliterated reducen la alineacion).
- La tuberia usa `HF_TOKEN` y descarga dependencias desde el Hub; deben fijarse revisiones concretas de modelo y de codigo para evitar cambios no esperados.
- No hay informacion sobre sesgos, datos de entrenamiento, numero de tokens, uso de RLHF/DPO ni evaluacion de seguridad.
- No hay datos de benchmarks ni de calidad video/audio, por lo que no se puede garantizar el rendimiento frente a alternativas.
- El codigo de la model card contiene rutas absolutas (`/mnt/data/huggingface`, `/dev/shm`, `./out`) y variables de entorno especificas de un entorno concreto; hay que adaptarlo antes de usarlo en otro sistema.
- Riesgo de alucinacion en la generacion de video: al ser un modelo de difusion generativa, puede producir artefactos, incoherencias temporales y contenido no fiel al prompt.
- El tamano del repositorio (80,5 GB) y la falta de documentacion sobre cuantizacion oficial pueden implicar descargas lentas y dificultades de despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-I-fuse-twin-turbo-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Rama personalizada de diffusers usada por el pipeline: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Variantes del codificador de texto (modo CLIP): https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos enlazados.
