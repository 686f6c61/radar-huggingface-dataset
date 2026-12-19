# Astronaut2364/goftar-models

## Resumen

Goftar Persian ASR Models (GGML) es un repositorio de pesos cuantizados en formato GGML para reconocimiento automatico del habla (ASR) en persian (farsi), derivados de los modelos Taraneh de Aref Farhadipour, bajo licencia MIT. El repositorio lo mantiene el usuario Astronaut2364 y esta pensado para su uso con el ecosistema whisper.cpp y el proyecto Goftar.

Incluye tres variantes cuantizadas con tamanos crecientes: `ggml-taraneh-wbase-q8_0.bin` (~77 MB), `ggml-taraneh-wmedium-q5_0.bin` (~530 MB) y `ggml-taraneh-wlarge-q5_0.bin` (~1.08 GB), lo que permite elegir entre un modelo ligero para entornos con recursos limitados y variantes mayores para mayor precision. El repo ocupa 2.4 GB en total y esta etiquetado con `onnx`, `whisper`, `whisper.cpp`, `ggml`, `persian`, `goftar` y `fa`.

Su relevancia radica en ofrecer una via de despliegue local y ligera para transcripcion de audio en persian mediante whisper.cpp, sin depender de APIs externas, y con una licencia permisiva (MIT) que facilita su integracion en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), segun las etiquetas del repo |
| Parametros totales | no disponible (tres variantes: base, medium, large) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (variante base), q5_0 (variantes medium y large) |
| Idiomas soportados | persian (fa) |
| Licencia | MIT |
| Formato de pesos | GGML (.bin), compatible con whisper.cpp |

## Arquitectura y entrenamiento

El repositorio contiene pesos cuantizados en GGML de los modelos Taraneh, una familia de modelos ASR en persian desarrollada por Aref Farhadipour y publicada bajo licencia MIT. Por las etiquetas y la denominacion de los ficheros (`wbase`, `wmedium`, `wlarge`), la arquitectura subyacente corresponde a la familia Whisper, un transformer encoder-decoder disenado para transcripcion de audio.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla de la conversion a GGML y la cuantizacion (q8_0 y q5_0) para su ejecucion con whisper.cpp.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en persian.
- Ejecucion local mediante whisper.cpp y el formato GGML.
- Tres variantes con distintos compromisos entre tamano y precision: base (q8_0), medium (q5_0) y large (q5_0).
- Compatibilidad con el ecosistema whisper.cpp, lo que permite integracion en aplicaciones de escritorio, moviles y servidores sin GPU dedicada.
- Soporte de un unico idioma: persian (fa).
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones y entrevistas en persian: las variantes medium y large permiten transcribir audio de forma local con buena calidad, sin enviar datos a servicios en la nube.
- Subtitulado de video en persian: la variante large (~1.08 GB) es adecuada para generar subtitulos en pipelines de postproduccion donde se prioriza precision sobre velocidad.
- Asistentes de voz en aplicaciones moviles o de escritorio: la variante base (~77 MB) permite integrar transcripcion en persian en dispositivos con recursos limitados mediante whisper.cpp.
- Procesamiento de call centers: transcripcion por lotes de grabaciones de atencion al cliente en persian para analisis de calidad y cumplimiento.
- Indexacion y busqueda de contenido audiovisual en persian: convertir archivos de audio a texto para alimentar motores de busqueda o sistemas de recuperacion.
- Herramientas de accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en contenido en persian, ejecutandose de forma local.
- Pipelines de investigacion en PLN persian: generacion de corpus transcritos para entrenamiento o evaluacion de modelos de lenguaje en farsi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros, la variante base (~77 MB) cabe en CPU y en cualquier GPU consumer, la medium (~530 MB) requiere alrededor de 1 GB de memoria en cuantizacion q5_0, y la large (~1.08 GB) alrededor de 2 GB, aunque estas cifras son estimaciones basadas en el tamano de los pesos.
- GPU recomendadas: no disponible; whisper.cpp esta optimizado para ejecucion en CPU, con soporte opcional de GPU.
- Cabe en GPU consumer: si, las tres variantes caben en GPUs consumer de gama media y baja (por ejemplo, RTX 3060 o superiores), aunque la ejecucion en CPU es viable.
- Opciones de despliegue: whisper.cpp (formato GGML nativo), y el proyecto Goftar mencionado en la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Goftar Persian ASR (GGML) | no disponible (base/medium/large) | no disponible | persian (fa) | MIT | GGML |
| Whisper original (OpenAI) | 39M a 1.55B segun variante | 30 s de audio por ventana | multilingue (99 idiomas) | MIT | PyTorch, GGML |
| Taraneh (modelo origen) | no disponible | no disponible | persian (fa) | MIT | no disponible |

Goftar se diferencia de Whisper original por estar especializado en persian y distribuido ya cuantizado en GGML. Respecto a Taraneh, Goftar es una conversion a GGML de esos mismos pesos, no un modelo nuevo. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en persian (fa); no se documenta soporte para otros idiomas.
- No se han publicado benchmarks ni evaluaciones de calidad (WER), por lo que el rendimiento real frente a Whisper original o Taraneh no es verificable con los datos disponibles.
- Riesgo de alucinacion y errores de transcripcion inherente a los modelos ASR, especialmente en audio con ruido, acentos marcados o vocabulario tecnico.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo origen Taraneh y del proyecto Goftar antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido ampliamente validado por la comunidad.
- La model card es muy breve y no documenta detalles de entrenamiento, evaluacion ni limitaciones conocidas.
- La fecha de creacion del repositorio es posterior a la fecha actual en algunos contextos de consulta, lo que puede indicar metadatos inconsistentes; conviene verificar la integridad de los ficheros antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Astronaut2364/goftar-models
- Proyecto Goftar: https://github.com/benastronaut2009/Goftar
- Perfil del autor de los modelos Taraneh: https://huggingface.co/areffarhadi
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
