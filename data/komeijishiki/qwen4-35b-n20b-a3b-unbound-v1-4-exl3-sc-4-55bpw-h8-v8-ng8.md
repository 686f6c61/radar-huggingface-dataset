# komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8

## Resumen

Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8 es una cuantización en formato EXL3 (ExLlamaV3) del modelo Qwen4-35B-A3B-Unbound v1.4 de nokeepai, a su vez un fine-tune completo de Qwen/Qwen4-35B-A3B. El modelo original es un MoE multimodal de 35.000 millones de parámetros totales con unos 3.000 millones activos, complementado con una tabla N-gram de 20.000 millones de parámetros, lo que da nombre al identificador "N20B-A3B". La variante "Unbound" elimina los rechazos a nivel de pesos, y esta cuantización conserva ese comportamiento.

La cuantización la firma el usuario komeijishiki y está pensada para ejecución con ExLlamaV3 en GPUs de consumo y semiprofesionales, reduciendo el peso de los expertos enrutados a una media de 4,55 bits por peso (bpw). Las 16 capas de expertos más sensibles a la cuantización, seleccionadas mediante medición y no por posición, se almacenan a 5 bits y el resto a 4 bits; atención (GDN, QSA e indexer), expertos compartidos, `embed_tokens`, `lm_head` y la torre de visión se mantienen a 8 bits. La calibración se realizó con 384 conversaciones generadas por el propio Unbound v1.4 y Hessianos ponderados por afinidad MoE por experto (`-mae 0.01`).

