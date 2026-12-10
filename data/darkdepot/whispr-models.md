# darkdepot/whispr-models

## Resumen

Whispr models es una coleccion de modelos compilados en Core ML para la transcripcion local de reuniones en Apple Silicon. El repositorio, publicado por el usuario darkdepot, no contiene un modelo de lenguaje generativo propio, sino un conjunto de cuatro artefactos especializados que cubren el pipeline completo de transcripcion: reconocimiento de voz (GigaAM), diarizacion de hablantes (Nemotron 3), deteccion de actividad de voz (Silero) y limpieza de eco de microfono (LocalVQE).

La relevancia del paquete radica en su enfoque de despliegue: todos los modelos estan convertidos al formato Core ML, lo que permite ejecutarlos de forma local y con aceleracion por hardware en equipos Apple (chips M-series), sin depender de servicios en la nube. Esto resulta util para aplicaciones de transcripcion de reuniones que requieren privacidad de datos y baja latencia.

El unico modelo convertido especificamente por el autor es GigaAM v4 raw RNN-T, transformado mediante la herramienta `tools/gigaam-coreml/convert.py` en el commit `5a19d8ab5540a3f74aa67a8e566edd7d2cdc4cf0`; el resto de ficheros Core ML son copias byte a byte de los repositorios originales. El repositorio ocupa 0,9 GB y no incluye model card con especificaciones de parametros, contexto ni licencia unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos especializados: RNN-T (GigaAM) para ASR, modelo de diarizacion (Nemotron 3), detector de actividad de voz (Silero) y modelo de mejora de voz (LocalVQE) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (GigaAM validado en fp16); resto no disponible |
| Idiomas soportados | no disponible (GigaAM esta orientado a ruso segun su proyecto upstream, pero no se confirma en la informacion disponible) |
| Licencia | no disponible a nivel de repositorio; por componente: MIT (GigaAM), Apache 2.0 (LocalVQE), OpenMDW 1.1 (Nemotron 3), MIT (Silero) |
| Formato de pesos | Core ML (ficheros compilados para Apple Silicon) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo; agrega y compila artefactos existentes. El componente principal, GigaAM v4, es un modelo de reconocimiento de voz basado en arquitectura RNN-T (Recurrent Neural Network Transducer), convertido a Core ML en precision fp16 y validado por el autor. Los demas componentes son copias directas de repositorios upstream: Nemotron 3 para diarizacion (separacion de hablantes), Silero para deteccion de actividad de voz y LocalVQE para limpieza de eco de microfono.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de alineacion (RLHF/DPO) en la informacion proporcionada. La innovacion tecnica del paquete es la integracion de un pipeline completo de transcripcion en formato Core ML, optimizado para ejecucion local en Apple Silicon, junto con un inventario de tokens incluido en el repositorio.

## Capacidades

- Reconocimiento automatico de voz (ASR) mediante GigaAM v4 en formato Core ML.
- Diarizacion de hablantes mediante Nemotron 3, que permite separar quien habla en cada momento.
- Deteccion de actividad de voz (VAD) con Silero, para segmentar audio y evitar procesar silencios.
- Limpieza de eco y mejora de voz con LocalVQE, orientada a grabaciones de microfono con reverberacion.
- Ejecucion local en Apple Silicon sin conexion a servicios externos.
- Pipeline completo de transcripcion de reuniones: VAD, ASR, diarizacion y postprocesado de audio.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking.

## Casos de uso

- Transcripcion de reuniones locales en Mac: el pipeline combina Silero para segmentar el audio, GigaAM para transcribir y Nemotron 3 para atribuir cada intervencion a un hablante, todo ejecutado en el dispositivo.
- Aplicaciones de notas privadas: al ejecutarse en Core ML sobre Apple Silicon, los datos de audio no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Generacion de actas con identificacion de participantes: la diarizacion permite etiquetar cada fragmento de transcripcion con el hablante correspondiente, facilitando el resumen posterior.
- Preprocesado de audio para pipelines de ASR: LocalVQE limpia el eco del microfono antes de la transcripcion, mejorando la calidad de entrada en salas con reverberacion.
- Herramientas de accesibilidad: transcripcion en tiempo real de conversaciones para personas con dificultades auditivas, aprovechando la ejecucion local y la baja dependencia de red.
- Integracion en apps macOS/iOS: los ficheros Core ML pueden empaquetarse en aplicaciones nativas que usan la Neural Engine y la GPU del chip Apple para inferencia acelerada.
- Investigacion en procesamiento de voz: el repositorio sirve como referencia de conversion de GigaAM a Core ML y de composicion de un pipeline de voz completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: equipos Apple Silicon (chips M-series) con soporte de Core ML y Neural Engine.
- VRAM estimada: no disponible; el repositorio completo ocupa 0,9 GB, pero no se detalla el reparto por modelo ni el consumo en memoria durante la inferencia.
- GPU recomendadas: no aplica en el sentido tradicional; el despliegue esta pensado para la GPU integrada y la Neural Engine de Apple Silicon.
- Compatibilidad con GPU de consumo (NVIDIA/AMD): no disponible; el formato Core ML esta orientado al ecosistema Apple.
- Opciones de despliegue: Core ML (framework nativo de Apple); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Whispr models (este repo) | Pipeline ASR + diarizacion + VAD + mejora de voz | Core ML | Por componente (MIT, Apache 2.0, OpenMDW 1.1) | Hugging Face (darkdepot/whispr-models) |
| GigaAM (upstream) | ASR RNN-T | Pesos originales (no Core ML) | MIT | GitHub salute-developers/GigaAM |
| FluidInference localvqe-coreml | Mejora de voz | Core ML | Apache 2.0 | Hugging Face |
| FluidInference nemotron-3-diarization-coreml | Diarizacion | Core ML | OpenMDW 1.1 | Hugging Face |
| FluidInference silero-vad-coreml | VAD | Core ML | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye una licencia unificada; cada componente conserva su licencia upstream (MIT, Apache 2.0, OpenMDW 1.1), por lo que el uso comercial debe verificarse componente a componente.
- No hay model card con especificaciones de parametros, contexto ni idiomas; la informacion disponible es muy limitada.
- El pipeline esta disenado exclusivamente para Apple Silicon mediante Core ML; no es portable a otros aceleradores sin reconversion.
- El soporte de idiomas no esta confirmado en la informacion disponible; GigaAM upstream esta orientado principalmente al ruso, lo que puede limitar su uso en castellano.
- Riesgo de errores de transcripcion y de atribucion incorrecta de hablantes en audio con ruido, solapamiento de voces o acentos no cubiertos por el entrenamiento.
- La diarizacion y la mejora de voz son copias upstream sin validacion adicional documentada por el autor.
- No se documentan sesgos conocidos, pero al ser modelos de voz pueden presentar sesgos acusticos segun idioma, genero o procedencia de los hablantes.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en produccion ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/darkdepot/whispr-models
- GigaAM upstream (GitHub): https://github.com/salute-developers/GigaAM/tree/e9bbf2e773eedd217c6f0d3b89b9728c41332b7d
- LocalVQE Core ML: https://huggingface.co/FluidInference/localvqe-coreml/tree/4205430781c240397073d6f7bf676fb4c732fc12
- Nemotron 3 diarization Core ML: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml/tree/25a90f97f254428d4b30374b76af9c74fdee8327
- Silero VAD Core ML: https://huggingface.co/FluidInference/silero-vad-coreml/tree/b419383c55c110e2c9271fa6ee0ea83d03c70d96
