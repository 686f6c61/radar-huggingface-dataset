# bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT8

## Resumen

`bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT8` es una cuantizacion GPTQ de 8 bits del modelo MoE multimodal Qwen4-35B-A3B, publicada por el usuario bradharrison. La cuantizacion es selectiva: solo los 30.720 lineales de los expertos enrutados (256 expertos por capa, 8 activos) se almacenan en 8 bits con grupo de 128 y escalas en fp16; el resto de la red (backbone GDN, expertos compartidos, atencion completa, torre de vision, cabezas MTP y tabla PLE) permanece en BF16.

El modelo base emplea una arquitectura hibrida de 40 capas: 30 capas de atencion lineal Gated DeltaNet (GDN) y 10 capas de atencion completa con GQA e indexador disperso (capas 3, 7, 11... 39), con dimension oculta de 2048. La cuantizacion esta orientada a hardware AMD gfx906 (tag `amd`, `gfx906`), lo que la hace relevante para quienes despliegan modelos MoE grandes en GPUs AMD antiguas con soporte de operaciones de 8 bits.

El repositorio ocupa 62,3 GB en 11 shards (58,0 GiB de pesos, 124.140 tensores) y se distribuye bajo licencia Apache 2.0. El pipeline declarado es `image-text-to-text`, lo que confirma que conserva la torre de vision del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas GDN lineal + 10 capas full attention con GQA e indexador), multimodal con torre de vision y cabeza MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (segun nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W8A8 (grupo 128, simetrico, `desc_act=false`, escalas fp16); expertos enrutados en 8 bits, resto en BF16; tabla PLE cuantizada a INT8 por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `gptq` estandar), 11 shards, 58,0 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE hibrido de 40 capas con dimension oculta 2048. Treinta capas usan atencion lineal Gated DeltaNet (GDN) con proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `conv1d`, `dt_bias`, `A_log` y `out_proj`; las diez restantes (capas 3, 7, 11, ..., 39) usan atencion completa con GQA, normalizacion Q/K y un indexador disperso (`self_attn.indexer.*`). Cada capa MoE contiene 256 expertos enrutados con 8 activos, un router (`mlp.gate`), un `shared_expert_gate` y un experto compartido BF16. Ademas, la capa 1 incorpora una tabla PLE (embedding posicional/lexico) con cabezas de n-gramas, y el modelo incluye una cabeza MTP (multi-token prediction) con `fc_embedding`, `fc_hidden` y una capa adicional.

La cuantizacion se realizo con `gptqmodel:7.15.0` en modo true-sequential y activation-group-aware, solo sobre los 30.720 lineales `mlp.experts.{0..255}.{gate,up,down}_proj` de las 40 capas. La tabla PLE no es un lineal y no puede cuantizarse con GPTQ, por lo que se distribuye en INT8 por separado. El resto del modelo (embedding, `lm_head`, router, expertos compartidos, hiperconexiones `attn_hyper_connection` y `mlp_hyper_connection`, atencion GDN y completa, torre de vision con 27 bloques y cabeza MTP) se mantiene en BF16. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes: la torre de vision (patch_embed, pos_embed, 27 bloques y merger) se conserva intacta en BF16.
- Razonamiento multi-paso con cabeza MTP (multi-token prediction) para decodificacion especulativa.
- Atencion hibrida con indexador disperso para eficiencia en contextos largos.
- Tabla PLE con cabezas de n-gramas para modelado lexico y de entidades.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia multimodal en GPUs AMD gfx906: el modelo esta etiquetado explicitamente para AMD gfx906 y cuantiza solo los expertos a 8 bits, lo que reduce el peso de los 30.720 lineales MoE y permite ejecutar un MoE de 35B en hardware AMD con soporte de operaciones INT8.
- Servicio de chat multimodal en produccion: al conservar la torre de vision en BF16 y la plantilla de chat original, puede atender conversaciones multi-turno con imagenes sin degradacion de la entrada visual, usando vLLM o TGI con soporte GPTQ.
- Generacion de codigo con decodificacion especulativa: la cabeza MTP incluida permite acelerar la generacion autoregresiva mediante prediccion multi-token, util en pipelines de autocompletado o agentes de codigo.
- Procesamiento de documentos con imagenes: extraccion y resumen de informacion de capturas, formularios o diagramas combinando vision e idioma en una sola pasada.
- Analisis de textos largos con atencion hibrida: las 30 capas GDN reducen el coste de atencion frente a un transformer denso, lo que favorece tareas de resumen y recuperacion sobre documentos extensos.
- Experimentacion en investigacion sobre MoE cuantizados: la receta "solo expertos en 8 bits, backbone en BF16" sirve como referencia reproducible para estudiar el impacto de la cuantizacion selectiva en calidad y latencia.
- Despliegue en entornos con VRAM limitada: al reducir los pesos MoE a 8 bits, el checkpoint de 58 GiB puede caber en configuraciones de una o dos GPUs de 48-80 GB segun el backend y el tamaño de lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 58,0 GiB en BF16/INT8 mixto; se requiere al menos ~60 GB de VRAM para cargar los pesos completos, mas overhead de activaciones y cache KV (no disponible).
- GPU recomendadas: AMD gfx906 (tag explicito del autor); GPUs con soporte GPTQ como A100 80GB, H100 80GB o MI200/MI300 para el checkpoint completo.
- Cabe en consumer GPU: no en una sola GPU consumer de 24 GB; seria necesario offload a CPU o una cuantizacion adicional no incluida en este repo.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI con soporte GPTQ; llama.cpp/Ollama no estan confirmados para esta arquitectura hibrida GDN.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT8 | 35B totales / 3B activos | no disponible | GPTQ W8A8 expertos + BF16 resto | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion solo afecta a los expertos enrutados; el backbone BF16 mantiene el checkpoint en 58 GiB, por lo que el ahorro de VRAM es parcial respecto al modelo original.
- El recuento de parametros (35B/3B) proviene del nombre del modelo y no esta verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La tabla PLE se cuantiza a INT8 por separado y puede introducir degradacion adicional en tareas dependientes de n-gramas o entidades.
- No hay informacion sobre idiomas soportados, contexto maximo ni benchmarks, lo que impide evaluar calidad frente al modelo base.
- Riesgo de alucinacion no cuantificado: no se han publicado evaluaciones de fidelidad tras la cuantizacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion al modelo base Qwen/Qwen4-35B-A3B.
- El soporte de la arquitectura hibrida GDN + indexador disperso en backends de inferencia (vLLM, TGI, llama.cpp) no esta confirmado en la informacion disponible; verificar compatibilidad antes de produccion.
- El modelo esta etiquetado para AMD gfx906; en otras GPUs el rendimiento de las operaciones INT8 puede variar.

## Enlaces

- Hugging Face: https://huggingface.co/bradharrison/Qwen4-35B-A3B-W8A8-PLE-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantizacion GPTQ: https://github.com/ModelCloud/GPTQModel
