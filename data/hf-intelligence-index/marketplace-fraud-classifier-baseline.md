# hf-intelligence-index/marketplace-fraud-classifier-baseline

## Resumen

El modelo `marketplace-fraud-classifier-baseline` es un clasificador de texto basado en arquitectura BERT, publicado por el usuario `hf-intelligence-index` en Hugging Face. Su propósito declarado, según las etiquetas del repositorio, es la detección de fraude en el contexto de mercados en línea (marketplace), mediante la tarea de clasificación de texto (`text-classification`). Se distribuye en formato safetensors y es compatible con la librería transformers y con Text Embeddings Inference (TEI).

Se trata de un modelo de tipo "baseline", lo que sugiere un punto de partida para tareas de clasificación de fraude más que un sistema de producción afinado. La información pública disponible es muy limitada: no se especifican parámetros, longitud de contexto, datos de entrenamiento, benchmarks ni idiomas soportados más allá de la etiqueta `en` (inglés). El repositorio registra cero descargas y cero "likes" en el momento de la consulta, lo que indica que es un artefacto recién creado o de uso interno.

Su relevancia radica en que ejemplifica el patrón habitual de publicación de clasificadores BERT para dominios específicos (fraude, moderación, riesgo) dentro del ecosistema Hugging Face, aunque la ausencia de documentación técnica impide evaluar su calidad real sin inspeccionar los pesos o la model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, según etiqueta `bert`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | inglés (según etiqueta `en`); no se detallan más idiomas |
| Licencia | Apache 2.0 (según etiqueta `license:apache-2.0`); el campo de licencia de la ficha figura como no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es BERT, un transformer encoder bidireccional diseñado originalmente para comprensión de lenguaje natural. Al tratarse de un clasificador de texto, el modelo probablemente añade una cabeza de clasificación (sequence classification head) sobre el encoder, con una o varias etiquetas de salida orientadas a distinguir contenido fraudulento de contenido legítimo en publicaciones o mensajes de marketplace.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, si se aplicó ajuste fino supervisado, ni si se emplearon técnicas como RLHF, DPO o data augmentation. Tampoco se documentan innovaciones técnicas (atención lineal, decodificación especulativa, destilación, etc.). El sufijo "baseline" sugiere un entrenamiento mínimo o de referencia, pero esto no puede confirmarse con los datos proporcionados.

## Capacidades

- Clasificación de texto binaria o multiclase orientada a detección de fraude en contextos de marketplace (según pipeline `text-classification` y etiqueta `fraud-detection`).
- Procesamiento de texto en inglés (etiqueta `en`).
- Compatible con la librería `transformers` y con `text-embeddings-inference` (TEI) para despliegue como servicio.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni modo "thinking".
- No se documenta soporte multilingüe más allá del inglés.

## Casos de uso

- Moderación de anuncios en marketplaces: el clasificador puede puntuar publicaciones de productos o servicios y marcar como sospechosas aquellas con patrones de fraude (precios anómalos, descripciones engañosas), integrándose en un pipeline de revisión previa a la publicación.
- Filtrado de mensajes en chats de compraventa: aplicar el modelo sobre los mensajes intercambiados entre comprador y vendedor para detectar intentos de phishing, solicitudes de pago fuera de plataforma o suplantación de identidad.
- Priorización de colas de revisión manual: usar la probabilidad de fraude como señal para ordenar los casos que deben revisar los equipos de confianza y seguridad, reduciendo el volumen de revisión humana.
- Detección de reseñas falsas: clasificar reseñas de productos o vendedores para identificar patrones de manipulación coordinada, siempre que el modelo haya sido entrenado con ese tipo de datos (no confirmado).
- Enriquecimiento de sistemas antifraude existentes: combinar la salida del clasificador con reglas heurísticas y modelos de grafos para mejorar la precisión global del sistema de detección.
- Prototipado rápido de pipelines de clasificación: al ser un "baseline" en formato safetensors y compatible con TEI, sirve como punto de partida para equipos que quieran validar la viabilidad de un enfoque BERT antes de entrenar un modelo propio con datos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que se desconoce el número de parámetros. Como referencia general para modelos BERT base (≈110 M de parámetros), la inferencia en fp32 requiere aproximadamente 0,5-1 GB de VRAM; en fp16, alrededor de 0,3-0,5 GB. Si el modelo fuera BERT large (≈340 M), las cifras se triplicarían aproximadamente. Estos valores son estimaciones genéricas, no datos del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para un BERT de tamaño base; para despliegues de alto throughput se recomiendan A10, L4, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2 GB de VRAM, dado el tamaño típico de BERT.
- Opciones de despliegue: `transformers` (Python), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`). No se documenta soporte para vLLM, llama.cpp u Ollama (habitualmente orientados a modelos generativos, no a clasificadores BERT).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas, ya que se desconocen el tamaño, el dataset de entrenamiento y las métricas del modelo. Como referencia categórica, los clasificadores BERT para detección de fraude o moderación suelen compararse con:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| marketplace-fraud-classifier-baseline | no disponible | no disponible | Apache 2.0 (según etiqueta) | Hugging Face |
| BERT base (google-bert/bert-base-uncased) | ~110 M | 512 tokens | Apache 2.0 | Hugging Face |
| RoBERTa base (FacebookAI/roberta-base) | ~125 M | 512 tokens | MIT | Hugging Face |
| DeBERTa-v3 base (microsoft/deberta-v3-base) | ~184 M | 512 tokens | MIT | Hugging Face |

La comparativa de rendimiento no está disponible porque el modelo no publica métricas.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: no hay model card con detalles de entrenamiento, datos, métricas ni limitaciones conocidas.
- Sesgos desconocidos: al no documentarse el dataset de entrenamiento, no es posible evaluar sesgos por idioma, género, geografía o tipo de producto.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, sin métricas publicadas que permitan acotarlo.
- Limitación de idioma: solo se declara inglés (`en`); su uso en castellano u otros idiomas no está soportado ni validado.
- Restricciones de licencia: la etiqueta indica Apache 2.0, pero el campo de licencia de la ficha figura como "no disponible"; conviene verificar el archivo LICENSE del repositorio antes de uso comercial.
- Estado del repositorio: cero descargas y cero "likes" en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Nombre "baseline": sugiere que no es un modelo afinado para producción; se recomienda validarlo con datos propios antes de desplegarlo.
- Fecha de creación y actualización: 2026-12-18, lo que indica un artefacto muy reciente o con fechas anómalas; conviene confirmar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/marketplace-fraud-classifier-baseline
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
