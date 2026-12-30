# ibyteohdear/Sulphur-3-raw

## Resumen
Sulphur-3-raw es un modelo de generacion de video multimodal desarrollado por el usuario de Hugging Face ibyteohdear, publicado el 14 de diciembre de 2026 y con un pipeline de image-to-video declarado en el Hub. Se trata de un ajuste fino (finetune) del modelo multimodalart/MiniMax-H3-Pruned, orientado a generacion de video a partir de texto e imagen con pista de audio asociada, dentro de la familia de modelos MiniMax H3.

El repositorio pesa 40,2 GB y los metadatos del Hub informan de 20.111.462.920 parametros de pesos completos, lo que lo situa en la liga de los modelos de difusion de video de gran tamano que requieren aceleracion GPU y tecnicas de cuantizacion agresivas para su ejecucion. La model card incluye un script de inferencia extenso que integra un pipeline modular de diffusers con un codificador de texto Qwen3-VL de hasta 32B en 4 bits, autoencoders de video y audio especificos de MiniMax H3 y tecnicas de cuantizacion torchao (Int8WeightOnlyConfig y Float8WeightOnlyConfig).

Su relevancia actual reside en que documenta, a traves del codigo publicado, una arquitectura de difusion de video con audio nativo (audio-video generation) y un flujo de trabajo modular basado en bloques de diffusers, lo cual resulta de interes para desarrolladores que necesiten reproducir pipelines de video generativo en infraestructura propia. El modelo esta marcado como not-for-all-audiences (NSFW) y su licencia no esta especificada.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline difussion modular para video y audio (familia MiniMax H3) con codificador de texto Qwen3-VL |
| Parametros totales | 20.111.462.920 (metadatos de pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8WeightOnlyConfig, Float8WeightOnlyConfig (torchao); codificador NF4 (repo ibyteohdear/qwen3_vl_32b_bnb_nf4); variantes CLIP/B4 abliteradas de Qwen3-VL |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo 40,2 GB) |

## Arquitectura y entrenamiento
La model card describe una arquitectura de difusion para generacion de video con audio integrado, articulada en torno a componentes especificos de MiniMax H3: AutoencoderKLMiniMaxH3 (video) y AutoencoderKLMiniMaxH3Audio (audio), junto con bloques modulares de diffusers que cubren la preparacion de latentes, la preparacion de layout, el conjunto de timesteps, la codificacion de texto, el denoising y la decodificacion. El codificador de texto es un modelo Qwen3-VL (familia de modelos de lenguaje con vision), seleccionable en versiones abliteradas de 4B u 8B o, por defecto en el script, una version de 32B cuantizada a NF4.

El script de inferencia incorpora pasos de auto-keyframe VAE encoding, lo que sugiere soporte para generacion de video condicionada por fotogramas clave, y utiliza la utilidad encode_video de diffusers para el export final. No se proporciona informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion linear. El modelo se presenta como un finetune de MiniMax-H3-Pruned, pero no se detalla el procedimiento de ajuste ni la naturaleza de los datos empleados.

## Capacidades
- Generacion de video a partir de texto (text-to-video) y a partir de imagen (image-to-video).
- Generacion conjunta de audio y video (audio-video), con autoencoder de audio dedicado.
- Acondicionamiento por fotogramas clave mediante auto-keyframe VAE encoding.
- Integracion con diffusers mediante pipelines modulares basados en bloques secuenciales.
- Codificacion de prompts con modelos Qwen3-VL de 4B, 8B o 32B (en NF4), lo que permite prompts multimodales con imagen y texto.
- Cuantizacion de pesos con torchao (Int8 y Float8 weight-only) para reduccion de huella de memoria.
- Despliegue compatible con Hugging Face Spaces (incluye integracion con la libreria spaces para SPACES_ZERO_GPU).

