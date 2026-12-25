# berna39/news-topic-classification

## Resumen

`berna39/news-topic-classification` es un modelo de clasificación de texto en inglés obtenido al afinar DistilBERT (`distilbert-base-uncased`) sobre el conjunto de datos AG News (`fancyzhx/ag_news`). Clasifica titulares y textos breves de noticias en cuatro categorías: World, Sports, Business y Sci/Tech. Lo publica el usuario de Hugging Face `berna39` como experimento de ajuste fino, con 0 descargas y 0 likes en el momento de la consulta.

El modelo parte de la arquitectura DistilBERT, un transformer encoder destilado de BERT-base con 66.956.548 parámetros y una ventana de contexto de 512 tokens (el tokenizador del entrenamiento trunca a 128). Su relevancia es acotada: no aporta innovaciones técnicas ni resultados verificables, y su utilidad se limita a servir como ejemplo reproducible de un pipeline de clasificación de noticias con `transformers` o como punto de partida para quien quiera ajustar el mismo corpus.

La información pública es escasa: la model card no incluye métricas finales, licencia, idiomas declarados ni detalles sobre hiperparámetros más allá del número de ejemplos y épocas. Todo lo que no figura explícitamente en la model card o en los metadatos del Hub se marca como no disponible en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT-base) |
| Parametros totales | 66.956.548 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (tokenizador de entrenamiento truncado a 128) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (el autor indica que el entrenamiento es sobre texto en inglés; no se declaran idiomas oficiales) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `distilbert-base-uncased`, un transformer encoder de 6 capas y 66,9 M de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se entrena para 4 clases mapeadas a `LABEL_0` (World), `LABEL_1` (Sports), `LABEL_2` (Business) y `LABEL_3` (Sci/Tech).

El entrenamiento utilizó el subconjunto `fancyzhx/ag_news` con 10.000 ejemplos de entrenamiento mezclados y una sola época. El tokenizador trunca las entradas a 128 tokens. El script asociado calcula accuracy sobre 2.000 ejemplos de test mezclados, pero la model card no reporta el valor obtenido. No se documenta uso de RLHF, DPO ni otras técnicas de alineación, ni composición detallada del dataset más allá de la referencia a AG News.

## Capacidades

- Clasificación de texto corto en inglés en cuatro categorías: World, Sports, Business y Sci/Tech.
- Salida de etiqueta con puntuación de confianza mediante `pipeline("text-classification")`.
- Integración directa con la librería `transformers` y compatibilidad con `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No tiene capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- No se declara soporte multilingüe: el entrenamiento se realizó sobre noticias en inglés.

## Casos de uso

- Clasificación de titulares en un agregador de noticias: el modelo asigna una de las cuatro categorías de AG News a cada titular en una sola pasada, con coste de inferencia bajo por su tamaño de 66,9 M de parámetros.
- Enrutamiento de contenidos en un CMS: etiquetar automáticamente artículos breves para dirigirlos a la sección correspondiente (deportes, negocios, tecnología o internacional).
- Filtrado y organización de feeds RSS: procesar lotes de titulares en inglés para agruparlos por temática antes de un análisis posterior.
- Prototipado de pipelines de NLP: servir como ejemplo reproducible de ajuste fino de DistilBERT con `transformers` y el dataset AG News para formation o pruebas internas.
- Monitorización de menciones de marca en prensa: clasificar titulares que mencionan una empresa para separar cobertura de negocios, tecnología y deportes.
- Etiquetado asistido en anotación humana: preanotar titulares en inglés para que un revisor corrija, dado que el modelo solo cubre cuatro categorías y textos cortos.
- Benchmark de referencia en experimentos de destilación o cuantización: comparar el comportamiento de un DistilBERT afinado frente a variantes más grandes o cuantizadas en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el script evalúa accuracy sobre 2.000 ejemplos de test de AG News, pero no incluye el valor de la métrica.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (66,9 M de parámetros) más overhead de activaciones; en fp16 o int8 desciende a menos de 150 MB.
- Cabe en GPU de consumo muy básicas (GTX 1650, RTX 3050, incluso iGPU con suficiente memoria) y en CPU para lotes pequeños.
- GPU recomendadas para producción de alto throughput: T4, L4 o A10G; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), y en principio exportación a ONNX o cuantización dinámica; no se documenta soporte explícito de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| berna39/news-topic-classification | 66,9 M | 512 tokens (truncado a 128) | Clasificación AG News (4 clases) | no disponible | Hugging Face, 0 descargas |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base enmascarado, sin cabeza de clasificación | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| BERT-base-uncased | 110 M | 512 tokens | Modelo base enmascarado | Apache 2.0 (según el modelo base) | Hugging Face, ampliamente usado |
| DistilBERT afinado en AG News de terceros | ~67 M | 512 tokens | Clasificación AG News | variable según autor | Múltiples repositorios en Hugging Face |

No se dispone de métricas comparativas publicadas para este modelo concreto; la comparación se limita a tamaño, contexto y licencia.

## Limitaciones y advertencias

- Entrenado solo con 10.000 ejemplos y una época: la calidad de las predicciones es limitada y no hay métricas publicadas que la respalden.
- Dominio restringido: el autor advierte de que las predicciones pueden ser poco fiables fuera del dominio de AG News y en textos muy cortos o ambiguos.
- Solo inglés: no se garantiza funcionamiento en castellano ni en otros idiomas.
- Ventana efectiva de 128 tokens en entrenamiento, aunque DistilBERT admite 512: los textos largos se truncan.
- La puntuación de confianza no garantiza que la predicción sea correcta.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor. Además, los términos del modelo base (`distilbert-base-uncased`) condicionan el uso derivado.
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero sí existe riesgo de etiquetado erróneo en textos ambiguos o fuera de dominio.
- El modelo tiene 0 descargas y 0 likes: no hay evidencia pública de uso en producción ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berna39/news-topic-classification
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset AG News: https://huggingface.co/datasets/fancyzhx/ag_news
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
