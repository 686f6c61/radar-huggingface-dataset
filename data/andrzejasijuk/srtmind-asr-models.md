# AndrzejAsijuk/srtmind-asr-models

## Resumen

`srtmind-asr-models` es un repositorio espejo publicado por el usuario AndrzejAsijuk que agrupa tres modelos de reconocimiento de voz en un unico espacio de Hugging Face, sin modificaciones respecto a sus fuentes originales. El objetivo declarado es operativo: el worker de voz de SRTMind, desplegado en Runpod Serverless, necesita un unico repositorio por endpoint para aprovechar la cache de modelos de la plataforma, de modo que los tres artefactos se mantienen juntos con hashes sha256 verificados en el fichero `tools.lock` del worker.

El contenido no es un modelo entrenado por el autor, sino una copia byte a byte de OpenAI Whisper large-v3 en formato `ggml` (MIT), NVIDIA Parakeet TDT 0.6B v3 convertido y cuantizado a GGUF por `cstr` (CC BY 4.0) y Silero VAD v6.2.0 en formato `ggml` (MIT). Por tanto, la ficha debe leerse como una ficha de distribucion de un paquete ASR, no como la de un modelo unico con pesos propios.

La relevancia es practica para quien despliegue pipelines de transcripcion: el repositorio ofrece en un solo sitio los dos motores ASR mas usados en el ecosistema `whisper.cpp`/GGUF junto con el detector de actividad de voz que ambos necesitan para segmentar audio largo. El recuento de 627.115.158 parametros en safetensors corresponde al componente principal empaquetado, no a la suma de los tres modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3); arquitectura TDT (Token-and-Duration Transducer) para Parakeet; red VAD para Silero |
| Parametros totales | 627.115.158 (dato safetensors del repo); no disponible el desglose por fichero |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; no disponible para Parakeet) |
| Tipos de cuantizacion | GGUF para Parakeet (`parakeet-tdt-0.6b-v3.gguf`); `ggml` binario para Whisper large-v3 y Silero VAD; nivel de cuantizacion no disponible |
| Idiomas soportados | no disponible en la informacion proporcionada (Whisper large-v3 es multilingue; Parakeet TDT 0.6B v3 esta orientado a ingles segun su model card original) |
| Licencia | Mixta: MIT (Whisper large-v3, Silero VAD) y CC BY 4.0 (Parakeet TDT 0.6B v3); etiqueta agregada `mixed-mit-cc-by-4.0` |
| Formato de pesos | `ggml` (`.bin`) y GGUF (`.gguf`); no hay safetensors en el repo pese al recuento de parametros |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta nada: es un espejo byte-identico. Whisper large-v3 es un transformer encoder-decoder de OpenAI entrenado con supervision debil sobre audio y texto emparejados a gran escala, con capacidad multilingue y de traduccion; su version `ggml` es la conversion oficial del proyecto `ggerganov/whisper.cpp` para inferencia en CPU y GPU sin dependencias de PyTorch. Parakeet TDT 0.6B v3 es un modelo de NVIDIA basado en Transducer con decodificacion Token-and-Duration, una variante que predice conjuntamente tokens y duraciones para acelerar la decodificacion; el fichero del repo es la conversion a GGUF realizada por `cstr`.

Silero VAD v6.2.0 es un detector de actividad de voz ligero que segmenta el audio en regiones con habla antes de pasarlas al motor ASR, reduciendo coste y alucinaciones en silencios. La innovacion tecnica relevante aqui no esta en los pesos, sino en el empaquetado: un unico repositorio con hashes verificados permite cachear los tres artefactos en un endpoint serverless sin descargas redundantes. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Transcripcion de voz a texto con Whisper large-v3, incluyendo audio multilingue y traduccion al ingles (capacidad heredada del modelo original).
- Transcripcion en ingles con Parakeet TDT 0.6B v3, con decodificacion TDT orientada a baja latencia.
- Deteccion de actividad de voz con Silero VAD para segmentar audio largo y descartar silencios.
- Ejecucion en CPU y GPU mediante `whisper.cpp` y runtimes compatibles con GGUF.
- Procesamiento por lotes de ficheros de audio en pipelines serverless.
- No soporta tool calling ni function calling: son modelos ASR, no LLM.
- No soporta razonamiento multi-paso ni modo thinking.
- No hay capacidades de vision ni de audio generativo.

## Casos de uso

