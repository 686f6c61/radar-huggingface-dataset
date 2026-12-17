# fastforks/sam2-1-hiera-tiny-video-fp16

## Resumen

`fastforks/sam2-1-hiera-tiny-video-fp16` es una conversion a precision mixta (FP16) del checkpoint original `facebook/sam2.1-hiera-tiny` de Meta, publicada por el usuario fastforks el 17 de diciembre de 2026. No es un modelo nuevo ni ha sido reentrenado: se trata del mismo modelo de segmentacion de imagenes y video SAM 2.1 (Segment Anything Model 2.1) en su variante "tiny" con backbone Hiera, convertido a FP16 para reducir el peso del checkpoint de 156,01 MB a 90,74 MB (una reduccion de aproximadamente el 42 %).

SAM 2.1 resuelve el problema de la segmentacion promptable (con puntos, cajas o mascaras) tanto en imagenes estaticas como en video, manteniendo la identidad de los objetos a lo largo de los fotogramas mediante un modulo de memoria. La variante hiera-tiny es la mas ligera de la familia y esta pensada para inferencia en tiempo real o en hardware con recursos limitados. La relevancia de esta publicacion concreta es practica: ofrece un artefacto mas pequeno, en formato safetensors y listo para inferencia CUDA FP16, con validacion de equivalencia numerica frente al checkpoint original.

