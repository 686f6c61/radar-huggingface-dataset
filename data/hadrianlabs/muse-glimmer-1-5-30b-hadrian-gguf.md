# HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Hadrian-GGUF es una cuantizacion en formato GGUF del modelo multimodal Muse-Glimmer 1.5 30B, desarrollado por meta-models y redistribuido por HadrianLabs. El modelo base es un transformer de 27.854.794.240 parametros con capacidad de vision (pipeline image-text-to-text) y modo de razonamiento interno, orientado a tareas conversacionales, generacion de codigo, matematicas y comprension de imagenes.

La relevancia de esta ficha radica en la cuantizacion: HadrianLabs ofrece dos variantes (Compact-IQ3_S de 11,80 GB e IQ4_XS de 13,50 GB) que permiten ejecutar un modelo de casi 28.000 millones de parametros en una GPU de consumo de 16 GB de VRAM mediante llama.cpp, junto con un archivo mmproj Q8_0 de 2,06 GB para habilitar la vision. La licencia es Apache 2.0.

La model card reporta evaluaciones propias con `reasoning_effort=low` en las que las versiones cuantizadas no se distinguen estadisticamente del original en 8 bits en el agregado de 2.683 preguntas (86,7% y 86,8% frente a 87,2%), con una pequena perdida en matematicas de aproximadamente dos puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles) |
| Parametros totales | 27.854.794.240 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; se mencionan pruebas con prompts de 64K y 105.717 tokens |
| Tipos de cuantizacion | IQ3_S (Compact, 11,80 GB), IQ4_XS (13,50 GB), mmproj Q8_0 (2,06 GB) para vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 27,4 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Version minima de llama.cpp | b13649 o posterior |

## Arquitectura y entrenamiento

No se proporcionan detalles sobre la arquitectura interna del modelo base mas alla de que es un transformer multimodal de 27.854.794.240 parametros con pipeline image-text-to-text. La model card de esta cuantizacion no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de esta distribucion es el proceso de cuantizacion y evaluacion: HadrianLabs publica metricas de deriva (KL divergence) frente al original BF16 (0,062 en texto y 0,075 en chats para IQ3_S; 0,047 y 0,045 para IQ4_XS), porcentaje de coincidencia en la palabra mas probable (91,4%-92,6%) y evaluaciones estadisticas con p-valores frente al modelo en 8 bits. Ademas, el modelo soporta decodificacion especulativa mediante un modelo auxiliar opcional DFlash-2 de 1,57 GB, que acelera la generacion entre 1,7 y 1,9 veces en los tests del autor.

El modelo base incorpora un modo de razonamiento interno controlado por el parametro `reasoning_effort` con valores `low`, `medium`, `high` y `xhigh` (por defecto). En llama.cpp el modelo siempre razona; el valor `none` se ignora.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con esfuerzo configurable (`low`, `medium`, `high`, `xhigh`).
- Generacion y comprension de codigo (HumanEval 97,6% en cuantizacion).
- Matematicas (MATH-500 87,8%-88,0%).
- Vision por imagen mediante el archivo mmproj Q8_0 (no se probo video).
- Salida estructurada en JSON y tool calling (97,5% en el test de 40 casos).
- Recuperacion de informacion en contextos largos: 45 de 45 passkeys encontradas en hasta 105.717 tokens.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente conversacional local en GPU de 16 GB: con la variante IQ3_S (11,80 GB) quedan aproximadamente 4 GB libres en una tarjeta de 16 GB, suficiente para contexto moderado y ejecucion de escritorio, lo que permite desplegar un asistente privado sin dependencia de la nube.
- Analisis de imagenes en local: cargando el archivo mmproj Q8_0 (2,06 GB) junto con el modelo principal, se pueden procesar imagenes y responder preguntas sobre ellas en un flujo image-text-to-text sin salida a servicios externos.
- Generacion de codigo asistida en IDE: con HumanEval del 97,6% y soporte de tool calling, el modelo puede integrarse en extensiones de editor para autocompletado, refactorizacion y generacion de pruebas.
- Agentes con llamadas a herramientas: el 97,5% en el test de JSON y tool calls lo hace adecuado para pipelines de agentes que emiten llamadas estructuradas a APIs y encadenan varios pasos.
- Procesamiento de documentos largos: la recuperacion de 45 de 45 passkeys en contextos de hasta 105.717 tokens permite tareas de resumen y extraccion sobre contratos, informes o bases de codigo extensas.
- Razonamiento matematico y cientifico asistido: con MATH-500 en torno al 88% y GPQA Diamond en torno al 82%, es util para tutoria tecnica y resolucion de problemas de nivel universitario en local.
- Evaluacion y prototipado de investigacion: al ser Apache 2.0 y ejecutable en hardware de consumo, sirve para reproducir experimentos de cuantizacion, comparar derivas y validar tecnicas de decodificacion especulativa.

## Benchmarks y rendimiento

Resultados publicados por HadrianLabs con su suite `hadrian-labs/evals`, a `temperature=0`, `seed=42`, `reasoning_effort=low` y hasta 4.096 tokens por respuesta. La columna de la derecha indica el p-valor frente al modelo en 8 bits (11,8 GB / 13,5 GB).

