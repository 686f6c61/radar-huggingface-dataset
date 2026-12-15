# mkkq/model-files

## Resumen

`mkkq/model-files` no es un modelo de IA en sentido estricto, sino un repositorio espejo (mirror) que agrupa copias sin modificar de ficheros de pesos, tokenizadores y configuraciones procedentes de terceros. El autor, `mkkq`, publica un indice con el hash SHA-256 y la URL de origen de cada fichero, de modo que cualquier consumidor pueda verificar la integridad y localizar la licencia original aplicable a cada uno.

El repositorio ocupa 449,5 GB y contiene ficheros heterogeneos: modelos de audio (ASR y TTS en GGUF y safetensors), embeddings, filtros de clasificacion de imagenes y modelos de lenguaje cuantizados en GGUF (por ejemplo, `gemma-4-12B-it-Q8_0.gguf` o `Jais-3-7B-Q4_K_M.gguf`). No hay un pipeline declarado, ni idiomas declarados, ni parametros propios: cada entrada hereda las caracteristicas del proyecto del que fue copiada.

Su relevancia es operativa mas que tecnica: funciona como punto unico de descarga con verificacion criptografica para despliegues reproducibles, aunque obliga al usuario a consultar la licencia original de cada fichero, ya que la licencia del repositorio es `other` con la etiqueta `per-file-original-licences`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio espejo con multiples arquitecturas de terceros) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_0, Q8_0 (segun los ficheros incluidos) |
| Idiomas soportados | no disponible |
| Licencia | other (`per-file-original-licences`) |
| Formato de pesos | GGUF, safetensors, ONNX, PyTorch `.pt`/`.bin` |

## Arquitectura y entrenamiento

No existe una arquitectura unica: el repositorio agrega artefactos de proyectos independientes. Entre los ficheros documentados en la model card aparecen modelos de reconocimiento y sintesis de voz (`Audar-ASR-V1-Turbo`, `Audar-TTS-V1-Flash`, `silma-tts`, `neucodec`, `chatterbox`, `voxcpm2`, `whisper` large-v3-turbo en Q5_0), un modelo de embeddings (`bge-m3` en Q8_0), un clasificador de imagenes NSFW (`Falconsai/nsfw_image_detection`) y modelos de lenguaje cuantizados (`gemma-4-12B-it` en Q8_0 con su `mmproj`, `Jais-3-7B` en Q4_K_M y Q8_0, y un `flux-2-klein-4b` en Q4_K_M).

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, procesos de RLHF o DPO, ni innovaciones tecnicas propias: el repositorio no entrena ni modifica los pesos, solo los replica. La unica informacion verificable por fichero es su hash SHA-256 y la URL de origen.

## Capacidades

- Distribucion de pesos verificables: cada fichero incluye hash SHA-256 y enlace al repositorio original.
- Cobertura multimodal heterogenea: ASR, TTS, embeddings de texto, filtrado de imagenes y LLM cuantizados en un mismo punto de descarga.
- Compatibilidad con ecosistemas GGUF (llama.cpp, Ollama, whisper.cpp) y con safetensors/Transformers.
- No ofrece capacidades propias de inferencia: no hay pipeline, no hay model card funcional, no hay demo.
- No dispone de soporte documentado de tool calling, agentes, modo pensamiento ni capacidades multilingues declaradas.

## Casos de uso

