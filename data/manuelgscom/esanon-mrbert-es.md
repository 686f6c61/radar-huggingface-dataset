# manuelgscom/esanon-mrbert-es

## Resumen

`esanon-mrbert-es` es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales (PII) en textos en castellano. Lo desarrolla el usuario `manuelgscom` como parte de la colección esanon, un conjunto de siete modelos (tres clasificadores y cuatro generativos) entrenados sobre los mismos datos y evaluados con el mismo banco de pruebas, `esanon-bench`. El modelo parte de `BSC-LT/MrBERT-es`, un encoder BERT en castellano del Barcelona Supercomputing Center, y se ha afinado con ajuste completo para una única tarea: localizar y etiquetar 18 tipos de datos personales.

Su relevancia práctica es directa: permite anonimizar o redactar información sensible (nombres, DNI, NIE, CIF, IBAN, teléfonos, direcciones, etc.) antes de almacenar un texto, compartirlo o enviarlo a un modelo en la nube, lo que encaja con requisitos de cumplimiento del RGPD. Con 150 millones de parámetros y 601 MB de pesos en safetensors, es un modelo pequeño y rápido: 25 ms por texto en GPU y 131 ms en CPU, con un F1 estricto de 0,991 en la parte A, 0,981 en la parte B y 0,925 en la parte C de su banco de evaluación. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo BERT (ModernBERT/BERT encoder, base `BSC-LT/MrBERT-es`) |
| Parametros totales | 150.272.293 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |
| Pipeline | token-classification |
| Tamano del repositorio | 0,6 GB |
| Modelo base | BSC-LT/MrBERT-es (finetune) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia BERT, derivado de `BSC-LT/MrBERT-es` mediante ajuste completo (full fine-tuning) para clasificación de tokens. La tarea consiste en etiquetar cada token del texto con una de las 18 categorías de datos personales definidas por el autor (entre ellas PERSONA, DNI, NIE, CIF, IBAN, teléfono y dirección). No se trata de un modelo generativo: no produce texto, sino etiquetas por token que permiten localizar y redactar las entidades detectadas.

El entrenamiento se realizó sobre los datos del proyecto esanon, comunes a los siete modelos de la colección, y la evaluación se hizo con `esanon-bench`, un conjunto dividido en tres partes: la parte A (sintética), la parte B (textos escritos por otro LLM distinto al que generó los datos de entrenamiento) y la parte C (MEDDOCAN, corpus clínico en castellano). No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un encoder de clasificación). Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección de datos personales (PII) en textos en castellano con 18 tipos de entidad, incluyendo nombres de persona, DNI, NIE, CIF, IBAN, teléfonos y direcciones.
- Clasificación a nivel de token con devolución de posiciones (offsets), lo que permite redactar o sustituir las entidades detectadas en el texto original.
- Evaluación de falsas alarmas: según la model card, no produce ninguna falsa alarma en 307 textos sin datos personales.
- Capacidad multilingüe limitada: etiquetado para es y en, aunque el entrenamiento y la evaluación se centran en castellano de España y América.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de agente: es un clasificador, no un modelo generativo.
- No soporta visión, audio ni generación de texto.

## Casos de uso

- Anonimización previa al almacenamiento: el modelo etiqueta cada token del texto y permite sustituir nombres, DNI, IBAN y direcciones por marcadores antes de guardar registros en bases de datos o logs, cumpliendo requisitos del RGPD.
- Redacción de documentos antes de enviarlos a un LLM en la nube: se ejecuta el detector localmente (25 ms en GPU, 131 ms en CPU) y se eliminan las entidades sensibles antes de construir el prompt, evitando fugas de datos personales a terceros.
- Atención al cliente y transcripciones: procesar conversaciones multi-turno y transcripciones para eliminar datos personales de clientes antes de almacenarlas o analizarlas con fines de calidad.
- Procesamiento de documentos clínicos: la parte C del banco de evaluación usa MEDDOCAN, un corpus clínico en castellano, por lo que el modelo es adecuado para redactar informes médicos o historiales antes de compartirlos con investigadores.
- Cumplimiento normativo y auditoría: integrar el modelo en pipelines de revisión para detectar si un documento contiene datos personales no declarados y generar informes de exposición.
- Enmascarado en pipelines de datos para entrenamiento: aplicar el detector sobre corpus de texto antes de usarlos para entrenar otros modelos, reduciendo el riesgo de memorizar PII.
- Procesamiento en tiempo real en entornos con recursos limitados: al ser un modelo de 150M de parámetros y 601 MB, puede ejecutarse en CPU (131 ms por texto) en servicios donde no hay GPU disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| esanon-bench parte A (sintetica) | Strict F1, textos en castellano, 18 tipos | 0,9911 |
| esanon-bench parte B (escrita por otro LLM) | Strict F1, textos en castellano, 18 tipos | 0,9814 |
| esanon-bench parte C (MEDDOCAN) | Strict F1, textos en castellano, 18 tipos | 0,9246 |

