# geudrik/Qwen3-Reranker-4B-FP8-Dynamic

## Resumen

Qwen3-Reranker-4B-FP8-Dynamic es una cuantizacion W8A8 en FP8 dinamico del modelo de reranking Qwen/Qwen3-Reranker-4B, publicada por el usuario geudrik. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer de 4.021.784.576 parametros (aproximadamente 4B) especializado en reranking de documentos: dado un par consulta-documento, produce una puntuacion de relevancia mediante una cabeza de clasificacion de secuencia de dos clases (no/yes). Esta version cuantizada reduce el peso en disco a 4,11 GiB (4,41 GB) y esta pensada para servirse con vLLM en GPUs NVIDIA Blackwell (SM120) y Hopper.

La motivacion principal de esta publicacion es la reproducibilidad y la precision frente a alternativas de 4 bits. El autor documenta que las cuantizaciones NVFP4 W4A4 de la comunidad sufrian deriva de puntuaciones entre lotes concurrentes y reinicios de contenedor en Blackwell SM120 bajo vLLM v0.34.0, con desviaciones de hasta 0,3197 en la misma pareja consulta-documento bajo concurrencia C=8. La version FP8 dinamica mantiene todos los pesos no lineales en BF16 limpio, conserva una correlacion de Pearson de 0,9964 frente al modelo BF16 original y reduce el error absoluto medio de puntuacion a 0,0161.

El modelo es relevante para pipelines de recuperacion aumentada (RAG) y busqueda semantica de dos etapas, donde un retriever inicial recupera candidatos y este reranker los reordena. Al estar bajo licencia Apache 2.0 y empaquetarse en formato compatible con transformers y vLLM, puede desplegarse en produccion sin conversiones de terceros, usando el soporte nativo de vLLM para la arquitectura Qwen3ForSequenceClassification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificacion de secuencia de 2 clases (no/yes) |
| Parametros totales | 4.021.784.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en el ejemplo de servicio con `--max-model-len 4096`) |
| Tipos de cuantizacion | FP8_DYNAMIC (W8A8) con compressed-tensors; pesos no lineales en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-4B es un transformer decoder-only de la familia Qwen3, adaptado a la tarea de ranking de texto mediante una cabeza de clasificacion de secuencia que evalua la probabilidad de la respuesta "yes" frente a "no" para un par consulta-documento. Esta version cuantizada se genera directamente desde el checkpoint BF16 oficial mediante llm-compressor, aplicando cuantizacion FP8 dinamica W8A8 a las proyecciones lineales (36 capas por 7 proyecciones lineales segun la model card) y manteniendo en BF16 las capas de normalizacion y los embeddings. El proceso es data-free, es decir, no requiere calibracion con un dataset.

La innovacion tecnica principal es el enfoque de cuantizacion orientado a determinismo: el autor documenta que las cuantizaciones NVFP4 W4A4 sufrian variabilidad por la seleccion de tacticas CUTLASS del autotuner de FlashInfer por lote y por arranque, lo que provocaba cambios de hasta 0,4037 en las puntuaciones y perdida de solapamiento Top-3. La version FP8 evita ese problema porque vLLM selecciona `CutlassFP8ScaledMMLinearKernel` de forma estable, y con `VLLM_BATCH_INVARIANT=1` y `--attention-backend FLASH_ATTN` las puntuaciones son identicas entre ejecuciones solitarias, concurrentes (C=4 y C=8) y tras reinicios. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Reranking de documentos: puntua la relevancia de un par consulta-documento mediante una cabeza de clasificacion de dos clases, devolviendo una puntuacion de relevancia.
- Formateo de prompts especifico: incluye la plantilla `qwen3_reranker.vllm-0.34.0.jinja` que construye los bloques `<Instruct>`, `<Query>` y `<Document>` con el bloque think vacio, y aplica la instruccion de busqueda web por defecto de Qwen si no se proporciona una.
- Servicio nativo en vLLM: soporta el endpoint `/v1/rerank` y la ruta de clasificacion de secuencia mediante `--hf-overrides`, sin conversiones de terceros.
- Determinismo entre lotes: con la configuracion recomendada, las puntuaciones son bit-exactas entre ejecuciones concurrentes y reinicios.
- Compatibilidad con transformers: el repositorio usa la libreria transformers y pesos safetensors.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; el modelo esta especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un modelo de embeddings, este reranker reordena los candidatos por relevancia real respecto a la consulta, mejorando la precision del contexto que se inyecta al modelo generador. Su ventana de 4096 tokens permite procesar pares consulta-documento de longitud moderada.
- Busqueda semantica de dos etapas en motores internos: integrado como segunda fase tras un retriever vectorial, reduce falsos positivos en la recuperacion de documentacion tecnica o bases de conocimiento corporativas.
- Atencion al cliente con base de conocimiento: permite seleccionar los articulos mas relevantes para una consulta de usuario antes de que un LLM genere la respuesta, con puntuaciones estables entre peticiones concurrentes gracias al modo batch-invariant.
- Filtrado de candidatos en sistemas de recomendacion de contenido: puntuar pares consulta-documento para descartar resultados irrelevantes antes de la presentacion al usuario.
- Evaluacion de calidad de respuestas: usar la puntuacion de relevancia como metrica automatica para comparar respuestas generadas frente a una consulta de referencia en pipelines de evaluacion.
- Despliegue en produccion con vLLM: el modelo se sirve mediante el endpoint `/v1/rerank` con la configuracion documentada, lo que facilita su integracion en infraestructuras existentes basadas en vLLM.
- Deduplicacion y agrupacion de documentos: puntuar la similitud consulta-documento para tareas de organizacion y priorizacion de contenido en repositorios documentales.

