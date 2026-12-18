# harkokdv/Wan-2.2

## Resumen

`harkokdv/Wan-2.2` es un repositorio de empaquetado (repackaging) de pesos de la familia Wan 2.2 de generación de vídeo e imagen, publicado por el usuario `harkokdv` en formato de archivo único para ComfyUI. No es un modelo entrenado desde cero por ese autor: agrupa checkpoints, LoRAs, encoders de texto y VAEs procedentes de una docena de repositorios originales (Wan-AI, alibaba-pai, nvidia y lightx2v) en un único espacio de nombres con la estructura de carpetas que espera ComfyUI.

El repositorio cubre las variantes Wan 2.2 de 14B y 5B: texto a vídeo (T2V), imagen a vídeo (I2V), primer y último fotograma a vídeo (FLF2V), texto+imagen a vídeo (TI2V), audio a vídeo (S2V), control de cámara, control de movimiento, inpainting, edición de imagen con ChronoEdit y LoRAs de destilación de 4 pasos de lightx2v. El tamaño del repositorio es de 734,3 GB, lo que refleja la acumulación de múltiples variantes y precisiones (fp16, bf16, fp8 escalado, int8).

Su relevancia práctica es de infraestructura: permite a un usuario de ComfyUI descargar en un solo lugar los ficheros necesarios para ejecutar los flujos de trabajo oficiales de Wan 2.2, sin tener que rastrear cada variante en repositorios separados. No aporta mejoras de modelo ni pesos nuevos; la licencia declarada es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (familia Wan 2.2), con variantes de 14B y 5B; no se detalla la arquitectura interna (DiT, MoE u otra) en la información disponible |
| Parametros totales | 14B y 5B según la variante (indicado en los nombres de fichero); no se especifica el número exacto por componente |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica en el sentido de LLM; no se indica longitud de prompt ni número de fotogramas) |
| Tipos de cuantizacion | fp16, bf16, fp8 escalado (`fp8_scaled`), int8 (`int8_convrot`) |
| Idiomas soportados | No disponible (la model card no lo indica; el encoder de texto es UMT5-XXL, multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivos únicos para ComfyUI, `diffusion-single-file`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los modelos Wan 2.2. Los nombres de fichero indican la existencia de variantes de 14B y 5B, y en varias de ellas (T2V, I2V, Fun Control, Fun Inpaint, Fun VACE, Fun Camera) los pesos están divididos en dos componentes, `high_noise` y `low_noise`, lo que sugiere un esquema de dos etapas de ruido o dos redes especializadas por nivel de ruido. El pipeline declarado es `image-to-video` y la librería es `diffusion-single-file`, orientada a ComfyUI.

Los componentes auxiliares incluidos son el encoder de texto UMT5-XXL (en fp16, int8 y fp8), el VAE de Wan 2.2 y el VAE de Wan 2.1, y un encoder de audio `wav2vec2_large_english_fp16` para la variante S2V (audio a vídeo). Se incluyen LoRAs de destilación de 4 pasos de lightx2v para T2V e I2V, y un LoRA de reiluminación para Animate. No se proporcionan datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), ni innovaciones técnicas documentadas en la model card.

## Capacidades

- Generación de vídeo a partir de texto (T2V) con las variantes de 14B.
- Generación de vídeo a partir de una imagen (I2V) con las variantes de 14B.
- Generación de vídeo a partir de primer y último fotograma (FLF2V).
- Generación de vídeo a partir de texto e imagen (TI2V) con la variante de 5B.
- Generación de vídeo guiada por audio (S2V) mediante el encoder wav2vec2 incluido.
- Control de cámara (Fun Camera Control) y control de movimiento (Fun Control) en variantes de 14B y 5B.
- Inpainting de vídeo (Fun Inpaint) en variantes de 14B y 5B.
- Control de vídeo con VACE (Fun VACE, 14B).
- Edición de imagen con ChronoEdit 14B.
- Reiluminación de vídeo mediante LoRA (Animate 14B relight).
- Aceleración a 4 pasos mediante LoRAs de destilación de lightx2v.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, por tratarse de modelos de difusión y no de modelos de lenguaje.

## Casos de uso

