# LiaaaEle/my-sentiment-classifier

## Resumen

`LiaaaEle/my-sentiment-classifier` es un modelo de clasificación de texto basado en DistilBERT, ajustado para análisis de sentimiento binario (POSITIVE / NEGATIVE). Lo publica el usuario LiaaaEle como ejercicio de despliegue, según indica la propia model card, y se distribuye con licencia Apache 2.0 en formato safetensors.

El modelo ocupa 66.955.010 parámetros según los metadatos del Hub y un repositorio de 0,3 GB. Al estar construido sobre DistilBERT, se trata de un transformer encoder destilado, pensado para inferencia rápida y ligera en tareas de clasificación, no para generación de texto. Su relevancia es práctica: es un ejemplo funcional y mínimo de un pipeline de clasificación de sentimiento desplegable con `transformers`, útil como base para prototipos o como referencia de cómo empaquetar un modelo fine-tuned.

No hay información pública sobre el dataset de ajuste, el proceso de entrenamiento ni evaluaciones de rendimiento más allá del ejemplo de uso incluido en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT admite hasta 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en DistilBERT, una versión destilada de BERT que reduce el número de capas y parámetros respecto al original manteniendo gran parte de la capacidad representacional. La arquitectura es un transformer encoder bidireccional, adecuado para tareas de comprensión y clasificación, no para generación autoregresiva.

La model card indica que se trata de un modelo fine-tuned para clasificación binaria de sentimiento, republicado como ejercicio de despliegue. No se especifica el dataset utilizado, el número de tokens de entrenamiento, si hubo destilación adicional, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables habitualmente a clasificación). Tampoco se documenta ninguna innovación técnica adicional.

## Capacidades

- Clasificación binaria de sentimiento: devuelve una etiqueta POSITIVE o NEGATIVE con una puntuación de confianza.
- Integración directa con el pipeline `text-classification` de Hugging Face `transformers`.
- Inferencia ligera y rápida gracias al tamaño reducido de DistilBERT.
- No soporta generación de texto, razonamiento multi-paso, tool calling ni function calling.
- No dispone de modo thinking, visión, audio ni capacidades de agente.
- Capacidades multilingües: no documentadas; los idiomas soportados figuran como no disponibles.

## Casos de uso

- Análisis de opiniones en reseñas de productos: el modelo clasifica cada reseña como positiva o negativa, permitiendo agregar métricas de satisfacción en un pipeline de procesamiento por lotes.
- Monitorización de redes sociales: se puede aplicar a publicaciones o comentarios para detectar tendencias de sentimiento en tiempo casi real, aprovechando la baja latencia de DistilBERT.
- Enrutamiento de tickets de soporte: clasificar el sentimiento del mensaje inicial del cliente para priorizar casos negativos hacia agentes humanos.
- Filtrado de comentarios en foros o comunidades: detectar automáticamente mensajes negativos para moderación o revisión humana.
- Análisis de encuestas abiertas: procesar respuestas de texto libre y convertir opiniones cualitativas en indicadores cuantitativos de sentimiento.
- Clasificación de feedback en formularios: integrar el modelo en un backend que etiquete automáticamente el feedback recibido y lo almacene en una base de datos para análisis posterior.
- Prototipado de pipelines de NLP: servir como ejemplo mínimo y reproducible de despliegue de un clasificador fine-tuned con `transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~67 millones de parámetros en fp32, el peso ocupa aproximadamente 268 MB; en fp16 unos 134 MB. La VRAM total necesaria es baja, por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también funciona en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (por ejemplo, GTX 1050, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: `transformers` (pipeline), y potencialmente ONNX Runtime o TorchScript si se exporta; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos).
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera inferencia en milisegundos en GPU y decenas de milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiaaaEle/my-sentiment-classifier | 66.955.010 | no disponible | Clasificación de sentimiento binaria | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 tokens | Clasificación de sentimiento binaria | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Base para fine-tuning | Apache 2.0 | Hugging Face |

El modelo es funcionalmente equivalente a otros clasificadores de sentimiento basados en DistilBERT, como `distilbert-base-uncased-finetuned-sst-2-english`, aunque no hay datos de rendimiento que permitan comparar su precisión. Frente a BERT base, tiene menos parámetros y menor coste de inferencia.

## Limitaciones y advertencias

- No hay información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Limitaciones de contexto e idioma no documentadas; los idiomas soportados figuran como no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre el origen de los datos de ajuste.
- Al ser un ejercicio de despliegue con 0 descargas y 1 like, no hay evidencia de validación en producción ni de mantenimiento.
- No se recomienda su uso en producción sin evaluar previamente su precisión en el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/LiaaaEle/my-sentiment-classifier
