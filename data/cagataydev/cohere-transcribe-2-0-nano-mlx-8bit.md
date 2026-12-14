# cagataydev/cohere-transcribe-2.0-nano-mlx-8bit

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Cohere Labs, disenado para transcripcion de audio a texto multilingue. Esta ficha concreta corresponde a la version cuantizada a 8 bits en formato MLX, publicada por el usuario cagataydev, que adapta el modelo original para su ejecucion eficiente en hardware de Apple (chips M-series) mediante el framework MLX y la libreria mlx-audio.

El modelo base resuelve el problema de la transcripcion automatica de voz en 14 idiomas, incluyendo espanol, ingles, aleman, frances, japones, coreano y chino, entre otros. La version cuantizada reduce el peso del repositorio a 565 MB, lo que la hace viable para despliegue en dispositivos con recursos limitados, como portatiles con Apple Silicon o incluso entornos iOS, segun indica el autor en las etiquetas.

La relevancia de esta variante radica en que mantiene la precision del modelo original (4,1 % de tasa de error de palabras en ingles, identica a la version sin cuantizar) mientras reduce el coste de memoria y almacenamiento. La licencia Apache 2.0 facilita su uso comercial. No se dispone de datos sobre arquitectura interna, numero de parametros ni longitud de contexto en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); existe variante de 4 bits publicada por el mismo autor |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 0,6 GB (pesos cuantizados de 565 MB) |
| Libreria | mlx / mlx-audio |
| Pipeline | automatic-speech-recognition |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card de esta version unicamente describe el proceso de conversion: el modelo original de Cohere Labs fue transformado al formato MLX y cuantizado a 8 bits. No se detallan el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado.

La innovacion tecnica destacable de esta publicacion es la propia cuantizacion para MLX, que permite ejecutar el modelo en hardware de Apple con una huella de memoria reducida. El autor reporta que la cuantizacion a 8 bits no degrada la precision respecto al modelo original en la metrica evaluada (tasa de error de palabras en ingles), lo que sugiere que el proceso de cuantizacion fue conservador.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica del idioma: el modelo puede identificar el idioma del audio y transcribir en consecuencia, segun el ejemplo de uso con `language="auto"`.
- Procesamiento de audio limpio y frases leidas: la evaluacion reportada se realizo sobre el conjunto FLEURS, compuesto por oraciones leidas en audio limpio.
- Ejecucion en dispositivos Apple: gracias al formato MLX y a la libreria mlx-audio, el modelo puede ejecutarse en chips M-series e iOS.
- No se dispone de informacion sobre soporte de tool calling, agentes, vision, audio mas alla de ASR, ni modos de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones en espanol e ingles: el modelo puede convertir grabaciones de audio en texto para actas o resumenes, aprovechando su soporte para ambos idiomas y su ejecucion local en Mac.
- Subtitulado automatico de contenido audiovisual: con 14 idiomas soportados, puede generar subtitulos para videos en multiples lenguas, aunque la evaluacion se limita a audio limpio, por lo que requeriria validacion en audio con ruido.
- Notas de voz en aplicaciones iOS: la etiqueta `ios` y el formato MLX sugieren viabilidad para integrar transcripcion en apps nativas de Apple sin depender de la nube.
- Asistentes de voz locales: al ejecutarse en hardware de Apple con 565 MB de pesos, puede integrarse en pipelines de voz que requieran privacidad y baja latencia sin conexion.
- Investigacion en ASR multilingue: util como linea base cuantizada para comparar el impacto de la cuantizacion en la precision de transcripcion en distintos idiomas.
- Prototipado rapido en portatiles Apple Silicon: desarrolladores que necesiten un motor ASR ligero para pruebas de concepto pueden cargarlo con `mlx_audio.stt.load` en pocas lineas.
- Transcripcion de entrevistas o podcasts en varios idiomas: el modelo puede procesar audio de una sola pista y detectar el idioma automaticamente, util para contenido multilingue.

## Benchmarks y rendimiento

La unica metrica publicada en la informacion disponible es la tasa de error de palabras (WER) en ingles, medida con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test FLEURS, con audio limpio y frases leidas, ignorando mayusculas y puntuacion.

| Version | WER ingles |
|---|---|
| Original sin cuantizar | 4,1 % |
| 8 bits (esta version) | 4,1 % |
| 4 bits | 4,0 % |

El autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks para otros idiomas ni para tareas distintas de ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamano de los pesos es de 565 MB en 8 bits, por lo que la huella de memoria en inferencia sera superior pero previsiblemente manejable en equipos con memoria unificada de 8 GB o mas.
- GPU recomendadas: hardware de Apple con chip M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra), dado que el formato es MLX. No se mencionan GPU NVIDIA en la informacion disponible.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se dispone de informacion sobre compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-audio (libreria principal), con carga mediante `mlx_audio.stt.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. Como referencia, el propio autor publica una variante de 4 bits del mismo modelo (365 MB), con WER de 4,0 % en ingles, practicamente identico al de esta version de 8 bits. No se conocen otras alternativas ASR con datos verificables en esta ficha.

| Modelo | Parametros | Contexto | WER ingles (FLEURS) | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano MLX 8-bit (esta version) | no disponible | no disponible | 4,1 % | Apache 2.0 | MLX safetensors |
| Cohere Transcribe 2.0 Nano MLX 4-bit | no disponible | no disponible | 4,0 % | Apache 2.0 | MLX safetensors |
| Cohere Transcribe 2.0 Nano original | no disponible | no disponible | 4,1 % | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La evaluacion de precision se limita a ingles y a audio limpio de frases leidas (FLEURS); no hay datos sobre rendimiento en audio con ruido, acentos marcados, habla espontanea o los otros 13 idiomas.
- Con solo 100 clips por conjunto de test, las diferencias de aproximadamente un punto porcentual pueden ser ruido estadistico, segun advierte el propio autor.
- No se dispone de informacion sobre sesgos demograficos, linguisticos o de otro tipo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en ASR, este riesgo se manifiesta como transcripciones inventadas en segmentos de silencio o ruido, pero no hay datos al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base CohereLabs/cohere-transcribe-2.0-nano, ya que esta version hereda la licencia del original.
- Dependencia del ecosistema Apple: el formato MLX limita su despliegue a hardware y software de Apple; no es directamente utilizable en entornos NVIDIA o CPU genericos sin conversion adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/cohere-transcribe-2.0-nano-mlx-8bit
- Variante de 4 bits: https://huggingface.co/cagataydev/cohere-transcribe-2.0-nano-mlx-4bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Libreria mlx-audio: no disponible en la informacion proporcionada
- Paper o blog de Cohere Labs: no disponible en la informacion proporcionada
