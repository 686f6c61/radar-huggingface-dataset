# gatilin/glm-5.4-vision-encoder

## Resumen

GLM-5.4 vision encoder es una extraccion no oficial y byte a byte de los 347 tensores `model.visual.*` del modelo multimodal zai-org/GLM-5.4, publicada por el usuario gatilin en Hugging Face. Contiene unicamente el codificador visual y el merger (sin el modelo de lenguaje, sin la cabeza LM ni las puertas del modulo Loop), por lo que no es un checkpoint de generacion de texto ni de chat standalone: sirve para extraer caracteristicas visuales (feature extraction) a partir de imagenes.

El componente pesa 655.907.840 parametros en formato BF16 original (1,3 GB en un unico `model.safetensors`), con patch embedding de tamano temporal 2 y espacial 14, 24 bloques de vision transformer de anchura 1024 y 16 cabezas, normalizacion final, downsampling espacial 2x2 y merger hasta una anchura de 6144. No se ha realizado fine-tuning, recuantizacion ni renombrado de claves.

Su relevancia radica en que permite reutilizar aisladamente el encoder visual de GLM-5.4 para tareas de vision por computador (clasificacion, retrieval, VLM custom) sin cargar el modelo completo; no obstante, la equivalencia numerica con el GLM-5.4 nativo no esta establecida y el adaptador de compatibilidad probado usa clases `Glm5NextVisionModel` de Transformers, no la implementacion Loop nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (24 bloques, anchura 1024, 16 cabezas) + patch embedding (temporal 2, espacial 14) + merger 2x2 con anchura de salida 6144 |
| Parametros totales | 655.907.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | No se ha recuantizado: los pesos se distribuyen en BF16 original; no disponible informacion sobre cuantizaciones alternativas |
| Idiomas soportados | no disponible |
| Licencia | Other (glm-5.4), con provision condicional de revision comercial segun la licencia original de zai-org/GLM-5.4 |
| Formato de pesos | safetensors (un unico `model.safetensors`, 1.311.854.576 bytes) |

## Arquitectura y entrenamiento

Se trata de una extraccion del subgrafo visual (`model.visual.*`) del modelo GLM-5.4 de Z.AI, con todas las claves y tensores originales conservados sin modificar ni renombrar. La arquitectura del encoder consta de patch embedding con kernel temporal 2 y espacial 14, 24 bloques de vision transformer con anchura 1024 y 16 cabezas de atencion, normalizacion final, un downsampling espacial 2x2 y un merger que proyecta a una anchura de 6144. El repositorio incluye `source_config.json` y `processor_config.json` sin modificar, y un `vision_config.json` con solo la configuracion visual.

No se ha realizado ningun entrenamiento ni fine-tuning adicional: es una extraccion byte-preserving verificada tensor a tensor frente al shard `model-00282-of-00282.safetensors` original mediante hashes SHA-256, con comprobacion de valores finitos en los 347 tensores. El adaptador de prueba incluido (`component.py`) usa `Glm5NextVisionModel` y `Glm5NextImageProcessor` de Transformers 5.20.1, no la implementacion nativa GLM Loop, y aplica valores por defecto en parametros no especificados (embeddings rotatorios, clamp de SwiGLU). No consta informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones como decodificacion especulativa en el componente extraido.

## Capacidades

- Extraccion de caracteristicas visuales a partir de imagenes (pipeline `feature-extraction`), con salida de tokens fusionados de 6144 canales.
- Codificacion de imagenes con adaptador de compatibilidad (`load_visual`, `encode_image` en `component.py`) sobre Transformers 5.20.1.
- Downsampling espacial 2x2 mediante merger, adecuado para reducir la secuencia de tokens visuales antes de alimentar un LLM.
- Carga estricta de pesos y forward pass en CPU FP32 probados sobre 24 bloques y el merger con cuatro imagenes de COCO (IDs 9, 25, 30 y 34).
- No incluye modelo de lenguaje, cabeza LM ni puertas del modulo Loop: no es un checkpoint de chat, de generation ni de embeddings de texto.
- Soporte de video: no evaluado segun la propia documentacion.
- Tool calling, agentes, razonamiento multi-paso, vision generativa o audio: no son capacidades de este componente aislado.

## Casos de uso

