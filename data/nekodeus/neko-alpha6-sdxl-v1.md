# Nekodeus/neko-alpha6-sdxl-v1

## Resumen

neko-alpha6-sdxl-v1 es un adaptador LoRA (Low-Rank Adaptation) para generación de imágenes mediante texto, entrenado sobre el modelo base stabilityai/stable-diffusion-xl-base-1.0. Lo desarrolla el usuario Nekodeus dentro de su serie "Hollywood alpha", un conjunto de adaptadores de personajes que reproducen rostros de celebridades sobre distintas arquitecturas de difusión. En concreto, este LoRA está especializado en el rostro del actor Keanu Reeves y se activa mediante el token disparador `alpha6`.

El modelo no es un generador autónomo: requiere cargarse junto al checkpoint SDXL base para funcionar. Su tamaño de repositorio es de 0,2 GB, lo que corresponde a los pesos del adaptador en formato safetensors, no a un modelo completo. Está pensado para integrarse en flujos de trabajo de Stable Diffusion XL (diffusers, ComfyUI) y producir retratos fotorrealistas del actor en 1024x1024 píxeles.

La relevancia de esta ficha es acotada: se trata de un LoRA de nicho, con 31 descargas y sin likes en el momento de la consulta, entrenado de forma local en GPU de Kaggle. Resulta útil como ejemplo de adaptación de personaje sobre SDXL y como caso práctico de personalización de modelos de difusión con recursos limitados, pero no compite en la categoría de modelos fundacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre difusión latente (Stable Diffusion XL base 1.0) |
| Parametros totales | no disponible (adaptador de bajo rango; dim/alpha 8 o 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, prompt de texto sin límite documentado) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite fp16/fp32) |
| Idiomas soportados | no disponible (el prompt se procesa con el text encoder de SDXL, predominantemente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`alpha6.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Stable Diffusion XL, un modelo de difusión latente con doble text encoder (CLIP ViT-L y OpenCLIP ViT-bigG) y un UNet que opera en el espacio latente a resolución de 1024x1024. El LoRA inyecta matrices de bajo rango en las capas del UNet (y presumiblemente del text encoder, aunque la model card no lo detalla), con una dimensión de red y alpha de 8/8 en algunos conjuntos y 16/16 en otros.

El entrenamiento se realizó con 1500 pasos, learning rate 1e-4, optimizador Adafactor con batch size 2, atención sdpa y hardware NVIDIA P100 en Kaggle, en modo completamente offline. El dataset consta de aproximadamente 100 imágenes curadas de Keanu Reeves, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of alpha6 person`). El dataset público asociado es `nekodeus/alpha6-keanu-reeves`. No se documentan etapas de RLHF, fine-tuning preferencial ni aumentos de datos más allá de la verificación facial.

## Capacidades

- Generación de imágenes fotorrealistas de un personaje concreto (Keanu Reeves) a partir de prompts de texto en inglés.
- Activación mediante token disparador `alpha6`, que ancla la identidad del personaje en el prompt.
- Composición de escenas: el LoRA permite situar al personaje en distintos contextos (retrato, iluminación de estudio, etc.) manteniendo el parecido facial.
- Integración con pipelines de diffusers y ComfyUI mediante carga de pesos LoRA.
- Compatibilidad con el ecosistema SDXL: puede combinarse con otros LoRA, ControlNet o técnicas de img2img, aunque la model card no lo verifica explícitamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Retratos de personaje para proyectos creativos: generar imágenes de Keanu Reeves en 1024x1024 con iluminación de estudio para ilustración editorial o fan art, usando el prompt `alpha6 Keanu Reeves, portrait photo, studio lighting`.
- Prototipado de personajes en videojuegos o cómics: producir variaciones de un rostro consistente para bocetos de diseño antes de modelado 3D, aprovechando la coherencia de identidad que aporta el token `alpha6`.
- Pruebas de concepto en pipelines de difusión: servir como ejemplo reproducible de entrenamiento de LoRA sobre SDXL con 1500 pasos y ~100 imágenes, útil para validar flujos de personalización en entornos con GPU limitada (P100 de Kaggle).
- Composición de escenas con ControlNet: combinar el LoRA con mapas de profundidad o pose para situar al personaje en encuadres controlados, manteniendo el parecido facial.
- Generación de material para moodboards o presentaciones: crear un set de retratos coherentes del actor para referencias visuales internas, dado el bajo coste computacional del adaptador (0,2 GB).
- Integración en ComfyUI para flujos de trabajo de estudio: cargar `alpha6.safetensors` en `models/loras/` y encadenar con otros nodos de upscaling o refinado para producir imágenes finales de alta resolución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa ~0,2 GB; el modelo base SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM para generar a 1024x1024.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia cómoda; el entrenamiento se realizó en una NVIDIA P100 (16 GB) de Kaggle.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB) y superiores; en GPUs de 8 GB puede requerir fp16 con offloading o resolución reducida.
- Opciones de despliegue: diffusers (StableDiffusionXLPipeline + load_lora_weights), ComfyUI (nodo LoRA loader), Automatic1111/Forge (carga de LoRA sobre checkpoint SDXL), InvokeAI.
- Latencia y throughput: no disponibles; dependen del hardware y del número de pasos de muestreo (no documentado en la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-alpha6-sdxl-v1 | LoRA de personaje | SDXL 1.0 | adaptador dim 8/16 | 1024x1024 | apache-2.0 | Hugging Face |
| neko-hollywood-alpha-sdxl-v1 | LoRA de personajes (serie) | SDXL 1.0 | no disponible | 1024x1024 | no disponible | Hugging Face |
| neko-hollywood-alpha-sd15-v1 | LoRA de personajes (serie) | SD 1.5 | no disponible | 512x512 | no disponible | Hugging Face |

No se dispone de datos de benchmarks para comparar rendimiento objetivo entre estos adaptadores; la comparación se limita a arquitectura base, resolución y licencia.

## Limitaciones y advertencias

- Sesgo de identidad: el LoRA está entrenado sobre un único individuo y un dataset de ~100 imágenes, por lo que puede reproducir sesgos de iluminación, ángulo o etnia presentes en esas imágenes.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar rasgos faciales inconsistentes o artefactos anatómicos, especialmente fuera del encuadre de retrato.
- Dependencia del token: sin el token `alpha6` en el prompt, el adaptador puede no activarse o producir resultados débiles; el prompt debe incluir el disparador.
- Limitación de idioma: el text encoder de SDXL está entrenado predominantemente en inglés; prompts en castellano pueden degradar la calidad.
- Restricciones legales sobre imagen de celebridades: aunque la licencia del adaptador es apache-2.0, el uso comercial de la imagen de Keanu Reeves puede infringir derechos de imagen o publicidad según la jurisdicción; la licencia del adaptador no cubre esos derechos.
- Licencia del modelo base: el uso está sujeto también a la licencia de stabilityai/stable-diffusion-xl-base-1.0, que impone condiciones adicionales sobre el uso comercial.
- Escasa validación: con 31 descargas y 0 likes, no hay evidencia comunitaria de robustez en producción; conviene validar el adaptador en el flujo concreto antes de desplegarlo.
- Documentación incompleta: no se especifican parámetros de muestreo recomendados (CFG, scheduler, pasos), lo que obliga a experimentar.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-alpha6-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/alpha6-keanu-reeves
- Serie Hollywood alpha (SD1.5): https://huggingface.co/Nekodeus/neko-hollywood-alpha-sd15-v1
- Serie Hollywood alpha (SDXL): https://huggingface.co/Nekodeus/neko-hollywood-alpha-sdxl-v1
