# leafiy/mia2-en

## Resumen

Mia2 EN es un clasificador de sentimiento binario (positivo o negativo) para texto corto en inglés, publicado por el usuario leafiy en Hugging Face. Es la adaptación al inglés de Mia2, un modelo construido sobre Qwen/Qwen3.5-2B, y cuenta con 1.881.829.186 parámetros según los metadatos del Hub. Su propósito declarado es determinar la actitud del autor respecto al sujeto del texto a partir de la totalidad del mismo, captando sarcasmo y giros de sentido que una lista de palabras no detectaría.

El modelo está orientado a reseñas, comentarios y respuestas de encuestas que expresan una postura. Su tarea se expone mediante la etiqueta de pipeline `text-classification`, con un script de inferencia propio (`mia2`) que devuelve etiqueta y probabilidades. El checkpoint se entrenó durante una época sobre 41.617 textos en inglés etiquetados como positivos o negativos y se conservó el paso 976 de 1.301. El repositorio ocupa 3,8 GB y se distribuye con licencia Apache 2.0.

Su relevancia actual es limitada y experimental: el modelo se creó el 29 de diciembre de 2026, registra 0 descargas y 0 me gusta en el Hub, y su utilidad principal es servir como referencia para tareas de análisis de sentimiento fino en inglés con modelos de base de 2B. La documentación publicada indica un rendimiento del 90,70% de precisión y macro-F1 sobre un conjunto de prueba reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiqueta del Hub `qwen3_5_text`; modelo base Qwen/Qwen3.5-2B) |
| Parametros totales | 1.881.829.186 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el preprocesado trunca a los primeros 1.000 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo: se indica únicamente que parte de Mia2, que a su vez se construye sobre Qwen/Qwen3.5-2B, y que el paquete se publica en formato safetensors para su carga con PyTorch 2.14.0 y Transformers 5.17.0. La etiqueta del Hub `qwen3_5_text` sugiere una familia de modelos de texto, pero no se publican detalles sobre número de capas, tipo de atención, cabezas o estrategia de decodificación.

El entrenamiento consistió en una época sobre 41.617 textos en inglés etiquetados como positivos o negativos, con el checkpoint del paso 976 de 1.301 conservado como versión final. Las fuentes de datos fueron DynaSent v1.1 (rondas 1 y 2, 40.181 textos, CC BY 4.0) y ParlaSent en inglés (1.436 textos, CC BY-SA 4.0). No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias. El prompt almacenado en `mia.json` está en chino, se empleó durante el entrenamiento y la model card recomienda no modificarlo; además, ese archivo existe porque el modelo parte del pipeline de Mia2 orientado al idioma chino.

## Capacidades

- Clasificación binaria de sentimiento (positivo o negativo) en inglés sobre textos cortos.
- Lectura de la actitud global del texto, con detección de sarcasmo y giros de sentido.
- Preprocesado basado en caracteres: se eliminan espacios al inicio y al final y se leen los primeros 1.000 caracteres, con indicador `truncated` cuando el texto es longer.
- Gestión de entradas vacías: devuelve `empty=True` sin etiqueta.
- Salida con etiqueta y vector de probabilidades por texto.
- No se documentan capacidades de generación libre, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento (etiquetas think).

## Casos de uso

- Análisis de reseñas de producto: el modelo clasifica reseñas cortas como positivas o negativas y detecta críticas encubiertas (por ejemplo, "The food was fantastic if you love cold greasy food."), lo que permite agregar puntuaciones de sentimiento en catálogos de comercio electrónico.
- Moderación de comentarios y redes sociales: con un throughput de aproximadamente 1.170 textos por segundo en una RTX 4090 y lote de 32, puede ejecutarse sobre flujos continuos de comentarios para marcar contenido negativo y priorizar revisiones humanas.
- Procesamiento de respuestas de encuestas: las respuestas abiertas de NPS o estudios de satisfacción se pueden etiquetar automáticamente en positivo o negativo antes de un análisis cualitativo más profundo.
- Monitorización de opinión en foros y comunidades: clasificación por lotes de hilos o mensajes breves para construir series temporales de sentimiento y detectar cambios abruptos.
- Enriquecimiento de conjuntos de datos: etiquetado preliminar de corpus de texto corto en inglés que posteriormente se revisan de forma manual, aprovechando la salida de probabilidades para ordenar los casos inciertos.
- Filtrado previo en pipelines de análisis de mercado o atención al cliente: separación rápida de mensajes positivos y negativos antes de aplicar modelos más costosos de resumen o respuesta.

