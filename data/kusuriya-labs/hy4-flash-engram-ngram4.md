# kusuriya-labs/Hy4-flash-Engram-Ngram4

## Resumen

Hy4-flash Engram Ngram4 es un artefacto de tabla cuantizada publicado por kusuriya-labs sobre el modelo base tencent/Hy4-flash. No es un modelo ejecutable por si solo: se trata de la tabla Engram (una memoria asociativa de tipo n-grama) del modelo base, convertida de BF16 a un formato cuantizado de 4 bits denominado `ngram-q` con codec `lloyd-row-f16`. Debe combinarse con un cuerpo de modelo compatible, como kusuriya-labs/Hy4-flash-EXL3-INT8-4bpw, para poder realizar inferencia.

La tabla contiene 4 capas x 16 cabezas, con un total de 660.006.416 filas de 96 dimensiones. La cuantizacion emplea Lloyd-Max de 4 bits con escalas FP16 por fila, lo que reduce el almacenamiento del repositorio a 33,0 GB. El runtime necesario es shelf, en la rama `feat/hy4-ngram45` (commit `7013326a` o posterior), ya que el soporte de `hy4_flash` no esta fusionado en main.

El repositorio esta marcado como obsoleto: su contenido se ha consolidado en kusuriya-labs/Hy4-flash-EXL3-INT8 bajo la revision `engram-ngram4`, y esta previsto eliminarlo despues del 31 de diciembre de 2026. La licencia aplicable es Tencent Hy License 1.0, que no es Apache 2.0 y contiene condiciones especificas de redistribucion y de MaaS en su articulo 10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla Engram de n-gramas (4 capas x 16 cabezas, 96 dimensiones) asociada a un modelo transformer base |
| Parametros totales | 660.006.416 filas x 96 dimensiones en la tabla Engram (parametros del modelo base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit Lloyd-Max con escalas FP16 por fila (formato `ngram-q`, version 1, perfil `ngram4`, codec `lloyd-row-f16`) |
| Idiomas soportados | no disponible |
| Licencia | Tencent Hy License 1.0 (`tencent-hy-license-1.0`) |
| Formato de pesos | `ngram-q` (tabla cuantizada); el modelo base usa safetensors/EXL3-INT8 segun el repositorio complementario |

## Arquitectura y entrenamiento

El artefacto corresponde a la componente Engram del modelo tencent/Hy4-flash. Las tablas Engram son memorias asociativas indexadas por n-gramas que el modelo consulta durante la inferencia para recuperar informacion factual y patrones locales; en este caso se distribuye la variante de 4 n-gramas (`ngram4`) con 4 capas y 16 cabezas, cada fila de 96 dimensiones. La tabla original en BF16 se ha cuantizado a 4 bits mediante cuantizacion Lloyd-Max por fila, con una escala FP16 independiente por fila para limitar la perdida de precision.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la documentacion proporcionada. La innovacion tecnica destacable de este artefacto es el formato `ngram-q` con codec `lloyd-row-f16`, que permite comprimir la tabla Engram a 4 bits manteniendo un error relativo L2 controlado (media 0,0891 y maximo 0,0902 en la inspeccion de formato fail-closed en C++).

## Capacidades

- Recuperacion de conocimiento factual mediante la tabla Engram de n-gramas, combinada con el cuerpo del modelo Hy4-flash.
- Generacion de texto en ingles verificada en pruebas limitadas (respuestas correctas a preguntas factuales sobre Paris, Jane Austen y Marte).
- No es un modelo autonomo: no genera texto por si mismo sin el cuerpo del modelo base y el runtime shelf.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre cuantizacion de memorias Engram: el artefacto permite evaluar el impacto de la cuantizacion Lloyd-Max de 4 bits en la recuperacion factual de un modelo Hy4-flash, comparando contra la tabla FP8 original en tareas como PopQA.
- Despliegue de bajo consumo de memoria de Hy4-flash: combinado con un cuerpo EXL3-INT8-4bpw, reduce el espacio ocupado por la tabla Engram de BF16 a 4 bits, util en entornos con VRAM limitada como una R9700 o dos V620.
- Experimentos de recuperacion de conocimiento en dominios especificos: al ser una tabla indexada por n-gramas, permite estudiar como el modelo consulta hechos concretos y donde falla la cuantizacion.
- Evaluacion de runtimes alternativos: sirve como banco de pruebas para el runtime shelf y su rama `feat/hy4-ngram45`, validando carga, decodificacion y verificacion de formato.
- Reproduccion de resultados de investigacion: el repositorio incluye enlaces a los experimentos de PopQA y a los PR de shelf, lo que facilita replicar las mediciones de exactitud y throughput.
- Integracion en pipelines de inferencia con requisitos de licencia restrictiva: al estar bajo Tencent Hy License 1.0, encaja en proyectos que ya cumplen las condiciones de la licencia del modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Error relativo L2 de cuantizacion | Media 0,0891; maximo 0,0902 | Inspeccion de formato fail-closed en C++ sobre una muestra |
| Tiempo de carga | 197,6 s | R9700 x1 + V620 x2, E2E real |
| Throughput de decodificacion | 23,79 tok/s | R9700 x1 + V620 x2; FP8 de referencia: 23,88 tok/s |
| PopQA (300 preguntas, respuesta corta, coincidencia exacta) | FP8: 112; `lloyd4` recuantizado: 111 | Experimento con build no fusionado; no corresponde a la tabla BF16 distribuida aqui |

No se han publicado resultados de benchmarks a gran escala con la tabla Ngram4 real. Los valores de PopQA proceden de una re-cuantizacion de la tabla FP8 incluida en el cuerpo de 4 bpw, no de la tabla BF16 que se distribuye en este repositorio. Los resultados dependen de las condiciones de medida.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 33,0 GB y debe sumarse al cuerpo del modelo (por ejemplo, Hy4-flash-EXL3-INT8-4bpw).
- GPU recomendadas: Radeon R9700 (probada en configuracion x1 y x4 en los PR de shelf) y Radeon V620 (probada en configuracion x2). No hay datos de GPUs NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: runtime shelf en la rama `feat/hy4-ngram45` (commit `7013326a` o posterior), con los comandos `tools/quantize/ngram_quantize.py verify` y `shelf-compute hy4 generate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificacion media de 23,79 tok/s y carga de 197,6 s en R9700 x1 + V620 x2.

## Comparativa con modelos similares

| Modelo | Parametros de tabla Engram | Cuantizacion | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Hy4-flash Engram Ngram4 (este) | 660.006.416 x 96 | 4-bit Lloyd-Max, escalas FP16 por fila | no disponible | Tencent Hy License 1.0 | Obsoleto, migrado a Hy4-flash-EXL3-INT8 (revision `engram-ngram4`) |
| Hy4-flash Engram FP8 (incluida en el cuerpo) | no disponible | FP8 | no disponible | Tencent Hy License 1.0 | Referencia en los experimentos de PopQA |
| Hy4-flash-EXL3-INT8-4bpw | no disponible | EXL3-INT8 4 bpw en el cuerpo | no disponible | Tencent Hy License 1.0 | Cuerpo compatible para combinar con esta tabla |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es ejecutable por si solo: requiere un cuerpo de modelo compatible (como Hy4-flash-EXL3-INT8-4bpw) y el runtime shelf en una rama no fusionada en main.
- Repositorio obsoleto: el contenido se ha consolidado en kusuriya-labs/Hy4-flash-EXL3-INT8 (revision `engram-ngram4`) y esta previsto eliminarlo despues del 31 de diciembre de 2026.
- Licencia Tencent Hy License 1.0, no Apache 2.0: hay que revisar las condiciones de redistribucion y el articulo 10 sobre MaaS antes de uso comercial.
- La cuantizacion introduce error (L2 relativo medio 0,0891, maximo 0,0902) que puede degradar la recuperacion factual; en PopQA la coincidencia exacta baja de 112 a 111 frente a FP8.
- No hay benchmarks a gran escala con la tabla Ngram4 real; las cifras de PopQA provienen de una re-cuantizacion de la tabla FP8, no de este artefacto.
- No se han publicado datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- Las pruebas de rendimiento se limitaron a un entorno concreto (R9700 x1 + V620 x2) y los valores dependen de las condiciones de medida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Hy4-flash-Engram-Ngram4
- Repositorio consolidado (revision `engram-ngram4`): https://huggingface.co/kusuriya-labs/Hy4-flash-EXL3-INT8/tree/engram-ngram4
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Especificacion del formato `ngram-q`: https://github.com/kusuriya-labs/shelf/blob/main/docs/developer/ngram_quantization.md
- Rama del runtime shelf: https://github.com/kusuriya-labs/shelf/tree/feat/hy4-ngram45
- Evaluacion PopQA: https://github.com/kusuriya-labs/shelf/blob/1fb31fd963cc4c71210aa0c9c461679af150be71/docs/research/20261121/ngram_q_step3_popqa_gen.md
- PR de shelf #50: https://github.com/kusuriya-labs/shelf/pull/50
- PR de shelf #51: https://github.com/kusuriya-labs/shelf/pull/51
- Licencia: LICENSE incluido en el repositorio (Tencent Hy License 1.0)
