# debdut/qwen3-asr-0.6b-q8

## Resumen

`debdut/qwen3-asr-0.6b-q8` es una variante cuantizada en formato MLX del modelo de reconocimiento automatico del habla `Qwen/Qwen3-ASR-0.6B`, publicado por el usuario debdut en Hugging Face. Se trata de un modelo de transcripcion de audio a texto (ASR) de aproximadamente 267 millones de parametros, cuantizado a 8 bits con un promedio de 8,54 bits por peso, pensado para ejecutarse en Apple Silicon mediante el framework MLX.

El modelo cubre 30 idiomas y 22 dialectos del chino, e incorpora funciones como identificacion automatica del idioma, forzado de idioma mediante `--lang`, prompts de contexto, streaming de tokens y control del numero maximo de tokens generados. Su relevancia radica en que permite transcripcion multilingue de calidad razonable en hardware de consumo con memoria unificada, con un peso en disco de 1,0 GB y un consumo maximo de memoria Metal de 1.519,6 MB.

La ficha se basa exclusivamente en la informacion disponible en el repositorio de Hugging Face y en su model card; los datos no publicados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qwen3_asr`; variante cuantizada MLX de Qwen3-ASR-0.6B) |
| Parametros totales | 267.000.320 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (MLX, `avg_bits=8.54`) |
| Idiomas soportados | 30 idiomas (zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk) + 22 dialectos del chino |
| Licencia | no disponible |
| Formato de pesos | safetensors (variante MLX) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. La model card indica unicamente que se trata de una variante cuantizada en MLX de `Qwen/Qwen3-ASR-0.6B`, con cuantizacion `q8` y un promedio de 8,54 bits por peso. El modelo base pertenece a la familia Qwen3-ASR de Alibaba/Qwen, orientada a reconocimiento automatico del habla, pero no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable de esta variante concreta es su empaquetado para MLX, que permite ejecutar inferencia en Apple Silicon con un tiempo de carga de 0,19 segundos, un consumo maximo de memoria Metal de 1.519,6 MB y un rendimiento de 10,5x RTFx (factor de tiempo real). Se preservan las funciones del modelo original: identificacion automatica del idioma, forzado de idioma, prompt de contexto, streaming de tokens y control de longitud maxima.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en 30 idiomas y 22 dialectos del chino.
- Identificacion automatica del idioma de entrada o forzado manual mediante el parametro `--lang`.
- Soporte de prompt de contexto (`--context`) para condicionar la transcripcion.
- Streaming de tokens (`--stream`) para transcripcion incremental.
- Control del numero maximo de tokens generados (`--max-tokens`).
- Ejecucion local en Apple Silicon mediante MLX.
- No se indica soporte de tool calling, agentes, vision ni audio de salida en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo puede convertir grabaciones en texto sin enviar audio a servicios en la nube, con un consumo de memoria Metal de unos 1,5 GB, adecuado para portatiles Apple Silicon.
- Subtitulado y transcripcion de contenido audiovisual multilingue: al cubrir 30 idiomas, permite generar subtitulos en castellano, ingles, frances, aleman, japones, chino y otros, usando `--lang` para forzar el idioma cuando se conoce.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el rendimiento de 10,5x RTFx permite transcribir horas de audio en minutos en un equipo de consumo, util para construir corpus de texto a partir de grabaciones.
- Asistentes de voz y dictado en aplicaciones de escritorio: el streaming de tokens (`--stream`) habilita transcripcion incremental con baja latencia percibida, integrable en herramientas de productividad.
- Analisis de llamadas de atencion al cliente: el prompt de contexto (`--context`) permite sesgar la transcripcion hacia vocabulario especifico del dominio (nombres de productos, terminologia tecnica).
- Investigacion en dialectos del chino: los 22 dialectos soportados lo hacen util para estudios linguisticos o para construir datasets anotados de variedades dialectales.
- Transcripcion de contenido en idiomas de bajos recursos dentro de la lista soportada (mk, fil, ms, etc.): permite generar texto de referencia en lenguas con menos herramientas ASR disponibles.

## Benchmarks y rendimiento

La model card publica metricas agregadas y por idioma. Los valores se expresan como WER% / CER% (tasa de error de palabras / tasa de error de caracteres).

Metricas agregadas:

| Metrica | Valor |
|---|---|
| Overall WER % | 26,56 % |
| Overall CER % | 9,65 % |
| RTFx | 10,5x |
| Tamano en disco | 1.000,9 MB |
| Memoria Metal maxima | 1.519,6 MB |
| Tiempo de carga | 0,19 s |

Resultados por idioma (WER% / CER%):

| Idioma | WER / CER | Idioma | WER / CER | Idioma | WER / CER |
|---|---|---|---|---|---|
| ar | 23,0 / 5,6 | cs | 46,3 / 17,4 | da | 43,8 / 16,3 |
| de | 3,2 / 0,8 | el | 55,3 / 21,9 | en | 5,1 / 1,9 |
| es | 5,1 / 1,7 | fa | 52,1 / 23,8 | fi | 44,4 / 12,6 |
| fil | 34,4 / 10,7 | fr | 18,7 / 5,5 | hi | 16,8 / 9,1 |
| hu | 59,0 / 27,9 | id | 1,9 / 0,3 | it | 6,5 / 1,1 |
| ja | 86,7 / 10,9 | ko | 23,2 / 5,7 | mk | 29,9 / 6,5 |
| ms | 19,7 / 6,3 | nl | 9,5 / 1,2 | pl | 30,6 / 8,5 |
| pt | 15,2 / 7,4 | ro | 34,1 / 12,2 | ru | 3,2 / 0,4 |
| sv | 44,4 / 18,9 | th | 86,7 / 10,3 | tr | 18,3 / 6,1 |
| vi | 5,6 / 2,3 | yue | 44,4 / 8,3 | zh | 77,8 / 19,6 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: aproximadamente 1.000,9 MB en disco y un pico de memoria Metal de 1.519,6 MB durante la inferencia.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra), al ser una variante MLX. No se indica compatibilidad con GPU NVIDIA en la informacion disponible.
- Cabe en equipos de consumo con memoria unificada de 8 GB o superior, dado el pico de 1,5 GB.
- Despliegue: inferencia mediante MLX con el script `scripts/qwen3_asr_mlx_infer.py` incluido en el repositorio del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Rendimiento: 10,5x RTFx (mas de diez veces tiempo real) y tiempo de carga de 0,19 s.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible construir una comparativa numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| debdut/qwen3-asr-0.6b-q8 | 267 M | no disponible | no disponible | safetensors (MLX) |
| Qwen/Qwen3-ASR-0.6B (modelo base) | no disponible | no disponible | no disponible | no disponible |
| Alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento es muy desigual segun el idioma: el WER supera el 40 % en checo, danes, finlandes, griego, hungaro, persa, sueco y tailandes, y llega al 86,7 % en japones y tailandes, mientras que en aleman, indonesio, ruso, ingles y castellano se situa por debajo del 6 %.
- El WER en chino es del 77,8 % (CER del 19,6 %), lo que sugiere dificultades importantes en la transcripcion de caracteres chinos pese a ser un idioma central del modelo; conviene validar en el dominio concreto antes de usarlo en produccion.
- La licencia no esta indicada en la informacion disponible; antes de un uso comercial es necesario consultar la licencia del modelo base `Qwen/Qwen3-ASR-0.6B` y del repositorio.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en transcripcion (inserciones de texto no presentes en el audio) ni sobre el comportamiento con audio ruidoso o con acentos no representados en el entrenamiento.
- La variante esta empaquetada para MLX, por lo que su uso queda restringido en la practica a hardware Apple Silicon; no se indica una version GGUF ni compatible con CUDA.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia, lo que indica que es una publicacion reciente sin validacion comunitaria.
- La longitud de contexto no esta disponible, lo que impide estimar la duracion maxima de audio procesable en una sola pasada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/qwen3-asr-0.6b-q8
- Modelo base referenciado en la model card: `Qwen/Qwen3-ASR-0.6B` (no se proporciona URL directa en la informacion disponible)