| Test | 11,8 GB (IQ3_S) | 13,5 GB (IQ4_XS) | 8 bits (29,6 GB) | p-valor vs 8 bits |
|---|---:|---:|---:|---:|
| GPQA Diamond (n=196) | 82,7% (162) | 80,6% (158) | 82,1% (161) | 1,000 / 0,648 |
| MATH-500 (n=500) | 88,0% (440) | 87,8% (439) | 90,2% (451) | 0,027 / 0,012 |
| MMLU-Pro, 50 por asignatura (n=700) | 81,6% (571) | 81,9% (573) | 81,9% (573) | 0,885 / 1,000 |
| IFEval strict (n=541) | 90,9% (492) | 91,7% (496) | 90,8% (491) | 1,000 / 0,442 |
| HumanEval (n=164) | 97,6% (160) | 97,6% (160) | 98,8% (162) | 0,625 / 0,625 |
| HumanEval+ (n=164) | 92,7% (152) | 95,1% (156) | 93,9% (154) | 0,625 / 0,625 |
| MBPP+ (n=378) | 82,0% (310) | 81,5% (308) | 81,5% (308) | 0,804 / 1,000 |
| JSON y tool calls (n=40) | 97,5% (39) | 97,5% (39) | 97,5% (39) | 1,000 / 1,000 |
| Total (n=2683) | 86,7% (2326) | 86,8% (2329) | 87,2% (2339) | 0,322 / 0,437 |
| Passkeys en hasta 105.717 tokens | 45 de 45 | 45 de 45 | no ejecutado | - |

Metricas de deriva (KL divergence) frente a la referencia:

| Archivo | Deriva texto | Coincidencia top-1 | Deriva chat | Coincidencia top-1 |
|---|---:|---:|---:|---:|
| 11,8 GB | 0,062 | 91,4% | 0,075 | 91,2% |
| 13,5 GB | 0,047 | 92,5% | 0,045 | 92,6% |

Notas del autor: los resultados a `low` no son comparables con los publicados por Meta a `xhigh`. Dos preguntas de GPQA se excluyeron por limitaciones del build de llama.cpp. En una prueba separada de memoria a corto plazo, el archivo de 11,8 GB dio un valor desactualizado en 2 de 30 preguntas y el de 13,5 GB no cometio errores.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,80 GB (IQ3_S) o 13,50 GB (IQ4_XS) para los pesos; anadir 2,06 GB si se usa vision (mmproj Q8_0) y unos 2 GiB adicionales si se usa el modelo auxiliar DFlash-2 de 1,57 GB para decodificacion especulativa.
- GPU recomendada por el autor: RTX 5060 Ti de 16 GB para los tests de velocidad. Cabe en cualquier GPU consumer con 16 GB o mas (RTX 4080, 4090, 5070 Ti, 5080, etc.). En GPUs de 24 GB o superiores (A100, H100, RTX 3090/4090) sobra espacio para contexto largo y vision.
- Configuracion con vision y helper: el archivo de 11,8 GB, vision y el helper usaron 15,7 GiB a contexto de 16K; con el de 13,5 GB y vision hay que reducir contexto.
- Opciones de despliegue: llama.cpp (version b13649 o posterior, probado en Windows con CUDA). El tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API. No se documentan recetas para vLLM, Ollama o TGI.
- Rendimiento medido en una RTX 5060 Ti de 16 GB, una peticion a la vez, sin helper: 33 tokens/s de generacion con IQ3_S y 30 tokens/s con IQ4_XS; lectura de prompt de 8K a 1.066-1.078 tokens/s y de 64K a 969-1.018 tokens/s.
- Con el helper DFlash-2: 57 tokens/s de media con IQ3_S (1,7x) y 58 tokens/s con IQ4_XS (1,9x), con picos de 99 tokens/s en JSON y 62 tokens/s en codigo.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con modelos de la misma categoria. La unica referencia interna es el propio modelo base en 8 bits (29,6 GB), frente al cual las cuantizaciones mantienen el rendimiento agregado (86,7%-86,8% frente a 87,2%) con una perdida de aproximadamente dos puntos en MATH-500.

| Modelo | Parametros | Contexto | Rendimiento agregado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hadrian IQ3_S | 27,85B | no disponible | 86,7% (n=2683) | Apache 2.0 | GGUF, 11,80 GB |
| Muse-Glimmer-1.5-30B-Hadrian IQ4_XS | 27,85B | no disponible | 86,8% (n=2683) | Apache 2.0 | GGUF, 13,50 GB |
| Muse-Glimmer-1.5-30B 8 bits | 27,85B | no disponible | 87,2% (n=2683) | Apache 2.0 | 29,6 GB |

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible en matematicas de unos dos puntos en MATH-500 (p-valor 0,027 y 0,012 frente al 8 bits), considerada por el autor como un coste real pequeno.
- El modo de razonamiento no se puede desactivar en llama.cpp: `reasoning_effort=none` se ignora y el modelo siempre razona, lo que incrementa el consumo de tokens y la latencia.
- Los benchmarks publicados usan `reasoning_effort=low`; no se han probado los niveles `medium`, `high` ni `xhigh`, y los resultados no son comparables con los de Meta a `xhigh`.
- La vision requiere el archivo mmproj adicional; sin el, el modelo es solo texto. No se ha probado el soporte de video.
- Las muestras de evaluacion de deriva son pequenas (1.497 posiciones de texto y 2.701 de chat) y los archivos se ajustaron parcialmente sobre chats de Muse, lo que favorece las cifras de chat.
- En la prueba de memoria a corto plazo, la variante IQ3_S fallo en 2 de 30 preguntas; la IQ4_XS no fallo.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Requiere llama.cpp b13649 o posterior; versiones anteriores pueden no reconocer Muse 1.5.
- El uso conjunto de IQ4_XS, vision y helper excede los 16 GB de VRAM a contextos de 16K o superiores, obligando a reducir el contexto.

## Enlaces

- Hugging Face: https://huggingface.co/HadrianLabs/Muse-Glimmer-1.5-30B-Hadrian-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite de evaluacion de HadrianLabs: https://github.com/hadrian-labs/evals
- Resultados completos de evaluacion (archivo del repositorio): `eval_results.json`
