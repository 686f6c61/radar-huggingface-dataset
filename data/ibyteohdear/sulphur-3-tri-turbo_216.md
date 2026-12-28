# ibyteohdear/Sulphur-3-tri-turbo_216

## Resumen

Sulphur-3-tri-turbo_216 es un modelo de generación de vídeo con audio condicionado por texto e imagen, publicado por el usuario ibyteohdear en Hugging Face y distribuido con la librería diffusers. Se trata de un ajuste (finetune) del modelo base multimodalart/MiniMax-H3-Pruned, del que hereda la arquitectura de difusión modular MiniMax H3 para vídeo y audio. El repositorio contiene 20.111.462.920 parámetros en pesos completos y ocupa 241,4 GB, con pipeline declarada de image-to-video.

El modelo resuelve la generación conjunta de pistas de vídeo y audio a partir de una descripción textual o de una imagen de referencia, e incorpora un codificador de texto de la familia Qwen3-VL (32B cuantizado en NF4 en la configuración por defecto del autor, con variantes de 4B y 8B ablacionadas cuando se activa el modo CLIP). La relevancia inmediata radica en que demuestra un flujo de trabajo reproducible sobre diffusers modular, con cuantización Int8/Float8 vía torchao, pensado para ejecutarse en GPU de consumo o en Hugging Face Spaces con memoria compartida.

El modelo está etiquetado como no apto para todas las audiencias (not-for-all-audiences) y carece de licencia e idiomas declarados en los metadatos del Hub, lo que condiciona su evaluación para uso en producción. Se publicó el 5 de diciembre de 2026 y se actualizó el 28 de diciembre de 2026, acumulando 1878 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión modular MiniMax H3 (autoencoders de vídeo y audio + denoiser), con codificador de texto Qwen3-VL |
| Parametros totales | 20.111.462.920 (pesos completos según metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible (depende del codificador de texto Qwen3-VL; no se especifica en la model card) |
| Tipos de cuantizacion | Int8WeightOnlyConfig y Float8WeightOnlyConfig (torchao); NF4 (bnb) en el codificador de texto Qwen3-VL 32B; no se detallan cuantizaciones del modelo de difusión |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio con custom_code y pipeline diffusers) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline de difusión modular de MiniMax H3 compuesto por bloques secuenciales: preparación de latentes y layout (MiniMaxH3PrepareLatentsStep, MiniMaxH3PrepareLayoutStep), fijado de timesteps, codificación de texto (MiniMaxH3TextEncoderStep), denoising (MiniMaxH3DenoiseStep), codificación de keyframes con VAE (MiniMaxH3AutoKeyframeVaeEncoderStep) y decodificación final (MiniMaxH3DecodeStep). El pipeline incluye dos autoencoders específicos, AutoencoderKLMiniMaxH3 para vídeo y AutoencoderKLMiniMaxH3Audio para audio, lo que confirma que el modelo genera pistas de audio sincronizadas con el vídeo en una única pasada de difusión.

El condicionamiento textual se realiza con Qwen3VLForConditionalGeneration en su variante de 32B cuantizada en NF4 por defecto (ibyteohdear/qwen3_vl_32b_bnb_nf4), con alternativas ablacionadas de 4B y 8B (prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2 y Qwen3-VL-8B-Instruct-c_abliterated-v3) seleccionables mediante las banderas CLIP y B4. El código de ejemplo no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se detalla si el ajuste sobre MiniMax-H3-Pruned se realizó con LoRA, full fine-tuning o destilación turbo, aunque el sufijo "turbo" del nombre y el tamaño de 241,4 GB sugieren pesos completos. La decodificación se exporta mediante encode_video de diffusers.utils.export_utils.

## Capacidades

- Generación de vídeo condicionada por texto (text-to-video).
- Generación de vídeo condicionada por imagen (image-to-video), con codificación de keyframes mediante VAE.
- Generación conjunta de vídeo y audio (audio-video) con autoencoder de audio dedicado.
- Condicionamiento textual multilingüe potencial a través del codificador Qwen3-VL, aunque no se declaran idiomas oficiales.
- Ejecución en Hugging Face Spaces con detección automática de SPACES_ZERO_GPU y uso de /dev/shm como directorio de salida.
- Cuantización en tiempo de carga con torchao (Int8 y Float8 weight-only) para reducir huella de memoria.
- Soporte de descarga selectiva del repositorio de diffusers personalizado mediante snapshot_download con allow_patterns.
- Registro de sesiones con gestor de logs por hilo y barra de progreso redirigida a fichero (infraestructura de Gradio incluida en la model card).
- No se documentan tool calling, function calling, capacidades de agentes ni modo thinking.

## Casos de uso

