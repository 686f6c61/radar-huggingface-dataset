# Comfy-Org/Wan_2.1_ComfyUI_repackaged

## Resumen
Comfy-Org/Wan_2.1_ComfyUI_repackaged es un repositorio de empaquetado de pesos del modelo de generacion de video Wan 2.1, publicado por Comfy-Org para su uso directo en ComfyUI. No es un modelo nuevo: es una recopilacion de archivos single-file (safetensors) derivados de los modelos oficiales Wan-AI y de variantes de terceros como los Wan2.1-Fun de alibaba-pai, MAGREF, Wan-Alpha e InfiniteTalk, reorganizados en la estructura de carpetas que espera ComfyUI.

El repositorio cubre el ecosistema completo de Wan 2.1: generacion texto-a-video (T2V) en versiones de 1.3B y 14B, imagen-a-video (I2V) en 480p y 720p, primer/ultimo fotograma a video (FLF2V), edicion y control de video con VACE (1.3B y 14B) y variantes Fun con control de camara e inpainting. El objetivo es que el usuario de ComfyUI pueda descargar directamente los pesos en el formato y precision necesarios sin tener que convertir checkpoints originales.

Su relevancia practica radica en el tamano del repositorio (549,4 GB) y en que concentra todas las variantes en un unico lugar con rutas de instalacion documentadas y flujos de trabajo oficiales enlazados a Comfy-Org/workflow_templates.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion para generacion de video (diT/video diffusion), en variantes T2V, I2V, FLF2V y VACE |
| Parametros totales | 1.3B y 14B segun la variante |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de video, no de texto) |
| Tipos de cuantizacion | fp16, bf16, fp8 e4m3fn, fp8 scaled, int8 convrot (en el text encoder umt5_xxl) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (single-file para ComfyUI) |

## Arquitectura y entrenamiento
Los modelos Wan 2.1 son modelos de difusion para video con arquitectura transformer de difusion (diT). El repositorio no incluye detalles de entrenamiento ni de la arquitectura interna; la model card se limita a indicar que son archivos reempaquetados para ComfyUI a partir de los repositorios originales de Wan-AI y de terceros.

La innovacion destacable de este repositorio no es arquitectonica sino de empaquetado: ofrece los pesos en varias precisiones (fp16, bf16, fp8 e4m3fn, fp8 scaled) para adaptarse a distintas GPUs, junto con los componentes auxiliares necesarios: el VAE (wan_2.1_vae.safetensors), el text encoder umt5_xxl en fp16, int8 y fp8, el clip_vision_h.safetensors, LoRAs (wan_alpha_2.1_rgba_lora.safetensors) y parches de modelo para InfiniteTalk (single y multi). Tambien incluye variantes VAE con canal alfa y RGB para el proyecto Wan-Alpha.

## Capacidades
- Generacion de video a partir de texto (T2V) en versiones 1.3B y 14B.
- Generacion de video a partir de una imagen (I2V) en 480p y 720p con el modelo de 14B.
- Generacion entre primer y ultimo fotograma (FLF2V) con el modelo de 14B a 720p.
- Control y edicion de video con VACE en 1.3B y 14B: video-a-video, inpainting de video y control de movimiento.
- Variantes Fun V1.1 de alibaba-pai con control de camara (1.3B y 14B), control general (1.3B) e inpainting (1.3B).
- Soporte de canal alfa (RGBA) mediante el LoRA wan_alpha y los VAE especificos.
- Lip-sync y avatares parlantes mediante los parches InfiniteTalk.
- Integracion nativa con ComfyUI y flujos de trabajo oficiales predefinidos.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento textual ni conversacion multilingue.

