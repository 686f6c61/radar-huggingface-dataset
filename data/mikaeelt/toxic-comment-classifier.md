# MikaeelT/toxic-comment-classifier

## Resumen

El toxic comment classifier es un modelo de clasificación de texto multi-etiqueta desarrollado por MikaeelT, pensado para detectar toxicidad en comentarios en inglés. Está construido sobre una base DistilBERT y clasifica cada entrada en seis categorías independientes: toxic, severe_toxic, obscene, threat, insult e identity_hate. Es, por tanto, una herramienta de moderación de contenido y filtrado de comentarios, no un modelo generativo.

El modelo cuenta con 66.958.086 parámetros y se distribuye en formato ONNX y safetensors, con soporte explícito para transformers.js, lo que permite ejecutarlo directamente en el navegador o en entornos JavaScript sin backend Python. El repositorio ocupa 1,2 GB y tiene una licencia MIT, lo que facilita su integración tanto en proyectos comerciales como de investigación.

Su relevancia práctica radica en la combinación de un tamaño contenido (apto para inferencia en CPU y en el navegador) con un rendimiento declarado de Macro-F1 0,6093 y ROC-AUC medio de 0,9848 en el conjunto de test. La información pública disponible es escasa: la model card es mínima y no detalla la composición del dataset ni el proceso de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado), cabeza de clasificación multi-etiqueta |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; típico de DistilBERT: 512 tokens) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (compatible con transformers.js) |

## Arquitectura y entrenamiento

La arquitectura es DistilBERT, una versión destilada de BERT con aproximadamente la mitad de parámetros que BERT-base, sobre la que se añade una cabeza de clasificación multi-etiqueta con seis salidas independientes (una por categoría de toxicidad). Al ser multi-etiqueta, cada salida se activa de forma independiente, de modo que un mismo comentario puede ser simultáneamente obsceno e insultante, por ejemplo.

No se dispone de información pública sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de las clases ni si se aplicaron técnicas de ajuste fino adicionales como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia destilación de DistilBERT y la exportación a ONNX para inferencia en JavaScript.

## Capacidades

- Clasificación de texto multi-etiqueta en seis categorías: toxic, severe_toxic, obscene, threat, insult e identity_hate.
- Detección simultánea de múltiples tipos de toxicidad en un mismo comentario.
- Inferencia en navegador y en entornos JavaScript mediante transformers.js y ONNX.
- Funcionamiento en CPU sin necesidad de GPU, dado el tamaño reducido del modelo.
- Soporte de texto en inglés exclusivamente.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo clasifica cada comentario entrante en las seis categorías y permite aplicar reglas automáticas (ocultar, revisar o bloquear) según la etiqueta activada y su probabilidad.
- Filtrado en tiempo real en el navegador: gracias a la exportación ONNX y transformers.js, puede ejecutarse del lado del cliente para advertir al usuario antes de publicar un comentario tóxico, sin enviar el texto a un servidor.
- Pre-moderación en plataformas de contenido generado por usuarios: se usa como primera capa de filtrado que reduce la carga de revisión humana, derivando solo los casos dudosos a moderadores.
- Análisis de toxicidad en conjuntos de datos históricos: permite etiquetar grandes volúmenes de comentarios ya almacenados para estudios de evolución de la toxicidad o auditorías de comunidad.
- Integración en pipelines de CI/CD de documentación o issues: puede clasificar automáticamente comentarios en repositorios y sistemas de tickets para alertar sobre amenazas o insultos.
- Filtrado de reseñas y feedback de producto: clasifica reseñas de usuarios para separar el feedback legítimo del contenido abusivo antes de que llegue a los equipos de soporte.
- Enmascarado o cuarentena de contenido en aplicaciones de chat: combinado con reglas de negocio, permite retener mensajes con alta probabilidad de amenaza o identidad odiosa.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Macro-F1 (test) | 0,6093 |
| ROC-AUC medio (test) | 0,9848 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (66,9 M de parámetros); en la práctica puede ejecutarse en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente si se desea acelerar el procesamiento por lotes.
- Cabe holgadamente en cualquier GPU consumer e incluso en dispositivos móviles mediante ONNX/transformers.js.
- Opciones de despliegue: transformers.js (navegador y Node.js), ONNX Runtime, y cualquier runtime compatible con safetensors (PyTorch, Hugging Face Transformers). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en CPU para entradas cortas, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikaeelT/toxic-comment-classifier | 66,9 M | no disponible | Multi-etiqueta (6 categorías) sobre DistilBERT | MIT | Hugging Face, ONNX, transformers.js |
| Jigsaw toxic comment models (referencia de la tarea) | variable | no disponible | Multi-etiqueta sobre BERT/RoBERTa | variable | Hugging Face |
| DistilBERT-base-uncased | 66,9 M | 512 tokens | Clasificación general (base) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado ni documentado.
- El Macro-F1 de 0,6093 indica un rendimiento moderado: las categorías minoritarias (threat, identity_hate, severe_toxic) probablemente tienen peor recall que toxic u obscene, aunque no se publican métricas por clase.
- Riesgo de falsos positivos y falsos negativos en lenguaje irónico, sarcástico o contextual; la clasificación de toxicidad es sensible al contexto y este modelo no lo modela más allá de la ventana de DistilBERT.
- No se documenta el dataset de entrenamiento, por lo que no se pueden evaluar sesgos demográficos ni de dominio.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos del de entrenamiento.
- No es un modelo generativo: no debe usarse para generar respuestas ni para tareas distintas de la clasificación.
- La model card es mínima; no hay información sobre versiones, limitaciones conocidas ni evaluación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MikaeelT/toxic-comment-classifier
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Documentación de DistilBERT: https://huggingface.co/docs/transformers/model_doc/distilbert
