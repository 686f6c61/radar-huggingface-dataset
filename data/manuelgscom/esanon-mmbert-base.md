# manuelgscom/esanon-mmbert-base

## Resumen

esanon-mmbert-base es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales (PII) en textos en castellano de España y América. Lo desarrolla manuelgscom y se construye mediante ajuste completo (full fine-tuning) del modelo base jhu-clsp/mmBERT-base, un encoder de arquitectura ModernBERT. El modelo identifica y localiza hasta 18 tipos de datos personales, como nombres, DNI, NIE, CIF, IBAN, teléfonos y direcciones, devolviendo las posiciones exactas de cada entidad en el texto.

Su relevancia radica en que resuelve un problema práctico de cumplimiento normativo (RGPD): permite eliminar o anonimizar datos personales antes de almacenar un texto, compartirlo o enviarlo a un LLM en la nube. Con 307,5 millones de parámetros y un tamaño de repositorio de 1,3 GB, ofrece un equilibrio entre precisión (F1 estricto de 0,986 en la parte A de su benchmark) y velocidad (26 ms por texto en GPU, 149 ms en CPU), muy superior a los detectores generativos comparados. Forma parte de la colección esanon, compuesta por siete modelos con licencia Apache 2.0 entrenados sobre los mismos datos y evaluados con el mismo examen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), ajuste completo sobre jhu-clsp/mmBERT-base |
| Parametros totales | 307.558.693 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de arquitectura ModernBERT, la evolución de BERT que incorpora attention lineal, rotary positional embeddings y capas de normalización modernas para procesar secuencias largas con mayor eficiencia. Se parte de jhu-clsp/mmBERT-base y se aplica un ajuste completo (full fine-tuning) para la tarea de token classification, es decir, etiquetado de cada token del texto con una de las 18 categorías de datos personales o con la etiqueta de no-entidad. El resultado es un clasificador que devuelve los offsets exactos de cada entidad detectada.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo discriminativo de este tipo. La model card indica que los siete modelos de la colección esanon se entrenaron con los mismos datos y se midieron con el mismo examen (esanon-bench), lo que permite comparaciones homogéneas entre ellos. Los datos de evaluación incluyen una parte sintética (part A), una parte escrita por otro LLM distinto al que generó los datos de entrenamiento (part B) y una parte basada en el corpus médico MEDDOCAN (part C).

## Capacidades

- Detección y localización de datos personales en textos en castellano: hasta 18 tipos de entidades, incluyendo nombres de persona, DNI, NIE, CIF, IBAN, números de teléfono y direcciones.
- Token classification con devolución de offsets (posiciones de inicio y fin de cada entidad en el texto), lo que permite anonimizar o eliminar selectivamente cada dato.
- Procesamiento de textos en español de España y América, con soporte adicional declarado para inglés.
- Capacidad de distinguir entidades en contextos conversacionales reales, como se muestra en el ejemplo de la model card con un mensaje que contiene nombre, DNI e IBAN.
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un modelo discriminativo, no generativo.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Anonimización previa al envío a LLMs en la nube: el modelo detecta y localiza los datos personales en un prompt antes de reenviarlo a un servicio externo, permitiendo sustituirlos por marcadores y cumplir con el RGPD sin perder la estructura del texto.
- Cumplimiento normativo en pipelines de datos: integrado como paso previo al almacenamiento de logs, tickets de soporte o formularios, el modelo marca las posiciones de los datos personales para que un proceso posterior los redacte o cifre.
- Procesamiento de documentación médica: la parte C de su benchmark se basa en MEDDOCAN, un corpus de textos clínicos en español, lo que lo hace adecuado para anonimizar historiales o informes médicos antes de compartirlos con investigadores.
- Atención al cliente automatizada: los mensajes de usuarios suelen contener DNI, teléfonos o direcciones; el modelo los detecta en 26 ms en GPU, permitiendo anonimizar en tiempo real antes de registrar la conversación o pasarla a un agente generativo.
- Enriquecimiento y auditoría de bases de datos: el modelo permite escanear corpus existentes para localizar datos personales no inventariados y generar informes de exposición de PII, útil en auditorías de privacidad.
- Filtrado en pipelines de entrenamiento de modelos: antes de usar un corpus para entrenar o afinar un LLM, el modelo identifica y permite eliminar datos personales para reducir riesgos de memorización y filtración.
- Detección de datos en documentos contractuales o financieros: IBAN, CIF y DNI aparecen con frecuencia en contratos y facturas; el modelo los localiza con offsets para su redacción automática en flujos de gestión documental.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (F1 estricto sobre textos en español, 18 tipos de entidad):

