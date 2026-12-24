# monokern/wolfgang-nemotron-3-diarization

## Resumen

`monokern/wolfgang-nemotron-3-diarization` es un repositorio de distribucion que contiene los ficheros Core ML del modelo de diarizacion de hablantes Nemotron 3 Diarization de NVIDIA, empaquetados para la app macOS Wolfgang, que transcribe audio de forma local en el propio ordenador. No es un modelo entrenado desde cero: se trata de una copia sin modificar de la conversion a Core ML realizada por Fluid Inference (preset `fast128`) del modelo original `nvidia/Nemotron-3-Diarization`.

El objetivo del repositorio es garantizar que la aplicacion Wolfgang descargue siempre la version exacta que se probo, fijada al commit `25a90f97f254428d4b30374b76af9c74fdee8327` del repositorio de FluidInference. Es relevante para desarrolladores que necesiten ejecutar diarizacion de hablantes en Apple Silicon sin depender de frameworks de Python ni de servicios en la nube, dentro de un flujo de transcripcion de audio en local.

El repo ocupa 0,2 GB y no publica pipeline, idiomas ni metricas propias; toda la informacion tecnica del modelo subyacente debe consultarse en la model card de NVIDIA. La licencia declarada es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: nvidia/Nemotron-3-Diarization, convertido a Core ML) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (conversion Core ML con preset `fast128`; no se detalla el tipo de precision) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | Core ML (paquete `.mlpackage`/`.mlmodelc` propio de Apple) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo original `nvidia/Nemotron-3-Diarization`: no se especifican tipo de red (transformer, convolucional, híbrido u otro), numero de parametros, datos de entrenamiento, tokens procesados ni si hubo etapas de ajuste fino o aprendizaje por refuerzo. Lo unico documentado es que el modelo realiza diarizacion de hablantes, es decir, segmentacion de audio en turnos e identificacion de quien habla en cada uno.

El artefacto distribuido en este repo es una conversion a Core ML realizada por Fluid Inference con el preset `fast128`, pensada para inferencia en Apple Silicon. El autor indica que los ficheros son copias sin modificar del repositorio `FluidInference/nemotron-3-diarization-coreml`, fijadas a un commit concreto para reproducibilidad. No se proporcionan detalles sobre tecnicas de optimizacion aplicadas durante la conversion (cuantizacion a pallets, poda o fusion de operadores) mas alla del nombre del preset.

## Capacidades

- Diarizacion de hablantes: identificacion y segmentacion de quien habla en grabaciones de audio.
- Ejecucion local en Apple Silicon mediante Core ML, sin necesidad de GPU dedicada ni de conexion a servicios externos.
- Integracion dentro de un flujo de transcripcion de audio en macOS (app Wolfgang).
- No se documenta soporte de generacion de texto, vision, tool calling, agentes ni modo de razonamiento, dado que el modelo es especificamente de audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local en macOS con separacion de interlocutores: la app Wolfgang usa estos ficheros Core ML para etiquetar turnos de habla mientras transcribe, de modo que el usuario obtiene actas o notas con cada participante identificado sin enviar el audio a la nube.
- Actas de reuniones y entrevistas: procesar grabaciones de varias personas y asociar cada fragmento de texto a un hablante, util para generar resumenes y registros de decisiones.
- Investigacion cualitativa y periodismo: etiquetar entrevistas largas en local para cumplir requisitos de confidencialidad de las fuentes, aprovechando que no hay salida de audio hacia servidores externos.
- Documentacion clinica o legal con datos sensibles: la inferencia local con Core ML reduce la exposicion de datos de pacientes o clientes al mantener todo el procesado en el dispositivo.
- Pipelines de accesibilidad: generar subtitulos o transcripciones con identificacion de hablantes en aplicaciones de accesibilidad para macOS.
- Reproduccion de experimentos: desarrolladores que quieran replicar exactamente la salida de Wolfgang pueden fijar el commit de este repo y evitar variaciones de version en la conversion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de error de diarizacion (DER), latencia ni throughput; remite al repositorio original de NVIDIA para resultados y descripcion del modelo.

## Requisitos de hardware

- Pensado para Apple Silicon (ARM64) mediante Core ML; no se documentan requisitos para GPU NVIDIA ni CPU x86.
- VRAM: no disponible; el repo ocupa 0,2 GB en disco, lo que sugiere un consumo de memoria reducido, pero no se confirma.
- Encaja en equipos consumer con chip de la serie M de Apple, al no requerir GPU dedicada.
- Despliegue: inferencia integrada en la app macOS Wolfgang; opciones alternativas como vLLM, llama.cpp, Ollama o TGI no aplican a un paquete Core ML.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | wolfgang-nemotron-3-diarization | FluidInference/nemotron-3-diarization-coreml | nvidia/Nemotron-3-Diarization |
|---|---|---|---|
| Origen | Copia fijada por monokern | Conversion original a Core ML | Modelo base de NVIDIA |
| Formato | Core ML | Core ML | no disponible |
| Preset de conversion | fast128 | fast128 | no aplica |
| Licencia | OpenMDW 1.1 | OpenMDW 1.1 (segun cascada) | OpenMDW 1.1 (segun cascada) |
| Uso previsto | Empaquetado para la app Wolfgang | Conversion reutilizable | Modelo de diarizacion |
| Tamano del repo | 0,2 GB | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo propio del autor: cualquier limitacion de precision, sesgo o calidad de diarizacion proviene del modelo base de NVIDIA, cuya documentacion no se ha incluido en la informacion proporcionada.
- No se especifican idiomas soportados; el rendimiento en castellano u otros idiomas queda sin verificar.
- Al ser un paquete Core ML, depende del ecosistema Apple y no es portable a Linux o Windows sin conversion adicional.
- El preset `fast128` implica una optimizacion agresiva de velocidad; no hay datos publicados sobre el impacto en precision frente a la conversion original.
- Licencia OpenMDW 1.1: deben revisarse las condiciones del acuerdo antes de uso comercial o redistribucion; el repo incluye el archivo `LICENSE`.
- Riesgo de asignacion incorrecta de hablantes en audio con solapamiento, ruido o voces similares, comportamiento comun en diarizacion, aunque no se cuantifica en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/monokern/wolfgang-nemotron-3-diarization
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Diarization
- Conversion Core ML de Fluid Inference: https://huggingface.co/FluidInference/nemotron-3-diarization-coreml
- App Wolfgang (transcripcion): https://monokern.app/wolfgang-transcription
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Commit de referencia: `25a90f97f254428d4b30374b76af9c74fdee8327`
