# GensPI/Vidu-S3

## Resumen

Vidu S3 es una familia de modelos generativos de vídeo en tiempo real desarrollada por GensPI, orientada a dos tareas principales: generación de avatares interactivos (Avatar) y edición de vídeo en directo (Editing). El modelo se distribuye con cuatro checkpoints cuantizados que combinan backbones de arquitectura MoE y densa con refinadores específicos de tarea, y es capaz de emitir vídeo 1080p en streaming sobre múltiples GPUs de consumo.

La propuesta diferencial es la latencia: ambos modelos pueden operar en modo tiempo real (streaming de cámara o sesión interactiva) además de en inferencia offline. Avatar sincroniza labios y movimiento corporal con audio de conducción, mientras que Editing transforma la apariencia, los objetos o el entorno de un vídeo fuente respetando su movimiento original, guiado por texto, imágenes de referencia o ambos.

El modelo se publica bajo la licencia comunitaria Vidu S3, con pesos en formato safetensors y cuantizaciones calibradas (W4A8 para los backbones Pro, INT8 para los Mini). El repositorio ocupa 820,6 GB e incluye decodificador LightVAE, Audio VAE y dependencias de codificadores externos como T5Gemma, Wan y wav2vec2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbones MoE (Pro) y densos (Mini) con refinador compartido por tarea; decodificador LightVAE, codificador de texto T5Gemma, codificador de vídeo Wan, Audio VAE y wav2vec2 |
| Parametros totales | Avatar Pro: 133B / Avatar Mini: 19B / Editing Pro: 125B / Editing Mini: 12,8B (mas refinadores: 13B Avatar, 6B Editing) |
| Parametros activos | Avatar Pro: 24B / Editing Pro: 16B (los Mini son densos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 calibrada (Pro), INT8 (Mini y refinadores) |
| Idiomas soportados | no disponible |
| Licencia | Vidu S3 Community Model License Agreement (licencia "other") |
| Formato de pesos | safetensors (repositorio PyTorch, checkpoints cuantizados con manifiesto de exportacion e indice de shards) |

## Arquitectura y entrenamiento

Vidu S3 se organiza en cuatro checkpoints: Avatar Pro (MoE, 133B totales / 24B activos), Avatar Mini (denso, 19B), Editing Pro (MoE, 125B totales / 16B activos) y Editing Mini (denso, 12,8B). Cada tarea comparte un refinador entre sus variantes Pro y Mini: 13B INT8 para Avatar y 6B INT8 para Editing. Los backbones Pro se exportan con cuantizacion W4A8 calibrada, mientras que los Mini usan INT8.

El pipeline combina varios componentes: el decodificador LightVAE (incluido en el repositorio), el codificador de texto T5Gemma, el codificador de vídeo Wan, un Audio VAE propio y el codificador de voz wav2vec2 de Meta. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el informe tecnico en arXiv (2612.05429) es la referencia indicada para esos detalles. La innovacion destacada es la capacidad de inferencia en tiempo real a 1080p sobre varias GPUs de consumo, con un modo Studio interactivo y un CLI offline.

## Capacidades

- Generacion de avatares interactivos con sincronizacion labial y movimiento corporal a partir de audio de conduccion o instrucciones habladas/escritas.
- Edicion de video en tiempo real sobre camara en directo o video grabado, guiada por texto, una o dos imagenes de referencia, o ambas.
- Video-to-video con preservacion del movimiento de la fuente.
- Audio-to-video para la tarea Avatar.
- Image-to-video como primer fotograma de arranque en sesiones de avatar.
- Insercion y sustitucion dinamica de imagenes de referencia durante una sesion (por ejemplo, cambio de vestuario o props en mitad del stream).
- Prompt timeline en modo offline: las imagenes de referencia pueden activarse en momentos concretos del video.
- S3-Director como componente auxiliar que genera discurso de conduccion y prompts de video para Avatar, o prompts de edicion a partir de texto e imagenes.
- Soporte de inferencia en tiempo real (streaming) y offline (CLI).
- Salida de video 1080p.

## Casos de uso

- Atencion al cliente con avatares: desplegar un personaje interactivo que responde con lip sync y lenguaje corporal a las consultas de los usuarios, manteniendo una sesion continua y admitiendo cambios de referencia (por ejemplo, mostrar un producto) en mitad de la conversacion.
- Formacion y e-learning: generar un presentador virtual que lea el guion del curso con sincronizacion labial precisa y pueda cambiar de vestuario o entorno mediante imagenes de referencia segun el modulo.
- Retransmision y creacion de contenido en directo: usar el modo Editing sobre una camara en directo para transformar la apariencia del streamer, sustituir objetos del plato o cambiar el fondo en tiempo real sin cortar la emision.
- Postproduccion rapida de video: aplicar el modo offline con prompt timeline para editar un video grabado (cambiar ropa del sujeto, reemplazar un microfono por un objeto, anadir efectos) respetando el movimiento original.
- Prototipado de campanas de marketing: generar variantes de un mismo video con distintos vestuarios, productos o escenarios usando imagenes de referencia, reduciendo el coste frente a rodajes adicionales.
- Doobles y localizacion de video: sustituir la voz y el habla de un presentador manteniendo el movimiento corporal, util para doblar contenido a otros idiomas con un avatar sincronizado.
- Asistentes embodied en interfaces conversacionales: integrar el avatar en aplicaciones de videollamada o quioscos interactivos donde el personaje responde a instrucciones habladas en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los backbones Pro (133B y 125B) con cuantizacion W4A8 requieren varios aceleradores; los Mini (19B y 12,8B) en INT8 son mas ligeros pero siguen necesitando memoria considerable sumando refinadores (13B y 6B INT8) y codificadores.
- La model card indica que ambos modelos pueden emitir 1080p en tiempo real sobre "multiples GPUs de consumo", sin especificar modelos concretos.
- GPU recomendadas: no disponible. El informe tecnico describe la configuracion de inferencia.
- Cabe en GPU de consumo: si, segun el autor, en configuracion multi-GPU para el modo tiempo real; no se detalla el numero minimo ni los modelos validos.
- Opciones de despliegue: inferencia via el codigo de GitHub (Studio interactivo y CLI offline); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo generativo de video.
- Latencia y throughput: no disponible salvo la afirmacion de streaming 1080p en tiempo real.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (generacion y edicion de video en tiempo real con avatares).

## Limitaciones y advertencias

- Licencia Vidu S3 Community Model License Agreement: es necesario revisar el texto completo antes de cualquier uso comercial; no es una licencia open source estandar.
- El acceso a los pesos requiere una cuenta de Hugging Face autorizada y la aceptacion de los terminos de acceso de T5Gemma (google/t5gemma-9b-9b-prefixlm-it), lo que anade una dependencia licencia.
- El repositorio pesa 820,6 GB, lo que implica requisitos de almacenamiento y ancho de banda elevados para la descarga.
- No se documentan idiomas soportados; el rendimiento multilingue del habla y la sincronizacion labial no esta verificado en la informacion disponible.
- No hay datos publicos de benchmarks ni de sesgos, por lo que el riesgo de alucinacion visual (artefactos, inconsistencias temporales) no puede cuantificarse.
- La generacion de avatares y edicion de video con personas reales plantea riesgos de suplantacion de identidad y deepfakes; es responsabilidad del usuario cumplir la normativa aplicable.
- La inferencia en tiempo real depende de una configuracion multi-GPU; el rendimiento en una sola GPU no esta especificado.
- El modelo depende de componentes externos (T5Gemma, Wan, wav2vec2) cuyas licencias y condiciones de uso deben respetarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/GensPI/Vidu-S3
- Licencia: https://huggingface.co/GensPI/Vidu-S3/blob/main/LICENSE
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.05429
- Codigo de inferencia (GitHub): https://github.com/shengshu-ai/Vidu-S3
- Web de Avatar: https://www.vidu.com/vidu-stream/avatar
- Web de Editing: https://www.vidu.com/vidu-stream/editing
- Documentacion API Avatar: https://platform.vidu.com/vidu-stream/doc/s2-avatar/realtime/quick-start
- Documentacion API Editing: https://platform.vidu.com/vidu-stream/doc/s2-editing/quick-start
- Terminos de acceso de T5Gemma: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
