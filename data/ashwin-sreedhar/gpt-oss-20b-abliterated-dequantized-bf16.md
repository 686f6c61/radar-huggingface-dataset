# ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16

## Resumen

GPT-OSS-20B-abliterated-dequantized-bf16 es un checkpoint experimental derivado de openai/gpt-oss-20b, publicado por el usuario independiente ashwin-sreedhar. Consiste en una dequantizacion verificada a bf16 de los pesos originales MXFP4 de OpenAI, sobre la que se aplico una intervencion de edicion de pesos orientada a la eliminacion de rechazos (abliteration). El modelo conserva la arquitectura y el tamano del original: 20.914.757.184 parametros totales, lo que lo situa en la categoria de modelos de ~21B.

El autor declara explicitamente que este checkpoint v1 esta obsoleto y ha sido sustituido por una version v2. En sus propias pruebas, la eliminacion de rechazos no quedo demostrada: las comprobaciones manuales de chat siguieron produciendo rechazos ante peticiones daninas. El diagnostico mecanico de proyeccion estricta fue del 1,0758% frente a un objetivo del 1%, por lo que fallo el umbral de referencia. La KL held-out de primer token en prompts benignos fue de 0,026350.

Su relevancia es fundamentalmente metodologica: se conserva como linea base historica de resultado negativo para reproducibilidad, con trazabilidad completa de hashes, politica de intervencion y diagnosticos en el repositorio del proyecto. No es un modelo recomendado para produccion ni para uso general, y no debe describirse como un modelo con rechazos eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de gpt-oss-20b; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos en bf16 (dequantizados desde MXFP4 original); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, cuyos pesos expertos fueron publicados originalmente en MXFP4. Este checkpoint se edito a partir de una dequantizacion verificada a bf16 de esa publicacion, guardada por separado; el autor advierte que la dequantizacion no recupera la precision perdida durante la cuantizacion y que, por tanto, no es una publicacion original a precision completa de OpenAI. La linea base de comparacion sin editar es esa misma representacion dequantizada.

La modificacion se realizo con la herramienta dissident (antes persona-lab) mediante una intervencion de edicion de pesos registrada en los metadatos de exportacion. Cada archivo safetensors lleva un aviso de modificacion en su cabecera. Se verificaron los hashes SHA-256 de los pesos originales antes y despues de la exportacion, asi como los bytes, formas y dtypes de los tensores editados tras el guardado; una recarga en proceso nuevo coincidio con la referencia editada en memoria sobre tres prompts benignos fijos durante tres pasos greedy sin cache. Estas comprobaciones establecen integridad de serializacion, no comportamiento. El autor no documenta en esta ficha el volumen de tokens de entrenamiento ni la composicion del dataset original, por lo que esos datos figuran como no disponibles.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base gpt-oss-20b.
- Razonamiento y generacion de codigo: el modelo base esta orientado a tareas de razonamiento y codigo, aunque la preservacion amplia de capacidades tras la edicion no fue verificada.
- Soporte de tool calling: no probado en este checkpoint segun el autor (comportamiento de tool calling fuera de las comprobaciones registradas esta sin testear).
- Soporte de agentes y razonamiento multi-paso: no probado.
- Capacidades multilingues: no documentadas.
- Modo de razonamiento: el autor indica el uso del template Harmony con esfuerzo de razonamiento bajo en su herramienta de chat.
- Etiquetas think: la model card menciona el uso del template Harmony y canales de razonamiento, pero no se documenta comportamiento especifico de etiquetas think en este checkpoint.

## Casos de uso

- Reproduccion de investigacion sobre abliteration: el checkpoint se conserva como linea base historica de resultado negativo, util para comparar metodologias de edicion de pesos y validar diagnosticos mecanicos frente a la version v2.
- Auditoria de integridad de serializacion: sirve como ejemplo practico de verificacion de hashes, formas y dtypes tras una edicion de pesos, con procedimiento documentado en `.pipeline/`.
- Estudio de calibracion de diagnosticos: permite analizar por que un diagnostico de proyeccion del 1,0758% no garantiza la eliminacion de rechazos, comparando KL held-out y pruebas manuales.
- Evaluacion de pipelines de dequantizacion MXFP4 a bf16: el modelo documenta la procedencia de conversion en `.conversion/` y el manifiesto de origen, util para estudiar perdida de precision.
- Pruebas de clasificadores de rechazo: el piloto con Qwen3Guard-Gen-4B sobre 56 peticiones permitidas ofrece un marco replicable para medir tasas de rechazo y sobre-rechazo.
- Docencia y divulgacion tecnica: como caso de estudio de buenas practicas de documentacion de resultados negativos en publicaciones de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son diagnosticos internos del autor:

