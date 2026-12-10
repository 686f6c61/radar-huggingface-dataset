# dnotitia/Qwen3.8-Flash-Next-NGQ2

## Resumen

Qwen3.8-Flash-Next-NGQ2 es un checkpoint cuantizado del modelo Qwen3.8-Flash-Next desarrollado por Qwen, publicado por el usuario dnotitia. Se trata de una cuantización selectiva: el backbone completo del modelo se copia byte a byte en bf16 sin modificar, mientras que únicamente la tabla de embeddings n-gram (PLE) se sustituye por su forma empaquetada en 2 bits mediante el método NGQ2. La tabla original ocupa 102,4 GB (16 bits por valor) y pasa a 13,4 GB (2,10 bits por valor), reduciendo el checkpoint total de 360,0 GB a 271,0 GB.

El modelo base es un transformer de tipo `qwen4_exp` con arquitectura de mezcla de expertos (MoE) y un mecanismo de embeddings n-gram de gran tamaño: la tabla PLE contiene 51,2 mil millones de parámetros (320 millones de filas × 160 dimensiones). El interés de esta ficha radica en que demuestra una técnica de compresión de tablas de búsqueda en modelos grandes sin reentrenamiento ni datos de calibración, manteniendo la fidelidad de los códigos almacenados y permitiendo servir el modelo con menos memoria y mayor caché KV.

