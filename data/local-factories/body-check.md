# local-factories/body-check

## Resumen

body-check es un clasificador de imágenes desarrollado por Local Factories, publicado en Hugging Face bajo el identificador `local-factories/body-check`. Su función es detectar errores anatómicos en imágenes generadas por modelos de difusión u otros generadores de imágenes: brazos o piernas ausentes, deformes o fusionados, extremidades extra, pies mal dibujados y cabezas o rostros incorrectos. El modelo devuelve, para cada categoría de error, una puntuación entre 0 y 1 junto con la localización en la imagen, y además localiza a las personas y sus articulaciones.

El modelo parte de un backbone DINOv2 ViT-L/14 con capas de salida específicas añadidas, almacenado en un único fichero safetensors de 16 bits de 616.770.152 bytes (aproximadamente 0,6 GB). Analiza la imagen completa y después cada persona en primer plano a una resolución de 616 x 616 píxeles. Es relevante porque cubre una necesidad concreta en pipelines de generación de imágenes: el filtrado automático de artefactos anatómicos antes de que una imagen llegue a un usuario final, sin requerir revisión humana.

La licencia es CC BY 4.0, lo que permite uso comercial con atribución. El modelo se publica con fecha de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes en Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DINOv2 ViT-L/14 con capas de salida adicionales (clasificación de imagen) |
| Parámetros totales | no disponible (el fichero de pesos ocupa 616.770.152 bytes en 16 bits) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible; los pesos se distribuyen en 16 bits (safetensors) |
| Idiomas soportados | no disponible (modelo de imagen; no procesa texto) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | safetensors (16 bits), fichero `auto_check/eyes.safetensors` |

## Arquitectura y entrenamiento

El modelo es una red de clasificación de imágenes construida sobre DINOv2 ViT-L/14, un transformer de visión preentrenado por auto-supervisión. Sobre ese backbone se añaden capas de salida nuevas que producen, por un lado, puntuaciones de error anatómico por categoría (arm, leg, extra, foot, head) y, por otro, localizaciones de personas y de sus articulaciones. La inferencia se realiza en dos pasadas: primero sobre la imagen completa y después sobre cada persona recortada en primer plano, a 616 x 616 píxeles.

La model card indica que el modelo "se inició a partir de y se entrenó con el trabajo de otros", cuyos nombres y licencias figuran en los ficheros `NOTICE`, `LICENSE-Apache-2.0` y `LICENSE-MIT`. No se proporcionan datos sobre el número de tokens, la composición del dataset de entrenamiento ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se detalla si hubo aumento de datos o qué proporción de imágenes sintéticas frente a reales se utilizó.

## Capacidades

