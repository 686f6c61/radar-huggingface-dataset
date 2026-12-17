# Grimxlock/OMH-Delta-GGUF

## Resumen

OMH-Delta 20B es un modelo de generacion de texto de aproximadamente 20.900 millones de parametros (20.914.757.184 segun los metadatos del Hub), desarrollado por el usuario Grimxlock y publicado en dos repositorios: el modelo base `Grimxlock/OMH-Delta` y esta version cuantizada en GGUF, `Grimxlock/OMH-Delta-GGUF`. La model card lo etiqueta con la familia `gpt-oss` y lo describe como un fine-tune del modelo base con los pesos ajustados incluidos en cada archivo GGUF.

El repositorio ofrece tres builds independientes para llama.cpp (Q4_K_M, Q6_K y Q8_0), pensadas para descarga directa de un unico archivo y ejecucion local sin dependencias adicionales. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion conversacional mediante el pipeline `text-generation`.

Su relevancia practica es limitada por el momento: el repositorio tiene 0 descargas y 0 likes, no declara idiomas soportados y la informacion publicada no incluye datos de entrenamiento, arquitectura detallada ni resultados de benchmarks. La ficha se limita, por tanto, a lo verificable en los metadatos y la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (etiquetado como familia `gpt-oss`; no se especifica transformer, MoE u otra) |
| Parametros totales | 20.914.757.184 (~20,9 B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de la model card usa `-c 2048`, pero no se declara el maximo) |
| Tipos de cuantizacion | GGUF: Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |
| Modelo base | Grimxlock/OMH-Delta (BF16) |
| Tamano del repositorio | 60,3 GB |
| Herramienta de cuantizacion | llama-quantize b13358 |
| Pipeline | text-generation |
| Etiquetas | gguf, gpt-oss, endpoints_compatible, conversational |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. La unica referencia es la etiqueta `gpt-oss` de la model card y de los metadatos del Hub, que sugiere una base de la familia GPT-OSS, pero no se confirma el tipo de bloque (transformer denso, MoE, hibrido), ni el numero de capas, cabezas de atencion o dimension de embedding.

Tampoco se publican datos sobre el entrenamiento: no hay numero de tokens, composicion del dataset, ni referencia a tecnicas de alineacion como RLHF, DPO o SFT. La model card indica unicamente que los pesos del fine-tune estan incluidos en los archivos GGUF y que la cuantizacion se realizo directamente desde el GGUF BF16 fusionado de OMH-Delta con `llama-quantize` b13358. Como verificacion, el autor declara que cada archivo supero nueve comprobaciones independientes en llama.cpp b13358 sobre CPU (correccion, formato y manejo de secretos sinteticos), con manifiestos que enlazan a las ejecuciones de test; el propio autor advierte que estas pruebas no establecen garantias amplias de precision ni de privacidad.

## Capacidades

