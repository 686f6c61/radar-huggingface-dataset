# DanteTrinh/echonus-nemotron3-diar-int8

## Resumen

Echonus Nemotron3 Diar int8 es una cuantizacion dinamica a int8 del export ONNX del modelo Nemotron 3 Diarization de NVIDIA (Streaming Sortformer v3), una arquitectura especializada en diarizacion de hablantes en tiempo real. No se trata de un modelo de lenguaje generativo, sino de un sistema de segmentacion de audio que identifica quien habla en cada momento de una senal de voz. El autor de esta version es DanteTrinh, que lo publica como componente del detector de crosstalk (solapamiento de voces) de su aplicacion echo-minutes; no es un lanzamiento oficial de NVIDIA.

El modelo base, Nemotron 3 Diarization, emplea la arquitectura Streaming Sortformer, disenada para procesar audio de forma continua y asignar etiquetas de hablante a cada frame. Esta version int8 reduce el peso del fichero de 402 MB a 107 MB y, segun las mediciones del autor sobre una reunion de 19 minutos en un Apple M4 Pro con ONNX Runtime en CPU, resulta aproximadamente el doble de rapida que la version fp32 sin cambiar las marcas de crosstalk detectadas.

Su relevancia practica es acotada pero clara: permite ejecutar diarizacion de hablantes en CPU con un consumo de memoria bajo, lo que facilita integrarla en aplicaciones de transcripcion de reuniones, actas automaticas o analisis de conversaciones sin depender de GPU. La licencia OpenMDW-1.1 se hereda del modelo original de NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Streaming Sortformer v3 (modelo base Nemotron 3 Diarization de NVIDIA) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en streaming) |
| Tipos de cuantizacion | int8 dinamica (QInt8 en pesos de MatMul y Gemm) |
| Idiomas soportados | no disponible (la diarizacion es independiente del idioma) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | ONNX (nemotron3_diar_v3_int8.onnx) |

## Arquitectura y entrenamiento

El modelo base es Streaming Sortformer v3, una arquitectura orientada a diarizacion de hablantes en flujo continuo. A diferencia de los transformers de texto, trabaja sobre representaciones de audio y produce etiquetas de hablante por frame, lo que permite identificar turnos de palabra y solapamientos en tiempo real. Esta publicacion no incluye detalles sobre el numero de parametros, los datos de entrenamiento ni el proceso de ajuste del modelo original; esa informacion corresponde a la model card de NVIDIA.

La aportacion de esta version es exclusivamente de compresion: se parte del export ONNX generado por el proyecto altunenes/parakeet-rs (fichero nemotron3_diar_v3.onnx, revision 664cc742197053fa11afd12f5100749fb8000181) y se aplica cuantizacion dinamica con onnxruntime.quantization.quantize_dynamic (onnxruntime 1.32.0), asignando QInt8 a los pesos de las operaciones MatMul y Gemm. La receta concreta esta en quant.py dentro del repositorio echo-minutes (workflow/changes/nemotron-int8/). No hay reentrenamiento ni fine-tuning: los pesos proceden integramente de NVIDIA.

## Capacidades

- Diarizacion de hablantes en streaming: asigna etiquetas de hablante a lo largo de una senal de audio continua.
- Deteccion de crosstalk: identifica solapamientos de voz entre hablantes, uso principal en la aplicacion echo-minutes.
- Procesamiento en CPU: el export ONNX con int8 esta pensado para ejecucion sin GPU mediante ONNX Runtime.
- Inferencia en tiempo real: la naturaleza streaming del modelo base permite procesar audio segun llega.
- Independencia del idioma: al operar sobre caracteristicas acusticas, no depende de un vocabulario concreto (aunque no se detallan idiomas validados).
- No soporta generacion de texto, tool calling, agentes ni vision; es un modelo puramente de audio.

## Casos de uso

