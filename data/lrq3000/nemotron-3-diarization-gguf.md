# lrq3000/Nemotron-3-Diarization-GGUF

## Resumen

Nemotron-3-Diarization-GGUF es un conjunto de re-cuantizaciones en formato GGUF del modelo nvidia/Nemotron-3-Diarization, un diarizador de hablantes Sortformer v3 de NVIDIA. No se trata de un modelo de lenguaje transformer, sino de una red neuronal de diarización de extremo a extremo de 99,26 millones de parámetros que emite una probabilidad de actividad para 8 hablantes cada 10 ms, numera a los hablantes por orden de aparición y gestiona solapamientos de forma nativa. El autor de las cuantizaciones es lrq3000 y las genera con la herramienta crispasr-quantize.

El repositorio proporciona una escalera de cuantizaciones que va desde q2_k hasta q8_0, pasando por q3_k, q4_0, q4_1, q4_k, q5_0, q5_1, q5_k, q6_k, iq4_nl e iq4_xs. Once de las doce cuantizaciones superan la prueba de fidelidad definida por el autor (identidad del hablante al 100 % en un fixture de 70,8 s con dos voces), y solo q2_k falla, con una concordancia del 72,727 % y 36 palabras asignadas al hablante equivocado. El archivo q8_0 original de NVIDIA se conserva sin modificar y sirve como referencia.

La relevancia de este repositorio es práctica: permite ejecutar un diarizador de calidad en entornos con recursos limitados, con artefactos de entre 38 y 110 MB y un consumo de RSS que ronda los 1,9 GB en el proceso completo del CLI. La licencia es openmdw-1.1 y los pesos están en formato GGUF, lo que facilita su integración en runtimes compatibles como crispasr.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sortformer v3 (red de diarizacion de extremo a extremo, no transformer LLM) |
| Parametros totales | 99.260.363 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming con resolucion de 10 ms) |
| Tipos de cuantizacion | q2_k, q3_k, q4_0, q4_1, q4_k, q5_0, q5_1, q5_k, q6_k, q8_0, iq4_nl, iq4_xs |
| Idiomas soportados | no disponible (la diarizacion es independiente del idioma) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un diarizador Sortformer v3 de NVIDIA, una arquitectura especifica para diarizacion de hablantes en streaming. Emite cada 10 ms un vector de probabilidad de actividad para hasta 8 hablantes, asigna identificadores por orden de primera aparicion y resuelve el solapamiento de voces de forma nativa. No es un transformer generativo ni un modelo de lenguaje: su salida es una secuencia de etiquetas de hablante asociadas a segmentos temporales.

El repositorio no documenta el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, RLHF/DPO), por lo que esos datos no estan disponibles. La innovacion tecnica del repositorio es la escalera de cuantizaciones generada con crispasr-quantize, con verificacion SHA-256 por archivo y una validacion palabra por palabra contra el q8_0 de referencia en un fixture fijo de 70,8 s. La medicion se hace a traves del CLI de crispasr en modo sortformer offline, porque el modo incremental de la aplicacion solo acepta los archivos q8_0 y q5_k registrados en su catalogo.

## Capacidades

- Diarizacion de hablantes en streaming con resolucion temporal de 10 ms.
- Soporte nativo de hasta 8 hablantes simultaneos, numerados por orden de aparicion.
- Gestion nativa de solapamiento de voces.
- Generacion de etiquetas de hablante por palabra cuando se combina con un ASR como Parakeet Ultra Q8_0 en el CLI de crispasr.
- Independencia del idioma en la tarea de diarizacion (no se documentan idiomas concretos).
- Ejecucion en CPU con consumo moderado: el proceso completo ronda los 1,9 GB de RSS pico.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un LLM.

## Casos de uso

- Transcripcion de reuniones con multiples participantes: el modelo etiqueta cada intervencion con su hablante y permite generar actas o resumenes atribuidos, combinado con un ASR en el mismo pipeline de crispasr.
- Analisis de llamadas de atencion al cliente: la diarizacion separa agente y cliente en grabaciones de contact center, lo que facilita metricas de habla, tiempos de respuesta y cumplimiento.
- Subtitulado de entrevistas y podcasts: la asignacion de hablante por palabra permite generar subtitulos con etiquetas de interlocutor en contenido de dos o mas voces.
- Investigacion cualitativa y transcripcion de grupos focales: el soporte de hasta 8 hablantes y el manejo de solapamientos encaja con dinamicas de discusion grupal.
- Verificacion de locutores en produccion audiovisual: permite comprobar que una pista de audio contiene las voces esperadas antes de publicar o doblar.
- Despliegue en entornos con recursos limitados: las cuantizaciones q4_k o iq4_xs (unos 58-61 MB) permiten ejecutar el diarizador en CPU sin GPU y con un RSS inferior a 2 GB, adecuado para servidores modestos o equipos de sobremesa.
- Filtrado y segmentacion previa de audio para pipelines de ASR: la salida de actividad por hablante se puede usar para trocear el audio antes de pasarlo a un modelo de reconocimiento de voz.

## Benchmarks y rendimiento

El autor publica una validacion sobre un fixture fijo de 70,8 s con dos voces, comparando palabra por palabra contra el q8_0 de referencia. La tabla siguiente resume los resultados por cuantizacion:

