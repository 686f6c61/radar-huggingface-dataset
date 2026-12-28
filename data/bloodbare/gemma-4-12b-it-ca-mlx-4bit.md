# bloodbare/gemma-4-12B-it-ca-mlx-4bit

## Resumen

`bloodbare/gemma-4-12B-it-ca-mlx-4bit` es una cuantizacion de 4 bits en formato Apple MLX del modelo `bloodbare/gemma-4-12B-it-ca`, un ajuste fino de Gemma 4 de 12B (`gemma4_unified`) especializado en reconocimiento automatico del habla (ASR) y comprension de audio hablado en catalan. Lo publica el usuario `bloodbare` en Hugging Face el 28 de diciembre de 2026, con licencia Apache 2.0.

El modelo resuelve la transcripcion y el analisis de audio en catalan sobre hardware Apple Silicon, manteniendo intactos los pesos del codificador de audio (`embed_audio`) y de proyeccion de vision junto al backbone de lenguaje cuantizado a 4 bits con group size 64. El repositorio ocupa 6,8 GB y la model card indica que se ejecuta en Macs con Apple Silicon de 16 GB o mas de memoria unificada.

Su relevancia actual es doble: por un lado, ofrece una via local y privada de ASR en catalan; por otro, demuestra la conversion de modelos multimodales Gemma 4 a MLX mediante `mlx-vlm` sin perder las capacidades de audio y vision. El pipeline declarado es `any-to-any`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (`gemma4_unified`), multimodal con backbone de lenguaje cuantizado a 4 bits y codificador de audio integrado (`embed_audio`) mas proyeccion de vision |
| Parametros totales | No disponible de forma verificada (el ID indica 12B; el recuento no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit, group size 64 (formato MLX) |
| Idiomas soportados | Catalan (`ca`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 de 12B bajo la arquitectura `gemma4_unified`, orientado a tareas any-to-any. La conversion a MLX, realizada con `mlx-vlm`, cuantiza el backbone de lenguaje a 4 bits con group size 64 mientras conserva sin cuantizar los pesos del codificador de audio `embed_audio` y de proyeccion de vision. El modelo base es `bloodbare/gemma-4-12B-it-ca` y la libreria de ejecucion es MLX.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas adicionales del ajuste fino. La model card no documenta el proceso de entrenamiento del modelo base original.

## Capacidades

- Reconocimiento automatico del habla (ASR) en catalan.
- Comprension de audio hablado y respuesta en lenguaje natural sobre el contenido del audio.
- Generacion de texto multimodal (pipeline `any-to-any`) con entrada de audio y texto.
- Soporte de vision mediante la proyeccion de vision preservada en la conversion.
- Ejecucion local en Apple Silicon a traves de `mlx-vlm`.
- Inferencia con temperatura configurable (la model card muestra `temp=0.0` para transcripcion determinista) y limite de tokens de salida.
- Soporte de procesamiento por lotes de audio en la API de Python (`audio=[...]`).

## Casos de uso

- Transcripcion de reuniones y reuniones tecnicas en catalan: el modelo recibe un archivo WAV y devuelve la transcripcion con `temp=0.0`, util para generar actas automaticas sin enviar audio a servicios en la nube.
- Subtitulado de contenido audiovisual en catalan: integrado en un pipeline que extrae pistas de audio con `ffmpeg` y pasa cada segmento al modelo para producir subtitulos SRT.
- Asistentes de voz locales en Mac: el modelo puede procesar ordenes habladas en catalan y responder en texto dentro de una aplicacion de escritorio con memoria unificada de 16 GB.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones presenciales o llamadas grabadas en catalan.
- Archivado y busqueda de grabaciones: transcripcion masiva de audios historicos en catalan para indexarlos en un sistema de busqueda textual.
- Analisis de llamadas de atencion al cliente: extraccion de contenido de grabaciones en catalan para revision de calidad o generacion de resumenes.
- Evaluacion de investigacion en ASR para lenguas de bajos recursos: uso como referencia cuantizada para comparar calidad de transcripcion en catalan en entornos locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No se dispone de metricas WER para ASR en catalan, ni de resultados de MMLU, HumanEval, GSM8K u otras pruebas. Tampoco se documentan cifras de latencia o throughput.

## Requisitos de hardware

- Memoria unificada estimada: el repositorio ocupa 6,8 GB en 4 bits; la model card indica que se ejecuta en Macs con Apple Silicon de 16 GB o mas.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con 16 GB o mas de memoria unificada. No es compatible con CUDA de forma nativa, al ser formato MLX.
- No cabe en GPU consumer NVIDIA sin reconversion previa: los pesos estan en formato MLX, no GGUF ni safetensors estandar de PyTorch.
- Opciones de despliegue: `mlx-vlm` (libreria oficial de uso, version >= 0.6.0 segun la model card) mediante CLI (`python -m mlx_vlm.generate`) o API de Python (`load` y `generate`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `bloodbare/gemma-4-12B-it-ca-mlx-4bit` | No verificado (ID indica 12B) | No disponible | Apache 2.0 | Hugging Face, formato MLX 4-bit |
| `bloodbare/gemma-4-12B-it-ca` (modelo base) | No verificado (ID indica 12B) | No disponible | Apache 2.0 | Hugging Face, formato sin cuantizar |
| `Whisper` (variantes multilingues) | 39M a 1.55B | No aplica (ventana de audio de 30 s) | MIT (varias variantes) | OpenAI / Hugging Face |
| Modelos ASR en catalan de `softcatala` | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de comparativas de rendimiento con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta el idioma catalan (`ca`) segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion a 4 bits puede degradar la precision de transcripcion y de razonamiento respecto al modelo base; no se han publicado evaluaciones comparativas.
- Formato exclusivo de Apple MLX: no puede ejecutarse en GPU NVIDIA, AMD ni entornos Linux/CUDA sin reconversion.
- No se dispone de datos sobre el contexto maximo, por lo que no se recomienda asumir ventanas superiores a las del modelo base sin verificacion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el mismo dia de consulta; no hay evidencia publica de validacion por terceros.
- Riesgo de alucinacion en transcripciones sobre audio con ruido, acentos o terminologia tecnica no documentado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Gemma 4 si estos difieren.
- No se ha verificado el recuento de parametros; no deben inferirse requisitos de memoria del peso a partir del ID del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/bloodbare/gemma-4-12B-it-ca-mlx-4bit
- Modelo base: https://huggingface.co/bloodbare/gemma-4-12B-it-ca
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Documentacion de MLX: https://ml-explore.github.io/mlx/
