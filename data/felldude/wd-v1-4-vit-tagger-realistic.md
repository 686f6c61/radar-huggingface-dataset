# Felldude/wd-v1-4-vit-tagger-realistic

## Resumen

WD 1.4 ViT Tagger Realistic es un ajuste fino (finetune) del modelo de etiquetado automático de imágenes SmilingWolf/wd-v1-4-vit-tagger-v2, publicado por el usuario Felldude. Su objetivo es mejorar el etiquetado de imágenes de estilo realista, un subconjunto donde el tagger original presenta más fallos. El modelo predice ratings (clasificación de contenido), etiquetas de personaje y etiquetas generales descriptivas, soportando las tres categorías señaladas en la model card.

El modelo se distribuye en formato ONNX dentro de un repositorio de 0,4 GB, lo que facilita su despliegue en entornos con y sin GPU mediante el runtime de ONNX. Está publicado con licencia Apache 2.0, lo que permite uso comercial y modificación. El interés actual radica en disponer de una alternativa específica para datasets de imágenes fotorrealistas sin tener que reentrenar el tagger base desde cero.

Al ser un modelo derivado y con pocas descargas (0 en el momento de la consulta), debe tratarse como un experimento comunitario más que como un modelo consolidado de producción. No se han publicado detalles sobre arquitectura interna, número de parámetros ni idiomas soportados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) heredada del modelo base SmilingWolf/wd-v1-4-vit-tagger-v2; detalles exactos no disponibles |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión/etiquetado de imágenes) |
| Tipos de cuantización | ONNX cuantizado (según tag `base_model:quantized:...`); niveles concretos no disponibles |
| Idiomas soportados | No disponibles (el etiquetado se realiza con etiquetas en inglés propias de WD) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte del ViT tagger de SmilingWolf, ampliamente usado en el ecosistema de etiquetado automático para Stable Diffusion (tags generales, de personaje y ratings). Felldude realizó un ajuste fino sobre un subconjunto de imágenes con etiquetas fallidas procedentes del dataset Flickr_30k_Cleaned_Sorted_Tagged, disponible en Hugging Face.

Según la model card, el entrenamiento duró 8 épocas, con una reducción del 47,5 % en la pérdida de entrenamiento y del 51,3 % en la pérdida de validación. No se detallan hiperparámetros, tamaño del subconjunto, composición exacta ni si hubo técnicas adicionales como aumento de datos o congelado de capas. El tamaño de 0,4 GB del repositorio es coherente con pesos ONNX de un ViT de tamaño moderado, si bien el número exacto de parámetros no está publicado.

## Capacidades

- Etiquetado general de imágenes: genera etiquetas descriptivas (personajes, objetos, escenarios) siguiendo el esquema de tags de WD.
- Clasificación de ratings: devuelve la categoría de contenido (rating) asociada a la imagen.
- Etiquetado de personajes: reconoce personajes cuando están presentes en la imagen.
- Orientado a imágenes fotorrealistas: el ajuste se centra en mejorar el rendimiento en ese subconjunto.
- Inferencia con ONNX: ejecutable con ONNX Runtime en CPU o GPU.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador multimodal de salida fija por etiquetas.

## Casos de uso

- Curación de datasets para entrenamiento de modelos de difusión: permitir filtrar y clasificar automáticamente imágenes realistas con etiquetas de alta calidad antes de usarlas en un dataset.
- Moderación de contenido en plataformas de imágenes: emplear el rating predicho para bloquear o marcar contenido sensible en pipelines de subida.
- Búsqueda semántica de imágenes: indexar imágenes por etiquetas generadas y habilitar consultas por descripción textual en un catálogo fotográfico.
- Organización de archivos fotográficos: clasificar automáticamente colecciones personales o profesionales por temática, personajes y escenario.
- Filtrado de datos para estudios de visión por computador: limpiar datasets de imágenes realistas mal etiquetados usando el modelo como anotador de segunda pasada.
- Preetiquetado en herramientas de anotación humana: generar propuestas de etiquetas que un anotador humano revisa, reduciendo el tiempo de etiquetado manual.
- Análisis de contenido en redes sociales: detectar temas y posibles ratings en lotes de imágenes subidas por usuarios antes de su publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de pérdida del entrenamiento (reducción del 47,5 %) y de validación (reducción del 51,3 %) a lo largo de 8 épocas, sin comparación numérica con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; para un ViT tagger con pesos ONNX de ~0,4 GB, la inferencia suele caber en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, A100 son sobradas para inferencia en lotes.
- GPU de consumo: sí, cabe en GPU integradas y tarjetas de gama baja (GTX 1650 o superior) por su tamaño reducido.
- Ejecución en CPU: viable mediante ONNX Runtime, con mayor latencia por imagen.
- Opciones de despliegue: ONNX Runtime (principal), TensorRT, ejecución custom con la librería original del tagger de SmilingWolf; no se documenta soporte específico de vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del hardware y del tamaño del lote.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Felldude/wd-v1-4-vit-tagger-realistic | No disponible | No aplica | Reducción de loss reportada; sin benchmarks públicos | Apache 2.0 | Hugging Face (ONNX) |
| SmilingWolf/wd-v1-4-vit-tagger-v2 | No disponible | No aplica | Métricas públicas del autor original (no detalladas aquí) | Apache 2.0 | Hugging Face |
| Otros taggers WD 1.4 (MoAT, ConvNeXt, SwinV2) | Variables según variante | No aplica | Métricas publicadas por el autor | Apache 2.0 | Hugging Face |

La comparativa de rendimiento cuantitativo con el modelo base no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo comunitario con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de validación independiente.
- No se publican métricas de precisión, recall ni F1 sobre etiquetas concretas, por lo que no se puede verificar cuánto mejora al modelo base más allá de la reducción de loss.
- Riesgo de etiquetas incorrectas en imágenes fuera del dominio realista, ya que el ajuste se limita a un subconjunto de Flickr.
- Riesgo de alucinación de personajes o etiquetas inexistentes típico de los taggers WD cuando la imagen es ambigua.
- La model card indica explícitamente "Subject to change and updates", por lo que los pesos pueden cambiar sin aviso.
- Al no especificarse los idiomas soportados, se asume que las etiquetas son las del vocabulario estándar de WD (inglés).
- Licencia Apache 2.0: permite uso comercial y modificación siempre que se mantengan las atribuciones y el aviso de licencia; conviene revisar los derechos del dataset de Flickr empleado en el entrenamiento para usos sensibles.
- El uso del modelo como filtro de moderación debe considerarse orientativo y combinarse con revisión humana, dado que el rating puede fallar en casos límite.

## Enlaces

- Hugging Face: https://huggingface.co/Felldude/wd-v1-4-vit-tagger-realistic
- Modelo base: https://huggingface.co/SmilingWolf/wd-v1-4-vit-tagger-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/Felldude/Flickr_30k_Cleaned_Sorted_Tagged
