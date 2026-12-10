# Beling86/granite-docling-v2-2b-W8A8-INT8

## Resumen

Granite Docling V2 2B W8A8 INT8 es una cuantizacion de alta fidelidad del modelo multimodal `ibm-granite/granite-docling-v2-2b` de IBM, publicada por el usuario Beling86. Se trata de un checkpoint de 2.683.522.544 parametros (2,68 mil millones) orientado a la conversion de imagenes de documentos en representaciones estructuradas (DocLang, con etiquetas XML, bounding boxes y texto) y en tablas en formato OTSL. El modelo base combina un encoder de vision de 27 capas con un decoder de texto Granite de 24 capas, y esta disenado especificamente para tareas de OCR, parsing de documentos y comprension de layout.

La relevancia de esta version concreta reside en su esquema de cuantizacion: pesos y activaciones en INT8 (W8A8) mediante `compressed-tensors`, con SmoothQuant por capa y GPTQ secuencial sobre 256 paginas de calibracion de dominio documental puro. El resultado es un checkpoint de 3,26 GiB que reduce el uso de VRAM a 3,13 GiB frente a los aproximadamente 5,0 GiB en BF16, manteniendo una paridad de calidad muy alta (1 - NED del 97,83% en contenido y 97,86% en DocLang completo frente al modelo BF16) y una mejora de throughput del 10,4% al 15,5% en vLLM sobre GPU Ampere.

