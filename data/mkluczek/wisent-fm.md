# mkluczek/Wisent-FM

## Resumen

Wisent-FM (con el nombre en polaco "Żubruś") es un modelo de embeddings geoespaciales orientado a imágenes multiespectrales del satélite Sentinel-2 sobre el territorio de Polonia, publicado por el usuario mkluczek en Hugging Face bajo licencia Apache 2.0. Se presenta como un modelo de tipo "pixel-based", lo que implica que genera representaciones vectoriales a partir de píxeles individuales (o vecindades locales) en lugar de operar sobre escenas completas.

El repositorio se encuentra en estado de marcador de posición ("Work in Progress"): el autor indica explícitamente que los pesos del modelo, la documentación y los ejemplos de uso se publicarán más adelante. En el momento de redactar esta ficha no hay información técnica disponible sobre arquitectura, tamaño, datos de entrenamiento ni rendimiento.

Su relevancia potencial radica en la combinación de teledetección (Sentinel-2), ámbito geográfico acotado (Polonia) y generación de embeddings, un nicho útil para tareas de clasificación de cobertura del suelo, detección de cambios y búsqueda semántica sobre series temporales de imágenes satelitales. Sin embargo, al no existir aún artefactos descargables, no es evaluable ni desplegable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio sin pesos publicados) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo. La única indicación técnica de la model card es que se trata de un enfoque "pixel-based" aplicado a Sentinel-2 multiespectral, lo que sugiere un modelo que produce embeddings por píxel (posiblemente un encoder tipo ViT aplicado a parches pequeños, una red convolucional ligera o un modelo tabular sobre bandas espectrales), pero no hay confirmación documentada.

Tampoco hay datos sobre el conjunto de entrenamiento (número de tokens o píxeles, número de escenas, período temporal cubierto, composición de bandas), ni sobre el uso de técnicas de aprendizaje autosupervisado, destilación o ajuste fino. El repositorio se describe como un placeholder pendiente de publicación.

## Capacidades

- Generación de embeddings a partir de imágenes multiespectrales Sentinel-2 (según la model card).
- Ámbito geográfico restringido a Polonia.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión en el sentido de VLM conversacional.
- No se documenta soporte de tool calling ni de agentes.
- No se documenta soporte multilingüe (los idiomas aparecen como "no disponibles").
- No se documenta ningún modo especial (thinking mode, audio, etc.).

## Casos de uso

- Clasificación de cobertura del suelo en Polonia: los embeddings por píxel podrían alimentar un clasificador ligero (regresión logística o MLP) entrenado con etiquetas CORINE Land Cover para segmentar cultivos, bosques y zonas urbanas.
- Detección de cambios entre pasadas Sentinel-2: comparar la distancia coseno entre embeddings del mismo píxel en dos fechas para identificar deforestación, inundaciones o crecimiento urbano.
- Búsqueda semántica de píxeles o parcelas: indexar embeddings en una base vectorial (FAISS, Qdrant) para recuperar zonas con características espectrales similares a una consulta dada.
- Monitorización agrícola: usar los embeddings como features para predecir estado fenológico o estrés hídrico de parcelas a partir de series temporales de Sentinel-2.
- Enriquecimiento de pipelines SIG: integrar el modelo en flujos de trabajo con rasterio y GDAL para generar capas vectoriales de características listas para análisis posterior.
- Análisis de series temporales satelitales: alimentar modelos secuenciales (LSTM, Transformer temporal) con embeddings por fecha para tareas de predicción de rendimiento agrícola o alerta temprana de incendios.

Advertencia: ninguno de estos casos es ejecutable actualmente porque los pesos no están publicados; los escenarios descritos son proyecciones basadas en la etiqueta "embeddings" y "sentinel-2" de la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos ni arquitectura publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no hay pesos en formato safetensors, GGUF ni similar; no se puede usar con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Región / dominio | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Wisent-FM | Embeddings Sentinel-2 pixel-based | Polonia | Apache 2.0 | No publicados (placeholder) |
| Clay (v1.5) | Embeddings Sentinel-2 (ViT) | Global | Apache 2.0 | Disponibles |
| SatMAE | Embeddings Sentinel-2 (ViT) | Global | CC-BY-NC 4.0 | Disponibles |
| Prithvi-EO-2.0 | Embeddings HLS/Sentinel-2 (ViT) | Global | Apache 2.0 | Disponibles |

Nota: la comparativa se basa únicamente en la categoría declarada por la model card (embeddings Sentinel-2); no hay datos de rendimiento de Wisent-FM para contrastar.

## Limitaciones y advertencias

- Repositorio en estado placeholder: no hay pesos, tokenizer, código de inferencia ni ejemplos; el modelo no es utilizable.
- Sesgos conocidos: no disponibles, aunque el entrenamiento restringido a Polonia implica que el modelo no generalizará bien fuera de esa región geográfica.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de embeddings poco fiables si el entrenamiento no cubre las condiciones atmosféricas o estacionales de la zona de aplicación.
- Limitaciones de contexto o idioma: no hay información; la restricción regional a Polonia es explícita.
- Licencia Apache 2.0: permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia; no obstante, al no haber pesos publicados, no hay nada que licenciar todavía.
- Caveat para producción: no desplegar en producción hasta que el autor publique pesos, arquitectura y documentación de uso; conviene verificar la fecha de actualización del repositorio (2026-12-04) para detectar si el estado cambia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mkluczek/Wisent-FM
- Perfil del autor: https://huggingface.co/mkluczek
- No se han encontrado papers, blogs, repositorios de código ni demos asociados en la información disponible.