- Generacion de texto conversacional (`-cnv` en llama-cli) segun el ejemplo de uso de la model card.
- Compatibilidad con endpoints (`endpoints_compatible` en los metadatos del Hub).
- Ejecucion local en llama.cpp mediante archivos GGUF autocontenidos.
- Capacidad de razonamiento, codigo, matematicas, vision o audio: no disponible en la informacion publicada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modo de pensamiento o etiquetas think: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con la build Q4_K_M (15,81 GB) el modelo cabe en una GPU de 24 GB o en una CPU con suficiente RAM, permitiendo ejecutar generacion de texto sin conexion mediante `llama-cli -m OMH-Delta-20B-Q4_K_M.gguf -cnv -c 2048`.
- Prototipado de asistentes conversacionales en llama.cpp: el modo conversacional (`-cnv`) y la compatibilidad con endpoints facilitan montar una demo de chat local antes de decidir si el modelo encaja en un producto.
- Evaluacion comparativa de cuantizaciones: al ofrecer Q4_K_M, Q6_K y Q8_0 del mismo modelo base, permite medir el compromiso entre tamano en disco (15,81 GB frente a 22,19/22,26 GB) y calidad de salida en un entorno controlado.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 habilita uso comercial sin las restricciones habituales de licencias comunitarias, siempre que se respeten las obligaciones de atribucion.
- Integracion en pipelines de generacion de texto con servidores compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere que puede servirse detras de una API HTTP, aunque no se documenta el servidor concreto.
- Pruebas de regresion de formato y manejo de secretos: el autor publica manifiestos con nueve comprobaciones por archivo, utiles como plantilla para validar despliegues propios de modelos GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona nueve comprobaciones de correctitud, formato y manejo de secretos sinteticos en llama.cpp b13358 sobre CPU, sin metricas de calidad (MMLU, HumanEval, GSM8K u otras) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente el tamano del archivo mas el contexto y el overhead de runtime. Q4_K_M ocupa 15,81 GB; Q6_K, 22,19 GB; Q8_0, 22,26 GB. La model card recomienda reservar memoria adicional para el contexto y el runtime.
- GPU recomendadas: no disponible en la informacion publicada. Por tamano de pesos, Q4_K_M encaja en GPUs de 24 GB (por ejemplo, RTX 4090 o A10G) y Q6_K/Q8_0 requieren 24 GB o mas con margen reducido, o GPUs de 40-80 GB (A100, H100) para contexto amplio.
- GPU de consumo: Q4_K_M es la unica build con posibilidades realistas en una GPU de 24 GB; las builds Q6_K y Q8_0 dejan poco margen para contexto y overhead en ese rango.
- Opciones de despliegue: llama.cpp (probado por el autor en la build b13358), llama-cli con modo conversacional; Ollama, vLLM o TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas verificables frente a modelos abiertos de tamano comparable en formato GGUF.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento publicado |
|---|---|---|---|---|---|
| OMH-Delta 20B GGUF | ~20,9 B | No disponible | Apache 2.0 | GGUF (Q4_K_M, Q6_K, Q8_0) | No disponible |
| Modelos de ~20 B en GGUF (categoria generica) | ~20 B | No disponible | Variable | GGUF | No disponible |

No se identifican en la informacion proporcionada alternativas concretas con las que comparar parametros, contexto, rendimiento y disponibilidad; se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documenta ninguna evaluacion de sesgo.
- Riesgo de alucinacion: no cuantificado; el autor advierte que las nueve comprobaciones realizadas no establecen garantias amplias de precision.
- Limitaciones de contexto o idioma: no se declara la longitud maxima de contexto ni los idiomas soportados; el ejemplo de la model card usa `-c 2048`, que es una configuracion de ejemplo y no un maximo confirmado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveat de trazabilidad: el repositorio tiene 0 descargas y 0 likes, sin historial de uso ni evaluaciones de terceros; el modelo base y el fine-tune no incluyen documentacion de entrenamiento.
- Caveat de seguridad: el autor indica explicitamente que las pruebas de manejo de secretos sinteticos no constituyen garantia de privacidad.
- Caveat de despliegue: la model card recomienda verificar las descargas contra el archivo SHA256SUMS antes de ejecutar los pesos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Grimxlock/OMH-Delta-GGUF
- Modelo base: https://huggingface.co/Grimxlock/OMH-Delta
- Descarga Q4_K_M: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/resolve/main/OMH-Delta-20B-Q4_K_M.gguf?download=true
- Descarga Q6_K: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/resolve/main/OMH-Delta-20B-Q6_K.gguf?download=true
- Descarga Q8_0: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/resolve/main/OMH-Delta-20B-Q8_0.gguf?download=true
- Manifiesto Q4_K_M: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/blob/main/OMH-Delta-20B-Q4_K_M.gguf.json
- Manifiesto Q6_K: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/blob/main/OMH-Delta-20B-Q6_K.gguf.json
- Manifiesto Q8_0: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/blob/main/OMH-Delta-20B-Q8_0.gguf.json
- Sumas de verificacion: https://huggingface.co/Grimxlock/OMH-Delta-GGUF/blob/main/SHA256SUMS
