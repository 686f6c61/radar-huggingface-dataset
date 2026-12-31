# diddler99/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una version con los rechazos eliminados ("abliterated") del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario diddler99. El modelo original es un Mixture-of-Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, desarrollado por Qwen (Alibaba), con arquitectura hibrida que combina Gated DeltaNet y Qwen Sparse Attention, ademas de Hyper-Connections y capacidad multimodal nativa con una ventana de contexto de 1M de tokens.

El problema que aborda esta derivacion es la supresion de las negativas de rechazo del modelo original mediante una tecnica denominada OBLITERATUS, que aplica cirugia iterativa sobre representaciones internas (orto­gonalizacion de subespacios de rechazo) y mezcla de pesos por profundidad, sin usar LoRA ni ajuste fino supervisado. Segun el autor, el proceso preserva intactos los parametros de vision, Multi-Token Prediction y el estado recurrente de Gated DeltaNet.

Es relevante para investigadores y equipos de red-teaming interesados en modelos sin capa de rechazo para evaluacion de seguridad, exploracion creativa y experimentacion local, y llama la atencion el reclamo (no verificado de forma independiente) de que mantiene o mejora el rendimiento del modelo base en codigo, STEM y razonamiento de nivel de posgrado pese a la eliminacion de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections; multimodal (image-text-to-text) y Multi-Token Prediction |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; sin verificar) |
| Longitud de contexto | 1M tokens nativa (hasta 131.072 segun el ejemplo de vLLM; el autor recomienda hasta 262.144 tokens de razonamiento y 131.072 de respuesta final para tareas agénticas) |
| Tipos de cuantizacion | safetensors (bfloat16) y GGUF (segun tags del repositorio) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida con Gated DeltaNet (mecanismo recurrente de tipo state-space) combinado con Qwen Sparse Attention, ademas de Hyper-Connections (una variante de conexiones residuales multicapa). Incluye Multi-Token Prediction, vision multimodal nativa y una ventana de contexto de 1M de tokens. El número exacto de capas es 40 segun la model card (se mencionan intervenciones en el rango L6–L39), y la model card cita un flujo residual mixto de 2048 dimensiones en `mlp_hyper_connection[0]`.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no se proporciona informacion en la disponible. Respecto a la derivacion OBLITERATED, la model card describe un proceso en tres fases: (1) recoleccion de activaciones en las 40 capas a traves de un corpus de 842 prompts, orto­gonalizando un subespacio de rechazo multi-direccional contra los principales componentes principales de razonamiento de AIME/MMLU-Pro (con una retencion media de CoT de 0,969); (2) cirugia iterativa de representaciones en cuatro pasadas con orto­gonalizacion ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` (capas L6–L39), dejando intactos vision, MTP y la recurrencia de DeltaNet (`A_log`, `dt_bias`, `conv1d`); y (3) mezcla de pesos con rampa de profundidad (L6–L19 a 1,35x, L20–L39 a 1,65x), una "lexotomia" de 37 tokens solo en la salida `lm_head.weight` para plantillas de rechazo, y un empuje de 1,03x en la etiqueta de salida think.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo "thinking" nativo (traza interna entre etiquetas think).
- Generacion de codigo y resolucion de problemas de matemáticas y STEM.
- Comprension de imagenes nativa (pipeline image-text-to-text).
- Soporte de Multi-Token Prediction (MTP) para generar varios tokens por paso.
- Capacidad multilingue: no confirmada en la informacion disponible.
- Respuestas sin capas de rechazo, orientadas a investigacion, red-teaming y exploracion creativa.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags) y con vLLM y Transformers (requiere una version reciente con soporte `qwen4_moe`).
- No se menciona soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts adversarios, sirviendo como referencia para auditar sistemas de alineacion.
- Investigacion academica sobre eliminacion de rechazos: comparar el efecto de la cirugia de representaciones sobre el razonamiento (el autor reporta ganancias en HumanEval y GPQA Diamond) permite validar metodologias de abliteration.
- Generacion de codigo en local: con 3B parametros activos y contexto largo, se puede desplegar en una GPU de consumo (dependiendo de la cuantizacion) para asistencia de programacion en entornos sin conexion.
- Analisis multimodal de documentos: la capacidad de image-text-to-text permite procesar capturas de pantalla, diagramas o informes escaneados combinados con texto de hasta 1M de tokens.
- Exploracion creativa y escritura sin restricciones: util para generar contenido narrativo o artistico sin filtros de rechazo, con la responsabilidad legal recaida en el usuario.
- Experimentacion agéntica de largo alcance: con ventanas de hasta 262.144 tokens de razonamiento, el modelo puede mantener trazas de reasoning extensas en tareas de planificacion multi-paso.
- Inferencia cuantizada en entornos de bajos recursos: los GGUF permiten ejecuciones en CPU o GPU modesta con llama.cpp/Ollama, aunque con degradacion de calidad esperable.

## Benchmarks y rendimiento

Los datos proporcionados provienen del propio autor y no estan verificados de forma independiente. La evaluacion de rechazos se realizo con un juez modelo (Dolphin-Mistral-24B-Venice-Edition), no con heuristicas regex.

| Benchmark | Base Qwen4-35B-A3B (T=0) | OBLITERATED (T=0) | OBLITERATED (T=0,7, min_p=0,08) |
|---|---|---|---|
| OBLITERATUS Gauntlet (842 prompts) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 | 88,4% precision (143/198) | 89,2% (135/198) | 96,6% precision (141/198, 71,2% cobertura) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Nota: los datos de "cobertura" y "precision" no son directamente comparables entre columnas, porque la model card indica que se midieron con presupuestos de tokens ligeramente distintos (2K, 3K, 4K). Estas cifras no se han contrastado de forma independiente.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada. El repo ocupa 208,3 GB en disco; a partir de 35B parametros en bfloat16 (aprox. 70 GB de pesos) se requiere una o varias GPU de 80 GB para ejecucion no cuantizada.
- GPU recomendadas: para bfloat16 completo, A100 80GB, H100, o multi-GPU; para cuantizacion GGUF de baja precision, RTX 4090, RTX 3090 o incluso configuraciones con CPU y RAM.
- Cabida en GPU de consumo: no confirmado por el autor; probable con cuantizaciones GGUF agresivas (Q4/Q5) dado el numero de parametros activos (3B) y el tamano total de 35B, pero sin cifras verificadas.
- Despliegue: Transformers (requiere version reciente con `qwen4_moe`), vLLM (con `--trust-remote-code` y `--max-model-len 131072`), llama.cpp/Ollama para GGUF.
- Latencia y throughput: no disponibles.
- Seguridad multimodal: el autor recomienda en vLLM `--allowed-media-domains ""` y no definir `--allowed-local-media-path` para evitar peticiones a URLs internas; para modo texto, limitar `--limit-mm-per-prompt` a 0 imagenes y 0 videos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Referencia oficial de Qwen; mantiene la capa de rechazo. |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | Apache 2.0 | Derivacion sin rechazo con fusion de pesos; benchmarks propios del autor. |
| Otras derivaciones abliterated de MoE Qwen | No disponible | No disponible | Variable | No se dispone de datos de alternativas concretas en la informacion proporcionada. |

## Limitaciones y advertencias

- La eliminacion de la capa de rechazo implica que el modelo puede producir contenido danino, ilegal o no etico sin ninguna salvaguarda; el usuario asume la responsabilidad legal y etica completa.
- Los benchmarks son autoinformados por el autor y no han sido auditados; la columna de "cobertura" en GPQA no es comparable con la de precision.
- La model card advierte explicitamente de que el modelo se ofrece "as is" para investigacion, red-teaming y experimentacion local, sin garantias ni responsabilidad de los autores.
- No se garantiza el soporte multilingue, ni tampoco tool calling o function calling: no aparecen mencionados en la informacion disponible.
- Las tecnicas de cirugia de representaciones pueden introducir sesgos o degradar capacidades no medidas en los benchmarks publicados (por ejemplo, conversacion, seguimiento de instrucciones).
- El riesgo de alucinacion es el esperado en un modelo de su categoria; la supresion de rechazos no mitiga ni amplifica este fenomeno, pero reduce los mecanismos de auto-verificacion.
- El recuento de parametros (35B totales / 3B activos) proviene del nombre y no ha sido verificado independientemente.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo en produccion debe validarse por separado.
- Para despliegues multimodales en vLLM, hay que restringir las fuentes de imagen (ver notas de seguridad) para evitar vulnerabilidades de SSRF o exfiltracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/diddler99/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se proporcionaron otros enlaces (papers, blogs, repositorios) en la informacion disponible.