- Transcripcion de reuniones y entrevistas: el pipeline aplica Silero VAD para trocear la grabacion en segmentos con habla y pasa cada segmento a Whisper large-v3, lo que evita procesar silencios y reduce el coste por hora de audio.
- Subtitulado automatico de video: Whisper large-v3 genera transcripciones con marcas temporales que se convierten en ficheros SRT, adecuado para contenido multilingue gracias a la cobertura de idiomas del modelo original.
- Servicio de transcripcion bajo demanda en serverless: el empaquetado en un unico repositorio permite que Runpod cachee los tres artefactos en un endpoint, reduciendo el arranque en frio de cada invocacion.
- Dictado y notas de voz en aplicaciones: Parakeet TDT 0.6B v3 ofrece una alternativa mas ligera que Whisper para audio en ingles, con menor coste computacional por minuto.
- Analitica de call centers: la transcripcion por lotes alimenta sistemas de busqueda y clasificacion de conversaciones; el VAD previene alucinaciones en tramos de silencio o musica de espera.
- Generacion de actas y resumenes: la salida ASR se encadena a un LLM posterior; el repositorio cubre solo la etapa de transcripcion, que es la que consume mas CPU/GPU.
- Investigacion en ASR comparativo: al reunir dos motores con arquitecturas distintas (encoder-decoder frente a Transducer) en el mismo formato de despliegue, facilita experimentos A/B sobre el mismo audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye WER, latencia ni comparativas numericas para ninguno de los tres artefactos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia de orden de magnitud, Whisper large-v3 en `ggml` ocupa del orden de 3 GB en el fichero del repositorio (repo total de 4,4 GB para los tres artefactos) y Parakeet TDT 0.6B en GGUF es sustancialmente menor; el VAD de Silero es de pocos megabytes.
- GPU recomendadas: no disponibles en la informacion proporcionada. Cualquier GPU con suficiente memoria para el fichero `ggml` de Whisper large-v3 deberia poder ejecutarlo mediante `whisper.cpp` con backend CUDA.
- GPU de consumo: es plausible en tarjetas con 8 GB o mas, dado el tamano de los artefactos, pero no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: `whisper.cpp` (formato nativo `ggml`), runtimes compatibles con GGUF para Parakeet, y contenedores serverless en Runpod con cache de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| srtmind-asr-models (este repo) | 627.115.158 (safetensors) | no disponible | MIT + CC BY 4.0 | ggml, GGUF | Espejo de tres artefactos, sin modificaciones |
| OpenAI Whisper large-v3 (original) | no disponible | ventana de audio de 30 s | MIT | PyTorch, `ggml` | Fuente del fichero `ggml-large-v3.bin` |
| NVIDIA Parakeet TDT 0.6B v3 (original) | 0,6 B | no disponible | CC BY 4.0 | NeMo, GGUF via `cstr` | Fuente del fichero GGUF |
| Silero VAD v6.2.0 (original) | no disponible | no disponible | MIT | `ggml`, ONNX | Detector de actividad de voz, no ASR |

## Limitaciones y advertencias

- No es un modelo propio: cualquier mejora, correccion o soporte depende de los autores originales (OpenAI, NVIDIA, Silero Team, `cstr`, `ggerganov`).
- La licencia es mixta; el uso comercial de Parakeet exige cumplir CC BY 4.0 con atribucion, y el de Whisper y Silero, MIT. Verificar cada fichero por separado antes de redistribuir.
- El autor declara explicitamente que el uso de estas copias no implica respaldo de los autores originales.
- Riesgo de alucinacion inherente a Whisper en audio con silencios, musica o ruido; el VAD incluido mitiga pero no elimina el problema.
- Idiomas soportados no documentados en este repositorio; no asumir cobertura multilingue de Parakeet sin consultar su model card original.
- Sin datos de benchmarks ni de latencia: no se puede dimensionar produccion solo con esta informacion.
- El recuento de parametros en safetensors no coincide con los formatos realmente distribuidos (`ggml`/GGUF), lo que puede confundir en herramientas automaticas.
- Repositorio con muy poca traccion (15 descargas, 0 likes) y creado recientemente; no hay garantia de mantenimiento a largo plazo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AndrzejAsijuk/srtmind-asr-models
- Fuente Whisper large-v3 (`ggml`): https://huggingface.co/ggerganov/whisper.cpp
- Fuente Parakeet TDT 0.6B v3 GGUF: https://huggingface.co/cstr/parakeet-tdt-0.6b-v3-GGUF
- Fuente Silero VAD: https://huggingface.co/ggml-org/whisper-vad
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Fichero de licencia Parakeet en el repo: https://huggingface.co/AndrzejAsijuk/srtmind-asr-models/blob/main/LICENSE-parakeet-tdt-0.6b-v3.txt
