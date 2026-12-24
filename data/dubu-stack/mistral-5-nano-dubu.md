# dubu-stack/Mistral-5-Nano-DUBU

## Resumen

Mistral-5-Nano-DUBU es una recuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario dubu-stack en el formato propietario `.dubu` para el runtime Dubu. Se trata de un modelo de tipo Mixture of Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, segun indica el propio nombre del modelo base. El repositorio ocupa 100 GB e incluye dos perfiles de cuantizacion nativos (42gb y 56gb) disenados para ajustarse a objetivos de memoria concretos.

Su relevancia practica radica en que permite ejecutar un modelo MoE de gran escala en hardware con presupuesto de VRAM o RAM delimitado (a partir de 42,71 GB de descarga) mediante el motor Dubu, con soporte declarado de contexto de 32.768 tokens y KV cache en cuantizacion q8. No obstante, el modelo no cuenta aun con descargas ni valoraciones publicas, la informacion de la model card es minima y el acceso esta sujeto a la Mistral 5 Ecosystem Open-Weight License, cuyas secciones 2 y 3 regulan el uso comercial y la evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), inferido del sufijo A7B del modelo base; detalles de capas no disponibles |
| Parametros totales | 95B (segun nombre del modelo base) |
| Parametros activos | 7B (segun nombre del modelo base) |
| Longitud de contexto | 32.768 tokens (valor usado en los comandos de servicio de la model card) |
| Tipos de cuantizacion | Dos perfiles nativos `.dubu`: `42gb` (42,71 GB de descarga) y `56gb` (57,30 GB de descarga); KV cache q8 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta `other`) |
| Formato de pesos | `.dubu` (formato propietario del runtime Dubu; no incluye safetensors ni GGUF) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview; unicamente el patron del nombre (95B-A7B) permite inferir que se trata de un transformer con Mixture of Experts y 7.000 millones de parametros activos. No se detallan numero de capas, dimensiones, atencion, funcion de perdida ni si incorpora tecnicas como decodificacion especulativa o atencion lineal.

Tampoco se publica informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni sobre el proceso de cuantizacion aplicado, salvo que las versiones `42gb` y `56gb` se produjeron a partir del revision fijada `8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07` del modelo upstream y que la procedencia de pesos queda registrada frente a la revision `b6299df6` de Dubu, con checksums SHA-256 verificables de cada archivo `model.dubu`.

## Capacidades

- Generacion de texto y razonamiento multimodelo: capacidades derivadas del modelo base, no detalladas en la informacion disponible.
- Soporte de codigo y matematicas: no confirmado para esta version.
- Tool calling y function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el autor no lista idiomas.
- Capacidades especiales: no se mencionan modo de pensamiento, vision ni audio.
- Ejecucion local en el runtime Dubu con contexto configurable y KV cache en q8.

## Casos de uso

- Despliegue local de un MoE de 95B con limite estricto de memoria: el perfil `42gb` permite servir el modelo en una maquina con alrededor de 42,71 GB de descarga y memoria ajustada al objetivo declarado, sin necesitar safetensors de precision completa.
- Servicio de chat o generacion con contexto de 32.768 tokens: adecuado para conversaciones largas o documentos medianos si la calidad del modelo base lo confirma, aunque la verificacion de capacidades queda pendiente por falta de documentacion.
- Entornos sin acceso a la nube: al operarse con el CLI `dubu pull` y `dubu serve`, puede desplegarse en estaciones de trabajo con GPU de alta capacidad o con memoria unificada.
- Escenarios de investigacion sobre cuantizacion: los dos perfiles (`42gb` y `56gb`) y los checksums SHA-256 publicados permiten comparar el impacto en la calidad de dos niveles de compresion.
- Integracion en pipelines internos que exijan ejecucion aislada: el formato `.dubu` y el servidor local permiten servir el modelo sin API externa, siempre que se cumpla la licencia.
- Pruebas comparativas frente al modelo base sin cuantizar: util para medir latencia, memoria y calidad de la cuantizacion antes de decidir una adopcion en produccion.
- Atencion al cliente automatizada: no se recomienda declararla sin validar antes el rendimiento en idiomas distintos del ingles y la calidad del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la etiqueta `eval-results`, pero no se detalla ningun dato numerico (MMLU, HumanEval, GSM8K ni otros).

## Requisitos de hardware

- VRAM estimada: alrededor de 42,71 GB de memoria para el perfil `42gb` y 57,30 GB para el perfil `56gb`; el uso total depende del contexto y del backend, segun la propia model card.
- GPU recomendadas: A100 80 GB, H100 o similares para el perfil `56gb`; GPUs de 48 GB (A6000, L40) para el perfil `42gb`; no se documentan pruebas en RTX 4090 (24 GB), en la que no parece caber con los tamanos indicados.
- Opciones de despliegue: runtime Dubu mediante `dubu pull` y `dubu serve`; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Parametros de servicio sugeridos: `--ctx 32768 --kv-dtype q8`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-DUBU | 95B totales / 7B activos | 32.768 | Mistral 5 Ecosystem Open-Weight License | `.dubu` (Dubu) | Publicado, sin descargas |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible | Upstream, revision fijada |
| Otros MoE de rango 7B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la informacion disponible alternativas concretas con datos verificables para comparar rendimiento; los resultados de evaluacion tampoco estan publicados.

## Limitaciones y advertencias

- Repositorio sin uso demostrado: 0 descargas y 0 likes; no existen evaluaciones independientes publicadas.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License exige revisar sus secciones 2 y 3 sobre licenciamiento comercial y evaluacion antes de cualquier uso o redistribucion.
- Formato propietario `.dubu`: solo funciona con el runtime Dubu; no es directamente convertible a GGUF ni ejecutable en vLLM, llama.cpp o Ollama.
- Oscuridad documental: no se aportan idiomas, pipeline, arquitectura detallada, datos de entrenamiento ni benchmarks, lo que impide valorar su calidad relativa.
- Riesgo de alucinacion: inherente a los modelos de lenguaje y agravado por la ausencia de evaluaciones que lo cuantifiquen.
- Memoria: los perfiles de 42 y 56 GB pueden exceder la memoria de GPUs de consumo de 24-32 GB; requiere planificacion de hardware.
- Contexto limitado a 32.768 tokens segun los comandos sugeridos; no se documenta soporte de ventanas mayores.
- Naming: el sufijo "DUBU" y la carpeta `dubu-stack` no guardan relacion con otros proyectos homonimos (equipos de esports, musica o restaurantes) que aparecen en la busqueda web; no son comparables.

## Enlaces

- Hugging Face: https://huggingface.co/dubu-stack/Mistral-5-Nano-DUBU
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/8b1fcd46eae2d962c3ccdab0d1dc929990ac2a07/LICENSE.md
- Repositorio de pesos Dubu (revision citada en la model card): `dubu-stack/NemoChonk-Nano-95B-A7B-Preview-DUBU` en la revision `c83dd5363584e6e2f1219da09b6a7cfa28ae0fff` (no se encontraron enlaces web adicionales relevantes en la busqueda).