La relevancia práctica es doble: por un lado, reduce el peso en disco y en memoria del checkpoint; por otro, al liberar memoria en la GPU permite aumentar la caché KV un 55% según las mediciones del autor con vLLM sobre 4 × H200 con TP4. El modelo se distribuye bajo la licencia Qwen Community License 1.0 y requiere `transformers>=5.8` con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen4_exp` con mezcla de expertos (MoE) y tabla de embeddings n-gram (PLE) |
| Parametros totales | 141.919.799.699 (141,9 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el modelo base Qwen3.8-Flash-Next no especifica contexto en la informacion proporcionada) |
| Tipos de cuantizacion | NGQ2: trellis de 2 bits (2,10 bits por valor) solo en la tabla n-gram; backbone en bf16 sin cambios |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (Qwen Community License 1.0) |
| Formato de pesos | safetensors (con codigo personalizado `modeling_ngq2.py`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de tipo `qwen4_exp` con mezcla de expertos y una tabla de embeddings n-gram de 51,2 mil millones de parámetros (320.001.536 filas de 160 dimensiones). Esta ficha no modifica el backbone: todos los tensores del backbone se copian byte a byte desde el modelo base en bf16. La única transformación es la cuantización de la tabla n-gram mediante NGQ2, que aplica un código trellis uniforme de 2 bits a cada fila y restaura la norma L2 original con una ganancia bf16 por fila.

El método NGQ2 emplea el trellis bitshift de QTIP (Tseng et al., 2024) con L = 16 bits de estado, 4 bits por par de valores, el codebook "HYB" (`quantlut_sym`) con tabla base de 512×2 y tail-biting. Cada fila de 160 dimensiones se codifica como una secuencia trellis de 80 pasos (40 bytes), de modo que cada fila se decodifica de forma independiente (granularidad de fila). No se aplica rotación, ni Hessian, ni datos de calibración, ni fine-tuning: el método es libre de datos (data-free) y de tasa uniforme. El direccionamiento y el hashing de la tabla no cambian: la fila empaquetada r reemplaza la fila r de `ple.ple_embedding.ngram_embedding`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. Tampoco se detalla la innovación de decodificación especulativa u otras técnicas del modelo original. La verificación indicada por el autor afirma que las 320.001.536 filas decodifican de forma bit-idéntica a la tabla evaluada.

## Capacidades

- Generación de texto conversacional y de formato largo, heredada del modelo base Qwen3.8-Flash-Next.
- Procesamiento de entrada multimodal imagen-texto, según el pipeline `image-text-to-text` declarado.
- Razonamiento multi-paso y modo de pensamiento (thinking mode), activable mediante `enable_thinking` en la plantilla de chat.
- Soporte de tool calling y function calling, propio de la familia Qwen.
- Capacidades de agente y razonamiento encadenado.
- Capacidades multilingües: no se especifican los idiomas concretos en la información disponible.
- Decodificación de la tabla n-gram en tres ubicaciones (`gpu`, `cpu`, `disk`) con logits bit-idénticos entre ellas.

## Casos de uso

- Servicio de inferencia en clúster con vLLM: el checkpoint reducido (271,0 GB frente a 360,0 GB) permite servir el modelo en 4 × H200 con TP4, con 63,9 GiB de pesos por GPU y una caché KV de 3,15 millones de tokens (frente a 2,03 millones del original), lo que mejora el throughput en cargas de contexto largo.
- Atención al cliente multi-turno: la mayor caché KV derivada de la tabla comprimida permite mantener conversaciones largas con historial extenso sin degradar el TPOT (variación del 2,2% según el autor).
- Generación de código en pipelines de CI/CD: el soporte de tool calling y el modo de pensamiento permiten integrar el modelo en flujos de revisión y generación de parches, siempre que se disponga de hardware de datacenter.
- Análisis de documentos e imágenes: la capacidad imagen-texto permite extraer información de capturas, diagramas o documentos escaneados en flujos de enriquecimiento de datos.
- Investigación en cuantización de tablas de búsqueda: el checkpoint sirve como referencia reproducible para estudiar el impacto de la compresión trellis de 2 bits en tablas n-gram de gran escala, con códigos verificados bit a bit.
- Despliegue con memoria limitada en GPU: la opción `table_device="cpu"` mantiene la tabla en DRAM del host y solo transfiere las filas consultadas a la GPU, reduciendo la presión sobre HBM en entornos con GPUs de menor capacidad.
- Inferencia con almacenamiento NVMe: la opción `table_device="disk"` lee registros alineados de 13,4 GB desde NVMe local con O_DIRECT, útil en nodos con poca memoria pero con almacenamiento rápido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta métricas de despliegue con vLLM sobre 4 × H200 con TP4:

| Metrica | Original bf16 | NGQ2 |
|---|---|---|
| Pesos por GPU | 84,6 GiB | 63,9 GiB |
| Capacidad de cache KV | 2,03 M tokens | 3,15 M tokens (+55%) |
| TPOT | referencia | dentro del 2,2% (una ejecución cada uno) |
| Tamano del checkpoint | 360,0 GB | 271,0 GB |
| Tamano de la tabla n-gram | 102,4 GB (16 bpp) | 13,4 GB (2,10 bpp) |

## Requisitos de hardware

- VRAM estimada: el checkpoint completo pesa 271,0 GB en bf16; con TP4 sobre 4 × H200 se miden 63,9 GiB de pesos por GPU. No cabe en una GPU de consumo.
- GPU recomendadas: H200 (configuración medida por el autor), A100 80 GB y H100 en configuraciones multi-GPU con tensor parallelism.
- GPU de consumo: no es viable por el tamaño del backbone (257,6 GB en bf16); la compresión solo afecta a la tabla n-gram.
- Opciones de despliegue: vLLM con el plugin `vllm-ngq2` (PR en revisión en el árbol de vLLM), `transformers>=5.8` con `trust_remote_code=True`, y el cargador alternativo `ngq.py` incluido en el repositorio.
- Ubicación de la tabla: `table_device="gpu"` (HBM, por defecto), `"cpu"` (DRAM del host) o `"disk"` (NVMe local con O_DIRECT, requiere Linux y gcc).
- Latencia y throughput: TPOT dentro del 2,2% respecto al modelo original en la medición del autor; no se publican valores absolutos de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-NGQ2 (esta ficha) | 141,9 B totales; tabla n-gram en 2 bits | no disponible | qwen-community-1.0 | Hugging Face, 291 descargas |
| Qwen3.8-Flash-Next (base, bf16) | 141,9 B totales; tabla n-gram en 16 bits | no disponible | qwen-community-1.0 | Hugging Face (Qwen) |
| Qwen3.8-Flash-Next FP4 (Nvidia) | cuantización FP4 del mismo base | no disponible | no disponible | distribución local según la fuente web |
| Qwen3.7-Plus | no disponible | no disponible | no disponible | referencia de la familia Qwen según el repositorio oficial |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- `trust_remote_code=True` es obligatorio: sin él, transformers carga la clase integrada `Qwen4ExpForConditionalGeneration`, que no contiene los pesos de la tabla n-gram, y la tabla queda sin inicializar con solo una advertencia por pesos faltantes.
- El cargador genérico registra el aviso "Unknown quantization type, got ngq2"; es esperado y no indica un fallo, ya que `modeling_ngq2.py` adjunta la tabla empaquetada.
- La cuantización solo afecta a la tabla n-gram; el backbone sigue en bf16 y requiere el mismo espacio que el modelo original (257,6 GB), por lo que no reduce los requisitos de VRAM del backbone.
- El método es libre de datos y de tasa uniforme, sin rotación ni calibración; la fidelidad se limita a la verificada por el autor (decodificación bit-idéntica de las filas), pero no se han publicado evaluaciones de calidad downstream en la información disponible.
- La opción `table_device="disk"` requiere Linux, gcc y almacenamiento NVMe local, y construye un archivo de registros de 13,4 GB.
- Riesgo de alucinación y sesgos: no se documentan en la información proporcionada; deben evaluarse sobre el modelo base.
- Idiomas soportados: no disponibles; la ficha no permite confirmar cobertura multilingüe.
- Licencia Qwen Community License 1.0: es necesario revisar sus términos para uso comercial, ya que no es una licencia permisiva estándar y puede imponer restricciones adicionales.
- El modelo base Qwen3.8-Flash-Next y esta variante tienen fechas de publicación de 2026; verificar la vigencia de los enlaces y del plugin de vLLM antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dnotitia/Qwen3.8-Flash-Next-NGQ2
- Árbol de archivos: https://huggingface.co/dnotitia/Qwen3.8-Flash-Next-NGQ2/tree/main
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Paper: https://arxiv.org/abs/2610.21810
- Paper en Hugging Face: https://huggingface.co/papers/2610.21810
- Repositorio del plugin vLLM: https://github.com/go-deung-eo/vllm-ngq2
- PR de vLLM: https://github.com/vllm-project/vllm/pull/66576
- Repositorio oficial de Qwen3.8-Flash-Next: https://github.com/QwenLM/Qwen3.8-Flash-Next/
- Ficha de paquete en Socket: https://socket.dev/huggingface/package/dnotitia/qwen3.8-flash-next-ngq2
- Guía de la variante FP4: https://www.stratat.com/en/guides/qwen3-8-flash-next-fp4-local