Es relevante ahora porque permite desplegar un MoE multimodal de 35B con solo 3B activos en hardware limitado, manteniendo la torre de visión y la tabla N-gram completa (19,37 GiB en `ngram_embedding.safetensors`), algo que las cuantizaciones genéricas a 4 bits suelen degradar. El repo ocupa 43,3 GB y la licencia declarada es Apache 2.0, con soporte de inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDN/QSA, indexer y tabla N-gram (Qwen4-35B-A3B) |
| Parámetros totales | 35B (según nombre del modelo; 11.220.776.576 en metadatos de pesos del repo) |
| Parámetros activos | 3B (A3B), más 20B de tabla N-gram |
| Longitud de contexto | No disponible |
| Tipos de cuantización | EXL3: expertos enrutados a 4,55 bpw de media (16 capas a 5 bits, resto a 4 bits), atención/shared experts/embeddings/lm_head/vision a 8 bits, MTP a 6 bits, N-gram a 8 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3, librería `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de 35B con 3B activos que incorpora mecanismos de atención GDN, QSA e indexer, expertos compartidos y una tabla N-gram de 20B que actúa como memoria de secuencias. La variante "Unbound v1.4" de nokeepai es un fine-tune completo del modelo Qwen original (commit `51d1db69`) orientado a eliminar las respuestas de rechazo directamente en los pesos. Este repo es una cuantización EXL3 de ese fine-tune, no un entrenamiento nuevo.

La cuantización aplica 4,55 bpw de media en los expertos enrutados, con un esquema no uniforme: las 16 capas más sensibles se almacenan a 5 bits y el resto a 4 bits, elegidas por medición de error. La calibración emplea 384 conversaciones escritas por el propio Unbound v1.4 y Hessianos por experto ponderados por afinidad MoE (`-mae 0.01`), lo que ajusta el error de cuantización a la distribución real de activaciones del modelo. Las capas críticas (atención, expertos compartidos, embeddings, lm_head y torre de visión) permanecen en 8 bits para preservar capacidades multimodales; el módulo MTP se cuantiza a 6 bits y la tabla N-gram completa a 8 bits.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en inglés y chino.
- Comprensión de imágenes (pipeline `image-text-to-text`) con torre de visión cuantizada a 8 bits.
- Capacidad multimodal imagen-texto: descripción, preguntas sobre imágenes y diálogo con contexto visual.
- Uso de tabla N-gram de 20B para memorización de secuencias y generación rápida.
- Comportamiento "uncensored": el fine-tune elimina rechazos frontalmente en los pesos.
- Tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Etiquetas think: no disponible en la información proporcionada.
- Despliegue nativo con ExLlamaV3 (librería `exllamav3`).

## Casos de uso

- Asistente multimodal en local: el modelo procesa imágenes y texto en una sola pasada gracias a la torre de visión cuantizada a 8 bits, adecuado para escritorios con GPU de 24 GB que no pueden cargar el modelo completo en bf16.
- Análisis de documentos escaneados y capturas: combinar la entrada imagen-texto con la ventana de contexto probablemente amplia (no disponible longitud exacta) para extraer información de facturas, formularios o pantallazos.
- Diálogo conversacional sin restricciones: el fine-tune Unbound suprime los rechazos, útil para investigación en evaluación de seguridad, red-teaming o generación de contenido sin filtros en entornos controlados.
- Despliegue en español/europeo con hardware modesto: aunque los idiomas declarados son inglés y chino, la cuantización a 4,55 bpw permite cargar un MoE de 35B en GPUs de 24 GB; el rendimiento en otros idiomas debe validarse.
- Backend de inferencia con ExLlamaV3: integrar el modelo en servidores de generación de alto rendimiento donde ExLlamaV3 ofrece kernels optimizados para EXL3 y decodificación especulativa con el módulo MTP cuantizado a 6 bits.
- Generación con memoria N-gram: la tabla N-gram de 20B a 8 bits (19,37 GiB) permite capturar secuencias largas y repetitivas, útil en tareas de autocompletado o generación estructurada.
- Estudio de cuantización: el esquema de selección de 16 capas por Hessianos ponderados por afinidad MoE sirve como caso de estudio para investigadores en cuantización de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio total de 43,3 GB, pero la tabla N-gram de 19,37 GiB (`ngram_embedding.safetensors`) se carga aparte; el peso de los expertos y demás capas ronda los 24 GB restantes según el esquema de 4,55 bpw.
- Estimación orientativa de VRAM: unos 24–26 GB para los tensores principales en EXL3, más el espacio de caché KV que depende de la longitud de contexto (no disponible). Para cargar la tabla N-gram completa hace falta añadir los 19,37 GiB, lo que excede las GPUs de consumo de 24 GB y apunta a GPUs de 48 GB o a CPU offload.
- GPUs recomendadas: A100 (40/80 GB), H100, RTX A6000 (48 GB) o configuraciones multi-GPU. En RTX 4090 (24 GB) el modelo puede caber sin la tabla N-gram completa o con cuantizaciones adicionales, pero no hay confirmación del autor.
- Compatibilidad con GPU de consumo: posible en 24 GB con el esquema de 4,55 bpw, siempre que la tabla N-gram se gestione por separado; en 16 GB no es viable sin cuantización extra.
- Opciones de despliegue: ExLlamaV3 (librería nativa del repo), con soporte de EXL3 y decodificación especulativa mediante el módulo MTP a 6 bits. No se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI para formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw (este repo) | 35B totales, 3B activos, N-gram 20B | no disponible | Apache 2.0 | safetensors EXL3 | Hugging Face, repo de 43,3 GB |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales, 3B activos, N-gram 20B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales, 3B activos | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos cuantizados equivalentes en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un fine-tune "uncensored" que elimina los rechazos a nivel de pesos; puede generar contenido sensible sin filtro, por lo que requiere medidas de seguridad en producción.
- Solo soporta inglés y chino; el rendimiento en castellano u otros idiomas no está documentado.
- La cuantización EXL3 a 4,55 bpw introduce pérdida de calidad frente al modelo en bf16, mayor riesgo en tareas de razonamiento numérico o código; no hay benchmarks publicados que la cuantifiquen.
- Riesgo de alucinación propio de un modelo generativo; la tabla N-gram no lo elimina.
- La longitud de contexto no se documenta, lo que impide planificar aplicaciones con ventanas largas sin validación empírica.
- La tabla N-gram de 19,37 GiB puede impedir el despliegue en GPUs de 24 GB si se carga completa; hay que evaluar si se puede omitir o recortar.
- La licencia Apache 2.0 del repo cubre esta cuantización, pero no se especifica la licencia del fine-tune base nokeepai/Qwen4-35B-A3B-Unbound ni la del modelo original Qwen; conviene verificarlas antes de uso comercial.
- El repo tiene 44 descargas y 0 likes, y se creó el 2026-12-21; es un artefacto reciente y poco validado por la comunidad.
- La librería `exllamav3` limita las opciones de despliegue frente a formatos GGUF o safetensors estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8
- Modelo base (fine-tune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card, no verificado)
- Thumbnail del repo: https://huggingface.co/komeijishiki/Qwen4-35B-N20B-A3B-Unbound-v1.4-EXL3-SC-4.55bpw-H8-V8-NG8/resolve/main/thumbnail.png
