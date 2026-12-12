# giuseppe-trisciuoglio/wav2vec2-xlsr-53-italian-ctc-coreml

## Resumen

`wav2vec2-xlsr-53-italian-ctc-coreml` es una conversion a Core ML del modelo `jonatasgrosman/wav2vec2-large-xlsr-53-italian`, un wav2vec2 grande preentrenado con XLS-R 53 y afinado para reconocimiento de voz en italiano. La publica el usuario giuseppe-trisciuoglio y su proposito no es transcribir audio de forma autonoma, sino actuar como alineador forzado CTC: a partir de un audio y su transcripcion, devuelve marcas temporales a nivel de palabra.

El modelo resuelve un problema concreto en macOS: muchos backends de transcripcion no generan timings por palabra, lo que impide atribuir hablantes palabra a palabra. Esta version empaqueta el modelo en formato `mlprogram` fp16 con una ventana fija de 20 segundos, de modo que puede ejecutarse de forma nativa en el ecosistema Core ML de Apple.

La relevancia es practica y acotada: es una pieza de infraestructura para pipelines de diarizacion y subtitulado en italiano sobre macOS, no un modelo generalista. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache-2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer convolucional + encoder transformer, cabeza CTC) |
| Parametros totales | no disponible (modelo base wav2vec2-large; el repo pesa 0,6 GB en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana fija de 20 s de audio (320000 muestras a 16000 Hz, 999 frames de 320 muestras) |
| Tipos de cuantizacion | fp16 (conversion Core ML); no se documentan otras |
| Idiomas soportados | italiano unicamente |
| Licencia | apache-2.0 |
| Formato de pesos | Core ML `mlprogram` compilado (`ctc.mlmodelc/`) mas `alignment.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es wav2vec2-large, un modelo de reconocimiento de voz que combina un extractor de caracteristicas convolucional con un encoder transformer y una cabeza de clasificacion CTC. El modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-italian` parte de XLS-R 53, el checkpoint multilingue de wav2vec2 preentrenado sobre audio de 53 idiomas, y fue afinado para italiano. La model card de esta conversion no detalla el volumen de datos de ese afinado ni si hubo pasos de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aqui.

La innovacion de esta ficha es la conversion, no el entrenamiento. Se realizo con `coremltools` en formato `mlprogram`, precision fp16 y objetivo macOS 15, y se compilo con `xcrun coremlcompiler`. La entrada es un tensor `waveform` float32 de forma `[1, 320000]` con media cero y varianza unitaria, y la salida es `log_probabilities` float32 de forma `[1, 999, 44]` con log-probabilidades. El fichero `alignment.json` aporta el vocabulario, el id de blank, el delimitador de palabra, el stride de frame y la procedencia. La ventana es fija: audios mas largos deben trocearse antes de la inferencia.

## Capacidades

- Alineacion forzada CTC: dados un audio y su transcripcion, produce timings a nivel de palabra.
- Atribucion de hablantes palabra a palabra cuando se combina con un backend de diarizacion.
- Generacion de subtitulos con marcas temporales precisas para contenido en italiano.
- Procesamiento de audio en italiano a 16000 Hz dentro de ventanas de 20 segundos.
- Inferencia nativa en macOS mediante Core ML, sin dependencia de PyTorch en tiempo de ejecucion.
- No realiza transcripcion autonoma: requiere la transcripcion como entrada.
- No soporta tool calling, agentes ni razonamiento multi-paso.
- No soporta otros idiomas distintos del italiano.

## Casos de uso

- Subtitulado de video en italiano: se transcribe el audio con un backend ASR y se pasa por este alineador para obtener los tiempos de cada palabra y generar subtitulos sincronizados.
- Diarizacion con atribucion por palabra: tras separar hablantes, el alineador permite asignar cada palabra del texto a un hablante concreto en entrevistas o reuniones.
- Post-procesado de transcripciones en macOS: se integra en aplicaciones nativas que ya usan Core ML y necesitan timings que el motor de transcripcion no proporciona.
- Analisis de locuciones en doblaje y audiodescripcion: permite medir la duracion exacta de cada palabra para ajustar sincronia en produccion audiovisual italiana.
- Indexacion y busqueda de audio: los timings por palabra permiten construir indices que enlazan terminos del texto con posiciones exactas en el audio.
- Control de calidad de transcripciones: comparar los timings generados con los esperados ayuda a detectar desalineaciones o errores de segmentacion en pipelines ASR en produccion.
- Investigacion en fonetica y prosodia: extraer fronteras de palabra alineadas con la senal para estudios sobre habla italiana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia exclusivamente en macOS 15 o superior mediante Core ML; no se documenta soporte en otras plataformas.
- VRAM estimada: no disponible. El modelo ocupa 0,6 GB en el repositorio, con pesos fp16; el consumo en memoria unificada de Apple Silicon sera del orden de ese tamano mas overhead del runtime.
- GPU recomendadas: no disponible. Al ser Core ML, se ejecuta sobre las unidades Neural Engine, GPU o CPU de los equipos Apple; no aplica la seleccion de GPUs NVIDIA.
- Cabe en hardware de consumo Apple Silicon; no se documenta compatibilidad con GPUs de escritorio convencionales.
- Opciones de despliegue: Core ML (`ctc.mlmodelc` compilado) con `xcrun coremlcompiler`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `giuseppe-trisciuoglio/wav2vec2-xlsr-53-italian-ctc-coreml` | Alineador CTC (Core ML) | Italiano | Ventana fija de 20 s | Apache-2.0 | Hugging Face |
| `jonatasgrosman/wav2vec2-large-xlsr-53-italian` | ASR wav2vec2 (PyTorch) | Italiano | no disponible | Apache-2.0 | Hugging Face |
| Otros alineadores CTC basados en wav2vec2 | Alineador CTC | Segun checkpoint | no disponible | Segun checkpoint | no disponible |

La diferencia principal frente al modelo original es el formato y el proposito: el modelo de jonatasgrosman realiza reconocimiento de voz, mientras que esta conversion esta pensada como alineador forzado dentro del ecosistema Apple. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Solo procesa italiano; texto con caracteres fuera del vocabulario (digitos, simbolos) no se alinea y debe interpolarse en el codigo llamador.
- Requiere la transcripcion como entrada; no transcribe audio por si mismo.
- Ventana fija de 20 segundos: los audios mas largos deben segmentarse, lo que puede introducir errores en las fronteras.
- Dependencia de macOS 15 y Core ML; no es portable a Linux ni a Windows sin reconversion.
- Riesgo de alineaciones incorrectas en audio con ruido, solapamiento de hablantes o pronunciacion atipica, heredado del modelo base.
- No se documentan sesgos especificos del modelo base ni del proceso de conversion.
- Licencia Apache-2.0, que permite uso comercial; conviene conservar el aviso de licencia y la atribucion al modelo original.
- Repositorio con cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/giuseppe-trisciuoglio/wav2vec2-xlsr-53-italian-ctc-coreml
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-italian
- Revision del modelo base citada: `dab04a3e00d8326052f3fb22a6ff276b822f6131`
- Paper de wav2vec 2.0: no disponible en la informacion proporcionada
- Paper de XLS-R: no disponible en la informacion proporcionada
- Documentacion de Core ML y coremltools: no disponible en la informacion proporcionada
