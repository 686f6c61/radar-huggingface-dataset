# mradermacher/Qwen3.8-27B-ablit-i1-GGUF

## Resumen

`mradermacher/Qwen3.8-27B-ablit-i1-GGUF` es una coleccion de cuantizaciones GGUF generadas con metodo imatrix (etiquetadas `i1`) a partir de `peelsa/Qwen3.8-27B-ablit`, una variante del modelo Qwen de 27.320.697.856 parametros a la que se ha aplicado ablacion direccional para eliminar los mecanismos de rechazo (modelo "abliterated"). El repo lo mantiene mradermacher, conocido por publicar cuantizaciones de terceros para inferencia local con llama.cpp y herramientas compatibles.

El modelo resuelve el problema de ejecutar un LLM de ~27B en hardware de consumo o en servidores con VRAM limitada: ofrece 25 cuantizaciones desde 7,9 GB (i1-IQ1_S) hasta 22,6 GB (i1-Q6_K), lo que permite ajustar el compromiso entre calidad y huella de memoria. El repo ocupa 311,1 GB en total y suma 5.232 descargas desde su creacion el 24 de diciembre de 2026.

Es relevante porque combina tres factores poco frecuentes a la vez: un modelo base de tamano medio-grande, una modificacion de comportamiento (supresion de rechazos) y un empaquetado GGUF listo para desplegar sin GPU de datacenter. La informacion disponible no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen; detalles concretos no disponibles) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix de 0,1 GB) |
| Idiomas soportados | Ingles (segun la model card; el campo de idiomas del Hub no esta disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (el modelo base se distribuye en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base: no se detallan el numero de capas, la dimension del modelo, el mecanismo de atencion ni si emplea atencion lineal o decodificacion especulativa. Los metadatos lo etiquetan con la familia `qwen3_5`, lo que sugiere una generacion Qwen 3.5, pero no hay confirmacion en la model card. El modelo base es una variante "abliterated" de `peelsa/Qwen3.8-27B-ablit`, obtenida mediante ablacion direccional de las direcciones de rechazo en los pesos (tecnica habitual para eliminar la tendencia a negarse a responder).

Tampoco se detallan los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo unico verificable sobre el proceso de este repo es el post-entrenamiento de cuantizacion: mradermacher aplica cuantizacion con calibracion imatrix (`quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf`), lo que produce los ficheros `i1-*` con mejor calidad por bit que las cuantizaciones estaticas equivalentes. Ademas, la model card indica que el modelo es multimodal en origen ("This is a vision model"), y que los ficheros `mmproj` necesarios para la vision se encuentran en el repositorio estatico `mradermacher/Qwen3.8-27B-ablit-GGUF`, no en este.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Capacidad multimodal de vision heredada del modelo base, siempre que se use el fichero `mmproj` del repositorio estatico.
- Comportamiento sin rechazos (`refusal-removed`, `abliterated`): el modelo no aplica las negativas tipicas del modelo original ante peticiones sensibles.
- Compatible con endpoints (`endpoints_compatible`) y con el ecosistema GGUF (llama.cpp, Ollama, LM Studio y derivados).
- No se documentan en la informacion disponible capacidades especificas de tool calling, function calling, uso de agentes, razonamiento multi-paso, modo thinking, audio o matematicas.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el efecto de la ablacion direccional sobre la tasa de rechazos, comparando respuestas frente al Qwen base no modificado.
- Evaluacion de cuantizaciones: con 25 variantes en el mismo repo se puede medir la degradacion de perplejidad y calidad entre IQ1_S y Q6_K para un modelo de ~27B, usando el fichero `imatrix.gguf` como referencia.
- Inferencia local en estacion de trabajo: la variante i1-Q4_K_M (17,1 GB) permite ejecutar el modelo en una GPU de consumo con 24 GB de VRAM, sin depender de APIs externas.
- Despliegue en servidor con VRAM ajustada: i1-Q5_K_M (19,8 GB) o i1-Q6_K (22,6 GB) encajan en GPUs de 24-32 GB para tareas de generacion de texto en lote.
- Analisis de imagenes en local: usando los ficheros `mmproj` del repo estatico, el modelo puede procesar imagenes junto con texto sin salir del entorno del usuario.
- Generacion de texto sin filtros editoriales: para prototipos de escritura creativa o simulacion de personajes donde las negativas del modelo alineado resultan un obstaculo.
- Pruebas de compatibilidad de runtimes: el rango de cuantizaciones permite validar cargadores GGUF (llama.cpp, Ollama, LM Studio) con diferentes tamanos de fichero y configuraciones de offload.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar cache KV ni overhead del runtime): entre 7,9 GB con i1-IQ1_S y 22,6 GB con i1-Q6_K. Las opciones recomendadas por el autor son i1-Q4_K_S (16,0 GB) e i1-Q4_K_M (17,1 GB).
- GPU recomendadas: no hay recomendaciones explicitas en la informacion disponible. Por tamano de pesos, encajan tarjetas de 24 GB o mas (RTX 3090, RTX 4090, RTX 5090) en cuantizaciones Q4_Q5; Q6_K requiere acercarse a los 24 GB con overhead.
- GPUs de datacenter (A100 40/80 GB, H100 80 GB) pueden alojar el modelo en Q6_K o en formatos mayores derivados del modelo base, con margen para cache KV.
- En GPU de consumo: las cuantizaciones IQ1 a IQ3 (7,9-15,7 GB) caben en tarjetas de 12-16 GB; i1-Q2_K_S (10,9 GB) y superiores encajan en 12 GB con contexto corto. Las cuantizaciones Q4 y superiores necesitan 16-24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; el repo se marca como `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mradermacher/Qwen3.8-27B-ablit-i1-GGUF (este) | ~27,3B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF, 25 cuantizaciones, 5.232 descargas |
| peelsa/Qwen3.8-27B-ablit (modelo base) | ~27,3B | No disponible | Sin benchmarks publicados | Apache 2.0 | Pesos completos en formato HF |
| mradermacher/Qwen3.8-27B-ablit-GGUF (cuantizaciones estaticas) | ~27,3B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF estatico, incluye ficheros `mmproj` para vision |
| Qwen original de ~27B sin ablacionar | No disponible | No disponible | No disponible | No disponible | No disponible |

La model card menciona el tag `qwen3_5` como referencia de familia, pero no se conocen en la informacion disponible los nombres, parametros ni licencias de los modelos Qwen comparables.

## Limitaciones y advertencias

- La ablacion direccional elimina mecanismos de rechazo y puede degradar la coherencia, la utilidad en tareas que requieren cautela y la capacidad de seguir instrucciones de seguridad. No es recomendable para produccion sin evaluacion propia.
- Riesgo de alucinacion: no hay datos de evaluacion; un modelo sin rechazos tiende a responder con seguridad a preguntas para las que deberia admitir incertidumbre.
- El campo de idiomas del Hub no esta disponible; la model card solo declara ingles. No hay soporte documentado de otros idiomas.
- No se documenta la longitud de contexto, lo que impide calcular memoria de cache KV y planificar despliegues de contexto largo.
- Licencia Apache 2.0 heredada del modelo base: permite uso comercial, pero la responsabilidad legal por respuestas sin filtros recae en el usuario. Conviene verificar que el modelo base y el Qwen original permiten efectivamente la relicenciacion Apache 2.0.
- Las cuantizaciones bajas (IQ1_S, IQ1_M, IQ2_XXS) estan marcadas por el autor como "for the desperate" o "mostly desperate", con degradacion esperable de calidad.
- El repositorio ocupa 311,1 GB: descargar el conjunto completo es inviable en la mayoria de entornos domésticos; hay que seleccionar un unico fichero GGUF.
- La vision requiere ficheros `mmproj` adicionales que no estan en este repo sino en el estatico, lo que complica el despliegue multimodal.
- El repo tiene 0 likes y fue creado dos dias antes de la fecha de referencia; no hay validaciones de terceros.

## Enlaces

- Repo principal: https://huggingface.co/mradermacher/Qwen3.8-27B-ablit-i1-GGUF
- Modelo base: https://huggingface.co/peelsa/Qwen3.8-27B-ablit
- Repositorio de cuantizaciones estaticas (incluye `mmproj` para vision): https://huggingface.co/mradermacher/Qwen3.8-27B-ablit-GGUF
- Listado de descargas del modelo: https://hf.tst.eu/model#Qwen3.8-27B-ablit-i1-GGUF
- README de referencia sobre GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Proveedor de hardware del autor: https://www.nethype.de/