- Preprocesado para VLM personalizados: usar el encoder y merger como torre visual de un LLM propio, extrayendo tokens de 6144 dimensiones con el downsampling 2x2 ya integrado, evitando cargar los mas de 600 mil millones de parametros del GLM-5.4 completo.
- Retrieval multimodal: generar embeddings visuales de imagenes para busqueda semantica o imagen-texto dentro de una base vectorial, aprovechando que la salida es un conjunto de tokens fusionados consistente.
- Clasificacion y etiquetado de imagenes: congelar el encoder y entrenar una cabeza ligera sobre las caracteristicas extraidas para datasets especificos (COCO, dominios medicos, industrial), reduciendo coste frente a entrenar un ViT desde cero.
- Analisis de documentos escaneados en pipelines de OCR: extraer caracteristicas de recortes de pagina antes de un OCR o de un LLM, combinando el merger 2x2 para mantener bajo el numero de tokens.
- Auditoria y reproducibilidad de checkpoints: al conservar todos los tensores originales byte a byte con hashes en `extraction.json`, sirve como base para verificar paridad numerica entre implementaciones o para estudios forenses de modelos.
- Prototipado rapido en CPU: el forward pass probado en CPU FP32 permite validar pipelines de vision sin GPU, util para entornos de investigacion con recursos limitados.
- Integracion como modulo de features en sistemas de recomendacion de imagenes o deteccion de duplicados, donde la anchura de 6144 y la salida fusionada son utilizables directamente como descriptor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,3 GB de pesos mas activaciones, lo que cabe con holgura en cualquier GPU consumer; el forward en CPU FP32 se ha probado con exito.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias para este componente aislado, pero pueden acelerar el procesado por lotes.
- Cabe en GPU consumer: si, por ejemplo RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas dedicadas, dado que el peso en BF16 es de 1,3 GB.
- Opciones de despliegue: no es un modelo generativo, por lo que vLLM, llama.cpp, Ollama y TGI no son aplicables directamente; la carga se realiza con `safe_open` (`safetensors`) y el adaptador `component.py` sobre Transformers 5.20.1.
- Latencia y throughput estimados: no disponible; solo consta que se ejecuto un forward en CPU FP32 sobre cuatro imagenes COCO sin medicion de tiempos publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gatilin/glm-5.4-vision-encoder (este) | 655.907.840 | no disponible | sin benchmarks | Other (glm-5.4) | Hugging Face, repo de 1,3 GB |
| zai-org/GLM-5.4 (modelo base completo) | no disponible en la informacion | no disponible | no disponible | glm-5.4 | Hugging Face |
| Otros ViT de ~650M (p. ej. ViT-L/14) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada: no se han hallado cifras de rendimiento ni especificaciones detalladas de modelos ViT comparables en los datos consultados.

## Limitaciones y advertencias

- No es un checkpoint funcional de chat ni de generacion de texto: carece de modelo de lenguaje, cabeza LM y puertas del modulo Loop; no usar con AutoModel de modelo completo.
- La equivalencia numerica con GLM-5.4 nativo no esta establecida: el adaptador probado usa `Glm5NextVisionModel` (Transformers 5.20.1) con valores por defecto para embeddings rotatorios y clamp de SwiGLU, y no la implementacion Loop nativa.
- No se han evaluado video, paridad nativa, comportamiento del LM ni calidad downstream; las pruebas se limitaron a carga estricta y forward en CPU FP32 sobre cuatro imagenes COCO.
- Licencia `other` (glm-5.4) con provision condicional de revision comercial: revisar los terminos originales enlazados antes de uso comercial o redistribucion.
- Extraccion no oficial publicada por un tercero (gatilin), sin aval de Z.AI; se ha verificado byte a byte frente a la fuente, con SHA-256 del fichero de salida registrado.
- Sin datos disponibles sobre sesgos, alucinacion, cobertura idiomatica o contexto maximo, ya que el componente no produce texto.
- No es un modelo MoE: no tiene parametros activos distintos de los totales (655.907.840 en BF16).

## Enlaces

- Hugging Face: https://huggingface.co/gatilin/glm-5.4-vision-encoder
- Modelo base GLM-5.4: https://huggingface.co/zai-org/GLM-5.4
- Licencia original: https://huggingface.co/zai-org/GLM-5.4/blob/e123c583d8cea643b7fec941d9b4b925a4ca4c2b/LICENSE
- Repositorio del modelo base (shards): https://huggingface.co/zai-org/GLM-5.4/tree/e123c583d8cea643b7fec941d9b4b925a4ca4c2b
- Fichero de licencia del componente: ./LICENSE (dentro del repositorio de gatilin/glm-5.4-vision-encoder)
- Fichero de extraccion con hashes: ./extraction.json (dentro del repositorio)
- Validacion de versiones probadas: ./validation.json (dentro del repositorio)
- Adaptador de compatibilidad: ./component.py (dentro del repositorio)
