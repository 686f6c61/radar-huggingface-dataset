# beast429/kotoba-cohere-transcribe-nano-onnx

## Resumen

`beast429/kotoba-cohere-transcribe-nano-onnx` es un espejo sin modificaciones del export ONNX en int8 del modelo de reconocimiento automático del habla (ASR) `CohereLabs/cohere-transcribe-2.0-nano`, desarrollado originalmente por Cohere Labs y exportado a ONNX por el proyecto k2-fsa/sherpa-onnx. El repositorio no aporta pesos nuevos: redistribuye los ficheros del archivo oficial `sherpa-onnx-cohere-transcribe-2.0-nano-int8.tar.bz2` descomprimidos, de modo que aplicaciones móviles puedan descargarlos uno a uno con soporte de reanudación.

El modelo resuelve transcripción de voz a texto en entornos con recursos limitados, ya que la cuantización int8 reduce el peso total a aproximadamente 1 GB (754 MB de encoder y 200 MB de decoder). Su relevancia práctica radica en que permite desplegar ASR offline mediante la librería sherpa-onnx en dispositivos sin GPU dedicada, con licencia Apache 2.0 tanto del modelo base como del export.

La información disponible en el repositorio es escasa: no se publican parámetros totales, longitud de contexto, idiomas soportados ni resultados de benchmarks. La ficha refleja únicamente los datos verificables del mirror y del export.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Cohere Transcribe 2.0 nano; export con encoder y decoder ONNX separados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8): `cohere-encoder.int8.onnx`, `cohere-decoder.int8.onnx`, `tokens.txt` |

## Arquitectura y entrenamiento

El repositorio es un espejo sin modificaciones del export ONNX int8 de `CohereLabs/cohere-transcribe-2.0-nano`. El export se generó con el script `scripts/cohere_transcribe/v2/export_onnx.py` del proyecto sherpa-onnx (añadido en el commit `6c0b71b67a56dfde0ceb08e41789e66419818583`), a partir de la revisión upstream `d99838e261282b5198596c33d7a106ca66230ff0`.

Los artefactos se distribuyen como encoder y decoder ONNX independientes más un fichero `tokens.txt` de 207.432 bytes. El archivo original del release de GitHub ocupa 515.904.224 bytes (sha256 `9ebcb7a6e2717f685111d515e39e872bc54e9c2bd45c2b16a52e8b619b9cafb3`); en este repositorio los ficheros se almacenan descomprimidos para permitir descargas parciales con reanudación. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de ajuste (RLHF/DPO) del modelo base.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) mediante la librería sherpa-onnx.
- Inferencia offline con el reconocedor `OfflineRecognizer` de sherpa-onnx, configurado con `--cohere-transcribe-encoder`, `--cohere-transcribe-decoder` y `--tokens`.
- Ejecución con pesos cuantizados a int8, orientada a dispositivos con memoria limitada.
- Descarga por ficheros individuales con soporte de reanudación, pensada para aplicaciones móviles.
- No se documentan capacidades de traducción, diarización, timestamps, tool calling, agentes ni multilingüismo en la información disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el modelo se integra con sherpa-onnx en iOS o Android y procesa audio localmente sin enviar datos a la nube, aprovechando el tamaño reducido del encoder int8 (754 MB) y la descarga por ficheros con reanudación.
- Subtitulado y actas de reuniones en local: un pipeline de escritorio con sherpa-onnx puede transcribir grabaciones de audio almacenadas en disco sin GPU, usando el decoder int8 de 200 MB.
- Asistentes de voz embebidos: en dispositivos IoT o Raspberry Pi con memoria restringida, el export int8 permite reconocimiento de comandos y dictado sin depender de servicios externos.
- Procesamiento por lotes de archivos de audio: en servidores CPU, el reconocedor offline de sherpa-onnx puede transcribir colas de grabaciones (podcasts, llamadas, entrevistas) con un coste de memoria predecible.
- Accesibilidad: aplicaciones de dictado para personas con movilidad reducida que requieren transcripción local y sin conexión.
- Archivado y búsqueda de audio: transcripción previa de grabaciones para indexar contenido textual en sistemas de gestión documental, con la ventaja de que la licencia Apache 2.0 permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB de pesos int8 (754 MB de encoder + 200 MB de decoder); se requiere memoria adicional para buffers de activación, no cuantificada en la información disponible.
- GPU recomendadas: no se especifican; el export ONNX int8 está orientado a ejecución en CPU y dispositivos móviles.
- Compatibilidad con GPU de consumo: no se documenta; al ser ONNX int8 y estar pensado para sherpa-onnx, el escenario principal es CPU.
- Opciones de despliegue: sherpa-onnx (`OfflineRecognizer` con `--cohere-transcribe-encoder`, `--cohere-transcribe-decoder`, `--tokens`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas ASR como Whisper o modelos de la familia sherpa-onnx.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| beast429/kotoba-cohere-transcribe-nano-onnx | no disponible | no disponible | Apache 2.0 | Hugging Face (mirror ONNX int8) |
| CohereLabs/cohere-transcribe-2.0-nano | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas ASR comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier defecto o limitación del modelo base `CohereLabs/cohere-transcribe-2.0-nano` se hereda tal cual.
- No se documentan idiomas soportados; no se puede asumir cobertura multilingüe sin verificar el modelo base.
- No se publican benchmarks ni métricas de error (WER/CER), por lo que el rendimiento real es desconocido.
- La cuantización int8 puede degradar la precisión respecto a los pesos originales; no se cuantifica esa pérdida.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos del modelo ASR.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-20; es un mirror reciente sin validación comunitaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de copyright de Cohere Labs y de los autores de sherpa-onnx.
- El tamaño del repo (1.0 GB) implica descargas pesadas en entornos móviles; el soporte de reanudación mitiga pero no elimina ese coste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/beast429/kotoba-cohere-transcribe-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Archivo original del export int8: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-cohere-transcribe-2.0-nano-int8.tar.bz2
- Script de exportación: `scripts/cohere_transcribe/v2/export_onnx.py` en el repositorio de sherpa-onnx (commit `6c0b71b67a56dfde0ceb08e41789e66419818583`)
