# freellmclaude/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusión para generación de vídeo que combina las modalidades texto-a-vídeo (T2V) e imagen-a-vídeo (I2V) en un único checkpoint de aproximadamente 5.000 millones de parámetros. Forma parte de la familia Wan2.2, desarrollada por el equipo Wan del ecosistema Alibaba (Wan-AI), y se distribuye con licencia Apache 2.0. El repositorio aquí referenciado es un espejo publicado por el usuario freellmclaude bajo el identificador `freellmclaude/Wan2.2-TI2V-5B`, con 29 descargas y un tamano de repositorio de 34,2 GB.

La innovación principal del modelo es el uso de un VAE de alta compresión (Wan2.2-VAE) con una relación de compresión de 16×16×4, que permite generar vídeo a 720P y 24 fps en una única GPU de consumo como la RTX 4090. Esto lo posiciona como uno de los modelos abiertos de 720P@24fps más rápidos disponibles, cubriendo tanto necesidades de investigación académica como de producción industrial.

Wan2.2 introduce además una arquitectura de mezcla de expertos (MoE) en el proceso de denoising de la difusión, separando el proceso por pasos temporales con expertos especializados. Esto aumenta la capacidad total del modelo manteniendo el coste computacional. El modelo está entrenado con un volumen de datos significativamente mayor que Wan2.1 (+65,6% de imágenes y +83,2% de vídeos), lo que mejora la generalización en movimiento, semántica y estética.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de vídeo con VAE de alta compresión (Wan2.2-VAE, ratio 16×16×4); la familia Wan2.2 emplea MoE en el proceso de denoising |
| Parametros totales | ~5B (modelo TI2V-5B) |
| Parametros activos | no disponible (el checkpoint TI2V-5B no se describe como MoE; la variante MoE es A14B) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; genera clips de vídeo) |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizaciones comunitarias no especificadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería diffusers / wan2.2) |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusión para vídeo construido sobre un transformer de difusión con un VAE especialmente diseñado para alta compresión espaciotemporal (16×16×4). Esta compresión reduce drásticamente el coste de cómputo y memoria, permitiendo generar vídeo a 720P y 24 fps en una sola GPU de consumo. El modelo unifica T2V e I2V en un único checkpoint, de modo que acepta tanto prompts de texto como una imagen de referencia inicial.

El entrenamiento de la familia Wan2.2 amplía considerablemente el corpus respecto a Wan2.1, con un 65,6% más de imágenes y un 83,2% más de vídeos. Además, se incorporaron datos estéticos curados con etiquetas detalladas de iluminación, composición, contraste y tono de color, lo que permite un control más preciso del estilo cinematográfico. La familia Wan2.2 introduce una arquitectura MoE que separa el proceso de denoising por pasos temporales con expertos especializados, aumentando la capacidad total sin incrementar el coste computacional; esta innovación se aplica a las variantes A14B, mientras que el TI2V-5B se describe como un modelo de 5B con VAE de alta compresión. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) a 720P y 24 fps.
- Generación de vídeo a partir de una imagen de referencia (image-to-video) a 720P y 24 fps.
- Generación híbrida texto-imagen-a-vídeo (TI2V) en un único checkpoint.
- Control de estética cinematográfica: iluminación, composición, contraste y tono de color mediante etiquetas.
- Generación de movimiento complejo gracias a la ampliación del corpus de entrenamiento.
- Soporte multilingüe de prompts en inglés y chino.
- Integración con ComfyUI y Diffusers.
- Ejecución en GPU de consumo (RTX 4090) para 720P@24fps.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento (thinking mode).

## Casos de uso

- Producción de vídeo publicitario: generación de clips a 720P y 24 fps a partir de descripciones textuales, con control de iluminación y composición para alinear el resultado con la identidad de marca.
- Creación de contenido para redes sociales: generación rápida de vídeos cortos en formato vertical u horizontal desde texto o desde una imagen de producto, aprovechando la velocidad del modelo en una sola GPU.
- Previsualización de storyboards: conversión de guiones e imágenes de referencia en clips animados para validar escenas antes de la producción final.
- Animación de imágenes fijas: uso de la modalidad I2V para dar movimiento a fotografías, ilustraciones o renders 3D, útil en motion graphics y presentaciones.
- Investigación en generación de vídeo: base reproducible con licencia Apache 2.0 para experimentar con VAEs de alta compresión y técnicas de difusión, con integración en Diffusers.
- Prototipado en estudios pequeños: al caber en una RTX 4090, permite a equipos sin clúster generar vídeo 720P@24fps en local para iterar conceptos.
- Educación y divulgación: creación de material audiovisual a partir de texto en inglés o chino para cursos y demostraciones técnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma numérica; el modelo está diseñado para ejecutarse en una única GPU de consumo como la RTX 4090 (24 GB de VRAM), generando 720P a 24 fps.
- GPU recomendadas: RTX 4090 para uso en consumo; para las variantes A14B de la familia se documenta inferencia multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 según la model card.
- Opciones de despliegue: Diffusers, ComfyUI, repositorio oficial Wan2.2 (GitHub), con soporte de descarga vía huggingface-cli y modelscope-cli.
- Latencia y throughput: no disponibles de forma numérica; la model card lo describe como uno de los modelos 720P@24fps más rápidos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-TI2V-5B | ~5B | 720P @ 24 fps, T2V+I2V | apache-2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | ~14B (MoE) | 480P y 720P, T2V | no disponible en la informacion | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | ~14B (MoE) | 480P y 720P, I2V | no disponible en la informacion | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | no disponible | GitHub, Hugging Face |

La comparativa se limita a la propia familia Wan2.2 y su predecesor Wan2.1, ya que la información proporcionada no incluye datos de modelos de otros desarrolladores. No se dispone de métricas de rendimiento comparativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse con datos web y estéticos curados, puede heredar sesgos de representación de esos corpus.
- Riesgo de alucinación visual: como modelo generativo, puede producir contenido incoherente, artefactos o movimientos no realistas, especialmente en escenas complejas.
- Limitaciones de idioma: los prompts solo están soportados en inglés y chino según la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del repositorio espejo y del modelo original Wan-AI.
- Caveat de producción: el repositorio referenciado es un espejo de terceros (freellmclaude) con pocas descargas; para producción se recomienda usar el repositorio oficial Wan-AI/Wan2.2-TI2V-5B.
- Requisitos de hardware: aunque cabe en una RTX 4090, la generación de vídeo 720P@24fps requiere gestión cuidadosa de memoria y tiempos de inferencia potencialmente largos.
- No se documentan limitaciones específicas de contexto, ya que no es un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/freellmclaude/Wan2.2-TI2V-5B
- Repositorio oficial Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Repositorio oficial T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Repositorio oficial I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- GitHub: https://github.com/Wan-Video/Wan2.2
- Informe técnico (arXiv): https://arxiv.org/abs/2503.20314
- Blog: https://wan.video/welcome
- Sitio web: https://wan.video
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Discord: https://discord.gg/AKNgpMK4Yj