- Actas de reunion automaticas: el modelo segmenta quien habla en cada momento y alimenta un pipeline de transcripcion (por ejemplo, con un ASR aparte) para atribuir cada frase a su interlocutor.
- Deteccion de solapamiento en llamadas: integrado como detector de crosstalk, permite marcar momentos en los que dos o mas participantes hablan a la vez, util para analisis de calidad de reuniones.
- Analisis de entrevistas y focus groups: separa las intervenciones de entrevistador y entrevistados para facilitar el analisis cualitativo posterior.
- Moderacion y analisis de contact centers: identifica turnos de agente y cliente en grabaciones de atencion telefonica para metricas de tiempo de habla y solapamientos.
- Subtitulado con etiquetas de hablante: en herramientas de subtitulado en directo, anade la identidad del hablante a cada linea sin requerir GPU en el equipo del usuario.
- Procesamiento por lotes en servidores sin GPU: al ocupar 107 MB y ejecutarse en CPU con ONNX Runtime, encaja en entornos de bajo coste para diarizar archivos de audio de forma masiva.
- Aplicaciones de accesibilidad: resalta visualmente quien habla en transcripciones en vivo para personas con dificultades auditivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (DER, MMLU, etc.) en la informacion disponible. El autor unicamente aporta una comprobacion comparativa contra fp32 sobre una reunion de 19 minutos en un Apple M4 Pro con ONNX Runtime 1.31.0 en CPU:

| Metrica | int8 | fp32 |
|---|---|---|
| Tamano del fichero | 107 MB | 402 MB |
| Velocidad relativa | ~2x mas rapido | referencia |
| Coincidencia de crosstalk detectado | identica | identica |

## Requisitos de hardware

- VRAM estimada: no aplica en el modo documentado; el modelo se ejecuta en CPU mediante ONNX Runtime.
- Memoria RAM: el fichero pesa 107 MB, por lo que la huella en memoria es reducida y cabe en equipos modestos.
- GPU recomendadas: no se documentan; al ser un export ONNX podria ejecutarse con proveedores de ejecucion GPU de ONNX Runtime, pero no hay datos de rendimiento.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, aunque el caso de uso validado es CPU.
- Opciones de despliegue: ONNX Runtime (version 1.31.0 o superior segun la prueba del autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 2x mas rapido que fp32 en CPU Apple M4 Pro para una reunion de 19 minutos; no se publican valores absolutos de latencia ni de factor en tiempo real.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Echonus Nemotron3 Diar int8 (este) | ONNX int8 | 107 MB | streaming | OpenMDW-1.1 | Cuantizacion no oficial, 2x mas rapido que fp32 |
| Nemotron 3 Diarization (NVIDIA) | original | no disponible | streaming | OpenMDW-1.1 | Modelo base oficial, sin cuantizar |
| Export ONNX fp32 de parakeet-rs | ONNX fp32 | 402 MB | streaming | heredada de NVIDIA | Referencia de precision completa |

No se dispone de datos de otros sistemas de diarizacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA: el autor declina responsabilidad sobre pesos y licencia, que pertenecen a NVIDIA.
- La cuantizacion int8 puede degradar la precision en escenarios distintos al probado; la validacion se limita a una unica reunion de 19 minutos.
- No se documentan sesgos, tasas de error de diarizacion (DER) ni comportamiento con acentos, ruido o numero elevado de hablantes; hay que remitirse a la model card de NVIDIA.
- No hay informacion sobre idiomas validados ni sobre el maximo de hablantes simultaneos soportado.
- La licencia OpenMDW-1.1 impone sus propios terminos; debe revisarse antes de un uso comercial.
- Al ser un modelo de audio, no sirve para generacion de texto ni tareas de lenguaje; requiere un ASR separado si se necesita transcripcion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DanteTrinh/echonus-nemotron3-diar-int8
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Export ONNX de origen (parakeet-rs): https://huggingface.co/altunenes/parakeet-rs
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