Comparativa declarada por el autor frente a otros sistemas en la parte B (550 textos escritos por un LLM distinto al de entrenamiento):

| Modelo | F1 parte A | F1 parte B | F1 parte C | Tiempo por texto (GPU) | Tiempo por texto (CPU) |
|---|---:|---:|---:|---:|---:|
| esanon-qwen3.5-4b | 0,999 | 0,998 | 0,940 | 656 ms | — |
| esanon-qwen3.5-2b | 0,997 | 0,996 | 0,928 | 329 ms | — |
| esanon-gemma-4-e2b | 0,998 | 0,995 | 0,930 | 458 ms | — |
| esanon-mmbert-base | 0,986 | 0,984 | 0,914 | 26 ms | 149 ms |
| esanon-mrbert-es (este modelo) | 0,991 | 0,981 | 0,925 | 25 ms | 131 ms |
| esanon-mmbert-small | 0,985 | 0,974 | 0,899 | 28 ms | 88 ms |
| esanon-qwen3.5-0.8b | 0,965 | 0,954 | 0,898 | 239 ms | 1.575 ms |
| Mejor baseline sin fine-tuning (Qwen3.5-9B) | 0,876 | 0,898 | 0,888 | 939 ms | — |

Según la model card, GLiNER2-PII obtiene 0,746 en la parte B. Los tiempos se midieron en una RTX 5070 y, para CPU, en 28 hilos de un AMD EPYC 7B13. Todas las cifras son datos declarados por el autor y no verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 150M de parámetros y pesa 601 MB en safetensors; en precisión completa (fp32) ocuparía aproximadamente 600 MB de pesos más activaciones, y en fp16/bf16 alrededor de 300 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el autor midió 25 ms por texto en una RTX 5070. GPUs como RTX 3060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (y también en CPU).
- Opciones de despliegue: transformers (librería declarada), y por ser un modelo compatible con endpoints (`endpoints_compatible`), puede servirse con TGI o vLLM; también es convertible a ONNX para inferencia en CPU. No se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: 25 ms por texto en GPU (RTX 5070) y 131 ms por texto en CPU (28 hilos de AMD EPYC 7B13). El throughput exacto no está documentado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | F1 parte B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-mrbert-es | Clasificador (encoder) | 150M | 0,981 | Apache 2.0 | Hugging Face |
| esanon-mmbert-base | Clasificador (encoder) | No disponible | 0,984 | Apache 2.0 | Hugging Face |
| esanon-mmbert-small | Clasificador (encoder) | No disponible | 0,974 | Apache 2.0 | Hugging Face |
| esanon-qwen3.5-2b | Generativo | No disponible | 0,996 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B sin fine-tuning | Generativo | 9B (aprox.) | 0,898 | No disponible | No disponible |
| GLiNER2-PII | Detector dedicado | No disponible | 0,746 | No disponible | No disponible |

Dentro de la colección esanon, `esanon-mrbert-es` es el clasificador más preciso en las partes A y C y el más rápido en GPU (25 ms por texto), mientras que los modelos generativos (qwen3.5-4b, qwen3.5-2b, gemma-4-e2b) obtienen mejor F1 en la parte B a costa de una latencia entre 10 y 25 veces mayor. Frente a baselines sin fine-tuning, la mejora en la parte B es sustancial (0,981 frente a 0,898 del Qwen3.5-9B y 0,746 de GLiNER2-PII). Los datos de parámetros de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al tratarse de un modelo entrenado con datos sintéticos y de un LLM, puede heredar los sesgos de esas fuentes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la etiquetación; el autor declara cero falsas alarmas en 307 textos sin datos personales, pero no se detalla la tasa de falsos negativos.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el modelo está orientado a castellano de España y América, con soporte declarado de inglés pero sin evaluación reportada en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: los resultados de benchmarks son declarados por el autor y no verificados de forma independiente; el modelo tiene 39 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa. Al ser un clasificador de tokens, requiere post-procesado para convertir las etiquetas en texto redactado y no genera explicaciones. No se documenta el rendimiento en dominios distintos a los del banco de evaluación (sintético, LLM y clínico).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mrbert-es
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Dataset de evaluacion esanon-bench: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Modelo esanon-qwen3.5-4b: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Modelo esanon-qwen3.5-2b: https://huggingface.co/manuelgscom/esanon-qwen3.5-2b
- Modelo esanon-gemma-4-e2b: https://huggingface.co/manuelgscom/esanon-gemma-4-e2b
- Modelo esanon-mmbert-base: https://huggingface.co/manuelgscom/esanon-mmbert-base
- Modelo esanon-mmbert-small: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Modelo esanon-qwen3.5-0.8b: https://huggingface.co/manuelgscom/esanon-qwen3.5-0.8b
- Demo en video: https://huggingface.co/manuelgscom/esanon-mrbert-es/resolve/main/assets/demo.mp4
