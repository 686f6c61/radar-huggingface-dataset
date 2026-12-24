# coder3101/gemma-4-E4B-it-heretic

## Resumen

Gemma-4-E4B-it-heretic es una variante "abliterada" (decensored) de google/gemma-4-E4B-it, publicada por el usuario coder3101. El modelo original es un modelo multimodal de Google DeepMind de la familia Gemma 4, con arquitectura densa de tipo transformer con atencion hibrida (sliding window + atencion global) y embeddings por capa (Per-Layer Embeddings, PLE) que lo hacen eficiente para ejecucion en dispositivo.

La modificacion elimina la mayoria de los rechazos del modelo alineado mediante la tecnica de ablacion de rank arbitrario (Arbitrary-Rank Ablation, ARA) implementada en Heretic v1.2.0. Segun la model card, los rechazos caen de 99/100 (modelo original) a 3/100, con una divergencia KL de 0.0058 respecto al original, es decir, cambios de comportamiento dirigidos con perturbacion minima de las distribuciones de salida.

El modelo procesa texto, imagen y audio (en la variante E4B) y genera texto, con una ventana de contexto de 128K tokens y soporte para mas de 140 idiomas segun la documentacion de Gemma 4. Es relevante para quienes necesitan un modelo multimodal pequeno y desplegable localmente sin los filtros de seguridad de la version oficial, aunque esto conlleva riesgos legales y de contenido importantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atencion hibrida (sliding window de 512 tokens + atencion global) y Per-Layer Embeddings (PLE) |
| Parametros totales | 7.996.156.490 segun metadatos del Hub (~8B, incluidos embeddings) |
| Parametros activos | No aplica (modelo denso; la nomenclatura E4B indica ~4.5B efectivos) |
| Longitud de contexto | 128K tokens (modelo pequeno de Gemma 4) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Mas de 140 idiomas segun documentacion de Gemma 4 (lista concreta no disponible) |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4 en la model card) |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales de la model card:

| Parametro (arquitectura E4B) | Valor |
|---|---|
| Capas | 42 |
| Sliding window | 512 tokens |
| Tamano de vocabulario | 262K |
| Modalidades soportadas | Texto, imagen y audio |
| Parametros del encoder de vision | ~150M |
| Parametros del encoder de audio | ~300M |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B: un transformer denso de 42 capas que intercala atencion local con ventana deslizante de 512 tokens y atencion global, garantizando que la ultima capa siempre sea global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. Los modelos pequenos incorporan Per-Layer Embeddings (PLE): cada capa decodificadora tiene su propia tabla de embeddings pequena para cada token, de modo que el numero efectivo de parametros (~4.5B) es mucho menor que el total (~8B con embeddings).

La variante heretic modifica los pesos del modelo base mediante ablacion de rank arbitrario (ARA) con preservacion de norma de fila, aplicada entre las capas 21 y 42 (indices start_layer_index 21 y end_layer_index 42). Los parametros de ablacion publicados son: preserve_good_behavior_weight 0.3873, steer_bad_behavior_weight 0.0003, overcorrect_relative_weight 0.8555 y neighbor_count 14. No se dispone de detalles sobre el dataset de entrenamiento original ni sobre si el modelo base uso RLHF o DPO, mas alla de que se trata de una variante instruction-tuned ("-it") de Gemma 4.

## Capacidades

- Generacion de texto, razonamiento y codigo, con modos de "thinking" configurables heredados de Gemma 4 (etiquetas think).
- Capacidad multimodal de entrada: texto, imagen (con soporte de aspecto y resolucion variable) y audio nativo en la variante E4B.
- Soporte nativo de function calling / tool calling.
- Capacidades agenticas y de razonamiento multi-paso, segun la documentacion de Gemma 4.
- Soporte nativo del rol system en conversaciones.
- Multilingue: mas de 140 idiomas segun la documentacion de Gemma 4.
- Comportamiento decensored: eliminacion de la mayoria de los rechazos por politicas de seguridad (3/100 rechazos frente a 99/100 del original en la evaluacion del autor).

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo sirve como caso de estudio de ablacion selectiva, permitiendo medir el efecto de ARA sobre rechazos y divergencia KL en un modelo multimodal pequeno.
- Generacion de codigo asistida en local: con 128K de contexto y soporte de function calling, puede integrarse en editores o pipelines de CI/CD que necesitan un modelo de ~8B ejecutable en portatil o GPU de consumo.
- Procesamiento de documentos escaneados con imagenes: el encoder de vision permite extraer informacion de capturas, facturas o formularios dentro de un flujo multimodal con contexto largo.
- Transcripcion y analisis de audio con contexto: el encoder de audio nativo (~300M parametros) permite resumir reuniones o notas de voz combinando audio y texto en la misma ventana.
- Prototipado de agentes autonomos: el soporte de tool calling y rol system facilita construir agentes multi-paso de bajo coste en entornos de desarrollo.
- Generacion de contenido creativo sin filtros: escritura de ficcion o guiones donde el modelo base rechazaria temas sensibles, con la advertencia de los riesgos asociados.
- Evaluacion comparativa de modelos "uncensored": util para benchmarks internos de utilidad frente a seguridad en despliegues on-device.

