# MonsterMMORPG/Model_Training_Experiments_As_A_Baseline

## Resumen

Este repositorio, publicado por MonsterMMORPG (Furkan Gözükara), no es un modelo de lenguaje sino una colección de experimentos de ajuste fino y entrenamiento LoRA sobre modelos de difusión de imagen (FLUX, SD 3.5, SDXL y SD 1.5). Su propósito es servir de línea base reproducible: incluye los checkpoints entrenados, el dataset de imágenes a 1024x1024, los ficheros de configuración JSON y los prompts de prueba para comparar el ajuste fino completo (DreamBooth) frente al entrenamiento LoRA.

El material se orienta a la comunidad de generación de imágenes que trabaja con SwarmUI y Kohya GUI, y documenta el flujo completo con vídeos y artículos del autor. El repositorio ocupa 527,1 GB, coherente con el almacenamiento de múltiples checkpoints de difusión en FP16/FP8 junto con el dataset y los recursos auxiliares.

Es relevante ahora porque el ajuste fino de FLUX y SD 3.5 sigue siendo un área activa, y disponer de configuraciones y resultados comparables entre fine-tuning y LoRA reduce el coste de experimentación. No debe confundirse con un modelo conversacional: no hay pipeline, licencia ni idiomas declarados en los metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusión (FLUX, SD 3.5, SDXL, SD 1.5) usados como base para experimentos de ajuste fino y LoRA |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | FP16 para generación; FP8 (Scaled FP8) para T5-XXL y conversión de LoRA a FP8 |
| Idiomas soportados | no disponible (prompts en inglés en los ejemplos) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de difusión (safetensors presumiblemente, no confirmado) y LoRA; incluye ficheros de configuración JSON y dataset de imágenes |
| Resolución de entrenamiento | 1024x1024 |
| Entorno | Kohya GUI (commit 021c6f5ae3055320a56967284e759620c349aa56), Torch 2.5.1, xFormers 0.0.28.post3 |
| UI de inferencia | SwarmUI (carpeta diffusion_models), con Clip-L y T5-XXL |

## Arquitectura y entrenamiento

El repositorio agrupa experimentos sobre varias familias de modelos de difusión. Para FLUX se emplea la arquitectura de doble stream con atención conjunta y un codificador de texto T5-XXL junto con Clip-L; para SD 3.5 y SDXL se usan sus respectivos text encoders. El autor documenta el ajuste fino completo (DreamBooth) frente al entrenamiento LoRA sobre el mismo dataset, con configuraciones de Kohya GUI y los JSON correspondientes.

El dataset consiste en imágenes a 1024x1024 (el tamaño exacto no queda completo en la información disponible), con metadatos de SwarmUI que permiten regenerar las muestras. El autor indica que el flujo sirve para entrenar ropa, objetos, animales, estilos y cualquier concepto. No se documentan número de tokens, composición del dataset ni etapas de RLHF/DPO, ya que no aplican a este tipo de modelo. Como innovación práctica, se incluye la conversión de LoRA de FLUX, SD 3.5 y SDXL a FP8 para reducir espacio, y el uso de enmascaramiento facial con YOLO en los prompts.

## Capacidades

