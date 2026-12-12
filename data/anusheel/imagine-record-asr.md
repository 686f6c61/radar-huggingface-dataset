# anusheel/imagine-record-asr

## Resumen

`anusheel/imagine-record-asr` es un repositorio de pesos preempaquetados para Metal del modelo `cohere-nano-2.0`, distribuidos como parte de Imagine Record, una aplicacion de grabacion, transcripcion y busqueda que funciona integramente en local (on-device) en macOS e iOS. Lo publica el desarrollador anusheel y no se trata de un modelo entrenado por el autor, sino de un artefacto de distribucion de pesos ya existentes, optimizado para ejecutarse sobre la GPU de los chips Apple Silicon mediante Metal.

El repositorio esta etiquetado como `automatic-speech-recognition` y su funcion es servir como dependencia de pesos del proyecto de codigo abierto Imagine Record (github.com/anusheel/record). Incluye un `manifest.json` con sumas de verificacion SHA-256 de cada fichero, lo que facilita la validacion de integridad en la descarga. El tamano del repositorio es de aproximadamente 0,9 GB.

La relevancia de este artefacto es acotada: no aporta un modelo nuevo ni resultados de evaluacion propios, sino un empaquetado orientado a despliegue local en el ecosistema Apple. Para desarrolladores que quieran integrar ASR en aplicaciones macOS/iOS sin enviar audio a la nube, puede resultar un punto de partida util, pero la informacion publica sobre arquitectura, entrenamiento y rendimiento es practicamente inexistente en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pesos derivados de `cohere-nano-2.0`; arquitectura del modelo base no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos preempaquetados para Metal, sin detallar precision) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos preempaquetados para Metal, con `manifest.json` y checksums SHA-256 (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente. La model card unicamente indica que se trata de pesos preempaquetados para Metal del modelo `cohere-nano-2.0`, orientados a ejecucion on-device en Apple Silicon. No se detalla si es un transformer encoder-decoder, un modelo CTC, un transducer ni ninguna otra variante de ASR, ni se indican parametros, capas o mecanismos de atencion.

Tampoco hay datos sobre el entrenamiento: numero de horas de audio, composicion del dataset, idiomas de entrenamiento, tecnicas de aumentacion o ajuste fino. El autor del repositorio no ha publicado informacion sobre fine-tuning propio; el artefacto parece ser una conversion o empaquetado de pesos existentes para el runtime de Imagine Record. Cualquier afirmacion sobre innovaciones tecnicas (decodificacion especulativa, atencion lineal, cuantizacion especifica) seria especulativa y no se incluye.

## Capacidades

- Reconocimiento automatico del habla (ASR) segun la etiqueta de pipeline del repositorio.
- Ejecucion on-device sobre Apple Silicon mediante Metal, sin dependencia de servicios en la nube.
- Integracion prevista con la aplicacion Imagine Record para grabacion, transcripcion y busqueda.
- Verificacion de integridad de los ficheros mediante checksums SHA-256 en `manifest.json`.
- Soporte de tool calling, agentes, vision, audio adicional, modo de razonamiento o capacidades multilingues: no disponible.

## Casos de uso

- Transcripcion local en macOS: integrar los pesos en una aplicacion de escritorio para transcribir reuniones o notas de voz sin enviar audio a servidores externos, aprovechando la ejecucion Metal en chips Apple.
- Dictado en iOS: usar el paquete como dependencia de un cliente movil que grabe y transcriba en el dispositivo, reduciendo latencia y preservando la privacidad del audio.
- Busqueda sobre grabaciones: combinar la transcripcion con un indice local de texto para permitir busqueda por palabras dentro del historial de grabaciones, tal como plantea el proyecto Imagine Record.
- Prototipado de ASR en Apple Silicon: servir como base para experimentar con pipelines de reconocimiento de voz en Metal antes de elegir un modelo definitivo.
- Aplicaciones con requisitos de privacidad estrictos: entornos sanitarios, legales o corporativos donde el audio no puede salir del dispositivo; el enfoque on-device encaja con esa restriccion.
- Distribucion verificable de pesos: el `manifest.json` con SHA-256 permite validar descargas en pipelines de build o en instaladores de aplicaciones, reduciendo el riesgo de artefactos corruptos o manipulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de pesos para Metal, la memoria se comparte con la memoria unificada del sistema Apple Silicon.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y equivalentes en iPhone/iPad) con soporte Metal; no se especifican modelos concretos ni minimos.
- Cabe en GPU consumer: si, en el sentido de que esta disenado para GPUs integradas de Apple; no se indica compatibilidad con GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime propio de Imagine Record sobre Metal; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| anusheel/imagine-record-asr | no disponible | no disponible | no disponible | Hugging Face, 0 descargas | Pesos Metal para app macOS/iOS |
| Whisper (OpenAI) | 39M–1.55B segun variante | 30 s por ventana | MIT | Hugging Face, ampliamente adoptado | Referencia ASR multilingue |
| Distil-Whisper | 756M aprox. | 30 s por ventana | MIT | Hugging Face | Version destilada de Whisper |
| Cohere `cohere-nano-2.0` | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base del que derivan los pesos |

La comparacion es limitada porque no se conocen parametros, contexto ni licencia del modelo evaluado. Whisper y Distil-Whisper se incluyen como referencias de categoria ASR, no como equivalentes directos.

## Limitaciones y advertencias

- Ausencia total de model card tecnica: no hay datos de arquitectura, entrenamiento, idiomas ni evaluacion, lo que impide valorar su calidad frente a alternativas.
- Licencia no disponible: no puede confirmarse si el uso comercial esta permitido; conviene contactar con el autor o revisar el repositorio de GitHub antes de integrarlo en produccion.
- Dependencia de un modelo base ajeno (`cohere-nano-2.0`) cuyas condiciones de uso no se detallan en este repositorio.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni de mantenimiento continuo.
- Riesgo de alucinacion y errores de transcripcion: inherente a cualquier sistema ASR; no se han publicado tasas de error (WER) que permitan acotar el riesgo.
- Idiomas soportados desconocidos: no puede asumirse cobertura del castellano ni de otras lenguas.
- Enfoque exclusivo Apple Silicon: no es portable a otros aceleradores sin trabajo adicional de conversion.
- Proyecto de autor individual: posible falta de soporte a largo plazo y de actualizaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/anusheel/imagine-record-asr
- Repositorio de codigo fuente: https://github.com/anusheel/record
