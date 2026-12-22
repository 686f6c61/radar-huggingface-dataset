# chouchou04/vocablens-models

## Resumen

VocabLens models es un repositorio de artefactos de inferencia para VocabLens, una aplicación de vocabulario visual. No contiene un modelo entrenado desde cero, sino dos ficheros que la aplicación carga al arrancar: el codificador de imagen de SigLIP2 ViT-B/16 (pesos `webli` de Google, exportado a ONNX en fp32) y `tier2_words.npz`, un conjunto de 1.348 vectores unitarios de palabras con términos de puntuación asociados.

La propuesta técnica es un clasificador de imágenes zero-shot construido sobre el espacio de embeddings de SigLIP2: se compara el embedding de una imagen con vectores de palabras precalculados para asignar etiquetas de vocabulario. La peculiaridad es que 43 de esos vectores no son embeddings de texto de SigLIP2, sino que se ajustaron sobre fotografías de Dollar Street, lo que introduce una licencia CC BY-SA 4.0 junto a la Apache 2.0 de los pesos de SigLIP2.

Es relevante ahora porque muestra un patrón de despliegue en el borde (ONNX, fp32, repo de 0,4 GB) para aplicaciones de vocabulario visual que necesitan funcionar sin servidor de inferencia dedicado, y porque ilustra cómo la mezcla de pesos con licencias distintas obliga a una licencia compuesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP2 ViT-B/16 (codificador de imagen) + vectores de palabras precalculados |
| Parametros totales | No disponible (ViT-B/16, cifra exacta no publicada en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | No disponible; el export está en fp32 |
| Idiomas soportados | No disponible |
| Licencia | Mixta: Apache 2.0 (pesos SigLIP2) y CC BY-SA 4.0 (43 vectores adaptados de Dollar Street) |
| Formato de pesos | ONNX (imagen) y NPZ (vectores de palabras) |

## Arquitectura y entrenamiento

El componente de visión es el codificador de imagen de SigLIP2 ViT-B/16 con pesos `webli`, obtenido vía open_clip y exportado a ONNX en precisión fp32. SigLIP2 es una familia de modelos de visión-lenguaje con pérdida sigmoide (en lugar de softmax contrastivo) que permite clasificación zero-shot mediante similitud entre el embedding de la imagen y embeddings de texto.

El segundo componente, `tier2_words.npz`, contiene un vector unitario por cada una de 1.348 palabras de vocabulario, más términos de puntuación: un prior de frecuencia de palabra, offsets y palabras de grupos bloqueados. La mayoría de los vectores son embeddings de texto de SigLIP2; 43 se ajustaron sobre fotos de Dollar Street. No se documenta en la model card el proceso de ajuste de esos 43 vectores, ni datos de entrenamiento adicionales, ni si hubo fine-tuning del codificador de imagen.

## Capacidades

- Clasificación de imágenes zero-shot mediante similitud entre embedding de imagen y vectores de palabras.
- Vocabulario cerrado de 1.348 palabras con vectores precalculados.
- Puntuación con prior de frecuencia de palabra, offsets y grupos bloqueados para filtrar o reordenar etiquetas.
- Inferencia en local vía ONNX, sin necesidad de servidor de texto.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Aplicación de vocabulario visual en dispositivo: la app carga `siglip2_image.onnx` y `tier2_words.npz` al arrancar y clasifica una foto contra el vocabulario de 1.348 palabras, sin depender de una API externa.
- Etiquetado automático de imágenes para bancos de recursos educativos: se compara el embedding de cada imagen con los vectores de palabras y se asigna la etiqueta de mayor similitud, con el prior de frecuencia como desempate.
- Filtrado de contenido por concepto: los grupos bloqueados del NPZ permiten excluir familias de palabras del resultado, útil para moderación o para restringir el vocabulario mostrado a un nivel educativo.
- Prototipado rápido de clasificadores zero-shot: al estar en ONNX y fp32, se puede integrar en un pipeline de Python con onnxruntime sin GPU dedicada.
- Evaluación de sesgos léxicos: el prior de frecuencia y los offsets permiten analizar cómo el vocabulario y el prior inclinan las predicciones hacia ciertas palabras.
- Despliegue en el borde o en navegador: el formato ONNX y el tamaño de 0,4 GB del repo facilitan empaquetar el modelo en aplicaciones de escritorio o móviles con runtime ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el export es fp32 y el repo ocupa 0,4 GB, por lo que la inferencia cabe en GPU consumer de gama media y también en CPU con onnxruntime.
- GPU recomendadas: no disponibles; al ser un ViT-B/16 en fp32, cualquier GPU con varios GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 o superiores; no se publican medidas concretas.
- Opciones de despliegue: onnxruntime (CPU/GPU), integración directa en la app VocabLens; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VocabLens models (SigLIP2 ViT-B/16 ONNX + vocabulario) | No disponible (ViT-B/16) | No aplica | Sin benchmarks publicados | Mixta Apache 2.0 / CC BY-SA 4.0 | Hugging Face, 0 descargas |
| SigLIP2 ViT-B/16 original (Google) | No disponible en esta ficha | No aplica | Benchmarks publicados por Google (no incluidos aquí) | Apache 2.0 | Hugging Face / open_clip |
| CLIP ViT-B/32 (OpenAI) | No disponible en esta ficha | No aplica | Benchmarks publicados por OpenAI (no incluidos aquí) | MIT (código) / licencia de pesos | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Licencia compuesta: los pesos de SigLIP2 son Apache 2.0, pero 43 vectores derivados de Dollar Street obligan a cumplir CC BY-SA 4.0, lo que puede afectar al uso comercial y exige atribución a Gapminder y MLCommons.
- El vocabulario está cerrado a 1.348 palabras; cualquier concepto fuera de esa lista no se puede predecir.
- 43 vectores ajustados sobre fotos de Dollar Street pueden introducir sesgos de dominio y geográficos en esas palabras concretas.
- No hay benchmarks publicados, por lo que el rendimiento real de clasificación es desconocido.
- El repo no incluye fotos; la atribución de Dollar Street debe mantenerse en cualquier redistribución.
- Al ser un clasificador zero-shot basado en similitud, es susceptible a etiquetas ambiguas y a confusiones entre palabras del vocabulario con embeddings cercanos.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- El export está en fp32; no se ofrecen versiones cuantizadas, lo que limita el despliegue en dispositivos con poca memoria.

## Enlaces

- Hugging Face: https://huggingface.co/chouchou04/vocablens-models
- Repositorio de la app VocabLens: https://github.com/haichauht/vocablens
- Dollar Street (Gapminder): https://www.gapminder.org/dollar-street
- MLCommons Dollar Street dataset: no disponible (enlace no incluido en la model card)