- Generación de imágenes condicionada por texto mediante los checkpoints ajustados (FLUX, SD 3.5, SDXL, SD 1.5).
- Reproducción exacta de las muestras subidas gracias a los metadatos de SwarmUI.
- Entrenamiento de conceptos personalizados: personas, ropa, objetos, animales, mascotas y estilos.
- Comparación directa entre ajuste fino completo y LoRA sobre el mismo dataset y configuración.
- Conversión de LoRA a FP8 para ahorrar espacio con pérdida de calidad mínima según el autor.
- Uso de enmascaramiento facial (YOLO) para preservar identidad en el entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Reproducción de experimentos de ajuste fino: descargar los checkpoints y los JSON de configuración para replicar el entrenamiento en Kohya GUI y comparar fine-tuning frente a LoRA con las mismas condiciones.
- Entrenamiento de conceptos de marca: usar el dataset y el flujo documentado para ajustar FLUX o SDXL sobre productos o estilos corporativos y generar material gráfico coherente.
- Preservación de identidad en retratos: aplicar el enmascaramiento facial con YOLO descrito para evitar que el modelo sobreajuste rostros y mantener consistencia en el sujeto.
- Optimización de almacenamiento en producción: convertir LoRA a FP8 siguiendo el tutorial para reducir el espacio de despliegue manteniendo calidad cercana a FP16.
- Docencia y formación: emplear los vídeos y artículos del autor como material de curso sobre difusión y LoRA, con resultados verificables en el repositorio.
- Evaluación de infraestructura: medir el coste de almacenamiento y entrenamiento de checkpoints de difusión a 1024x1024 en distintos formatos (FP16/FP8) para planificar recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; los modelos de difusión tipo FLUX en FP16 requieren típicamente GPUs de gama alta, y el autor recomienda T5-XXL en FP16 o Scaled FP8.
- GPU recomendadas: no especificadas en la información; el flujo se documenta sobre SwarmUI, que admite GPUs de consumo y profesionales.
- ¿Cabe en GPU de consumo? No confirmado; la generación en FP8 reduce requisitos, pero no hay cifras publicadas.
- Opciones de despliegue: SwarmUI (con Clip-L y T5-XXL), Kohya GUI para entrenamiento.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 527,1 GB, lo que condiciona la descarga y el despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MonsterMMORPG/Model_Training_Experiments_As_A_Baseline | Colección de experimentos de ajuste fino/LoRA sobre difusión | no disponible | no aplica | no disponible | Hugging Face |
| FLUX (base) | Difusión texto-imagen | no disponible en esta información | no aplica | no disponible | Hugging Face |
| SD 3.5 (base) | Difusión texto-imagen | no disponible en esta información | no aplica | no disponible | Hugging Face |
| SDXL (base) | Difusión texto-imagen | no disponible en esta información | no aplica | no disponible | Hugging Face |

Los datos de los modelos base no se detallan en la información proporcionada; la comparación se limita a la categoría y al propósito.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generación de texto, código, matemáticas ni tool calling.
- Licencia no declarada: no se puede garantizar el uso comercial; conviene contactar con el autor antes de emplearlo en producción.
- El autor restringe el uso a fines educativos y de investigación, con generación de imágenes SFW y ética.
- El dataset y los checkpoints pueden contener sesgos propios de las imágenes de entrenamiento; no se documentan análisis de sesgo.
- Riesgo de sobreajuste en el ajuste fino completo, especialmente en rostros, mitigado parcialmente con enmascaramiento YOLO.
- El tamaño del repositorio (527,1 GB) dificulta la descarga y el despliegue en entornos con almacenamiento limitado.
- La información sobre el dataset está incompleta (el tamaño exacto queda truncado en la model card).
- Los resultados de calidad dependen del uso de Clip-L y T5-XXL correctos y de la configuración de SwarmUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MonsterMMORPG/Model_Training_Experiments_As_A_Baseline
- Descarga de checkpoints y LoRA: https://huggingface.co/MonsterMMORPG/Model_Training_Experiments_As_A_Baseline/tree/main
- Artículo sobre dataset de imágenes de calidad: https://furkangozukara.com/apps/perfect-quality-training-image-dataset-for-flux-sd-3-5-sdxl-sd-1-5/
- Artículo sobre fine-tuning frente a LoRA en FLUX: https://furkangozukara.com/apps/flux-fine-tuning-vs-lora-example-dataset-trained-models-configs/
- Artículo sobre conversión de LoRA a FP8: https://furkangozukara.com/apps/kohya-gui-convert-flux-sd-3-5-sdxl-loras-to-fp8-to-save-space/
- Tutorial de uso: https://youtu.be/-zOKhoO9a5s
- Tutorial de fine-tuning FLUX: https://youtu.be/FvpWy1x5etM
- Tutorial de LoRA FLUX: https://youtu.be/nySGu12Y05k
- Instaladores y configuración: https://www.patreon.com/posts/112099700
- Dataset, configs y prompts: https://www.patreon.com/posts/114972274
- Discord del autor: https://discord.com/servers/software-engineering-courses-secourses-772774097734074388
- YouTube del autor: https://www.youtube.com/SECourses