- Prototipado de vídeo generativo en ComfyUI: el repositorio permite montar los flujos oficiales de T2V, I2V y TI2V descargando los archivos en las carpetas `diffusion_models`, `text_encoders`, `vae` y `loras`, sin buscar cada variante por separado.
- Animación de retratos o personajes a partir de una imagen fija: la variante I2V de 14B y la variante Animate permiten animar una fotografía con control de movimiento y reiluminación mediante el LoRA incluido.
- Sincronización labial y vídeo guiado por voz: la variante S2V con el encoder wav2vec2 permite generar vídeo cuyo movimiento facial sigue una pista de audio, útil para avatares y doblaje.
- Control cinematográfico de cámara: las variantes Fun Camera Control permiten especificar trayectorias de cámara en la generación, adecuadas para previsualización de planos y storyboards.
- Edición y retoque de vídeo existente: las variantes Fun Inpaint y Fun VACE permiten sustituir o modificar regiones de un vídeo manteniendo la coherencia temporal, útil en postproducción.
- Edición de imagen con ChronoEdit 14B: el flujo de edición de imagen incluido sirve para modificar fotografías con instrucciones textuales dentro del mismo entorno ComfyUI.
- Generación rápida con destilación: los LoRAs de lightx2v permiten reducir a 4 pasos el muestreo de T2V e I2V, lo que facilita iteración rápida en equipos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por el tamaño de los ficheros, las variantes de 14B en fp16/bf16 requieren del orden de 28 GB solo para los pesos del modelo de difusión, a lo que se suman el encoder de texto UMT5-XXL (varios GB) y el VAE; las variantes en fp8 escalado o int8 reducen esa cifra aproximadamente a la mitad. Las variantes de 5B son considerablemente más ligeras.
- GPU recomendadas: no se indica una lista oficial. Por tamaño, las variantes de 14B en fp16/bf16 encajan en A100 80 GB, H100 80 GB o GPUs con 48 GB o más; las variantes en fp8 o int8 pueden caber en GPUs de 24 GB (RTX 4090, RTX 3090) con gestión cuidadosa de memoria.
- GPU de consumo: las variantes de 5B y las de 14B cuantizadas a fp8/int8 son las candidatas a ejecutarse en GPUs de consumo de 24 GB; no hay datos oficiales de compatibilidad.
- Opciones de despliegue: ComfyUI es el entorno previsto (estructura de carpetas y workflows oficiales incluidos). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| harkokdv/Wan-2.2 (este repo) | 14B y 5B (varias variantes) | No disponible | Apache 2.0 | Hugging Face, empaquetado para ComfyUI |
| Wan-AI/Wan2.2-T2V-A14B | 14B | No disponible | Apache 2.0 (según repo base) | Hugging Face |
| Wan-AI/Wan2.2-I2V-A14B | 14B | No disponible | Apache 2.0 (según repo base) | Hugging Face |
| Wan-AI/Wan2.2-TI2V-5B | 5B | No disponible | Apache 2.0 (según repo base) | Hugging Face |

La comparativa se limita a los repositorios base citados en la model card, ya que no se dispone de datos de rendimiento ni de otros modelos de vídeo comparables en la información proporcionada. La diferencia principal de este repositorio frente a los originales es el empaquetado conjunto y la estructura de carpetas para ComfyUI, no el modelo en sí.

## Limitaciones y advertencias

- El repositorio es un repackaging de terceros: no hay garantía de que los pesos coincidan bit a bit con los originales ni de que se actualicen cuando los repositorios base cambien.
- El tamaño del repositorio (734,3 GB) implica un coste de almacenamiento y descarga muy elevado; conviene descargar solo los ficheros necesarios para el flujo de trabajo concreto.
- La model card no documenta sesgos, riesgo de alucinación visual, limitaciones de duración de vídeo, resolución soportada ni idiomas de los prompts; estos datos deben consultarse en los repositorios originales.
- La licencia Apache 2.0 se hereda de los modelos base, pero no se detallan restricciones adicionales de uso comercial ni de contenido generado; conviene verificar las condiciones de cada repositorio original antes de uso en producción.
- Al tratarse de modelos de difusión, no aplican conceptos de contexto de LLM, tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- No se han publicado benchmarks ni métricas de calidad en la información disponible, por lo que no es posible evaluar el rendimiento frente a alternativas sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/harkokdv/Wan-2.2
- Ejemplos de ComfyUI para Wan 2.2: https://comfyanonymous.github.io/ComfyUI_examples/wan22/
- Workflow I2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_i2v.json
- Workflow FLF2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_flf2v.json
- Workflow T2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_t2v.json
- Workflow TI2V 5B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_ti2v.json
- Workflow Fun Control 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_control.json
- Workflow S2V 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_s2v.json
- Workflow ChronoEdit 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/image_chrono_edit_14B.json
- Workflow Fun Camera 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_camera.json
- Workflow Fun Control 5B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_fun_control.json
- Workflow Fun Inpaint 14B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_14B_fun_inpaint.json
- Workflow Fun Inpaint 5B: https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_wan2_2_5B_fun_inpaint.json
- Modelo base ChronoEdit: https://huggingface.co/nvidia/ChronoEdit-14B-Diffusers
- Modelo base Wan2.2-Animate-14B: https://huggingface.co/Wan-AI/Wan2.2-Animate-14B
- Modelo base Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base Wan2.2-S2V-14B: https://huggingface.co/Wan-AI/Wan2.2-S2V-14B
- Modelo base Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Modelo base Wan2.2-Fun-A14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control-Camera
- Modelo base Wan2.2-Fun-A14B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-Control
- Modelo base Wan2.2-Fun-5B-Control: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-Control
- Modelo base Wan2.2-Fun-5B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-5B-InP
- Modelo base Wan2.2-Fun-A14B-InP: https://huggingface.co/alibaba-pai/Wan2.2-Fun-A14B-InP
- Modelo base Wan2.2-VACE-Fun-A14B: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- LoRAs de destilación: https://huggingface.co/lightx2v/Wan2.2-Distill-Loras