## Casos de uso
- Generacion de clips publicitarios a partir de texto: con la variante T2V 14B en fp8 es posible generar videos de varios segundos en una sola GPU de 24 GB, suficiente para piezas cortas de redes sociales.
- Animacion de imagenes fijas de producto: la variante I2V 480p/720p convierte una fotografia en un plano con movimiento, util para catalogos y demos de producto.
- Edicion de video existente: VACE permite video-a-video e inpainting de video, por ejemplo para eliminar objetos o sustituir fondos en clips ya grabados.
- Transiciones entre fotogramas clave: FLF2V 720p genera la interpolacion cinematografica entre dos imagenes dadas, util en postproduccion y storyboards animados.
- Control de camara en generacion: las variantes Fun Control-Camera permiten especificar movimientos de camara (paneo, zoom, orbita) en el prompt de generacion.
- Avatares parlantes y doblaje: con los parches InfiniteTalk se genera video sincronizado con audio para presentadores virtuales o localizacion de videos.
- Composicion con transparencia: el LoRA wan_alpha y los VAE con canal alfa permiten generar elementos de video con fondo transparente para superponerlos en edicion.
- Prototipado rapido en ComfyUI: la variante T2V 1.3B en bf16 cabe en GPUs consumer de gama media y sirve para iterar prompts antes de lanzar la generacion final con el modelo de 14B.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: la variante de 1.3B en bf16/fp16 requiere aproximadamente 8-12 GB; la de 14B en fp8 ronda los 20-24 GB; en fp16/bf16 la de 14B necesita del orden de 32-40 GB o mas, dependiendo de la resolucion y duracion del video.
- GPU recomendadas: A100 40/80 GB y H100 para las variantes 14B en fp16/bf16 a 720p; RTX 4090 (24 GB) para las variantes 14B en fp8; RTX 3090/4080 para 1.3B y 14B en cuantizaciones bajas.
- Cabe en GPU consumer: si, la 1.3B en cualquier GPU de 8 GB o mas y la 14B en fp8 en GPUs de 24 GB como la RTX 4090.
- Opciones de despliegue: ComfyUI es el entorno principal (el repositorio esta disenado para ello); no se documentan despliegues con vLLM, TGI ni llama.cpp porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan 2.1 (este repo) | 1.3B y 14B | no aplica (video) | no disponible | apache-2.0 | Hugging Face, ComfyUI |
| Wan2.1-Fun V1.1 (alibaba-pai) | 1.3B y 14B | no aplica (video) | no disponible | no disponible | Hugging Face (incluido como base) |
| MAGREF | no disponible | no aplica (video) | no disponible | no disponible | Hugging Face (incluido como base) |
| InfiniteTalk | no disponible | no aplica (video) | no disponible | no disponible | Hugging Face (incluido como base) |

Nota: las alternativas listadas son los propios modelos base empaquetados en este repositorio; no se dispone de datos comparativos de rendimiento frente a otros generadores de video como Sora, Kling o Runway en la informacion proporcionada.

## Limitaciones y advertencias
- Es un repositorio de reempaquetado, no un modelo original: la calidad y las limitaciones dependen de los modelos Wan-AI subyacentes.
- El tamano total del repositorio es de 549,4 GB; descargar el conjunto completo no es necesario ni practico, conviene bajar solo las variantes y precisiones que se vayan a usar.
- El repositorio mezcla modelos base con licencias y condiciones propias de cada autor (Wan-AI, alibaba-pai, MAGREF-Video, htdong, MeiGen-AI); la licencia apache-2.0 del repo no necesariamente cubre todos los pesos derivados.
- Riesgo de artefactos visuales, incoherencias temporales y alucinacion de detalles en videos generados, especialmente en prompts ambiguos o duraciones largas.
- No hay informacion sobre sesgos en la model card; los modelos de difusion de video pueden reproducir sesgos de los datos de entrenamiento.
- No es un modelo de lenguaje ni de razonamiento: no debe usarse para tareas de texto, codigo o agentes.
- Requiere ComfyUI y los nodos y flujos de trabajo correspondientes; el uso fuera de ComfyUI exige convertir o cargar los safetensors con las herramientas adecuadas.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Comfy-Org/Wan_2.1_ComfyUI_repackaged
- Wan2.1-FLF2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P
- Wan2.1-Fun-V1.1-1.3B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera
- Wan2.1-Fun-V1.1-14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera
- Wan2.1-Fun-V1.1-1.3B-Control: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control
- Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP
- Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- MAGREF: https://huggingface.co/MAGREF-Video/MAGREF
- Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Wan2.1-VACE-1.3B: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Wan2.1-VACE-14B: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
- Wan-Alpha: https://huggingface.co/htdong/Wan-Alpha
- InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- ComfyUI (GitHub): https://github.com/Comfy-Org/ComfyUI
- Comfy Cloud: https://wbd.comfy.org/
- Plantillas de flujos de trabajo: https://github.com/Comfy-Org/workflow_templates