| Dataset | Metrica | Valor |
|---|---|---|
| esanon-bench (part A, sintetico) | Strict F1 | 0,986 |
| esanon-bench (part B, escrito por otro LLM) | Strict F1 | 0,9837 |
| esanon-bench (part C, MEDDOCAN) | Strict F1 | 0,9135 |

La model card indica además que el modelo no produce ninguna falsa alarma en 307 textos sin datos personales, con un tiempo de 26 ms por texto en GPU (RTX 5070) y 149 ms en CPU (28 hilos de AMD EPYC 7B13). En la parte B, el mejor detector dedicado medido (GLiNER2-PII) obtiene 0,746 y un Qwen3.5-9B sin ajuste fino con prompt largo obtiene 0,898, frente al 0,984 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 307,5 millones de parámetros y pesa 1,2 GB en precisión completa; en fp16 se estima alrededor de 0,6-0,7 GB de pesos, más overhead de activaciones y batch, por lo que cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; el autor midió 26 ms por texto en una RTX 5070. GPUs de datacenter como A100 o H100 no son necesarias, pero permitirían mayor throughput con batches grandes.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (librería declarada), con endpoints compatibles según los tags del Hub. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: 26 ms por texto en GPU (RTX 5070) y 149 ms por texto en CPU (28 hilos de AMD EPYC 7B13), según mediciones del autor.

## Comparativa con modelos similares

Comparación con otros modelos de la misma colección esanon y con el mejor baseline medido, según los datos de la model card (F1 estricto en las tres partes del examen):

| Modelo | Tipo | F1 part A | F1 part B | F1 part C | Tiempo GPU | Licencia |
|---|---|---:|---:|---:|---:|---|
| esanon-qwen3.5-4b | generativo | 0,999 | 0,998 | 0,940 | 656 ms | Apache 2.0 |
| esanon-qwen3.5-2b | generativo | 0,997 | 0,996 | 0,928 | 329 ms | Apache 2.0 |
| esanon-gemma-4-e2b | generativo | 0,998 | 0,995 | 0,930 | 458 ms | Apache 2.0 |
| esanon-mmbert-base (este modelo) | clasificador | 0,986 | 0,984 | 0,914 | 26 ms | Apache 2.0 |
| esanon-mrbert-es | clasificador | 0,991 | 0,981 | 0,925 | 25 ms | Apache 2.0 |
| esanon-mmbert-small | clasificador | 0,985 | 0,974 | 0,899 | 28 ms | Apache 2.0 |
| esanon-qwen3.5-0.8b | generativo | 0,965 | 0,954 | 0,898 | 239 ms | Apache 2.0 |
| Qwen3.5-9B (sin ajuste) | generativo | 0,876 | 0,898 | 0,888 | 939 ms | no disponible |

El modelo se posiciona como el clasificador con mayor F1 en la parte B (0,984), con un tiempo por texto de 26 ms en GPU, frente a los 239-656 ms de los modelos generativos. Es el doble de grande que esanon-mmbert-small a cambio de aproximadamente un punto de F1.

## Limitaciones y advertencias

- Es un modelo discriminativo de token classification: no genera texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Los resultados de benchmarks son declarados por el autor y marcados como no verificados (verified: false) en el model-index; conviene validarlos en el dominio concreto de uso.
- La parte C del benchmark (MEDDOCAN) muestra un F1 de 0,914, notablemente inferior a las partes A y B (0,986 y 0,984), lo que sugiere mayor dificultad en textos clínicos reales.
- No se dispone de información sobre sesgos, composición del dataset de entrenamiento ni evaluación de robustez frente a variaciones dialectales dentro del español.
- La longitud máxima de contexto no está documentada en la información disponible, lo que limita saber si puede procesar documentos largos sin truncar.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el autor no documenta condiciones adicionales ni garantías sobre el cumplimiento normativo derivado del uso del modelo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de falsos positivos o negativos en la detección de entidades, que en un contexto de anonimización puede tener consecuencias de privacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mmbert-base
- Dataset de evaluación esanon-bench: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo base jhu-clsp/mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo esanon-qwen3.5-4b: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Modelo esanon-qwen3.5-2b: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Modelo esanon-gemma-4-e2b: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b
- Modelo esanon-mrbert-es: https://huggingface.co/manuelgscom/esanon-mrbert-es
- Modelo esanon-mmbert-small: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Modelo esanon-qwen3.5-0.8b: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Demo en video: https://huggingface.co/manuelgscom/esanon-mmbert-base/resolve/main/assets/demo.mp4
