# hf-intelligence-index/marketplace-fraud-classifier

## Resumen

`marketplace-fraud-classifier` es un modelo de clasificación de texto basado en una arquitectura RoBERTa, afinado a partir del checkpoint base `distilbert/distilroberta-base` y publicado bajo el identificador `hf-intelligence-index/marketplace-fraud-classifier`. Su propósito aparente, deducible del nombre y del dataset de entrenamiento referenciado (`hf-intelligence-index/marketplace-messages`), es detectar mensajes fraudulentos en el contexto de plataformas de compraventa o marketplaces.

El modelo se distribuye en formato safetensors dentro de la librería transformers, con pipeline `text-classification`, y está etiquetado como compatible con text-embeddings-inference y endpoints. Se trata de un modelo de tamaño reducido (la familia DistilRoBERTa tiene del orden de 82 millones de parámetros), lo que lo hace adecuado para despliegues de baja latencia en tareas de moderación y filtrado en tiempo real.

La información pública disponible es muy escasa: no se detallan volúmenes de entrenamiento, métricas de evaluación, número de clases ni umbrales de decisión. Esta ficha recoge únicamente los datos verificables y marca explícitamente como no disponibles aquellos que no figuran en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (encoder transformer), afinado desde `distilbert/distilroberta-base` |
| Parametros totales | No disponible (la familia DistilRoBERTa ronda los 82 millones, pero no se confirma en la informacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tag de idioma: `en`) |
| Licencia | Apache 2.0 (segun tag `license:apache-2.0`; el campo de licencia de la ficha indica "no disponible") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo encoder transformer propia de la familia RoBERTa, inicializada desde `distilbert/distilroberta-base` y afinada para clasificación de texto. Al tratarse de un modelo de clasificación, la salida esperada es una distribución de probabilidad sobre un conjunto de etiquetas (posiblemente binaria: fraude / no fraude, aunque el número de clases no se especifica).

El entrenamiento se realizó, segun los metadatos, sobre el dataset `hf-intelligence-index/marketplace-messages`. No se proporcionan detalles sobre el número de ejemplos, la composición del dataset, el balance de clases, la técnica de ajuste (fine-tuning supervisado, posiblemente con pesos de clase o muestreo estratificado) ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco consta información sobre evaluación, métricas (F1, precision, recall, AUC) ni validación cruzada.

## Capacidades

- Clasificación de texto (pipeline `text-classification`) orientada a la detección de fraude en mensajes de marketplace.
- Generación de etiquetas o puntuaciones de probabilidad por clase (el número de clases no está documentado).
- Procesamiento de mensajes en inglés (tag `en`), aunque no se garantiza cobertura multilingüe.
- Compatible con text-embeddings-inference y endpoints de Hugging Face para despliegue gestionado.
- No dispone de capacidades de generación de texto, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Moderación de mensajes en marketplaces: el modelo puede puntuar cada mensaje entrante entre comprador y vendedor y marcar como sospechosos aquellos con alta probabilidad de fraude, integrándose en un pipeline de pre-moderación antes de la revisión humana.
- Filtrado en tiempo real de chats de compraventa: al ser un encoder ligero, permite inferencia de baja latencia en el flujo de mensajería, descartando automáticamente mensajes con patrones de estafa (pagos fuera de plataforma, enlaces sospechosos, suplantación).
- Priorización de colas de revisión: los mensajes con puntuación intermedia pueden enrutarse a revisores humanos, reduciendo la carga operativa del equipo de confianza y seguridad.
- Detección de intentos de phishing en notificaciones: aplicable a mensajes que simulan comunicaciones oficiales de la plataforma y solicitan credenciales o pagos.
- Señal auxiliar en sistemas antifraude: la puntuación del clasificador puede combinarse con reglas heurísticas y modelos de comportamiento de usuario para mejorar la detección global.
- Análisis retrospectivo de incidentes: clasificación masiva de históricos de conversaciones para identificar patrones de fraude y generar datasets etiquetados para reentrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; para un encoder de la familia DistilRoBERTa en fp32 se sitúa habitualmente en el rango de 0,5-1 GB, y menos en fp16 o int8, pero estos valores no están confirmados en la ficha.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU para cargas moderadas, aunque no hay datos oficiales.
- Cabe en consumer GPU: previsiblemente sí, dado el tamaño reducido de la arquitectura base, sin confirmación oficial.
- Opciones de despliegue: transformers (pipeline `text-classification`), text-embeddings-inference, endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf-intelligence-index/marketplace-fraud-classifier | No disponible (base DistilRoBERTa) | No disponible | Clasificacion de fraude en mensajes | Apache 2.0 | Hugging Face |
| distilbert/distilroberta-base | ~82 M | 512 tokens (tipico de la familia) | Modelo base (MLM) | Apache 2.0 | Hugging Face |
| Modelos de moderacion genericos (p. ej. clasificadores de toxicidad) | Variable | Variable | Clasificacion de contenido | Variable | Hugging Face |

La comparativa con alternativas específicas de detección de fraude en marketplaces no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación, por lo que se desconoce su precisión, recall y comportamiento ante falsos positivos y falsos negativos.
- El dataset de entrenamiento (`marketplace-messages`) no está descrito en detalle; posibles sesgos de dominio, idioma o tipo de fraude no pueden evaluarse.
- El tag de idioma es `en`; el rendimiento en castellano u otros idiomas no está garantizado.
- La licencia Apache 2.0 figura en los tags, pero el campo de licencia de la ficha indica "no disponible"; conviene verificar antes de uso comercial en producción.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en mensajes ambiguos o con sarcasmo, ironía o jerga.
- No se especifica el número de clases ni el umbral recomendado de decisión, lo que dificulta su integración directa sin calibración previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hf-intelligence-index/marketplace-fraud-classifier
- Dataset referenciado: https://huggingface.co/datasets/hf-intelligence-index/marketplace-messages
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