La ficha se centra en el modelo subyacente (SAM 2.1 hiera-tiny) y en las particularidades de esta conversion FP16, ya que la model card del repositorio solo documenta el proceso de conversion y validacion, no las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 2.1 con backbone de vision Hiera (transformer jerarquico) y modulo de memoria para video |
| Parametros totales | no disponible (el checkpoint original pesa 156,01 MB; la conversion FP16, 90,74 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision/segmentacion, no de texto) |
| Tipos de cuantizacion | FP16 (precision mixta: vectores y tensores sensibles a la precision se mantienen en FP32) |
| Idiomas soportados | no disponible (modelo multimodal de vision, sin salida de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | facebook/sam2.1-hiera-tiny |
| Tamano del repositorio | 0,1 GB |
| Libreria | fastforks |

## Arquitectura y entrenamiento

El modelo base SAM 2.1 combina un codificador de imagen Hiera (transformer jerarquico con atencion por ventanas y convoluciones depthwise) con un codificador de prompts, un decodificador de mascaras y, para video, un modulo de memoria que almacena caracteristicas de fotogramas anteriores y las fusiona con la informacion del fotograma actual mediante atencion cruzada. El checkpoint incluye pesos del rastreador de video cargados de forma perezosa (lazy video tracker weights), segun indica la model card.

Esta publicacion no ha implicado entrenamiento adicional: fastforks convirtio el checkpoint original `sam2.1_hiera_tiny.pt` el 17 de diciembre de 2026 mediante dos scripts (`flatten_checkpoint.py` y `convert_fp16.py`) bajo licencia Apache-2.0. La conversion aplica FP16 a la mayoria de tensores pero mantiene en FP32 un conjunto seleccionado de capas sensibles a la precision, entre ellas el cuello del codificador de imagen (`image_encoder.neck.convs.2`, `convs.3`), los primeros bloques del tronco (`image_encoder.trunk.blocks.0`, `blocks.1`, `blocks.2`, `patch_embed`), `mask_downsample`, `maskmem_tpos_enc`, varias capas de atencion del modulo de memoria (`memory_attention.layers.0` a `layers.3`), el fusionador y downsampler del codificador de memoria (`memory_encoder.fuser`, `mask_downsampler`, `out_proj`, `pix_feat_proj`), los embeddings de "sin memoria" (`no_mem_embed`, `no_mem_pos_enc`, `no_obj_embed_spatial`, `no_obj_ptr`), las proyecciones de puntero de objeto (`obj_ptr_proj`, `obj_ptr_tpos_proj`) y todo el decodificador y codificador de prompts (`sam_mask_decoder`, `sam_prompt_encoder`). El SHA-256 esperado del safetensors resultante es `dfe6dd474e7ac8612a8e74baf56242aedfc1b48f034eefef2e81ec6a86e7b20e`.

La validacion documentada se realizo en una RTX 5060 Ti: el checkpoint original cargado en CUDA FP16 y esta copia produjeron tensores de runner y salidas golden identicos en cada modo (488 tensores en modo portable y 486 en modo kernels). Ademas, sobre seis fotogramas del conjunto DAVIS bike-packing con dos objetos, los prompts de mascara y caja en el primer fotograma dieron mascaras de salida, logits de mascara y puntuaciones de objeto identicas entre original y conversion en cada modo CUDA.

## Capacidades

- Segmentacion promptable de imagenes: genera mascaras a partir de puntos, cajas o mascaras de entrada.
- Segmentacion y seguimiento de video: propaga mascaras de objetos a lo largo de fotogramas manteniendo su identidad mediante el modulo de memoria.
- Multiples objetos simultaneos: soporta prompts para varios objetos en la misma secuencia (la validacion usa dos objetos).
- Salida de mascaras, logits de mascara y puntuaciones de objeto (object scores) para cada objeto rastreado.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Edicion de video asistida: el modelo puede segmentar un objeto en el primer fotograma con un prompt de caja o punto y propagar la mascara a lo largo de la secuencia, lo que permite aplicar efectos, desenfoques o recortes selectivos por objeto en pipelines de postproduccion.
- Anotacion automatica de datasets de vision: dado un conjunto de imagenes o videos, el modelo genera mascaras de alta calidad a partir de prompts minimos, acelerando la creacion de ground truth para entrenar modelos de segmentacion o deteccion.
- Rastreo de objetos en video de vigilancia o analitica: la combinacion de backbone Hiera-tiny y memoria de video permite seguir objetos concretos (vehiculos, personas, productos) en secuencias con hardware modesto, algo util en sistemas de conteo o analitica de trafico.
- Segmentacion interactiva en aplicaciones de escritorio o web: con 90,74 MB en FP16 y menos de 1 GB de VRAM estimada, el modelo puede integrarse en herramientas de recorte o seleccion de objetos que se ejecutan en GPU consumer, ofreciendo seleccion por clic casi instantanea.
- Procesamiento de imagen medica o cientifica (con cautela): la segmentacion promptable permite aislar regiones de interes en imagenes con un solo clic o caja; la variante tiny reduce el coste de despliegue en entornos con GPU limitada, aunque la precision debe validarse en cada dominio.
- Pipeline de generacion aumentada por recuperacion visual o edicion generativa: las mascaras producidas por SAM 2.1 pueden alimentar modelos de inpainting o de edicion de video para reemplazar o modificar objetos concretos manteniendo el resto del fotograma intacto.
- Prototipado rapido en investigacion: al ser una conversion FP16 con equivalencia numerica validada frente al original, sirve para reducir tiempos de descarga y almacenamiento en entornos de experimentacion sin cambiar el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una validacion de equivalencia numerica entre el checkpoint original y la conversion FP16 en una RTX 5060 Ti (488 tensores en modo portable, 486 en modo kernels, y salidas identicas en seis fotogramas de DAVIS bike-packing con dos objetos), sin metricas de calidad tipo mIoU o J&F.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint FP16 ocupa 90,74 MB en disco, por lo que la huella en VRAM es del orden de unos cientos de MB a menos de 1 GB segun resolucion de entrada y numero de objetos rastreados.
- GPU recomendadas: la validacion se realizo en una RTX 5060 Ti en modo CUDA FP16; por el tamano del modelo, cabe en cualquier GPU consumer moderna (RTX 3060 o superior, RTX 4060, RTX 4090) y tambien en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte CUDA FP16 y al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: la libreria declarada es `fastforks`, que selecciona automaticamente esta conversion al descargar el modelo para inferencia CUDA FP16; para uso con el codigo oficial de SAM 2 de Meta debe usarse el checkpoint original `sam2.1_hiera_tiny.pt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de segmentacion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| fastforks/sam2-1-hiera-tiny-video-fp16 | no disponible (checkpoint FP16 de 90,74 MB) | Segmentacion de imagen y video con memoria | Apache-2.0 | Hugging Face (fastforks) |
| facebook/sam2.1-hiera-tiny | no disponible (checkpoint original de 156,01 MB) | Segmentacion de imagen y video con memoria | Apache-2.0 | Meta / GitHub SAM 2 |
| facebook/sam2.1-hiera-small / base / large | no disponibles | Segmentacion de imagen y video con memoria | Apache-2.0 | Meta / GitHub SAM 2 |
| facebook/sam (SAM 1) | no disponibles | Segmentacion solo de imagen, sin memoria de video | Apache-2.0 | Meta / GitHub |

La comparativa se limita a variantes de la misma familia porque la informacion proporcionada no incluye datos de modelos de segmentacion de otros autores. La diferencia clave de esta publicacion frente al checkpoint original es el formato (safetensors frente a `.pt`) y el tamano (90,74 MB frente a 156,01 MB), con equivalencia numerica validada en CUDA FP16.

## Limitaciones y advertencias

- Es una conversion de precision, no un modelo nuevo: cualquier limitacion del SAM 2.1 hiera-tiny original se mantiene integra.
- La variante tiny es la menos precisa de la familia SAM 2.1; para tareas que requieran mascaras de alta fidelidad en objetos pequenos o escenas complejas conviene evaluar variantes mayores (small, base, large).
- La equivalencia numerica solo se ha validado en una RTX 5060 Ti en CUDA FP16 y sobre un unico clip de DAVIS (seis fotogramas, dos objetos); no hay garantia de comportamiento identico en otras GPU, precisiones o dominios.
- La model card indica que debe usarse el checkpoint original para precision completa; esta conversion esta orientada a inferencia CUDA FP16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia de uso en produccion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base procede de Meta y la model card enlaza a la licencia del repositorio SAM 2 en GitHub; conviene revisar dicha licencia antes de un despliegue comercial.
- No es un modelo de lenguaje: no debe esperarse generacion de texto, razonamiento, soporte multilingue ni tool calling.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica en el sentido habitual de los LLM), pero como modelo de vision puede fallar en objetos ocluidos, cambios bruscos de escena o clases poco representadas en sus datos de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fastforks/sam2-1-hiera-tiny-video-fp16
- Modelo base: https://huggingface.co/facebook/sam2.1-hiera-tiny
- Repositorio SAM 2 de Meta (licencia y documentacion): https://github.com/facebookresearch/sam2/blob/2b90b9f5ceec907a1c18123530e92e794ad901a4/README.md#license
- Checkpoint original: https://dl.fbaipublicfiles.com/segment_anything_2/092824/sam2.1_hiera_tiny.pt
- Herramientas de conversion de FastForks: https://github.com/kleinicke/fastforks/tree/270dd2f67a985fb11bb6f6a06f825529b64bab80/tools
- Configuracion del repositorio (incluye `base_model_sha256`): https://huggingface.co/fastforks/sam2-1-hiera-tiny-video-fp16/blob/main/config.json
