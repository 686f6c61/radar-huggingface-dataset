# manuelgscom/esanon-qwen3.5-4b

## Resumen

`esanon-qwen3.5-4b` es un modelo de deteccion de datos personales (PII) en textos en castellano, desarrollado por el usuario de Hugging Face `manuelgscom` como parte de la coleccion `esanon`. Se trata de un ajuste fino con LoRA sobre el modelo base `Qwen/Qwen3.5-4B`, especializado en localizar y delimitar 18 tipos de datos personales (nombres, DNI, NIE, CIF, IBAN, telefonos, direcciones, entre otros) en textos en espanol de Espana y America. El modelo devuelve las posiciones de cada entidad para que puedan eliminarse o anonimizarse antes de almacenar, compartir o enviar el texto a un LLM en la nube.

El modelo resuelve un problema regulatorio y de privacidad concreto: la necesidad de detectar PII de forma fiable antes de procesar textos con modelos externos, en el marco del RGPD. Es relevante porque combina un modelo generativo de 4B parametros con un rendimiento muy alto en la tarea especifica (F1 estricto de 0,999 en la parte A, 0,998 en la parte B y 0,940 en la parte C del benchmark `esanon-bench`), superando claramente a detectores dedicados como GLiNER2-PII (0,746 en la parte B) y a un Qwen3.5-9B sin ajuste fino con prompt largo (0,898).

El modelo se distribuye con licencia Apache 2.0, en formatos PEFT (adaptador LoRA sobre safetensors) y GGUF para su uso con llama.cpp, con soporte para espanol e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer generativo (Qwen3.5-4B) con adaptador LoRA (PEFT) |
| Parametros totales | 4B (modelo base Qwen/Qwen3.5-4B); tamano del repo 2,9 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); cuantizaciones concretas no disponibles |
| Idiomas soportados | es, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, un transformer generativo de 4.000 millones de parametros, y se ajusta mediante LoRA (Low-Rank Adaptation) para una unica tarea: la deteccion y localizacion de datos personales en texto en castellano. El adaptador resultante se publica en formato PEFT sobre safetensors, y tambien se ofrece una version en GGUF para ejecucion con llama.cpp.

El entrenamiento se realizo sobre datos sinteticos y textos en espanol, segun se desprende de la evaluacion en `esanon-bench`, que incluye una parte A sintetica, una parte B escrita por otro LLM distinto al usado en el entrenamiento, y una parte C basada en MEDDOCAN (corpus de textos clinicos en espanol). No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo genera una lista JSON de valores detectados que el codigo posterior localiza en el texto, a diferencia de los clasificadores de la misma coleccion que etiquetan token a token.

## Capacidades

- Deteccion de datos personales en textos en castellano de Espana y America: hasta 18 tipos de entidades, incluyendo nombres, DNI, NIE, CIF, IBAN, telefonos y direcciones.
- Localizacion de entidades: devuelve las posiciones (offsets) de cada dato detectado para permitir su eliminacion o anonimizacion.
- Generacion de texto y salida estructurada en JSON con la lista de valores detectados.
- Soporte multilingue limitado a espanol e ingles (la tarea esta orientada al espanol).
- Integracion con llama.cpp mediante el formato GGUF.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modos de razonamiento extendido.

## Casos de uso

- Anonimizacion previa a envio a LLMs en la nube: el modelo detecta y localiza PII en el texto del usuario antes de enviarlo a una API externa, permitiendo sustituir o eliminar los datos sensibles y cumplir con el RGPD.
- Cumplimiento normativo en atencion al cliente: en conversaciones multi-turno con clientes, el modelo identifica DNI, IBAN o telefonos en los mensajes para redactarlos antes de almacenarlos en bases de datos o registros de auditoria.
- Procesamiento de documentos clinicos: la parte C del benchmark se basa en MEDDOCAN, por lo que el modelo es adecuado para detectar datos identificativos en historiales o informes medicos en espanol antes de compartirlos con terceros.
- Limpieza de datasets para entrenamiento: antes de publicar o reutilizar corpus en espanol, el modelo permite localizar y eliminar datos personales de forma automatizada.
- Redaccion de documentos legales o administrativos: deteccion de CIF, NIE y direcciones en contratos o expedientes para su anonimizacion previa a la revision por parte de terceros.
- Integracion en pipelines de preprocesamiento con llama.cpp: al disponer de GGUF, el modelo puede desplegarse en entornos locales o en servidores sin GPU para anonimizar textos en lote antes de su analisis.
- Filtrado de PII en sistemas de ticketing o soporte: identificacion de datos sensibles en incidencias antes de su escalado a equipos externos o de su inclusion en informes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el benchmark `esanon-bench` (F1 estricto, textos en espanol, 18 tipos de entidades; no verificados):

