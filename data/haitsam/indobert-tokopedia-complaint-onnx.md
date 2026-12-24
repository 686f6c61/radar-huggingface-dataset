# Haitsam/indobert-tokopedia-complaint-onnx

## Resumen

IndoBERT Tokopedia complaint ONNX es una versión cuantizada a 8 bits en formato ONNX del modelo de clasificación de quejas de reseñas de comercio electrónico indonesio descrito en el trabajo "Deep Learning-Based Sentiment Analysis of Indonesian E-Commerce Customer Reviews" (UAP Machine Learning 2026, Universitas Muhammadiyah Malang), cuyo autor es Haitsam Dzaki Dasiyanto. El modelo se publica bajo el identificador `Haitsam/indobert-tokopedia-complaint-onnx` y está pensado para inferencia en navegador mediante la librería Transformers.js.

Se trata de un modelo de clasificación de texto multi-etiqueta basado en IndoBERT (arquitectura BERT para indonesio), orientado a detectar quejas en reseñas de la plataforma Tokopedia. Su relevancia práctica radica en el formato de despliegue: al estar exportado a ONNX cuantizado a 8 bits y empaquetado con Transformers.js, puede ejecutarse del lado del cliente sin servidor de inferencia, lo que reduce costes y latencia en aplicaciones web.

El repositorio ocupa aproximadamente 0,1 GB y declara únicamente el idioma indonesio. Se trata de un artefacto derivado de los pesos en precisión completa publicados por el mismo autor en `Haitsam/tokopedia-review-sentiment-models`, por lo que la información detallada de entrenamiento y evaluación debe consultarse en ese repositorio y en el trabajo asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (IndoBERT), clasificación de texto multi-etiqueta |
| Parametros totales | no disponible (modelo derivado de la familia IndoBERT; la model card no indica el tamaño de la base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado a 8 bits |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | ONNX (compatible con Transformers.js) |

## Arquitectura y entrenamiento

La model card indica únicamente que la arquitectura es BERT (IndoBERT) y que la tarea es clasificación multi-etiqueta de quejas en reseñas de Tokopedia. No se detallan en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud máxima de secuencia.

Tampoco se especifican el volumen de tokens de entrenamiento, la composición del conjunto de datos, el uso de técnicas de ajuste como RLHF o DPO (poco habituales en clasificación de texto) ni procesos de destilación. El trabajo de referencia es "Deep Learning-Based Sentiment Analysis of Indonesian E-Commerce Customer Reviews" (UAP Machine Learning 2026, Universitas Muhammadiyah Malang). Los pesos en precisión completa están en el repositorio hermano `Haitsam/tokopedia-review-sentiment-models`, que constituye la fuente principal para detalles de entrenamiento y evaluación.

La innovación técnica de esta versión concreta es la exportación a ONNX con cuantización de 8 bits y su integración con Transformers.js, lo que permite ejecutar el modelo en el navegador con un peso de repositorio de aproximadamente 0,1 GB.

## Capacidades

- Clasificación de texto multi-etiqueta: el modelo puede asignar varias etiquetas simultáneas a una misma reseña, lo que encaja con reseñas que contienen varias quejas a la vez.
- Detección de quejas en reseñas de comercio electrónico en indonesio, en el dominio de Tokopedia.
- Inferencia en navegador mediante Transformers.js y pesos ONNX cuantizados a 8 bits.
- Ejecución offline o del lado del cliente sin necesidad de servidor de inferencia.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe no disponible: el modelo declara solo indonesio.

## Casos de uso

- Moderación y análisis de reseñas en el cliente: el modelo puede ejecutarse en el navegador del usuario para clasificar reseñas de un marketplace antes de enviarlas al backend, reduciendo el volumen de datos personales que salen del dispositivo.
- Panel de análisis de quejas en tiempo real: con etiquetas multi-etiqueta, un panel web puede agregar las quejas detectadas por categoría (producto, envío, atención) directamente en el navegador sin coste de GPU en servidor.
- Filtrado previo de reseñas problemáticas: en pipelines de atención al cliente, el modelo marca reseñas con quejas para priorizarlas en colas de revisión humana.
- Prototipado rápido sin infraestructura: al ser un artefacto ONNX de unos 0,1 GB compatible con Transformers.js, permite validar la tarea de clasificación de quejas en una aplicación web estática sin levantar un servicio de inferencia.
- Extensión del modelo en edge o dispositivos de baja capacidad: la cuantización a 8 bits facilita el despliegue en entornos con memoria limitada, aunque no se publican requisitos exactos.
- Investigación y docencia: sirve como ejemplo reproducible de exportación de un modelo IndoBERT a ONNX con Transformers.js para tareas de clasificación multi-etiqueta en indonesio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,1 GB en disco, lo que sugiere un modelo pequeño, pero la model card no indica el tamaño de la base IndoBERT ni la memoria necesaria en ejecución.
- GPU recomendadas: no disponible; el artefacto está orientado a inferencia en navegador con Transformers.js, por lo que no se documentan requisitos de GPU dedicada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el diseño para navegador apunta a ejecución en CPU o WebGPU/WebAssembly según el runtime del cliente.
- Opciones de despliegue: Transformers.js (declarado); al ser ONNX, también podría ejecutarse con runtimes ONNX compatibles, aunque no se confirma en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoBERT Tokopedia complaint ONNX (este) | Clasificación multi-etiqueta de quejas (indonesio) | BERT / IndoBERT, ONNX 8 bits | no disponible | MIT | Hugging Face, Transformers.js |
| Haitsam/tokopedia-review-sentiment-models | Sentimiento/reseñas Tokopedia | IndoBERT (pesos en precisión completa) | no disponible | no disponible en la información | Hugging Face |
| IndoBERT estándar | Embeddings y ajuste para tareas en indonesio | BERT | 512 tokens (valor habitual de BERT; no confirmado aquí) | MIT (según publicación original; no confirmado aquí) | Hugging Face |

No se dispone en la información proporcionada de resultados cuantitativos que permitan contrastar el rendimiento con alternativas, ni de modelos comparables adicionales del mismo dominio con datos verificables.

## Limitaciones y advertencias

- Dominio muy específico: entrenado para quejas en reseñas de Tokopedia; su comportamiento fuera de ese dominio o en otro tipo de texto puede degradarse.
- Idioma restringido: solo indonesio.
- Riesgo de alucinación: al ser un clasificador, no genera texto; el riesgo se traslada a falsos positivos y falsos negativos en las etiquetas, especialmente con reseñas ambiguas o sarcásticas.
- Sesgos: no se documentan análisis de sesgo ni evaluación por segmentos en la model card.
- Cuantización a 8 bits: puede suponer una pérdida de precisión frente a los pesos en precisión completa de `Haitsam/tokopedia-review-sentiment-models`; no se publican comparaciones de exactitud entre ambas versiones.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y copia de la licencia; conviene revisar los términos de los pesos base de IndoBERT original antes de un despliegue comercial.
- Ausencia de métricas públicas: no hay benchmarks ni tarjetas con F1, precisión o recall en la información disponible, por lo que no se recomienda su uso en producción sin una evaluación propia.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: conviene tratarlo como artefacto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Haitsam/indobert-tokopedia-complaint-onnx
- Pesos en precisión completa: https://huggingface.co/Haitsam/tokopedia-review-sentiment-models
- Transformers.js: https://github.com/huggingface/transformers.js