- Despliegue reproducible con verificacion de integridad: descargar un GGUF concreto y comprobar su SHA-256 contra el indice antes de cargarlo en produccion, evitando pesos manipulados.
- Espejo interno en entornos air-gapped: replicar el repositorio en una infraestructura privada para servir modelos de audio y LLM sin depender de la disponibilidad de los repositorios originales.
- Pipeline de voz completo: combinar `Audar-ASR-V1-Turbo` (Q8_0) para transcripcion, un LLM GGUF para el razonamiento y `Audar-TTS-V1-Flash` o `silma-tts` para la respuesta hablada, todo desde un mismo origen.
- Busqueda semantica y RAG: usar `bge-m3-q8_0.gguf` como modelo de embeddings para indexar documentacion y recuperar contexto en un sistema de preguntas y respuestas.
- Moderacion de contenido visual: integrar `falconsai-nsfw-image-detection` como filtro previo en una plataforma de subida de imagenes.
- Evaluacion comparativa de cuantizaciones: disponer de `Jais-3-7B` en Q4_K_M y Q8_0 en el mismo repositorio facilita medir la degradacion de calidad frente al ahorro de memoria.
- Prototipado local de generacion de imagen: emplear `flux-2-klein-4b` en Q4_K_M para pruebas en equipos con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias ni comparativas; cualquier metrica deberia consultarse en la model card del proyecto original de cada fichero.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del fichero seleccionado. Como referencia orientativa, un GGUF Q8_0 de un modelo de 12B ronda los 12-13 GB de VRAM, y un Q4_K_M de 7B ronda los 4-5 GB.
- GPU recomendadas: no disponible. Para los LLM incluidos, una RTX 4090 (24 GB) cubre con holgura los ficheros Q8_0 de 12B y Q4_K_M de 7B; para servir varios modelos a la vez se recomienda A100 o H100.
- Cabe en GPU de consumo: si, para los GGUF de 7B en Q4_K_M y Q8_0 en GPUs de 8-12 GB; los ficheros de audio y el clasificador NSFW son ligeros.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; whisper.cpp para `ggml-large-v3-turbo-q5_0.bin`; Transformers para safetensors; vLLM y TGI no estan documentados en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Utilidad |
|---|---|---|---|---|
| `mkkq/model-files` | Espejo multimodal (audio, embeddings, LLM GGUF) | 449,5 GB | other, por fichero | Punto unico con verificacion SHA-256 |
| Repositorios originales (`ggml-org/gemma-4-12B-it-GGUF`, `IFM/Jais-3-7B-GGUF`, etc.) | Un solo modelo por repo | Variable | La del autor original | Model card completa y benchmarks |
| `ggml-org/bge-m3-Q8_0-GGUF` | Embeddings bge-m3 | Menor | MIT (segun origen) | Especifico para RAG |

La diferencia principal frente a los repositorios originales es la trazabilidad: el espejo anade hashes y un indice centralizado, pero pierde la model card, los benchmarks y la documentacion de uso de cada proyecto.

## Limitaciones y advertencias

- No es un modelo entrenado ni evaluado: no debe citarse como modelo propio en publicaciones tecnicas.
- Licencia `per-file-original-licences`: cada fichero se rige por los terminos de su repositorio de origen; es obligatorio revisar la licencia original antes de cualquier uso comercial.
- Ausencia de model card funcional: no hay pipeline, idiomas, contexto ni parametros declarados.
- Riesgo de desactualizacion: al ser copias sin modificar, los ficheros no reciben mejoras ni parches de seguridad del proyecto original.
- Trazabilidad dependiente del indice: si el autor del espejo deja de mantenerlo, los enlaces y hashes pueden quedar obsoletos.
- Tamano del repositorio (449,5 GB): la descarga completa es costosa; conviene descargar ficheros individuales.
- No se han verificado sesgos ni tasas de alucinacion: dependen integramente del modelo original de cada fichero.

## Enlaces

- Repositorio espejo: https://huggingface.co/mkkq/model-files
- Origenes citados en la model card:
  - https://huggingface.co/audarai/Audar-ASR-V1-Turbo
  - https://huggingface.co/audarai/Audar-TTS-V1-Flash
  - https://huggingface.co/audio-cpp/audio.cpp-gguf
  - https://huggingface.co/ggerganov/whisper.cpp
  - https://huggingface.co/neuphonic/neucodec
  - https://huggingface.co/ragtag-ai/neucodec-decoder
  - https://huggingface.co/silma-ai/silma-tts
  - https://huggingface.co/ggml-org/bge-m3-Q8_0-GGUF
  - https://huggingface.co/Falconsai/nsfw_image_detection
  - https://huggingface.co/ggml-org/gemma-4-12B-it-GGUF
  - https://huggingface.co/IFM/Jais-3-7B-GGUF