## Benchmarks y rendimiento

Los datos disponibles provienen de la suite interna de cualificacion del autor (6 consultas por 25 documentos, 150 pares consulta-documento con coincidencias exactas, casos limite entre 0,35 y 0,65, negativos duros y distractores), no de MTEB ni BEIR.

| Metrica | FP8_DYNAMIC (este modelo) | NVFP4 batch-invariant | BF16 (referencia) |
|---|---|---|---|
| Correlacion de Pearson vs BF16 | 0,9964 | 0,9338 | 1,0 |
| Error absoluto medio de puntuacion | 0,0161 | 0,0844 | 0 |
| Pares que cruzan el umbral 0,5 (de 150) | 2 (1,33%) | 14 (9,33%) | 0 |
| Deriva maxima bajo concurrencia C=8 | no documentada (bit-exacta con batch-invariant) | hasta 0,3197 | 0 |
| VRAM total (con cache KV de 5 GiB) | 10,7 GiB | 9,5 GiB | no disponible |
| Latencia p95 C=4, 25 documentos | 85,3 ms | 159,9 ms | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, BEIR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 10,7 GiB en total con una cache KV de 5 GiB (5368709120 bytes), segun las pruebas del autor.
- GPUs recomendadas: NVIDIA Blackwell (SM120) como RTX 5090 (32 GiB) y RTX PRO 6000 (96 GiB), y GPUs Hopper. El autor uso `--gpu-memory-utilization 0.34` en una RTX 5090 y `0,14` en una RTX PRO 6000.
- Cabe en GPU de consumo: si, en una RTX 5090 de 32 GiB con la configuracion documentada.
- Opciones de despliegue: vLLM v0.34.0 con `--runner pooling`, `--hf-overrides`, `--chat-template` y `VLLM_BATCH_INVARIANT=1`; compatible con transformers para carga de pesos.
- Latencia y throughput: p95 de 85,3 ms en C=4 con 25 documentos; el autor reporta que la configuracion batch-invariant redujo la latencia p95 de 159,9 ms a 85,3 ms frente a la alternativa NVFP4.
- Nota de despliegue: `--disable-flashinfer-autotune` evita una pasada de arranque de 10 a 20 segundos innecesaria, ya que vLLM usa `CutlassFP8ScaledMMLinearKernel` para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geudrik/Qwen3-Reranker-4B-FP8-Dynamic | 4,02B | 4096 | FP8_DYNAMIC W8A8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-4B (base) | 4,02B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| throwerdopey0/Qwen3-Reranker-4B-seq-cls-NVFP4 | 4,02B | no disponible | NVFP4 W4A4 | no disponible | Hugging Face (commit 4ef86f1c) |

Frente al modelo base BF16, esta version reduce el peso en disco a 4,11 GiB con una correlacion de 0,9964 y un error medio de 0,0161. Frente a la alternativa NVFP4 de la comunidad, ofrece mayor precision (0,9338 de correlacion y 14 cruces de umbral en NVFP4 frente a 0,9964 y 2 cruces en FP8) y determinismo entre lotes, a costa de aproximadamente 1,2 GiB adicionales de VRAM. No se dispone de datos de benchmarks estandar para comparar con otros rerankers de la misma categoria.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en ranking de texto; no genera texto ni soporta tool calling, agentes, vision ni audio.
- La evaluacion publicada es una suite interna de 150 pares, no un benchmark estandar como MTEB o BEIR, por lo que la generalizacion a otros dominios no esta validada.
- La longitud de contexto configurada en el ejemplo es de 4096 tokens; documentos mas largos requeriran truncado o ajuste de configuracion.
- Los idiomas soportados no estan documentados; no se garantiza un rendimiento multilingue uniforme.
- Riesgo de alucinacion: al ser un modelo de puntuacion, el riesgo se manifiesta como puntuaciones de relevancia erroneas en pares ambiguos o con negativos duros, no como texto inventado.
- La configuracion de servicio requiere flags especificos (`VLLM_BATCH_INVARIANT=1`, `--attention-backend FLASH_ATTN`, `--disable-flashinfer-autotune`) para garantizar el determinismo documentado; sin ellos, el comportamiento puede variar.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la precision en dominios distintos a los evaluados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/geudrik/Qwen3-Reranker-4B-FP8-Dynamic
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Alternativa NVFP4 citada: https://huggingface.co/throwerdopey0/Qwen3-Reranker-4B-seq-cls-NVFP4
- Embedder NVFP4 citado: https://huggingface.co/ironbcc/Qwen3-Embedding-4B-NVFP4
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion proporcionada.
