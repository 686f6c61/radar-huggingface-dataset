# ashrf96x/muno-fastconformer-quran-streaming

## Resumen

`ashrf96x/muno-fastconformer-quran-streaming` es un espejo (mirror) del modelo `Muno459/fastconformer-quran-streaming`, fijado al commit `7ee1d188d506b7a1f013ca88010d37a186e5a9eb`. Se trata de un modelo basado en arquitectura FastConformer orientado al reconocimiento de voz en streaming sobre recitacion del Coran, distribuido en formato ONNX cuantizado (q8) junto con estadisticas CMVN globales y un tokenizer SentencePiece. El espejo existe para que la aplicacion gratuita y sin anuncios Khatma Quran pueda descargar los pesos directamente.

El modelo no es un LLM de proposito general: es un sistema de reconocimiento automatico del habla (ASR) especializado, con licencia No-Profit License 1.1 (npl-1.1). El repositorio ocupa aproximadamente 0,1 GB y contiene tres ficheros verificables por SHA-256: `model_streaming_with_encoder.q8.onnx`, `streaming_global_cmvn.npz` y `tokenizer.model`. Todos los creditos pertenecen al autor original, Muno459; este repositorio es una copia sin modificaciones.

La relevancia actual radica en su caracter de componente de inferencia en dispositivo para una aplicacion movil de recitacion coranica, con un formato optimizado para ejecucion en streaming y un tamano reducido que permite su despliegue en clientes ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder Conformer con downsampling, variante streaming) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio en streaming) |
| Tipos de cuantizacion | int8 (q8, fichero `model_streaming_with_encoder.q8.onnx`) |
| Idiomas soportados | no disponible (dominio: recitacion del Coran en arabe) |
| Licencia | No-Profit License 1.1 (npl-1.1) |
| Formato de pesos | ONNX (cuantizado q8), CMVN en NPZ, tokenizer SentencePiece (`tokenizer.model`) |
| Tamano del repositorio | ~0,1 GB |
| Autor original | Muno459 |
| Mirror | ashrf96x |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer, una variante del encoder Conformer (atencion multi-cabeza combinada con convoluciones y modulos feed-forward) que incorpora downsampling de la secuencia de entrada para reducir el coste computacional. El sufijo `streaming` y el nombre del fichero (`model_streaming_with_encoder.q8.onnx`) indican que el encoder esta preparado para inferencia en streaming, es decir, procesar audio de forma incremental por fragmentos en lugar de exigir la utterance completa.

El modelo se distribuye unicamente en formato ONNX cuantizado a int8, acompanado de un fichero `streaming_global_cmvn.npz` con estadisticas de normalizacion cepstral (CMVN) y un `tokenizer.model` en formato SentencePiece. No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre recitacion del Coran en arabe, en modo streaming.
- Inferencia incremental por fragmentos de audio, apta para captura de microfono en tiempo real.
- Ejecucion en dispositivo mediante ONNX Runtime con pesos cuantizados a int8.
- Tokenizacion subword con SentencePiece (`tokenizer.model`).
- Normalizacion de caracteristicas de audio mediante estadisticas CMVN globales incluidas en el repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el dominio declarado es la recitacion coranica.
- Capacidades de vision, audio generativo o modo de razonamiento: no disponibles.

## Casos de uso

- Seguimiento de recitacion en tiempo real en una aplicacion movil: el modelo procesa el audio del microfono en streaming y permite comparar la recitacion del usuario con el texto esperado, gracias a su encoder preparado para inferencia incremental y su tamano reducido (~0,1 GB).
- Verificacion de memorizacion (hifz): la aplicacion puede detectar errores u omisiones durante la recitacion y marcar la posicion exacta, alineando la salida del ASR con el texto coranico.
- Aplicaciones sin conexion: al distribuirse como ONNX int8, el modelo puede ejecutarse localmente en el dispositivo sin enviar audio a servidores, lo que encaja con el objetivo declarado de la app Khatma Quran (gratuita y sin anuncios).
- Transcripcion de sesiones de recitacion grabadas: procesar grabaciones completas o por segmentos para generar transcripciones alineadas con el texto.
- Asistencia a personas con discapacidad auditiva o en aprendizaje de la recitacion: subtitulado en directo de la recitacion con baja latencia gracias al modo streaming.
- Integracion en pipelines de evaluacion de recitadores: generacion automatica de metricas de precision de recitacion (palabras correctas, omisiones, sustituciones) a partir de la salida del ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa ~0,1 GB y los pesos estan cuantizados a int8, por lo que la huella en memoria es muy reducida (del orden de decenas o pocos cientos de MB, segun el tamano real de los parametros, no documentado).
- GPU recomendadas: no disponible; el formato ONNX permite ejecucion en CPU, GPU o aceleradores moviles (NNAPI, Core ML) segun el runtime.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano reducido y la cuantizacion int8, aunque no hay datos publicados de latencia ni throughput.
- Opciones de despliegue: ONNX Runtime (incluido en moviles y escritorio); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo ASR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia de ASR basados en FastConformer (por ejemplo, variantes de NeMo de NVIDIA), pero no se han facilitado parametros, contexto ni resultados que permitan una comparacion cuantitativa fiable; por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- Licencia No-Profit License 1.1 (npl-1.1): restringe el uso comercial; cualquier despliegue en producto comercial requiere revisar los terminos del fichero LICENSE del repositorio.
- Es un mirror no oficial: los creditos y el mantenimiento corresponden a Muno459; el autor original puede solicitar la retirada de esta copia.
- Dominio muy restringido: disenado para recitacion coranica en arabe; su rendimiento fuera de ese dominio no esta documentado.
- No hay informacion sobre sesgos, tasa de alucinacion ni comportamiento ante audio ruidoso o acentos no arabes.
- No se documentan parametros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- El pipeline de Hugging Face no esta declarado y el modelo no es compatible con las herramientas habituales de LLM (vLLM, llama.cpp, Ollama); requiere ONNX Runtime.
- Al ser un modelo ASR, no genera texto libre ni razona: no debe emplearse como asistente conversacional.

## Enlaces

- Repositorio mirror en Hugging Face: https://huggingface.co/ashrf96x/muno-fastconformer-quran-streaming
- Repositorio original: https://huggingface.co/Muno459/fastconformer-quran-streaming
- Commit fijado del original: `7ee1d188d506b7a1f013ca88010d37a186e5a9eb`
- Ficheros incluidos: `model_streaming_with_encoder.q8.onnx`, `streaming_global_cmvn.npz`, `tokenizer.model`, `LICENSE`, `ORIGINAL_README.md`
