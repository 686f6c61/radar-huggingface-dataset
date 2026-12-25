# ibyteohdear/Sulphur-3-I-fuse-mike-t-raw-v2

## Resumen

Sulphur-3-I-fuse-mike-t-raw-v2 es un modelo de difusion para generacion de video a partir de texto e imagen, publicado por el usuario ibyteohdear en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo base multimodalart/MiniMax-H3-Pruned, que a su vez deriva de la familia MiniMax-H3, orientada a la sintesis conjunta de video y audio. El modelo se distribuye en formato diffusers con pesos safetensors y una tuberia modular propia (MiniMaxH3) que integra codificadores de texto, VAE de video y VAE de audio.

El repositorio ocupa 160,9 GB y declara 20.111.462.920 parametros en los metadatos del Hub, lo que lo situa en la categoria de modelos de video de gran escala, no aptos para GPU de consumo sin cuantizacion agresiva. La model card incluye un script de inferencia con Gradio, cuantizacion torchao (Int8 y Float8 weight-only) y un codificador de texto Qwen3-VL de 32B en NF4, lo que refleja un diseno pensado para ejecucion en entornos con VRAM elevada o en Hugging Face Spaces con GPU Zero.

Su relevancia actual radica en que combina text-to-video, image-to-video y generacion audio-video en una unica tuberia, con soporte de keyframes automaticos y etapas de refinado. La licencia no esta declarada y la model card incluye la etiqueta not-for-all-audiences, lo que condiciona su uso en produccion y su evaluacion legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion (pipeline modular MiniMaxH3) con VAE de video y VAE de audio; codificador de texto Qwen3-VL |
| Parametros totales | 20.111.462.920 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 weight-only y Float8 weight-only (torchao); NF4 para el codificador de texto Qwen3-VL-32B |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria diffusers), con custom_code |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de difusion de la familia MiniMax-H3, implementada en diffusers como una tuberia modular (`diffusers.modular_pipelines.minimax_h3`) con bloques secuenciales: preparacion de latentes y layout, fijado de timesteps, codificacion de texto, denoising, codificacion de keyframes automaticos, decodificacion y exportacion de video. Emplea dos autoencoders especificos, `AutoencoderKLMiniMaxH3` para video y `AutoencoderKLMiniMaxH3Audio` para audio, lo que permite generar pistas de audio sincronizadas con el video en la misma pasada de difusion.

El codificador de texto por defecto es `ibyteohdear/qwen3_vl_32b_bnb_nf4_v2` (Qwen3-VL-32B cuantizado en NF4), con alternativas de 4B y 8B en versiones abliterated cuando se activa el modo CLIP. El script de la model card soporta cuantizacion del modelo principal con torchao (Int8WeightOnlyConfig y Float8WeightOnlyConfig) y gestion de memoria con `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base declarado es `multimodalart/MiniMax-H3-Pruned`, un recorte del MiniMax-H3 original.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), con pipeline declarado `image-to-video`.
- Generacion conjunta de audio y video (audio-video) mediante VAE de audio dedicado.
- Codificacion de keyframes automaticos (`MiniMaxH3AutoKeyframeVaeEncoderStep`) para control temporal.
- Etapas de refinado posteriores al denoising, segun el flujo de progreso del script.
- Integracion con Gradio para demos interactivas.
- Soporte de cuantizacion en tiempo de carga (torchao Int8/Float8) para reducir huella de VRAM.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues explicitas.

## Casos de uso

- Prototipado de clips publicitarios: generar videos cortos con audio sincronizado a partir de un prompt de texto y una imagen de referencia, usando la tuberia image-to-video con keyframes automaticos para fijar la composicion inicial.
- Creacion de contenido para redes sociales: producir piezas verticales u horizontales con audio integrado en una sola pasada de difusion, reduciendo el numero de herramientas frente a pipelines separados de video y audio.
- Previsualizacion de storyboards: convertir imagenes clave en secuencias animadas para validar direccion de arte antes de una produccion real.
- Investigacion en generacion multimodal: estudiar la coherencia audio-video en modelos de difusion con VAE separados, usando las etapas de refinado y los distintos codificadores de texto (4B, 8B, 32B NF4).
- Demos en Hugging Face Spaces: el script incluye deteccion de `SPACES_ZERO_GPU` y uso de `/dev/shm` como directorio base, lo que facilita desplegar una demo con `spaces` y Gradio.
- Experimentacion con cuantizacion: comparar calidad de salida entre pesos en precision original, Int8 weight-only y Float8 weight-only para estudiar el impacto en fidelidad temporal y de audio.
- Fine-tuning y fusion de pesos: al ser un modelo derivado de MiniMax-H3-Pruned con etiqueta de fine-tune, sirve como punto de partida para ajustes especificos de estilo o dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 20.111 millones de parametros en precision completa (fp16/bf16) se requeririan del orden de 40 GB solo para pesos, mas el codificador Qwen3-VL-32B en NF4 y los VAE de video y audio.
- GPU recomendadas: A100 80GB o H100 80GB para ejecucion sin cuantizacion agresiva; el script contempla cuantizacion Int8/Float8 para reducir requisitos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en precision completa; seria necesario cuantizacion adicional no documentada en la model card.
- Opciones de despliegue: diffusers (libreria declarada), pipeline modular MiniMaxH3, Gradio, Hugging Face Spaces con GPU Zero y `spaces`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de este tipo).
- Latencia y throughput: no disponibles; el script emite trazas de progreso por etapas (GENERATE, REFINE, ENCODING) pero no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-I-fuse-mike-t-raw-v2 | 20.111.462.920 | no disponible | text-to-video, image-to-video, audio-video | no disponible | Hugging Face (diffusers) |
| multimodalart/MiniMax-H3-Pruned (modelo base) | no disponible | no disponible | video | no disponible | Hugging Face |
| MiniMax-H3 (familia original) | no disponible | no disponible | video y audio | no disponible | no disponible en la informacion proporcionada |
| Qwen3-VL-32B (codificador de texto usado) | 32B (NF4 en este pipeline) | no disponible | texto y vision | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de licencias de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y modalidad declarados.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; cualquier despliegue en produccion requiere verificar la licencia del modelo base y del fine-tune.
- Etiqueta `not-for-all-audiences`: el modelo esta marcado como no apto para todo publico, lo que implica riesgo de contenido sensible y necesidad de moderacion en produccion.
- Riesgo de alucinacion y artefactos temporales: como modelo de difusion de video, puede generar incoherencias entre fotogramas y desincronizacion entre audio y video; no se han publicado evaluaciones cuantitativas.
- Dependencia de un codificador de texto muy grande (Qwen3-VL-32B en NF4): incrementa la huella de memoria y la complejidad del despliegue.
- `custom_code` en los tags: requiere `trust_remote_code` y ejecucion de codigo del repositorio, con el riesgo de seguridad asociado.
- Repositorio de 160,9 GB: la descarga y el almacenamiento son costosos; el script usa `/mnt/data/huggingface` y `/dev/shm` como rutas de trabajo.
- Idiomas no declarados: no hay garantia de soporte multilingue en los prompts.
- Longitud de contexto no disponible: no se puede planificar la gestion de prompts largos.
- Sin datos de benchmarks: no es posible comparar objetivamente la calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-I-fuse-mike-t-raw-v2
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers referenciado en la model card: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4_v2
- Codificadores alternativos citados: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