## Casos de uso
- Generacion de clips cortos para redes sociales a partir de una imagen fija: el modelo puede animar fotografias o ilustraciones mediante el pipeline image-to-video, anadiendo pista de audio sincronizada gracias al autoencoder de audio.
- Prototipado de previsualizaciones audiovisuales en publicidad: permite generar borradores de anuncios con audio y video a partir de un prompt y una imagen de referencia, sin equipos de produccion completos.
- Creacion de contenido generativo para videojuegos: generacion de animaciones de fondo o cinematica de escenas a partir de descripciones textuales, aprovechando la capacidad text-to-video.
- Investigacion en generacion de video multimodal: el modelo sirve como referencia reproducible para estudiar arquitecturas de difusion con audio nativo y pipelines modulares de diffusers.
- Experimentacion con cuantizacion y eficiencia de inferencia: las configuraciones torchao (Int8/Float8) y el uso de Qwen3-VL en NF4 permiten evaluar compromisos entre calidad y huella de memoria en GPUs de gama alta.
- Generacion de material audiovisual en entornos con GPUs de gran memoria: al tratarse de un modelo de 20B, tiene sentido en laboratorios con A100/H100 donde se quieran producir clips con audio de forma local y sin dependencia de APIs externas.
- Estudio de tecnicas de acondicionamiento por keyframes: el auto-keyframe VAE encoding publicado permite investigar el control de movimiento y la interpolacion entre fotogramas clave.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el script utiliza cuantizacion Int8/Float8 y, para el codificador, modelos Qwen3-VL en NF4 (32B) o abliterados (4B/8B). Con pesos de 20B, se estima una necesidad de al menos 24-48 GB de VRAM segun la precision y si se ejecuta el codificador de 32B; no disponible como cifra oficial.
- GPU recomendadas: A100 o H100 de 80 GB para ejecucion sin cuantizacion agresiva del codificador de 32B; GPUs de 24 GB (RTX 4090) podrian ser viables con cuantizacion intensiva del pipeline, aunque no documentado.
- Si cabe en consumer GPU: no confirmado; previsiblemente solo en configuraciones con cuantizacion agresiva y codificador reducido (Qwen3-VL 4B/8B).
- Opciones de despliegue: Hugging Face Spaces (el script contempla SPACES_ZERO_GPU), ejecucion local con CUDA y diffusers, integracion con torchao para cuantizacion. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-raw (ibyteohdear) | 20,1B | no disponible | sin benchmarks publicados | no disponible | Hub de HF (40,2 GB) |
| MiniMax-H3-Pruned (multimodalart) | no disponible | no disponible | no disponible | no disponible | Hub de HF (base del finetune) |
| Qwen3-VL-4B/8B/32B (prithivMLmods, abliterados/NF4) | 4B-32B | no disponible | no disponible | no disponible | Hub de HF (usados como codificador en el script) |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas de generacion de video de la misma categoria.

## Limitaciones y advertencias
- Contenido NSFW: el modelo esta etiquetado como not-for-all-audiences, lo que implica contenido adulto y responsabilidad del usuario en su uso y distribucion.
- Licencia no disponible: la ausencia de licencia explicita crea incertidumbre legal para uso comercial y distribucion derivada.
- Sin benchmarks publicados: no se puede verificar calidad de generacion, fidelidad audiovisual ni estabilidad frente a alternativas.
- Dependencia de codificadores de terceros cuantizados y abliterados (Qwen3-VL de prithivMLmods o NF4 de ibyteohdear), lo que anade variabilidad y riesgos de alucinacion en la interpretacion de prompts.
- Repositorio muy grande (40,2 GB) y codigo de inferencia extenso con dependencias especificas (diffusers personalizado desde ibyteohdear/diffusers, torchao, transformers, Qwen3-VL), lo que aumenta la fragilidad del entorno.
- Requiere infraestructura de GPU de gama alta o cuantizacion agresiva; no hay evidencia de que funcione en consumer GPU sin degradar calidad.
- Sin informacion sobre sesgos, idiomas o datos de entrenamiento, impidiendo evaluar riesgos de contenido estereotipado.

## Enlaces
- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-raw
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers personalizado: https://huggingface.co/ibyteohdear/diffusers
- Codificador Qwen3-VL 32B en NF4: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador Qwen3-VL 8B abliterado: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador Qwen3-VL 4B abliterado: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
