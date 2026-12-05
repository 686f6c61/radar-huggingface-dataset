# erlangram/indobert-mbg-sentiment

## Resumen

IndoBERT-MBG-Sentiment es un modelo de clasificación de sentimiento en indonesio, publicado por el usuario erlangram en Hugging Face. Se trata de un ajuste fino (fine-tuning) de la arquitectura BERT con 124.443.651 parámetros, derivado presumiblemente de IndoBERT, el modelo BERT preentrenado para indonesio desarrollado por IndoLEM/Universitas Indonesia. El nombre "MBG" sugiere un dominio de aplicación específico, aunque la model card no lo documenta.

El modelo se distribuye bajo licencia MIT en formato safetensors, con un tamaño de repositorio de 0,5 GB, lo que corresponde a pesos en precisión FP32 (aproximadamente 4 bytes por parámetro). No se han publicado métricas de evaluación, detalles del dataset de entrenamiento, idiomas soportados ni ejemplos de uso en la información disponible.

Su relevancia es limitada en el momento actual: cuenta con cero descargas y cero likes, no tiene pipeline declarado y la model card es prácticamente vacía (solo contiene la licencia). Se recomienda precaución antes de usarlo en producción, dado que no hay evidencia publicada de su calidad ni de su procedencia de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, inferido de los tags y del nombre) |
| Parametros totales | 124.443.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente FP32) |
| Idiomas soportados | no disponible (por el nombre, presumiblemente indonesio; no confirmado) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT, un transformer encoder bidireccional. El número de parámetros (124,4 millones) coincide con el de BERT-base, lo que sitúa al modelo en la misma escala que IndoBERT-base. Al tratarse de un modelo de clasificación, lo esperable es que sobre el encoder se haya añadido una cabeza de clasificación (probablemente una capa lineal sobre el token [CLS]) para tareas de sentimiento, aunque la model card no lo especifica.

No hay información publicada sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos BERT de clasificación). Tampoco se documenta el proceso de ajuste fino ni hiperparámetros. Toda la información sobre el entrenamiento debe considerarse no disponible.

## Capacidades

- Clasificación de sentimiento en indonesio (inferido del nombre del modelo; no confirmado en la model card).
- Al ser un encoder BERT, no genera texto libre de forma nativa; su uso esperado es la clasificación de secuencias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; por el nombre, orientado a indonesio.
- No se documentan capacidades especiales (modo thinking, visión, audio).

## Casos de uso

- Análisis de opiniones en redes sociales en indonesio: clasificar tuits o comentarios como positivos, negativos o neutros, aprovechando el ajuste específico del modelo sobre IndoBERT.
- Monitorización de reputación de marca: procesar reseñas de productos o menciones en foros indonesios para agregar sentimiento por producto o campaña.
- Moderación de comentarios: filtrar automáticamente contenido negativo o tóxico en plataformas con audiencia indonesia, como paso previo a revisión humana.
- Análisis de encuestas de satisfacción (NPS): clasificar respuestas abiertas de clientes en indonesio para segmentar por polaridad.
- Investigación en PLN para indonesio: servir como baseline de clasificación de sentimiento en experimentos académicos, dado su tamaño manejable y licencia permisiva.
- Clasificación por lotes en pipelines de datos: integrar el modelo en un servicio de inferencia (por ejemplo, con Hugging Face Transformers o ONNX Runtime) para etiquetar grandes volúmenes de texto de forma económica en CPU o GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,5 GB de pesos; en FP16, unos 0,25 GB. Con overhead de activaciones, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es más que suficiente. También funciona en CPU para volúmenes moderados.
- Cabe en cualquier GPU de consumo actual (GTX 1650, RTX 2060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: Hugging Face Transformers (AutoModelForSequenceClassification), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM está más orientado a modelos generativos; para clasificación es más habitual usar Transformers o un servicio REST propio).
- Latencia y throughput estimados: no disponibles; al ser un BERT-base, en GPU se esperan latencias de milisegundos por secuencia y throughput de cientos a miles de secuencias por segundo en lote, pero no hay mediciones publicadas para este modelo concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| erlangram/indobert-mbg-sentiment | 124,4 M | no disponible | Clasificación de sentimiento (indonesio) | MIT | Hugging Face, sin métricas publicadas |
| IndoBERT-base (indolem/indobert-base-uncased) | ~124 M | 512 | Modelo base preentrenado (indonesio) | MIT | Hugging Face, ampliamente usado |
| mBERT (bert-base-multilingual-cased) | ~178 M | 512 | Modelo base multilingüe | Apache 2.0 | Hugging Face, muy extendido |
| XLM-RoBERTa-base | ~278 M | 512 | Modelo base multilingüe | MIT | Hugging Face, muy extendido |

La comparación con alternativas de clasificación de sentimiento específicas para indonesio no está disponible en la información proporcionada. IndoBERT-base es el punto de partida natural del modelo, y mBERT o XLM-RoBERTa-base son alternativas multilingües con más documentación y comunidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero todo modelo entrenado con datos de internet puede heredar sesgos sociales y culturales.
- Riesgo de alucinación no aplica de forma directa (es un clasificador), pero sí riesgo de clasificaciones erróneas sin métricas publicadas que lo cuantifiquen.
- No se documenta la longitud de contexto efectiva ni los idiomas soportados; usar fuera del indonesio probablemente degrade el rendimiento.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni validación externa.
- No hay información sobre el dataset de entrenamiento, lo que impide evaluar la calidad y la representatividad de los datos.
- Para producción, se recomienda validar el modelo en un conjunto de datos propio antes de desplegarlo, y considerar alternativas con métricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/erlangram/indobert-mbg-sentiment
- IndoBERT (modelo base probable): https://huggingface.co/indolem/indobert-base-uncased
- IndoLEM (proyecto de IndoBERT): https://indolem.github.io/
