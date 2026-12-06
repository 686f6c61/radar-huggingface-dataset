# Eth8/MiniMax-H3-ETH8-Vidal

## Resumen

MiniMax-H3-ETH8-Vidal es un modelo de generación de vídeo con audio sincronizado, distribuido como un merge no oficial del modelo base MiniMaxAI/MiniMax-H3. Lo publica el usuario Eth8 en Hugging Face y combina los pipelines FL2VA (frame-to-video con audio) y REF2V (reference-to-video) del modelo original, con ajustes orientados a mejorar la calidad visual y la animación. Se distribuye en formato fp8 escalado y en archivos safetensors de un solo fichero (diffusion-single-file), pensados para su uso en ComfyUI.

El modelo resuelve la generación multimodal de vídeo y audio: acepta texto, imagen, vídeo y audio como entradas y produce vídeo con pista de audio sincronizada. Cubre tareas como text-to-video, image-to-video, video-to-video, text-to-audio-video, reference-to-audio-video y audio-to-audio-video, lo que lo convierte en una herramienta versátil para pipelines creativos que necesitan audio y vídeo coherentes en una sola pasada.

Es relevante ahora porque el autor justifica explícitamente el cambio de cuantización: tras usar builds int8-convrot con salidas ruidosas que obligaban a repetir generaciones, el build fp8 produce visuales más limpios y requiere menos reintentos para el mismo prompt. El repositorio ocupa 57,3 GB y acumula 707 descargas. No hay información pública sobre arquitectura interna, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusión para vídeo y audio, derivado de MiniMax-H3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 escalado (fp8scaled); el autor menciona builds int8-convrot alternativos |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement (license: other) |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base MiniMax-H3 ni del merge publicado. Por los tags y el pipeline (image-to-video, text-to-audio-video, reference-to-audio-video), se trata de un modelo de difusión multimodal capaz de generar vídeo y audio de forma conjunta y sincronizada, con variantes de flujo condicionadas por imagen de referencia (REF2V) y por primer/último frame con audio (FL2VA).

El modelo es un merge de los checkpoints FL2VA y REF2V de MiniMax-H3, ajustado por el autor para mejorar apariencia y animación. Se acompaña de LoRAs externos: pi-H3 (versión 1.5 DWD 2Step Ref2V, con variante Comfy r64 de Kijai) y los LoRAs Pika H3 Flex (ref2va y fl2va en bf16). No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO. La innovación destacable es la elección de fp8 escalado frente a int8-convrot para reducir el ruido de salida y los reintentos necesarios.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video).
- Generación de vídeo a partir de imagen (image-to-video).
- Generación condicionada por imagen y texto simultáneamente (image-text-to-video).
- Transformación de vídeo existente (video-to-video).
- Generación conjunta de vídeo y audio sincronizado (text-to-audio-video, image-to-audio-video, image-text-to-audio-video, video-to-audio-video, audio-to-audio-video).
- Generación con referencia visual (reference-to-audio-video).
- Soporte de LoRAs para control de estilo y calidad (pi-H3, Pika H3 Flex).
- Flujos de dos pasos (2Step) mediante LoRAs de destilación para acelerar la generación.
- Integración con ComfyUI mediante workflows incluidos en el repositorio.

## Casos de uso

- Producción de vídeo publicitario con audio: el modelo genera clips con pista de audio sincronizada en una sola pasada, lo que reduce el número de herramientas y pasos en el pipeline creativo.
- Prototipado rápido de storyboards animados: a partir de una imagen de referencia (REF2V) se obtienen secuencias animadas que sirven para validar una idea antes de la producción final.
- Creación de contenido para redes sociales: el flujo text-to-audio-video permite generar piezas cortas con voz o ambiente sonoro sin postproducción de audio separada.
- Doblaje y adaptación de vídeo existente: las capacidades video-to-video y video-to-audio-video permiten transformar clips manteniendo coherencia entre imagen y sonido.
- Iteración creativa con LoRAs: los flujos pi-H3 2Step y Pika Flex permiten ajustar estilo y velocidad de generación según el proyecto, útil en estudios pequeños con recursos limitados.
- Generación de material para videojuegos o entornos virtuales: clips de referencia con audio para texturizar animaciones o generar cinemáticas preliminares.
- Investigación en generación multimodal: el modelo sirve como base para experimentar con merges, cuantizaciones y LoRAs en tareas de audio-vídeo conjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 57,3 GB, lo que da una orientación del espacio en disco necesario para descargar todos los checkpoints y LoRAs.
- Los ficheros principales son MiniMax-H3-Ref2V-ETH8_Vidal_fp8.safetensors y MiniMax-H3-FL2V-ETH8_Vidal_fp8.safetensors; al estar en fp8, la VRAM necesaria para cargar un checkpoint completo es del orden de decenas de GB, aunque no se especifica una cifra exacta.
- No se dispone de datos oficiales sobre GPU recomendadas (A100, H100, RTX 4090) ni sobre si cabe en GPU de consumo.
- El despliegue previsto es ComfyUI, dado que el autor incluye workflows y LoRAs compatibles con Comfy (variante r64 de Kijai). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de difusión.
- No se conocen datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3-ETH8-Vidal | no disponible | no disponible | no disponible (sin benchmarks) | minimax-h3-community-license-agreement | Hugging Face, 707 descargas |
| MiniMaxAI/MiniMax-H3 (base) | no disponible | no disponible | no disponible | minimax-h3-community-license-agreement | Hugging Face (modelo oficial) |
| Alternativas de generación audio-vídeo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con otros modelos de la misma categoría.

## Limitaciones y advertencias

- El autor describe el modelo como "uncensored", lo que implica ausencia de filtros de contenido y traslada al usuario la responsabilidad sobre los resultados generados.
- Se trata de un merge no oficial: no está validado por MiniMaxAI y puede presentar comportamientos distintos al modelo base.
- El autor reconoce problemas de ruido en builds int8 alternativos; aunque el fp8 mejora la limpieza, no se garantiza la ausencia de artefactos en todas las generaciones.
- La licencia minimax-h3-community-license-agreement es de tipo "other": es imprescindible revisar sus términos antes de cualquier uso comercial.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos de este modelo.
- No se documentan requisitos mínimos de hardware ni límites de resolución o duración de vídeo.
- El uso de LoRAs de terceros (pi-H3, Pika H3 Flex) añade dependencias externas cuya licencia y estabilidad deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eth8/MiniMax-H3-ETH8-Vidal
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- LoRA pi-H3: https://huggingface.co/Lakonik/pi-H3/tree/main
- LoRA pi-H3 para Comfy (Kijai): https://huggingface.co/Kijai/MiniMax-H3_comfy/tree/main/loras/pi-H3
- LoRAs Pika H3 Flex: https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_ref2va_v1_bf16.safetensors y https://huggingface.co/Comfy-Org/MiniMax-H3/resolve/main/loras/pika_h3_flex_fl2va_v1_bf16.safetensors
- Workflows: https://huggingface.co/Eth8/MiniMax-H3-ETH8-Vidal/tree/main/workflow
- DOI: 10.57967/hf/12115