- Detección de errores anatómicos en imágenes generadas por IA en cinco categorías: `arm`, `leg`, `extra`, `foot` y `head`.
- Puntuación de confianza entre 0 y 1 por cada categoría de error detectada.
- Localización espacial del error dentro de la imagen.
- Detección y localización de personas en la imagen.
- Detección de las articulaciones del cuerpo de cada persona.
- Clasificación de imágenes (pipeline `image-classification`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo exclusivamente de visión.

## Casos de uso

- Filtrado automático en pipelines de generación de imágenes: integrar body-check como etapa posterior al generador para descartar o marcar imágenes con errores anatómicos antes de mostrarlas al usuario, reduciendo la revisión manual.
- Selección de la mejor versión entre varias candidatas: dado un lote de imágenes generadas a partir del mismo prompt, puntuar cada una con body-check y elegir la que presente menos errores anatómicos y menor confianza en las categorías problemáticas.
- Clasificación y ordenación de carpetas grandes de imágenes generadas: procesar lotes masivos y separar automáticamente las imágenes limpias de las que requieren revisión, usando los umbrales configurables por categoría.
- Control de calidad en plataformas de contenido generado: aplicar el modelo como verificación previa a la publicación para detectar extremidades extra o deformes antes de que el contenido llegue a producción.
- Evaluación comparativa de modelos de generación de imágenes: usar las tasas de error anatómico como métrica objetiva para comparar la calidad de distintos generadores o versiones de un mismo generador sobre un mismo conjunto de prompts.
- Análisis de datasets sintéticos: auditar conjuntos de imágenes generadas para estimar la prevalencia de artefactos anatómicos y decidir qué subconjuntos requieren limpieza o regeneración.
- Herramienta de asistencia en flujos de edición: señalar al operador humano las zonas de la imagen con posibles errores anatómicos para acelerar la corrección manual o el inpainting selectivo.

## Benchmarks y rendimiento

Los datos de evaluación publicados en la model card se midieron en diciembre de 2026 sobre 92 imágenes con un error claro y 95 imágenes correctas de tipo "story pictures". Los umbrales por categoría (arm / leg / extra / foot / head) se ajustaron sobre ese mismo conjunto.

| Configuración de umbrales (arm / leg / extra / foot / head) | Errores claros detectados | Imágenes correctas marcadas como erróneas |
|---|---|---|
| Estricta: 0.117 / 0.117 / 0.100 / 0.153 / 0.278 | 92 de 92 | 42 de 95 |
| Equilibrada: 0.328 / 0.246 / 0.100 / 0.520 / 0.313 | 90 de 92 | 5 de 95 |

La propia model card advierte de que los umbrales se eligieron sobre esas mismas imágenes, por lo que el rendimiento en imágenes nuevas puede ser algo inferior. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de visión y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB de memoria de GPU, según la model card.
- GPU recomendadas: la model card cita una RTX 5090 de portátil como referencia de velocidad; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con unos 2 GB de VRAM el modelo cabe en cualquier GPU de consumo moderna con al menos 4 GB de memoria.
- Opciones de despliegue: no se detallan en la información disponible; al ser un modelo PyTorch en safetensors, es desplegable con infraestructura estándar de PyTorch o con frameworks de inferencia que soporten ViT, aunque no se confirman integraciones concretas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: aproximadamente 0,1 segundos por imagen en una RTX 5090 de portátil, según la model card.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de detección de errores anatómicos en imágenes generadas por IA. No disponible.

## Limitaciones y advertencias

- Manos que se tocan: apretones de manos, manos entrelazadas o abrazos suelen clasificarse como "un brazo de más"; en zonas donde dos personas se tocan, la model card recomienda que la decisión la tome otro sistema o una persona.
- Dedos: el modelo no evalúa la corrección de los dedos.
- Animales y personas con cabeza de animal: el modelo está entrenado para cuerpos humanos y no cubre estos casos.
- Personas reales: el modelo está diseñado para imágenes generadas; no debe usarse para juzgar el cuerpo o la salud de una persona real.
- Sesgo de evaluación: los umbrales se ajustaron sobre el mismo conjunto de evaluación, por lo que el rendimiento en imágenes nuevas puede degradarse; se recomienda calibrar los umbrales con imágenes propias.
- Licencia: CC BY 4.0 permite uso comercial, pero exige atribución con el texto "body-check by Local Factories - https://local-factories.com - CC BY 4.0".
- Garantía: el modelo se distribuye "AS IS", sin garantía de ningún tipo.
- Sin datos de sesgos demográficos ni de rendimiento por grupos de población en la información disponible.
- El modelo depende de otros trabajos previos cuyas licencias (Apache 2.0 y MIT) figuran en los ficheros `NOTICE`, `LICENSE-Apache-2.0` y `LICENSE-MIT`; conviene revisarlas antes de un despliegue comercial.

## Enlaces

- Hugging Face: https://huggingface.co/local-factories/body-check
- Sitio del autor: https://local-factories.com
- Contacto de soporte: support@local-factories.com
- Ficheros de licencia y avisos en el repositorio: `LICENSE`, `LICENSE-Apache-2.0`, `LICENSE-MIT`, `NOTICE`
