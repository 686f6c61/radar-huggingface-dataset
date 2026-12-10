# bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer

## Resumen

El modelo `bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer` es un clasificador de emociones multi-etiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg (Alemania), dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino del modelo base `microsoft/deberta-v3-base` sobre el corpus REMAN en la anotación de "experiencer" (quien siente la emoción), y su función es asignar una o varias emociones a un texto en inglés a partir de diez categorías predefinidas.

El modelo resuelve el problema de la detección de emociones en texto con granularidad fina: en lugar de forzar una única etiqueta, devuelve una probabilidad independiente por emoción mediante una sigmoide sobre los logits, aplicando después umbrales calibrados por clase. Esto lo hace útil para análisis de opiniones, minería de emociones en narrativa y moderación de contenido, entre otros usos.

Con 184.429.834 parámetros y un peso de repositorio de unos 0,4 GB en float16, es un modelo compacto de la familia DeBERTa-v2, orientado a inferencia eficiente en CPU o GPU de gama media. Su relevancia actual radica en que forma parte de un ecosistema estandarizado de clasificación emocional (formato unificado de emotionanalysis.de) con umbrales publicados y verificables, lo que facilita su reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, base) |
| Parametros totales | 184.429.834 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | float16 (pesos publicados); cuantización adicional no especificada |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo se construye sobre `microsoft/deberta-v3-base`, un transformer encoder de la familia DeBERTa-v2 con atención desenredada (disentangled attention) y embeddings de posición relativos. La cabeza de clasificación se ha sustituido por una capa de clasificación multi-etiqueta con diez salidas (una por emoción), activada mediante sigmoide en inferencia en lugar de softmax, de modo que cada emoción se evalúa de forma independiente.

El ajuste fino se realizó sobre el corpus REMAN (Kim y Klinger, 2018), anotado con roles semánticos de emociones, en la variante "experiencer" y con todas las etiquetas del corpus (las compartidas de emotionanalysis.de más las propias sin equivalente). El entrenamiento se ejecutó con semilla 13. No se detalla en la información disponible el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de clasificación, lo habitual es un ajuste supervisado con entropía cruzada binaria sobre las etiquetas. El macro-F1 de validación reportado es 0,438, un valor moderado que refleja la dificultad del corpus y la dispersión de etiquetas.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés: anger, disgust, fear, joy, sadness, surprise, trust, none, anticipation y other emotion.
- Salida de probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Aplicación de umbrales calibrados por clase (por ejemplo, anger 0,25; disgust 0,60; fear 0,50; joy 0,40; sadness 0,50; surprise 0,30; trust 0,15; none 0,15; anticipation 0,55; other emotion 0,45).
- Mecanismo de respaldo: si ninguna etiqueta supera su umbral, se devuelve la emoción más probable.
- Compatible con `transformers` y con Text Embeddings Inference (tag `text-embeddings-inference`).
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada al inglés (idioma declarado: en).

## Casos de uso

- Análisis de opiniones y redes sociales: clasificar comentarios de clientes en inglés para detectar emociones como frustración (anger) o satisfacción (joy), integrando el modelo en un pipeline de NLP que procese lotes de textos cortos.
- Moderación de contenido: identificar mensajes con carga emocional negativa (anger, disgust, fear) para priorizar la revisión humana, aprovechando los umbrales ajustados por clase para reducir falsos positivos en emociones poco frecuentes.
- Minería de emociones en narrativa y literatura: analizar corpus literarios anotados con roles semánticos, ya que el modelo fue entrenado específicamente sobre REMAN, un corpus de literatura con anotación de experiencer.
- Investigación en psicología computacional: estudiar la distribución de emociones en textos de dominio específico, usando las probabilidades continuas por emoción como variables dependientes en análisis estadísticos.
- Enrutamiento de atención al cliente: derivar tickets a equipos especializados según la emoción dominante detectada en el mensaje inicial del usuario.
- Análisis de reseñas de productos: etiquetar grandes volúmenes de reseñas con emociones múltiples para construir dashboards de sentimiento emocional más ricos que el análisis positivo/negativo binario.
- Detección de "ninguna emoción": filtrar textos neutros (etiqueta none) antes de pasarlos a modelos más costosos, reduciendo el coste computacional de pipelines de análisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,438 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (tamaño del repositorio), y alrededor de 0,8 GB en float32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para no requerir hardware de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), y exportación a ONNX no documentada pero viable por ser un encoder estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer | 184 M | 512 | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 | Modelo base (encoder) | MIT | Hugging Face |
| Modelos GoEmotions (p. ej. RoBERTa-base ajustado) | ~125 M | 512 | Clasificación multi-etiqueta de emociones (en) | variable | Hugging Face |

La comparación con alternativas de la misma categoría (clasificadores de emociones multi-etiqueta en inglés) es limitada porque no se dispone de resultados de benchmarks comunes en la información proporcionada. El modelo se distingue por su integración en el ecosistema estandarizado de emotionanalysis.de y por publicar umbrales calibrados por clase.

## Limitaciones y advertencias

- Solo soporta inglés; no debe usarse con textos en otros idiomas sin reentrenamiento.
- El macro-F1 de validación es 0,438, lo que indica un rendimiento moderado y un margen considerable de error en la clasificación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la asignación de emociones, especialmente en clases poco representadas.
- Los umbrales están calibrados para el corpus REMAN y pueden no transferirse bien a otros dominios (redes sociales, atención al cliente, etc.).
- El modelo fue entrenado sobre un corpus literario con anotación de roles semánticos; su comportamiento en textos conversacionales o informales no está garantizado.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento (Kim y Klinger, 2018) según indica la model card.
- No es un modelo generativo: no puede producir texto, razonar ni ejecutar herramientas; su uso está restringido a clasificación.
- El truncamiento a 256 tokens en el ejemplo de uso implica que textos más largos pierden información; conviene segmentar previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-reman-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset REMAN (experiencer) en formato unificado: https://www.emotionanalysis.de/datasets/#reman@experiencer
- Paper de REMAN (Kim y Klinger, 2018): https://aclanthology.org/C18-1114/