El modelo esta pensado para despliegue en produccion sobre hardware Ampere (`sm_80`/`sm_86`) con vLLM, e incluye soporte nativo de decodificacion especulativa MTP (multi-token prediction) con 3 capas mantenidas en BF16. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (encoder de vision ViT de 27 capas + decoder de texto Granite de 24 capas, con conector DeepStack y 3 capas MTP) |
| Parametros totales | 2.683.522.544 (2,68 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (`--max-model-len` en la configuracion de vLLM) |
| Tipos de cuantizacion | W8A8 INT8 (pesos simetricos per-channel + activaciones dinamicas per-token simetricas), via `compressed-tensors`; BF16 para embeddings, conector, LayerNorms y capas MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 3,26 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal compuesto por un encoder de vision de 27 capas (`model.vision_model.encoder.layers.0..26`) y un decoder de texto Granite de 24 capas (`model.text_model.layers.0..23`). El conector DeepStack (mergers y proyeccion gruesa) une ambas torres. La version cuantizada mantiene en BF16 intacto el encoder de embeddings de vision, el conector, los embeddings de tokens, el `lm_head` atado, todas las LayerNorm/RMSNorm y los 39 tensores de las 3 capas de MTP (`TransformersForMTP`). Se cuantizan 330 de 330 lineales del encoder y del decoder (162 en vision, 168 en texto), que en vLLM se fusionan en 204 modulos `CutlassInt8ScaledMMLinearKernel`.

El proceso de cuantizacion combina dos tecnicas. Primero, una busqueda del parametro alpha optimo de SmoothQuant por capa, minimizando el MSE exacto de salida W8A8 en los bloques `ln1→QKV`, `ln2→fc1/gate_up` y SwiGLU `up→down`, dejando sin escalar `V→O` para evitar picos de logits. Despues, GPTQ secuencial con Cholesky consciente de activaciones (`block_size=128`, `actorder="static"`, `damp=0.01`), propagando activaciones W8A8 cuantizadas de extremo a extremo desde la capa 0 del ViT hasta la capa 23 del decoder de texto. La calibracion usa 256 paginas de dominio documental puro (sin imagenes de escena natural), balanceadas entre `vidore/vidore_v3_finance_en`, `DocLayNet-v1.2`, `OmniDocBench`, `Sujet-Finance-QA-Vision-100k`, `FinTabNet_OTSL`, `PubTabNet_OTSL` y `cord-v2`, con completions objetivo `<doclang>` generadas on-policy en BF16. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Conversion de imagenes de documentos a DocLang: genera XML estructurado con etiquetas, bounding boxes (`<loc>`) y texto.
- Reconocimiento optico de caracteres (OCR) sobre documentos escaneados y digitales.
- Parsing de estructura de tablas en formato OTSL.
- Comprension de layout documental (secciones, figuras, tablas, formularios).
- Generacion de texto conversacional (tag `conversational` en el modelo base).
- Procesamiento image-text-to-text (pipeline declarado).
- Decodificacion especulativa MTP con 3 tokens especulativos (capas MTP en BF16).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion masiva de facturas y formularios escaneados: el modelo convierte imagenes de formularios (como los de CORD) en DocLang estructurado con bounding boxes, con una paridad de contenido del 90,59% frente a BF16, adecuado para pipelines de extraccion de datos financieros.
- Procesamiento de informes financieros (SEC 10-K/10-Q): con 32.768 tokens de contexto y entrenamiento de calibracion sobre ViDoRe Finance, puede extraer tablas y texto de filings extensos manteniendo una paridad del 99,69% en contenido.
- Extraccion de tablas en publicaciones cientificas y tecnicas: el soporte nativo de OTSL permite reconstruir la estructura de tablas de PubTabNet (99,95% de paridad) y FinTabNet (99,91%), integrable en pipelines de mineria de datos.
- Indexacion y busqueda documental (RAG): la salida DocLang con bounding boxes permite construir indices estructurados que preservan la ubicacion espacial del contenido, util para sistemas de recuperacion sobre archivos PDF corporativos.
- Despliegue en produccion de bajo coste: con 3,13 GiB de VRAM cargada y 3,58 paginas/segundo sostenidas en vLLM sobre una CMP 170HX, permite servir OCR a escala en GPUs Ampere de gama media sin sacrificar calidad.
- Procesamiento por lotes de alta concurrencia: la configuracion de vLLM con `conc=64`, prefix caching y chunked prefill permite procesar lotes grandes de documentos con decodificacion especulativa MTP, ideal para backfills nocturnos de digitalizacion.
- Analisis de layout en documentos heterogeneos: la calibracion sobre DocLayNet y OmniDocBench permite segmentar y etiquetar regiones en documentos con maquetacion variada (informes, articulos, formularios).

## Benchmarks y rendimiento

Paridad de calidad frente a BF16 en vLLM (64 paginas no vistas, `temperature=0.0`, MTP-3, `conc=64`):

| Metrica | Resultado |
|---|---|
| Contenido 1 - NED (media) | 97,83% |
| Contenido 1 - NED (mediana) | 100,00% |
| DocLang completo 1 - NED (media) | 97,86% |
| Estructura de tabla OTSL 1 - NED (33 paginas) | 97,63% |

Desglose por dominio (contenido / DocLang):

| Dominio | Contenido 1 - NED | DocLang 1 - NED |
|---|---|---|
| PubTabNet OTSL | 99,95% | 99,97% |
| FinTabNet OTSL | 99,91% | 99,83% |
| ViDoRe Finance (SEC 10-K) | 99,69% | 99,29% |
| OmniDocBench | 98,55% | 97,42% |
| Sujet Finance | 96,42% | 92,61% |
| DocLayNet | 96,30% | 99,14% |
| CORD Scanned Forms | 90,59% | 93,10% |

Divergencia KL con vocabulario completo (133.800 tokens, 64 paginas retenidas, 41.421 posiciones DocLang):

| Variante | KL media | KL mediana | KL P99 | Delta NLL | Acuerdo top-1 |
|---|---|---|---|---|---|
| RTN W8A8 (control 32p) | 0,007014 | 0,000001 | 0,13389 | +0,00660 | 99,45% |
| SQ por capa + GPTQ secuencial 256p | 0,003592 | 0,000000 | 0,05867 | +0,00219 | 99,54% |

Throughput en vLLM (CMP 170HX `sm_80`, `conc=64`, MTP-3, KV en FP8):

| Benchmark | BF16 | W8A8 INT8 | Mejora |
|---|---|---|---|
| Evaluacion 64 paginas (cold) | 3,27 pag/s (2.415,6 tok/s) | 3,61 pag/s (2.659,8 tok/s) | +10,4% |
| Sostenido 256 paginas | 3,10 pag/s (2.148,0 tok/s) | 3,58 pag/s (2.485,2 tok/s) | +15,5% |

## Requisitos de hardware

- VRAM estimada para inferencia: 3,13 GiB cargados (checkpoint de 3,26 GiB), frente a aproximadamente 5,0 GiB en BF16. La KV cache es configurable (ejemplo de la model card: 32.214.272.000 bytes de KV cache en FP8, con capacidad para 1,16M tokens FP8).
- GPU recomendadas: NVIDIA Ampere (`sm_80`/`sm_86`) con soporte de CUTLASS INT8. La model card valida sobre una CMP 170HX de 64 GB. GPUs `sm_86` con relacion INT8:FP16 de 2,0x completa obtendrian mayores ganancias.
- Cabe en GPU de consumo: si, dado el bajo uso de VRAM (3,13 GiB), cualquier GPU Ampere consumer (RTX 3090, 3080, 3060) con suficiente memoria para la KV cache puede ejecutarlo. No se especifican otras familias (Ada, Hopper) en la informacion disponible.
- Opciones de despliegue: vLLM (`vllm/vllm-openai:qwen4`) con `--model-impl transformers`. No se mencionan llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: 3,61 paginas/segundo (cold, `conc=64`) y 3,58 paginas/segundo sostenidas en CMP 170HX. Microbenchmarks de `ops.cutlass_scaled_mm` muestran aceleraciones de 1,25x a 1,69x en GEMMs grandes (M=8192-10240, hasta 264,5 TOPS), mientras que en decode de M pequeno (M=128-256) hay sobrecarga de `ops.scaled_int8_quant` (0,61x-0,67x en `down_proj` a M=256).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B W8A8 INT8 (este) | 2,68B | 32.768 | W8A8 INT8 | Apache 2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-2b (base BF16) | 2,68B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| RTN W8A8 (control de referencia) | 2,68B | no disponible | W8A8 INT8 | Apache 2.0 | no disponible como checkpoint publico |

No se dispone de informacion sobre otros modelos comparables de la misma categoria (parsing documental multimodal) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W8A8 introduce una degradacion pequena pero medible: KL media de 0,003592 y Delta NLL de +0,00219 frente a BF16. En dominios con formularios escaneados (CORD) la paridad de contenido baja al 90,59%, por lo que conviene validar en el dominio objetivo antes de produccion.
- El checkpoint esta optimizado para GPU Ampere (`sm_80`/`sm_86`) con CUTLASS INT8. En otras arquitecturas (Hopper, Ada) el rendimiento puede no ser optimo o no estar soportado.
- En decode de M pequeno (M=128-256) la cuantizacion puede ser mas lenta que BF16 por la sobrecarga de `ops.scaled_int8_quant`, segun los microbenchmarks de la model card.
- La calibracion se hizo exclusivamente con documentos (sin imagenes de escena natural), por lo que el comportamiento fuera del dominio documental no esta validado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion especifico, idiomas soportados ni restricciones adicionales de licencia mas alla de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado el 2026-12-09; se trata de una publicacion reciente sin validacion comunitaria.
- La model card no documenta el entrenamiento original del modelo base (tokens, dataset, RLHF/DPO), por lo que no se puede evaluar esa dimension.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/granite-docling-v2-2b-W8A8-INT8
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Commit del modelo base referenciado: `1188de9c73d1944d15bbd03ea8691fffe9d1ac09`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