## Benchmarks y rendimiento

| Conjunto de prueba | Textos | Exactitud | Macro-F1 |
|---|---:|---:|---:|
| Prueba reservada (DynaSent rondas 1 y 2, ParlaSent) | 3.130 | 90,70% | 90,70% |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El conjunto de prueba se mantuvo fuera del entrenamiento y se evaluó una sola vez. Con lote de 32 y una RTX 4090, el modelo procesa aproximadamente 1.170 textos por segundo.

## Requisitos de hardware

- Memoria: aproximadamente 4 GB de VRAM para inferencia en BF16, según la model card.
- GPU: se requiere una NVIDIA con soporte de BF16; el rendimiento documentado se midió en una RTX 4090.
- GPU de consumo: cabe en tarjetas de consumo con al menos 4 GB de memoria y soporte de BF16.
- Despliegue: el paquete incluye el módulo `mia2` con la clase `Mia2` y requiere descargar el repositorio completo; funcionamiento sin conexión una vez descargados los archivos. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento: unos 1.170 textos por segundo en RTX 4090 con lote de 32; no se publican métricas de latencia por petición.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Se indican a continuación únicamente los datos conocidos del propio modelo frente a su base:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| leafiy/mia2-en | 1,88B | No disponible | Clasificación de sentimiento en inglés | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-2B | No disponible en esta ficha | No disponible | Modelo base de texto | No disponible en esta ficha | Hugging Face |
| leafiy/mia2 | No disponible en esta ficha | No disponible | Versión original de Mia2 | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Cobertura limitada al inglés: los idiomas soportados declarados son únicamente `en`.
- Entrada restringida a los primeros 1.000 caracteres; textos más largos se marcan como truncados y pueden perder el sentimiento expresado al final.
- El prompt en `mia.json` está en chino y debe mantenerse sin cambios; modificarlo puede degradar el rendimiento.
- Entrenamiento con una sola época y sobre 41.617 ejemplos, con el checkpoint del paso 976: no hay información sobre estabilidad ni sobre variabilidad en distintos dominios.
- No se documentan análisis de sesgos ni evaluación fuera de los conjuntos citados; el riesgo de alucinación en clasificación es menor, pero los ejemplos ambiguos o irónicos fuera de distribución pueden recibir etiquetas erróneas.
- La evaluación se realizó una única vez sobre un conjunto reservado de 3.130 textos; las métricas no cubren dominios fuera de DynaSent y ParlaSent.
- Los datos de entrenamiento no se incluyen en el repositorio, lo que dificulta reproducir el entrenamiento.
- El modelo presenta 0 descargas y 0 me gusta en el Hub y se publicó el 29 de diciembre de 2026: no existe evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales derivadas de las licencias de los dataset (CC BY 4.0 y CC BY-SA 4.0).
- No se documenta compatibilidad con los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en plataformas estándar.

## Enlaces

- Hugging Face: https://huggingface.co/leafiy/mia2-en
- Modelo original Mia2: https://huggingface.co/leafiy/mia2
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset ParlaSent: https://huggingface.co/datasets/classla/ParlaSent
- Repositorio DynaSent: https://github.com/cgpotts/dynasent
- Referencia DynaSent: Potts, C., Wu, Z., Geiger, A., & Kiela, D. (2021). DynaSent: A dynamic benchmark for sentiment analysis. ACL-IJCNLP 2021.
- Referencia ParlaSent: Mochtak, M., Rupnik, P., & Ljubešić, N. (2024). The ParlaSent multilingual training dataset for sentiment identification in parliamentary proceedings. LREC-COLING 2024.