- Generación de clips publicitarios a partir de una imagen de producto: el pipeline image-to-video permite fijar un keyframe inicial y sintetizar movimiento y audio sincronizado en una sola pasada, útil para prototipado rápido de anuncios.
- Creación de vídeo con audio para redes sociales: el modelo produce pista de audio junto al vídeo, lo que elimina la necesidad de un pipeline separado de TTS y muxing.
- Prototipado de escenas en producción audiovisual: usando el modo text-to-video se pueden generar previos de guion antes de rodaje, con la ventaja de que el modelo base MiniMax-H3-Pruned ya está podado para reducir coste computacional.
- Experimentación académica en generación conjunta vídeo-audio: la arquitectura modular de diffusers facilita sustituir bloques (por ejemplo, el codificador de texto Qwen3-VL 32B por variantes 4B u 8B ablacionadas) para estudios de ablación.
- Demos interactivas en Hugging Face Spaces: el código de la model card detecta SPACES_ZERO_GPU y redirige la salida a /dev/shm, lo que permite desplegar una demo Gradio sin almacenamiento persistente.
- Generación de material de animación para videojuegos indie: con keyframes de entrada se pueden producir clips cortos con audio ambiente para prototipos de juego.
- Evaluación de pipelines de cuantización: el soporte de Int8WeightOnlyConfig y Float8WeightOnlyConfig vía torchao permite comparar calidad frente a memoria en un modelo de 20B parámetros.
- Filtrado y moderación de contenido: dado el etiquetado not-for-all-audiences, el modelo también sirve como caso de estudio para pipelines de moderación que deban detectar contenido sensible generado por difusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 20,1B parámetros; en FP16 requiere aproximadamente 40 GB solo para pesos, más activaciones y los autoencoders de vídeo y audio. Con cuantización Int8 o Float8 (torchao) se reduce a unos 20 GB de pesos, y el codificador de texto Qwen3-VL 32B en NF4 añade aproximadamente 16-18 GB adicionales si se mantiene en memoria simultáneamente.
- GPU recomendadas: A100 80 GB o H100 80 GB para ejecución en FP16 sin cuantizar; A100 40 GB o RTX 6000 Ada 48 GB con cuantización Int8/Float8 y codificador de texto en NF4.
- GPU de consumo: no cabe en RTX 4090 24 GB en configuración por defecto (20B pesos + codificador 32B NF4 superan 24 GB); sería necesario descargar el codificador de texto a variantes 4B u 8B (banderas CLIP/B4) y cuantizar el denoiser, o usar descarga por capas.
- Opciones de despliegue: diffusers modular (obligatorio, con repositorio personalizado ibyteohdear/diffusers), Gradio para demos, Hugging Face Spaces con SPACES_ZERO_GPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje autoregresivo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Almacenamiento: el repositorio ocupa 241,4 GB, por lo que se requiere ese espacio en disco o descarga selectiva con allow_patterns.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sulphur-3-tri-turbo_216 | 20,1B | No disponible | Difusión vídeo+audio | No disponible | Hugging Face (1878 descargas) |
| multimodalart/MiniMax-H3-Pruned | No disponible | No disponible | Difusión vídeo | No disponible | Hugging Face (modelo base) |
| Qwen3-VL-32B-Instruct (codificador usado) | 32B | No disponible | LLM multimodal | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría. La comparación con MiniMax-H3-Pruned es estructural (Sulphur-3 es un finetune del primero), y la comparación con Qwen3-VL-32B es funcional (actúa como codificador de texto del pipeline).

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; es un bloqueo para producción.
- Etiquetado como not-for-all-audiences: el modelo puede generar contenido sensible o no apto para todos los públicos; requiere moderación si se expone a usuarios finales.
- Riesgo de alucinación visual y auditiva: como todo modelo de difusión, puede producir artefactos, incoherencias temporales y audio no sincronizado con la escena.
- Idiomas no declarados: no hay garantía de calidad multilingüe en los prompts, aunque el codificador Qwen3-VL sea multilingüe.
- Dependencia de un repositorio diffusers personalizado (ibyteohdear/diffusers): el código de ejemplo inyecta esa ruta en sys.path, lo que introduce riesgo de cadena de suministro y de compatibilidad con versiones estándar de diffusers.
- Tamaño de 241,4 GB: inviable en la mayoría de estaciones de trabajo sin almacenamiento dedicado o descarga selectiva.
- Cero likes y autor único: no hay validación comunitaria significativa ni mantenimiento documentado más allá de la última actualización del 28 de diciembre de 2026.
- El código de la model card incluye rutas absolutas (/mnt/data/huggingface, /dev/shm) y variables de entorno (HF_TOKEN, SPACES_ZERO_GPU) que deben adaptarse antes de ejecutar; no es un script listo para producción.
- No se documenta el proceso de entrenamiento ni los datos utilizados, por lo que no se pueden evaluar sesgos de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ibyteohdear/Sulphur-3-tri-turbo_216
- Modelo base: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Repositorio diffusers personalizado: https://huggingface.co/ibyteohdear/diffusers
- Codificador de texto por defecto: https://huggingface.co/ibyteohdear/qwen3_vl_32b_bnb_nf4
- Codificador alternativo 8B: https://huggingface.co/prithivMLmods/Qwen3-VL-8B-Instruct-c_abliterated-v3
- Codificador alternativo 4B: https://huggingface.co/prithivMLmods/Qwen3-VL-4B-Instruct-c_abliterated-v2
