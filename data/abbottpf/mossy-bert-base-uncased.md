# abbottpf/mossy-bert-base-uncased

## Resumen

`mossy-bert-base-uncased` es un fork del modelo `google-bert/bert-base-uncased` publicado por el usuario abbottpf en Hugging Face. Se trata de una copia del encoder BERT base original con 110.106.428 parametros, redistribuida bajo licencia Apache 2.0 y con los pesos exportados en multiples formatos (PyTorch, TensorFlow, JAX, Rust, CoreML, ONNX y safetensors).

El modelo no introduce cambios arquitectonicos ni de entrenamiento respecto al BERT base de Google: la model card se limita a indicar que es un fork y a fijar la revision de origen (`86b5e0934494bd15c9632b12f734a8a67f723594`). Su relevancia es, por tanto, la de un espejo del checkpoint original con empaquetados adicionales, sin pipeline declarado y sin descargas ni likes registrados en el momento de la consulta.

Al tratarse de un fork sin informacion adicional de entrenamiento, todas las capacidades, limitaciones y rendimientos deben entenderse heredados del BERT base uncased de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parametros totales | 110.106.428 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el BERT base original admite 512 tokens) |
| Tipos de cuantizacion | no disponible (etiqueta `base_model:quantized` presente en los tags del Hub) |
| Idiomas soportados | no disponibles (el BERT base original es principalmente ingles, `uncased`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX, Rust, CoreML, ONNX |

## Arquitectura y entrenamiento

Arquitectura transformer encoder de tipo BERT base, con 110.106.428 parametros. El modelo es un fork directo de `google-bert/bert-base-uncased` en la revision `86b5e0934494bd15c9632b12f734a8a67f723594`, por lo que la arquitectura y los pesos corresponden al checkpoint original de Google.

No se proporciona informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de ajuste (RLHF, DPO u otros) en la informacion disponible. Tampoco se documentan innovaciones tecnicas adicionales respecto al BERT base.

## Capacidades

- Codificacion de texto y generacion de representaciones contextuales (embeddings) por token y por secuencia.
- Clasificacion de secuencias (sentimiento, topicos, deteccion de spam, etc.) mediante cabeceras de clasificacion.
- Etiquetado de tokens (NER, POS tagging, extraccion de entidades).
- Question answering extractivo.
- Similitud semantica y recuperacion de informacion mediante embeddings.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (el checkpoint base es `uncased` en ingles).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Clasificacion de textos en produccion: fine-tuning de una cabecera de clasificacion sobre los embeddings del encoder para tareas como moderacion de contenido o categorizacion de tickets.
- Extraccion de entidades (NER): ajuste del modelo para identificar personas, organizaciones y lugares en documentos.
- Question answering extractivo: uso del modelo como base para localizar respuestas dentro de un pasaje de texto.
- Busqueda semantica: generacion de embeddings de frases para indexar y recuperar documentos por similitud.
- Reranking en pipelines de recuperacion: puntuacion de pares consulta-documento para reordenar resultados de un buscador.
- Analisis de sentimiento en resenas: ajuste ligero sobre el encoder para clasificar polaridad en grandes volumenes de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos (110 M parametros x 4 bytes), mas activaciones y overhead.
- VRAM estimada en fp16/bf16: aproximadamente 0,22 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para despliegues a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y ONNX Runtime (pesos ONNX disponibles), aunque al ser un encoder no generativo las opciones de serving especificas de LLM no aplican directamente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abbottpf/mossy-bert-base-uncased | 110,1 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110,1 M | 512 tokens | referencia del original | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | superior a BERT base en GLUE (segun literatura publica) | MIT | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | ~97 % de rendimiento de BERT base con menor coste | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo es un fork sin modificaciones documentadas; cualquier limitacion del BERT base original (sesgos de genero y raza en el corpus de entrenamiento, conocimiento limitado al corte de entrenamiento) aplica igualmente.
- Riesgo de alucinacion: al ser un encoder no generativo, no produce texto libre, pero puede generar predicciones erroneas o sobreconfiadas en tareas de clasificacion y QA.
- Limitaciones de idioma: el checkpoint base es `uncased` en ingles; el rendimiento en castellano sera limitado sin fine-tuning.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; no hay restricciones adicionales documentadas.
- Caveat para produccion: no hay pipeline declarado ni descargas registradas; se recomienda validar la integridad de los pesos frente al checkpoint original de Google antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/abbottpf/mossy-bert-base-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
