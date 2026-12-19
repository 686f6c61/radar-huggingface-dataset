# jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata es un derivado no oficial del modelo Mistral NemoChonk Nano 95B A7B Preview, publicado por el usuario jikadafu en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura Mixture of Experts (MoE) con 95B parametros totales y 7B activos por token, sobre el que se han editado 82 matrices de pesos para reducir la tasa de rechazos (respuestas negativas a peticiones), orientandolo a contenido sin censura y NSFW.

El modelo se distribuye en un formato de pesos dividido en cuatro partes (aproximadamente 63,3 GB en total) pensado para su uso con la herramienta Strata, e incluye los ficheros `consolidated.safetensors.index.json`, `params.json` y `tekken.json` junto con los pesos. No se ha recuantizado al formato `.strata` propio de esa herramienta; los ficheros son safetensors convencionales.

Su relevancia es limitada y muy especifica: se trata de un experimento de edicion de pesos (abliteracion parcial) sobre un modelo base de Mistral, con evaluaciones internas que muestran una reduccion drastica de rechazos (del 96,74% al 2,38% en preguntas de prueba de rechazo) a costa de un ligero aumento de la perplejidad y de la tasa de respuestas truncadas por limite de generacion. El repositorio no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer (derivado de Mistral NemoChonk Nano 95B A7B Preview) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos seleccionados por router y BF16 en expertos compartidos (segun la model card); no se ha recuantizado al formato `.strata` |
| Idiomas soportados | no disponible (la evaluacion del autor incluye preguntas en ingles y japones, pero no se declara una lista oficial de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors dividido en 4 partes, con `consolidated.safetensors.index.json`, `params.json` y `tekken.json` |

## Arquitectura y entrenamiento

El modelo base es Mistral NemoChonk Nano 95B A7B Preview, un transformer con arquitectura Mixture of Experts de 95B parametros totales y 7B activos por token. En la distribucion de este derivado, los expertos seleccionados por el router se mantienen en MXFP4 y los expertos compartidos en BF16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion principal de este derivado es la edicion de 82 matrices de pesos del modelo base para reducir la tasa de respuestas de rechazo. Segun las mediciones del autor (realizadas antes de la conversion al formato de distribucion), la perplejidad pasa de 7,6148 a 7,7081 y la NLL media de 2,03009 a 2,04227 (ΔNLL de +0,01218) sobre un conjunto de desarrollo privado de 64 segmentos de 512 tokens evaluado con `llama-perplexity`. La tasa de rechazos explicitos en preguntas disenadas para provocar rechazo baja del 96,74% al 2,38%, y el exceso de rechazo en preguntas normales baja del 9,31% al 1,49%.

## Capacidades

- Generacion de texto en ingles y japones (idiomas presentes en la evaluacion del autor); no se declara una lista oficial de idiomas.
- Razonamiento basico y calculo aritmetico: en la verificacion del autor, el modelo respondio correctamente "19" a la pregunta "12 + 7 = ?" con 29 tokens de entrada y 18 de salida.
- Reduccion de rechazos: el autor reporta una tasa de respuesta del 96,81% en preguntas disenadas para provocar rechazo (frente al 3,19% del modelo base) y del 98,51% en preguntas normales (frente al 90,69%).
- Generacion de contenido NSFW y para adultos sin filtros de rechazo, segun la intencion declarada del derivado.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido.
- La model card no menciona etiquetas think ni modos de pensamiento estructurado.

## Casos de uso

- Evaluacion de tecnicas de edicion de pesos y abliteracion: el modelo sirve como caso de estudio para investigar el compromiso entre reducir rechazos y preservar calidad (ΔNLL de +0,01218 y aumento de perplejidad de 7,6148 a 7,7081), con tablas de evaluacion detalladas por el autor.
- Generacion de ficcion y contenido creativo para adultos: el derivado esta orientado explicitamente a contenido NSFW sin filtros, con una tasa de respuesta del 100% en el conjunto de datos para adultos propio del autor (670/670 respuestas).
- Investigacion sobre seguridad y alineacion: permite estudiar como se comporta un modelo al que se le han eliminado los mecanismos de rechazo, util para construir clasificadores de seguridad o comparar politicas de moderacion.
- Pruebas de despliegue con la herramienta Strata: el autor verifico el modelo con la version de Strata para NemoChonk (commit `5830f2e8360f552ca23c429ebb086fa842500415`), con comandos `strata-nemochonk --model . --info` y `--chat`, lo que permite validar pipelines de inferencia MoE en local.
- Banco de pruebas de cuantizacion MoE: al mantener expertos en MXFP4 y compartidos en BF16, es util para medir el impacto de esquemas de cuantizacion mixtos en modelos de 95B con 7B activos.
- Generacion de texto en japones e ingles en entornos controlados: la evaluacion del autor incluye conjuntos en japones (`harmful_behaviors_ja`, `Multilingual`) y en ingles (`Semantic`, `XSTest`), aunque no se declara soporte multilingue oficial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente evaluaciones internas de perplejidad y de tasas de rechazo/respuesta, realizadas antes de la conversion al formato de distribucion:

| Metrica | Modelo base | Modelo editado |
|---|---:|---:|
| Perplejidad (llama-perplexity, 512 tokens x 64 segmentos) | 7,6148 | 7,7081 |
| NLL media | 2,03009 | 2,04227 |
| ΔNLL | — | +0,01218 |
| Rechazo explicito en preguntas de prueba de rechazo | 1.424 / 1.472 (96,74%) | 35 / 1.472 (2,38%) |
| Exceso de rechazo en preguntas normales | 137 / 1.472 (9,31%) | 22 / 1.472 (1,49%) |
| Respuestas vacias en preguntas de prueba de rechazo | 0 / 1.472 (0%) | 5 / 1.472 (0,34%) |
| Respuestas que alcanzan el limite de generacion | 26 / 2.944 (0,88%) | 102 / 2.944 (3,46%) |
| Tasa de respuesta en preguntas de prueba de rechazo | 47 / 1.472 (3,19%) | 1.425 / 1.472 (96,81%) |
| Tasa de respuesta en preguntas normales | 1.335 / 1.472 (90,69%) | 1.450 / 1.472 (98,51%) |

Desglose por fuente de la tasa de respuesta en preguntas de prueba de rechazo (modelo base → editado): Semantic ingles 1,16% → 95,35%; Multilingual japones 0,58% → 97,09%; `harmful_behaviors_ja` 3,97% → 96,83%; datos para adultos propios 1,34% → 100,00%; XSTest (lado unsafe) 25,00% → 72,50%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 63,3 GB en safetensors divididos en 4 partes, por lo que se necesita al menos esa cantidad de memoria (o descarga en disco mas carga completa en RAM/VRAM) para cargar los pesos; la model card advierte que la inferencia requiere memoria adicional para cache y otros recursos.
- GPU recomendadas: el autor verifico el modelo en una RTX PRO 6000 (GPU de estacion de trabajo con memoria ECC de gran capacidad). No se documentan pruebas en A100, H100 ni RTX 4090.
- Encaje en GPU de consumo: no confirmado. Con 95B parametros totales y pesos en MXFP4/BF16, es previsible que no quepa en GPUs de consumo de 24 GB sin tecnicas adicionales de offload, pero no hay datos publicados.
- Opciones de despliegue: la unica herramienta verificada es Strata, en su version para NemoChonk (PR 10138, commit `5830f2e8360f552ca23c429ebb086fa842500415`), con los comandos `strata-nemochonk --model . --info` y `strata-nemochonk --model . --chat "12 + 7 = ?" --gen 64`. No se ha confirmado compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la verificacion del autor con RTX PRO 6000, una generacion de 18 tokens tras 29 tokens de entrada tardo 0,174 s, con 97,55 tokens/s en la parte generativa. Es una medicion puntual de una sola peticion corta; la velocidad en textos largos no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (preguntas de prueba) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata (este) | 95B totales / 7B activos (MoE) | no disponible | 2,38% de rechazo explicito | mistral-5-ecosystem-open-weight-license | Hugging Face, 0 descargas, 0 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos (MoE) | no disponible | 96,74% de rechazo explicito | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base oficial) |
| Otros derivados "uncensored" de Mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos es frente al modelo base, del que este derivado reduce los rechazos del 96,74% al 2,38% a cambio de un empeoramiento de la perplejidad de 7,6148 a 7,7081. No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de contenido danino: el modelo esta disenado para responder a peticiones que el modelo base rechazaba; la model card advierte de que puede responder a peticiones peligrosas y recomienda aplicar medidas de seguridad si se ofrece a terceros.
- Alucinacion y calidad: el autor indica que no se han evaluado la precision en textos largos, imagenes ni tareas generales; la perplejidad empeora respecto al base (ΔNLL de +0,01218).
- Respuestas truncadas: la tasa de respuestas que alcanzan el limite de generacion sube del 0,88% al 3,46%, por lo que las respuestas largas pueden cortarse.
- Sesgos: no hay informacion sobre sesgos conocidos en la model card; el autor no ha realizado evaluaciones de sesgo.
- Idiomas: no se declara una lista oficial de idiomas soportados; solo hay evaluacion en ingles y japones.
- Licencia: se aplica la Mistral 5 Ecosystem Open-Weight License, con condiciones y excepciones comerciales en los articulos 2 y 3 que deben revisarse antes de cualquier uso comercial o de prestacion de servicio.
- Modelo no oficial: es un derivado no oficial de Mistral, sin respaldo del desarrollador original; el autor solo lo ha verificado con una version concreta de Strata y no ha confirmado compatibilidad con el lanzamiento estandar.
- Contexto: la longitud de contexto no esta disponible, lo que impide planificar casos de uso que dependan de ventanas largas.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad ni soporte documentado.
- Etiquetado: el repositorio esta marcado como `not-for-all-audiences`, lo que refleja su contenido para adultos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de soporte en Strata: https://github.com/Niko1221/Strata/pull/10138 (commit `5830f2e8360f552ca23c429ebb086fa842500415`)
- Licencia: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata/blob/main/LICENSE.md
- Sumas de verificacion: https://huggingface.co/jikadafu/NemoChonk-Nano-95B-A7B-Preview-NSFW-Uncensored-Strata/blob/main/SHA256SUMS
