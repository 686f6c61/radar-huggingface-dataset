# manuelgscom/esanon-mmbert-small

## Resumen

`esanon-mmbert-small` es un modelo de clasificación de tokens (token classification) especializado en la detección de datos personales (PII) en textos en castellano. Lo desarrolla el usuario `manuelgscom` y forma parte de la colección esanon, un conjunto de siete modelos orientados a la anonimización y el cumplimiento del RGPD. El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT multilingüe, y se ha afinado con ajuste completo para una única tarea: localizar y etiquetar 18 tipos distintos de datos personales, entre ellos nombres, DNI, NIE, CIF, IBAN, teléfonos y direcciones.

Con 140.655.781 parámetros y un tamaño de repositorio de 0,6 GB, es el más pequeño de la colección y el más rápido en CPU (88 ms por texto en 28 hilos de un AMD EPYC 7B13). Su relevancia práctica radica en que permite eliminar o enmascarar información sensible antes de almacenar un texto, compartirlo o enviarlo a un LLM en la nube, con un coste computacional muy bajo y sin necesidad de GPU.

La licencia Apache 2.0 y la disponibilidad en Hugging Face en formatos estándar de `transformers` (safetensors) facilitan su integración en pipelines de producción. No es un modelo generativo: devuelve etiquetas y posiciones de carácter, lo que simplifica el postprocesado y reduce el riesgo de alucinación en la detección.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-small` |
| Parámetros totales | 140.655.781 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, en concreto el checkpoint `jhu-clsp/mmBERT-small` de 140M de parámetros, afinado con ajuste completo (full fine-tuning) para clasificación de tokens. No emplea arquitectura MoE ni mecanismos de atención lineal específicos documentados en la información disponible; se apoya en la arquitectura ModernBERT del modelo base, que incorpora atención con ventanas locales y globales y mejoras de eficiencia propias de esta familia.

El entrenamiento se realizó sobre datos sintéticos y textos en castellano de España y América, con un total de 18 tipos de entidades PII. No se documenta el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo discriminativo de este tipo). La evaluación se realizó sobre `esanon-bench`, un banco de pruebas con tres partes: la parte A (sintética), la parte B (textos escritos por otro LLM distinto al de los datos de entrenamiento) y la parte C (basada en MEDDOCAN, corpus clínico en español).

## Capacidades

- Detección y localización de 18 tipos de datos personales en textos en castellano: nombres de persona, DNI, NIE, CIF, IBAN, números de teléfono, direcciones y doce tipos más.
- Salida a nivel de token con posiciones de carácter, lo que permite enmascarar o eliminar exactamente los fragmentos detectados.
- Clasificación de tokens (token-classification) mediante el pipeline estándar de `transformers`.
- Soporte de textos en español de España y América, con capacidad secundaria en inglés según los idiomas declarados.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente; es un modelo puramente discriminativo.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Anonimización previa a almacenamiento: el modelo etiqueta cada fragmento sensible con su posición, de modo que un script puede sustituir DNI, IBAN o nombres por marcadores antes de guardar el texto en una base de datos, reduciendo la exposición de datos personales.
- Filtrado previo al envío a un LLM en la nube: antes de enviar un prompt a una API externa, se pasa el texto por el modelo y se eliminan los datos personales detectados, lo que ayuda a cumplir con el RGPD en flujos de trabajo con modelos externos.
- Cumplimiento normativo y auditoría de documentos: procesar lotes de documentos para localizar datos personales no declarados y generar informes de exposición, aprovechando la salida estructurada por token.
- Procesamiento de alto volumen sin GPU: con 88 ms por texto en CPU y 28 ms en GPU (RTX 5070), el modelo es adecuado para pipelines batch donde no hay acelerador disponible o el volumen es elevado.
- Redacción de informes clínicos: la parte C de la evaluación (MEDDOCAN) indica que el modelo se ha probado en textos clínicos en español, por lo que puede usarse para enmascarar identificadores de pacientes antes de compartir historiales.
- Integración en pipelines de CI/CD o servicios de mensajería: al ser un modelo de 140M parámetros y 0,6 GB, puede desplegarse como microservicio ligero que intercepte y limpie textos entrantes o salientes.
- Preprocesado para datasets de entrenamiento: eliminar PII de corpus antes de publicarlos o usarlos para entrenar otros modelos, con un coste mínimo de cómputo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Métrica | Valor |
|---|---|---|
| esanon-bench (parte A, sintética) | Strict F1, textos en español, 18 tipos | 0,9846 |
| esanon-bench (parte B, escrita por otro LLM) | Strict F1, textos en español, 18 tipos | 0,9743 |
| esanon-bench (parte C, MEDDOCAN) | Strict F1, textos en español, 18 tipos | 0,8994 |

Según la model card, el modelo no produce falsas alarmas en 307 textos sin datos personales. En la parte B, el mejor detector dedicado medido (GLiNER2-PII) obtiene 0,746 y un Qwen3.5-9B sin ajuste fino con un prompt largo obtiene 0,898, frente al 0,974 de este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 140M parámetros en fp32 ocupa aproximadamente 0,56 GB de pesos, y en fp16 alrededor de 0,28 GB, más el overhead de activaciones.
- GPU recomendadas: el autor reporta 28 ms por texto en una RTX 5070; cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: sí, con holgura, incluso en GPUs de gama baja o integradas.
- Opciones de despliegue: pipeline de `transformers` (token-classification) y servidores compatibles con la librería; no se documentan despliegues específicos con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: 28 ms por texto en GPU (RTX 5070) y 88 ms por texto en CPU (28 hilos de AMD EPYC 7B13), según el autor.

## Comparativa con modelos similares

Comparativa con los otros modelos de la colección esanon y con el mejor baseline medido por el autor (datos de la model card):

| Modelo | Tipo | F1 parte A | F1 parte B | F1 parte C | Tiempo/texto (GPU) | Tiempo/texto (CPU) |
|---|---|---|---|---|---|---|
| esanon-qwen3.5-4b | generativo | 0,999 | 0,998 | 0,940 | 656 ms | no medido |
| esanon-qwen3.5-2b | generativo | 0,997 | 0,996 | 0,928 | 329 ms | no medido |
| esanon-gemma-4-e2b | generativo | 0,998 | 0,995 | 0,930 | 458 ms | no medido |
| esanon-mmbert-base | clasificador | 0,986 | 0,984 | 0,914 | 26 ms | 149 ms |
| esanon-mrbert-es | clasificador | 0,991 | 0,981 | 0,925 | 25 ms | 131 ms |
| esanon-mmbert-small (este modelo) | clasificador | 0,985 | 0,974 | 0,899 | 28 ms | 88 ms |
| esanon-qwen3.5-0.8b | generativo | 0,965 | 0,954 | 0,898 | 239 ms | 1.575 ms |
| Qwen3.5-9B sin ajuste (mejor baseline) | generativo | 0,876 | 0,898 | 0,888 | 939 ms | no medido |

Todos los modelos esanon comparten licencia Apache 2.0. Este modelo es el más pequeño de la colección y el más rápido en CPU, a costa de un F1 ligeramente inferior al de los clasificadores más grandes en las partes B y C.

## Limitaciones y advertencias

- Es un modelo puramente discriminativo: no genera texto ni explica sus decisiones; devuelve etiquetas y posiciones.
- El rendimiento cae en la parte C (MEDDOCAN, textos clínicos) hasta 0,899, frente a 0,985 y 0,974 en las partes A y B, lo que indica mayor dificultad en dominios clínicos reales.
- Los resultados de los benchmarks son declarados por el autor y figuran como no verificados en el model-index.
- No se documentan sesgos específicos, pero al estar entrenado con datos sintéticos en castellano de España y América, su cobertura de variantes dialectales y de otros idiomas (inglés) es limitada.
- Riesgo de alucinación bajo en la tarea de detección, pero pueden existir falsos negativos en formatos de PII poco representados en el entrenamiento; la model card solo reporta ausencia de falsas alarmas en 307 textos sin datos personales.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- No se documenta la longitud máxima de contexto soportada, por lo que en textos muy largos habrá que trocear y gestionar los límites del tokenizador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-mmbert-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Colección esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- Demo (vídeo): https://huggingface.co/manuelgscom/esanon-mmbert-small/resolve/main/assets/demo.mp4
