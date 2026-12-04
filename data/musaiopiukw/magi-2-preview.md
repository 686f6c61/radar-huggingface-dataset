# Musaiopiukw/MAGI-2-preview

## Resumen

MAGI-2 Preview es un modelo de generación unificada de audio y vídeo desarrollado por Sand.ai. Se trata de un modelo de 114 000 millones de parámetros construido sobre una arquitectura de mezcla de expertos (MoE) denominada MagiMoE, que activa únicamente 6000 millones de parámetros por token. El modelo genera clips de 10 segundos de duración a partir de un prompt de texto (T2V) o de un prompt combinado con una imagen fija (I2V), produciendo simultáneamente la pista de audio sincronizada con el vídeo.

La relevancia del modelo reside en su enfoque de eficiencia: al combinar una arquitectura MoE con un sistema de entrenamiento y un pipeline de datos co-diseñados, Sand.ai propone una vía para escalar la generación de vídeo sin que el coste computacional crezca linealmente con el número de parámetros. La generación se realiza en dos etapas: `magi2_preview` elimina el ruido del clip a baja resolución y `magi2_refiner` lo eleva hasta 1080p.

El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un repositorio de 306,7 GB. Está orientado a despliegues en infraestructura de gama alta: requiere ocho GPU NVIDIA Hopper para su ejecución según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) MagiMoE, con etapas de denoising y refiner |
| Parametros totales | 114 000 millones (114B) |
| Parametros activos | 6000 millones (6B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Duracion de clip | 10 segundos (unica duracion soportada) |
| Resolucion de salida | hasta 1080p (mediante etapa refiner) |
| Modalidades | texto, imagen, audio, video |

## Arquitectura y entrenamiento

MAGI-2 Preview se basa en MagiMoE, una arquitectura de mezcla de expertos en la que cada token activa 6000 millones de parámetros de un total de 114 000 millones. El sistema se ha co-diseñado en tres frentes: arquitectura, sistema de entrenamiento y pipeline de datos, según se detalla en el blog técnico de Sand.ai. La inferencia se estructura en dos etapas: una primera de denoising a baja resolución (`magi2_preview`) y una segunda de refinado hasta 1080p (`magi2_refiner`).

El modelo incorpora dependencias técnicas específicas como MagiAttention y MagiCompiler, lo que sugiere optimizaciones propias para el entrenamiento e inferencia de atención sobre arquitecturas MoE. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de vídeo a partir de texto (T2V): produce clips de 10 segundos con audio sincronizado.
- Generación de vídeo a partir de imagen y texto (I2V): anima una imagen fija guiada por un prompt.
- Generación de audio sincronizado con el vídeo, mezclado en el archivo de salida mediante ffmpeg.
- Generación multimodal unificada: texto, imagen, audio y vídeo en un mismo pipeline.
- Refinado a 1080p mediante la etapa `magi2_refiner`.
- Soporte de múltiples modalidades de entrada según los tags: text-to-audio-video, image-to-audio-video, image-text-to-audio-video.
- No se dispone de información sobre tool calling, agentes o razonamiento multi-paso en la documentación proporcionada.

## Casos de uso

- Producción de clips publicitarios cortos: el modelo genera 10 segundos de vídeo con audio sincronizado a partir de un prompt, adecuado para anuncios en redes sociales donde la duración breve es el formato estándar.
- Animación de imágenes fijas para marketing: la modalidad I2V permite convertir fotografías de producto o ilustraciones en clips animados con sonido, útil para catálogos interactivos.
- Generación de contenido para previsualización cinematográfica: la etapa refiner a 1080p permite obtener material de calidad suficiente para maquetas y storyboards animados.
- Creación de fondos animados con audio para aplicaciones y webs: clips de 10 segundos con pista sonora integrada para entornos de presentación o interfaces.
- Prototipado rápido en estudios de animación: generación de secuencias cortas para evaluar encuadres, ritmo y ambientación sonora antes de la producción final.
- Generación de material educativo audiovisual: clips breves con narración o ambiente sonoro para explicar conceptos de forma visual.
- Investigación en generación multimodal: el modelo sirve como base para estudiar la sincronización audio-vídeo y el escalado eficiente con MoE en tareas generativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU: ocho GPU NVIDIA Hopper (H100 o similar) según la model card.
- VRAM estimada: no disponible de forma explícita; el requisito de ocho GPU Hopper implica un despliegue multi-GPU de gama alta.
- No cabe en GPU de consumo (RTX 4090, etc.) según los requisitos declarados.
- Sistema operativo y entorno: Python 3.12, toolkit CUDA reciente y `ffmpeg` en el `PATH` para mezclar la pista de audio.
- Opciones de despliegue: imagen Docker oficial `sandai/magi-2-preview` (con etiqueta por commit) o instalación desde código fuente con `pip install -r requirements.txt`.
- Dependencias adicionales: MagiAttention y MagiCompiler.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Preview | 114B totales / 6B activos (MoE) | no disponible | texto, imagen, audio, video | Apache 2.0 | Hugging Face (sand-ai/MAGI-2-preview) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Duracion fija: el modelo solo soporta clips de 10 segundos, sin posibilidad de extender la duración.
- Requisito de hardware muy elevado: ocho GPU Hopper, lo que limita su uso a entornos con infraestructura de centro de datos.
- Sin información sobre sesgos: no se documentan sesgos conocidos en la model card.
- Riesgo de alucinación y artefactos: no se documenta el comportamiento del modelo ante prompts ambiguos o fuera de distribución.
- Idiomas: no se especifican los idiomas soportados para los prompts.
- Cuantización: no se documentan opciones de cuantización, lo que dificulta el despliegue en hardware inferior.
- Dependencia de ffmpeg: sin ffmpeg en el PATH, el vídeo se genera sin pista de audio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las dependencias (MagiAttention, MagiCompiler) por si tuvieran condiciones distintas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación comunitaria.

## Enlaces

- Hugging Face (repo consultado): https://huggingface.co/Musaiopiukw/MAGI-2-preview
- Hugging Face (repo oficial): https://huggingface.co/sand-ai/MAGI-2-preview
- Blog técnico: https://sand.ai/blog/magi-2-preview
- Página de Sand.ai: https://sand.ai
- Twitter de Sand.ai: https://x.com/SandAI_HQ
- Docker Hub: https://hub.docker.com/r/sandai/magi-2-preview
- MagiAttention: https://github.com/SandAI-org/MagiAttention
- MagiCompiler: https://github.com/SandAI-org/MagiCom
- Repositorio MAGI-1 (logo y referencia): https://github.com/SandAI-org/MAGI-1