## Benchmarks y rendimiento

La model card solo publica metricas de la ablacion, no benchmarks estandar (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Este modelo | Modelo original (google/gemma-4-E4B-it) |
|---|---|---|
| Divergencia KL | 0.0058 | 0 (por definicion) |
| Rechazos | 3/100 | 99/100 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~16 GB en bf16/fp16 para los ~8B parametros totales (mas overhead de KV cache y encoders de vision/audio); el repo ocupa 16.0 GB. En cuantizacion de 8 bits cabria en ~8-9 GB y en 4 bits en ~5-6 GB (estimaciones, no confirmadas en la informacion disponible).
- GPU recomendadas: A100/H100 para inferencia en precision completa con contextos largos; RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16; GPUs de 8-12 GB con cuantizacion.
- Cabe en consumer GPU: si, en tarjetas de 16 GB o mas en bf16 y en 8 GB o mas con cuantizacion.
- Opciones de despliegue: libreria transformers (soporte confirmado); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion proporcionada, aunque el tag endpoints_compatible sugiere compatibilidad con inferencia gestionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| coder3101/gemma-4-E4B-it-heretic | ~8B totales (~4.5B efectivos) | 128K | Texto, imagen, audio | 3/100 (autor) | apache-2.0 | Hugging Face, 1613 descargas |
| google/gemma-4-E4B-it | ~8B totales (~4.5B efectivos) | 128K | Texto, imagen, audio | 99/100 (autor) | Apache 2.0 / licencia Gemma 4 | Hugging Face oficial |
| google/gemma-4-E2B-it | 5.1B totales (2.3B efectivos) | 128K | Texto, imagen, audio | No disponible | Apache 2.0 / licencia Gemma 4 | Hugging Face oficial |
| google/gemma-4-31B | 30.7B | 256K | Texto, imagen | No disponible | Apache 2.0 / licencia Gemma 4 | Hugging Face oficial |

El dato de rechazos corresponde a la evaluacion publicada por el autor de la variante heretic; no hay comparativas de calidad general frente a los modelos originales.

## Limitaciones y advertencias

- La ablacion elimina los mecanismos de rechazo del modelo: es esperable que genere contenido sensible, ofensivo o potencialmente ilegal que el modelo base filtraria, con responsabilidad del usuario y del operador.
- La licencia en el Hub figura como apache-2.0, pero la model card enlaza a la licencia especifica de Gemma 4; conviene revisar las condiciones reales aplicables antes de uso comercial.
- La divergencia KL de 0.0058 indica cambios pequenos pero no nulos: puede haber degradacion de capacidades generales no evaluada en la model card.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como modelo de ~4.5B efectivos, la fiabilidad en tareas complejas sera inferior a modelos mayores.
- No se dispone de lista detallada de idiomas, resultados de benchmarks ni datos sobre sesgos.
- El modelo no ha sido auditado por el autor original (Google DeepMind); el autor de la variante es un usuario independiente.
- Compatibilidad de despliegue: solo esta confirmada la libreria transformers; otras herramientas pueden requerir conversion.

## Enlaces

- Hugging Face: https://huggingface.co/coder3101/gemma-4-E4B-it-heretic
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- Repositorio Heretic: https://github.com/p-e-w/heretic
- PR de ARA en Heretic: https://github.com/p-e-w/heretic/pull/211
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma 4: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- GitHub de Google Gemma: https://github.com/google-gemma
- Pagina de Gemma en DeepMind: https://deepmind.google/models/gemma/
- Banner de TokenChange (mencionado en la model card): https://tokenchange.io
