# getwavery/ivrit-whisper

## Resumen

ivrit-whisper es una coleccion de conversiones al formato GGUF de los modelos Whisper de ivrit.ai, publicada por el usuario getwavery para su uso con transcribe.cpp 0.6.0, el motor empleado por Wavery Studio. El repositorio no entrena ningun modelo nuevo: redistribuye los pesos de ivrit-ai/whisper-large-v3 y ivrit-ai/whisper-large-v3-turbo, especializados en reconocimiento automatico del habla en hebreo, en cuantizacion Q6_K y con nombres de fichero versionados e inmutables.

La relevancia practica esta en el empaquetado: convertir los pesos originales a GGUF permite ejecutar estos modelos de ASR en entornos ligeros (CPU o GPU de gama media) mediante transcribe.cpp, sin depender del stack completo de PyTorch. El repositorio incluye dos ficheros, uno derivado de la variante turbo (692.536.672 bytes) y otro de la variante large-v3 completa (1.297.129.920 bytes).

El modelo base declarado en los metadatos de Hugging Face suma 1.543.516.688 parametros, coherente con la arquitectura Whisper large-v3/turbo (encoder-decoder transformer con ~1,55 mil millones de parametros). La licencia es Apache 2.0, heredada de los modelos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3 / large-v3-turbo) |
| Parametros totales | 1.543.516.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | Q6_K |
| Idiomas soportados | no disponible en la ficha; los modelos upstream estan especializados en hebreo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder que procesa espectrogramas Mel de audio en ventanas de 30 segundos y genera transcripciones autoregresivas. La variante large-v3-turbo reduce el numero de capas del decoder respecto a large-v3, lo que disminuye el coste de inferencia a cambio de una ligera perdida de precision. Los modelos upstream de ivrit.ai fueron ajustados especificamente para hebreo; segun la informacion disponible, el proyecto ivrit.ai contaba con experiencia previa entrenando Whisper Large V2 con aproximadamente 200 horas de audio antes de abordar la variante Turbo.

Esta publicacion no aporta entrenamiento propio: solo realiza la conversion a GGUF y la cuantizacion a Q6_K de los pesos ya entrenados por ivrit.ai. La model card indica que cada fichero es una version inmutable identificada por nombre y que cualquier reconversion se publicaria como un fichero nuevo con su propio hash SHA-256, lo que facilita la trazabilidad. No se documentan detalles sobre dataset de entrenamiento, uso de RLHF/DPO ni innovaciones tecnicas adicionales en esta ficha.

## Capacidades

- Reconocimiento automatico del habla (ASR) sobre audio, con salida de transcripcion de texto.
- Especializacion en hebreo, heredada de los modelos ivrit-ai.
- Ejecucion mediante transcribe.cpp 0.6.0, lo que permite inferencia en entornos C++ sin dependencia de Python.
- Dos perfiles de modelo: turbo (mas rapido y ligero) y large-v3 (mayor calidad potencial).
- No se documentan capacidades de traduccion, diarizacion, tool calling ni agentes en la informacion disponible.
- No se documentan modos de razonamiento ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones en hebreo: el modelo large-v3 en Q6_K permite generar actas o resumenes a partir de grabaciones, con buena relacion calidad/tamano para uso en servidor.
- Subtitulado de contenido audiovisual en hebreo: la variante turbo reduce el tiempo de procesado, adecuada para pipelines de generacion de subtitulos por lotes.
- Integracion en aplicaciones de escritorio o moviles: al estar en GGUF y ejecutarse con transcribe.cpp, puede embeberse en software nativo sin stack de Python.
- Archivado y busqueda de audio: transcripcion masiva de archivos historicos para indexacion y busqueda por texto.
- Asistentes de voz en hebreo: transcripcion en tiempo casi real con la variante turbo en hardware modesto.
- Investigacion en ASR para hebreo: punto de partida reproducible (con hashes SHA-256) para experimentos y comparativas.
- Despliegue en entornos con recursos limitados: la cuantizacion Q6_K reduce el peso del modelo frente a los pesos originales en punto flotante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero turbo Q6_K ocupa 692.536.672 bytes (~0,69 GB) y el large-v3 Q6_K 1.297.129.920 bytes (~1,30 GB); la VRAM necesaria sera algo superior al tamano del fichero por buffers de activacion y contexto de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU con 2-4 GB de VRAM libre deberia poder cargar los pesos.
- GPU de consumo: por el tamano de los ficheros, es plausible su ejecucion en GPUs de consumo (por ejemplo, RTX 3060 o superiores), aunque no se confirma en la ficha.
- Opciones de despliegue: transcribe.cpp 0.6.0 (motor objetivo declarado). No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| getwavery/ivrit-whisper (este) | 1.543.516.688 | no disponible | Apache 2.0 | GGUF (Q6_K) | Conversion de ivrit-ai para transcribe.cpp |
| ivrit-ai/whisper-large-v3 | no disponible | no disponible | Apache 2.0 | safetensors (upstream) | Modelo original en hebreo, requiere stack PyTorch |
| ivrit-ai/whisper-large-v3-turbo | no disponible | no disponible | Apache 2.0 | safetensors (upstream) | Variante turbo del anterior, mas rapida |
| openai/whisper-large-v3 | ~1,55 mil millones | ventana de 30 s | Apache 2.0 | safetensors | Modelo generalista multilingue de referencia |

## Limitaciones y advertencias

- El modelo esta especializado en hebreo; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser una conversion de pesos, hereda los sesgos y errores de los modelos ivrit-ai originales.
- Riesgo de alucinacion en pasajes de audio con ruido, silencios o habla solapada, comun en modelos Whisper.
- La ficha no documenta el dataset de entrenamiento ni evaluaciones, por lo que la calidad real en produccion debe validarse empiricamente.
- Solo se ofrece cuantizacion Q6_K; no hay variantes Q4, Q5 u otras que reduzcan mas el tamano.
- Compatibilidad limitada a transcribe.cpp 0.6.0 segun la model card; no se garantiza su uso con otros motores GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar la atribucion a los autores originales de los pesos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/getwavery/ivrit-whisper
- Modelo upstream turbo: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo/tree/f33172a8c3c6efbc040a7200e00835257cac0447
- Modelo upstream large-v3: https://huggingface.co/ivrit-ai/whisper-large-v3/tree/766847c9795b3b5cc0d42f8476199c711d5cee21
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