| Quant | Tamano (bytes) | Identidad | Palabras mal asignadas | Palabras sin etiquetar | Limite mediana / p95 (ms) | Veredicto |
|---|---:|---:|---:|---:|---:|---|
| q2_k | 38.635.072 | 72,727 % (132 palabras) | 36 / 4 | 0 / 0 | 360 / 23.600 | **fail** |
| q3_k | 48.549.184 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q4_0 | 61.513.792 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q4_1 | 67.614.784 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q4_k | 61.513.792 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q5_0 | 73.715.776 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q5_1 | 79.816.768 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q5_k | 73.715.776 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q6_k | 86.680.384 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q8_0 | 110.321.728 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| iq4_nl | 61.513.792 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| iq4_xs | 58.463.296 | 100,000 % | 0 / 0 | 0 / 0 | 0 / 0 | pass |
| q8_0 upstream | 107.012.128 | referencia | 0 / 0 | 0 / 0 | 0 / 0 | referencia |

Coste computacional medido (CPU del worker y del proceso, segundos de CPU por segundo de audio, tiempo de reloj y RSS pico):

| Quant | CPU worker s/audio s | CPU proceso s/audio s | Reloj (s) | RSS pico proceso / worker (MiB) |
|---|---:|---:|---:|---:|
| q2_k | 0,1304 | 0,5513 | 21,4 | 1868,6 / 61,7 |
| q3_k | 0,1044 | 0,5202 | 19,7 | 1878,0 / 71,3 |
| q4_0 | 0,1896 | 0,5771 | 17,5 | 1887,9 / 81,9 |
| q4_1 | 0,1505 | 0,6029 | 15,1 | 1894,5 / 87,7 |
| q4_k | 0,1492 | 0,4575 | 17,6 | 1890,1 / 84,1 |
| q5_0 | 0,2717 | 0,6020 | 24,6 | 1899,8 / 93,0 |
| q5_1 | 0,3246 | 0,6508 | 21,3 | 1905,5 / 99,2 |
| q5_k | 0,1750 | 0,5151 | 17,6 | 1901,7 / 95,6 |
| q6_k | 0,1346 | 0,8141 | 34,1 | 1914,0 / 108,0 |
| q8_0 | 0,2734 | 0,7938 | 33,9 | 1934,9 / 127,5 |
| iq4_nl | 0,2659 | 0,6409 | 22,2 | 1888,0 / 81,7 |
| iq4_xs | 0,1887 | 0,5729 | 17,7 | 1887,5 / 80,8 |
| q8_0 upstream | 0,1604 | 0,6349 | 22,0 | 1931,9 / 125,9 |

No se han publicado resultados de benchmarks estandar (DER, MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. Los datos anteriores son mediciones de fidelidad y coste del propio autor sobre un unico fixture.

## Requisitos de hardware

- Inferencia en CPU: no requiere GPU. El proceso completo del CLI ronda los 1,9 GB de RSS pico con cualquier cuantizacion de la escalera.
- VRAM estimada: no disponible, pero el tamano de los pesos (38-110 MB) permite cargarlos en cualquier GPU consumer con holgura si se opta por aceleracion.
- GPU recomendadas: no especificadas por el autor; dado el tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es sobrada para los pesos, aunque el cuello de botella real es el procesamiento de audio.
- Cabe en GPU consumer: si, con cualquier cuantizacion; el modelo completo en q8_0 ocupa unos 110 MB.
- Opciones de despliegue: CLI de crispasr 0.8.55 en modo sortformer offline (`-di --diarize-method sortformer`), combinado con Parakeet Ultra Q8_0 para las palabras. El modo incremental de la aplicacion de escritorio solo acepta los archivos q8_0 upstream y q5_k registrados en su catalogo.
- Latencia y throughput: el tiempo de reloj medido para el fixture de 70,8 s oscila entre 15,1 s (q4_1) y 34,1 s (q6_k), lo que equivale a un factor de tiempo real de aproximadamente 0,21x a 0,48x. El coste de CPU del worker por segundo de audio va de 0,1044 s (q3_k) a 0,3246 s (q5_1).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Nemotron-3-Diarization (GGUF, este repo) | 99,26 M | 10 ms por frame, 8 hablantes | openmdw-1.1 | GGUF | Escalera de 12 cuantizaciones con validacion palabra por palabra |
| nvidia/Nemotron-3-Diarization (base) | 99,26 M | 10 ms por frame, 8 hablantes | openmdw-1.1 | safetensors | Modelo original sin cuantizar |
| pyannote/speaker-diarization (referencia de categoria) | no disponible en la informacion | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |
| NeMo Sortformer (otras variantes) | no disponible en la informacion | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- La validacion se ha realizado sobre un unico fixture de 70,8 s con dos voces; no hay evidencia publicada sobre grabaciones mas largas, mas de dos hablantes, ruido de fondo o dominios acusticos distintos.
- q2_k falla la prueba de fidelidad (72,727 % de identidad, 36 palabras mal asignadas) y no debe usarse en produccion.
- El modo incremental de la aplicacion de escritorio rechaza cualquier archivo que no sea el q8_0 upstream o el q5_k del catalogo, con el error "Incremental speaker evidence is unavailable"; es una restriccion del catalogo de la app, no de la cuantizacion.
- El modelo no es un LLM: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier expectativa en ese sentido es un error de uso.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en idiomas concretos; la diarizacion es independiente del idioma pero no hay evaluacion al respecto.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el repositorio la etiqueta como "other" con enlace a openmdw.ai, y no se detallan en la informacion las restricciones concretas.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- El repositorio se creo y actualizo el mismo dia (2026-12-06), con una unica revision; no hay historial de mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lrq3000/Nemotron-3-Diarization-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Herramienta de cuantizacion crispasr-quantize: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo del modelo original: no disponible en la informacion proporcionada