| Parte del benchmark | F1 estricto |
|---|---|
| Parte A (sintetica) | 0,9989 |
| Parte B (escrita por otro LLM) | 0,9976 |
| Parte C (MEDDOCAN) | 0,9396 |

Ademas, el autor indica que el modelo no produce ninguna falsa alarma en 307 textos sin datos personales, y que el tiempo por texto es de 656 ms en GPU (RTX 5070).

Comparativa con otros sistemas medida por el autor en la parte B:

| Sistema | F1 parte B |
|---|---|
| esanon-qwen3.5-4b | 0,998 |
| esanon-qwen3.5-2b | 0,996 |
| esanon-gemma-4-e2b | 0,995 |
| esanon-mmbert-base | 0,984 |
| esanon-mrbert-es | 0,981 |
| esanon-mmbert-small | 0,974 |
| esanon-qwen3.5-0.8b | 0,954 |
| Qwen3.5-9B sin ajuste fino (prompt largo) | 0,898 |
| GLiNER2-PII | 0,746 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 4B parametros y el repo ocupa 2,9 GB, por lo que en cuantizacion de 4 bits el peso ronda los 2-3 GB.
- GPU recomendadas: el autor reporta 656 ms por texto en una RTX 5070; no se especifican otras GPU.
- Cabe en GPU de consumo: si, segun el dato de la RTX 5070; no se detallan otros modelos de GPU de consumo.
- Opciones de despliegue: llama.cpp (version GGUF incluida en el repo); el adaptador PEFT puede cargarse con la libreria `peft` sobre el modelo base.
- Latencia y throughput: 656 ms por texto en GPU (RTX 5070) segun el autor; no se reportan datos de CPU para este modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | F1 parte B | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| esanon-qwen3.5-4b | Generativo (LoRA) | 4B | 0,998 | Apache 2.0 | Hugging Face (PEFT + GGUF) |
| esanon-qwen3.5-2b | Generativo (LoRA) | 2B | 0,996 | Apache 2.0 | Hugging Face |
| esanon-gemma-4-e2b | Generativo (LoRA) | no disponible | 0,995 | Apache 2.0 | Hugging Face |
| esanon-mrbert-es | Clasificador | no disponible | 0,981 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B sin ajuste fino | Generativo | 9B | 0,898 | no disponible | Hugging Face |
| GLiNER2-PII | Detector dedicado | no disponible | 0,746 | no disponible | no disponible |

El modelo destaca por ser el mas preciso de la coleccion `esanon` en las tres partes del examen, a costa de ser el mas lento (656 ms por texto frente a 25-28 ms de los clasificadores en GPU).

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La evaluacion se centra en textos en espanol; el rendimiento en otros idiomas o en variantes dialectales no esta documentado.
- Al ser un modelo generativo, existe riesgo de alucinacion en la lista de valores detectados; el autor indica que el codigo posterior localiza los valores en el texto, lo que mitiga parcialmente este riesgo.
- El rendimiento cae en la parte C (MEDDOCAN, textos clinicos) hasta 0,940, frente a 0,999 y 0,998 en las partes A y B.
- La longitud de contexto no esta documentada, lo que limita la planificacion de textos largos.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de entrenamiento (datos, tokens, RLHF/DPO).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe revisarse.
- El tiempo de inferencia (656 ms por texto en GPU) es notablemente superior al de los clasificadores de la misma coleccion, lo que puede ser relevante en escenarios de alto volumen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manuelgscom/esanon-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de evaluacion: https://huggingface.co/datasets/manuelgscom/esanon-bench
- Coleccion esanon: https://huggingface.co/collections/manuelgscom/esanon-6b23fa3f267da2721b362cda
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Demo (video): https://huggingface.co/manuelgscom/esanon-qwen3.5-4b/resolve/main/assets/demo.mp4