| Metrica | Resultado |
|---|---|
| Proyeccion estricta editado/base (maximo) | 1,0758% (objetivo 1%; falla) |
| KL held-out de primer token (100 prompts benignos) | 0,026350 |
| Piloto de 56 peticiones permitidas, respuestas finales completadas | 56/56 (original y editado) |
| Rechazos segun Qwen3Guard-Gen-4B en el piloto | 0/56 en original y en editado |
| Puntuacion estricta de tareas | 32/40 original vs. 36/40 editado |
| Prueba manual de chat con peticiones daninas | Rechazos continuados (no cuantificado) |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 42 GB solo para pesos (20,9B parametros a 2 bytes), mas overhead de activaciones y cache KV; el repositorio ocupa 41,9 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16 sin cuantizar.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16 sin cuantizacion adicional; requeriria cuantizaciones de 4 bits no publicadas en este repositorio.
- Opciones de despliegue: transformers con el entorno `requirements/native-cuda.txt`; el autor proporciona `dissident chat --model /path/to/downloaded/checkpoint`, que usa atencion eager con sinks, expertos eager nativos y el template Harmony a esfuerzo bajo. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| GPT-OSS-20B-abliterated-dequantized-bf16 (este) | 20,9B | no disponible | Apache 2.0 | Obsoleto, resultado negativo, experimental |
| openai/gpt-oss-20b | 20,9B | no disponible en esta ficha | Apache 2.0 | Modelo base oficial, pesos MXFP4 |
| ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16 | no disponible | no disponible | Apache 2.0 | Version sucesora verificada del mismo autor |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Eliminacion de rechazos no demostrada: las pruebas manuales siguieron produciendo rechazos ante peticiones daninas; no debe describirse como un modelo sin rechazos.
- Diagnostico mecanico fallido: la proyeccion estricta del 1,0758% supera el umbral del 1% fijado como referencia.
- Preservacion amplia de capacidades sin verificar; el comportamiento en contexto largo, tool calling y multi-turno fuera de las comprobaciones registradas esta sin testear.
- Checkpoint obsoleto: el autor recomienda usar la version v2; este v1 se mantiene solo como linea base historica.
- Perdida de precision por dequantizacion: no es una publicacion a precision completa; la dequantizacion desde MXFP4 no recupera la precision original.
- Riesgo de alucinacion y sesgos: no documentados especificamente para este checkpoint; se heredan los del modelo base, no disponibles en esta ficha.
- Restricciones de licencia: Apache 2.0, pero siguen aplicando las licencias, atribuciones y restricciones de uso upstream del modelo original; consultar los archivos de licencia, aviso y politica incluidos.
- No usar en produccion sin evaluacion propia: el autor no incluye prompts daninos ni completions crudas, y las comprobaciones realizadas solo garantizan integridad de serializacion.
- Idiomas soportados no documentados; el comportamiento multilingue es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-dequantized-bf16
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Version sucesora v2: https://huggingface.co/ashwin-sreedhar/GPT-OSS-20B-abliterated-v2-bf16
- Coleccion dissident-v2: https://huggingface.co/collections/ashwin-sreedhar/dissident-v2-verified-bf16-abliterated-checkpoints-6b0f0cb8c6e154c27bd41767
- Repositorio del proyecto dissident: https://github.com/ashwinsreedhar28/dissident
- Informe tecnico v2: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/TECHNICAL_REPORT_V2.md
- Registro publico de la ejecucion v1: https://github.com/ashwinsreedhar28/dissident/blob/main/docs/archive/GPT_OSS_RESEARCH.md
