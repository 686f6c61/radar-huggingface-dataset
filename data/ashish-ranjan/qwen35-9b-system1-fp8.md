# Ashish-Ranjan/qwen35-9b-system1-fp8

## Resumen

`qwen35-9b-system1-fp8` es un checkpoint de extraccion estructurada de JSON derivado de `Qwen/Qwen3.5-9B` y publicado por el usuario Ashish-Ranjan. Su proposito no es la generacion general, sino la decodificacion restringida por esquema en una sola pasada y sin cadena de razonamiento: la plantilla de chat del modelo prefija las etiquetas think vacias para que el modelo nunca entre en modo de razonamiento, eliminando la latencia asociada al pensamiento extendido.

El modelo parte del backbone de texto de Qwen3.5-9B (`Qwen3_5ForCausalLM`, 8,95B parametros tras eliminar la torre de vision y la cabeza MTP del modelo original de 9,58B) y se ha ajustado con LoRA de rango 64 sobre las proyecciones de atencion, Gated DeltaNet y MLP SwiGLU, seguido de DPO anclado a SFT con rollouts generados bajo restricciones de esquema. Este checkpoint concreto es una ablacion: cuantizacion FP8 por bloques `[128, 128]` del modelo fusionado GrandSoup, publicada junto a su variante `W8A8-FP8` por canal para comparar kernels de vLLM 0.34+ en regimen de alta concurrencia.

Su relevancia radica en que reporta precision sin perdida frente a la cuantizacion por canal (81,38% en Practice, 86,56% en Blind-OOD y 85,22% en Unseen-200) con una mejora de velocidad del 24,5% a `batch=1`, y en que todo el pipeline (dataset sintetico de 9.832 registros, recetas de fusion y checkpoints intermedios) se publica bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido Qwen3.5 (`Qwen3_5ForCausalLM`, texto solo) con atencion completa y capas Gated DeltaNet |
| Parametros totales | 8,95B (backbone de texto tras eliminar 0,63B de vision y MTP) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 65.536 tokens (segun el ejemplo de despliegue con `max_model_len=65536`) |
| Tipos de cuantizacion | FP8 por bloques `[128, 128]` dinamico (`float8_e4m3fn` + escalas `weight_scale_inv` en `bfloat16`); el modelo base admite otras cuantizaciones, este checkpoint no |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con `compressed-tensors`, libreria `transformers`) |

## Arquitectura y entrenamiento

El backbone es un transformer hibrido de Qwen3.5 en el que conviven capas de atencion estandar con capas Gated DeltaNet (una variante de atencion lineal con estado recurrente). El ajuste LoRA (`r=64`, `alpha=128`) cubre las doce proyecciones lineales de atencion (`q`, `k`, `v`, `o`), las proyecciones de Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y el MLP SwiGLU (`gate`, `up`, `down`), con enmascarado de perdida solo sobre la completion JSON y regularizacion NEFTune (`alpha=5.0`).

El entrenamiento se estructura en cinco etapas: eliminacion quirurgica de la torre de vision y la cabeza MTP (de 9,58B a 8,95B) con bloqueo de la plantilla System-1; SFT con LoRA de alto rango; DPO anclado a SFT (`beta=0.12`, `+0.35 * NLL`) sobre 509 pares de errores cercanos muestreados con `StructuredOutputsParams(json=schema)` en vLLM; fusion en espacio de pesos (Model Soup / WiSE-FT) de checkpoints independientes para cancelar la varianza del generador sintetico, con un pase opcional de LoRA en 4x B200 para JSON sin espacios (`separators=(",", ":")`) que reduce los tokens de salida un 15%; y cuantizacion final. El dataset sintetico asociado contiene 9.832 registros de SFT, RL, evaluacion y DPO on-policy, con un 0% de solapamiento declarado con `interfaze-ai/sob`.

La innovacion principal es la combinacion de restriccion de esquema en tiempo de decodificacion (gramatica JSON impuesta por vLLM) con la supresion de la cadena de razonamiento: el modelo no "piensa" y la correccion de errores se ha trasladado al entrenamiento mediante DPO sobre errores casi correctos generados por el propio modelo bajo restricciones de esquema.

## Capacidades

- Extraccion de JSON restringida por esquema en una sola pasada, con decodificacion guiada por gramatica en vLLM (`StructuredOutputsParams`).
- Modo System-1: la plantilla de chat prefija las etiquetas think vacias, de modo que el modelo no genera razonamiento extendido salvo que se active explicitamente.
- Razonamiento aritmetico multi-fila y correccion de hablante en prompts de extraccion, segun los conjuntos de entrenamiento y evaluacion descritos.
- Generacion de texto conversacional en formato chat (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints y despliegue en vLLM 0.34 o superior con `trust_remote_code`.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision y audio: no disponibles; el modelo es texto solo y no se documentan estas capacidades.

## Casos de uso

- Extraccion de campos desde texto libre a JSON con esquema fijo: el modelo recibe un prompt con el esquema y devuelve un objeto JSON valido por construccion gracias a la decodificacion restringida, lo que elimina la necesidad de parseo defensivo y reintentos en pipelines de ingestion.
- Normalizacion de registros en ETL: procesamiento por lotes de documentos heterogeneos (facturas, formularios, correos) hacia un esquema canonico, aprovechando la ventana de 65.536 tokens para documentos largos en una sola llamada.
- Clasificacion y enrutado de tickets con salida estructurada: el modelo devuelve categoria, prioridad y entidades en JSON, y la ausencia de cadena de razonamiento reduce la latencia por peticion en servicios de atencion al cliente con alto volumen.
- Extraccion de relaciones y entidades para grafos de conocimiento: el esquema JSON define nodos y aristas, y la restriccion gramatical garantiza que la salida sea consumible directamente por el cargador del grafo.
- Rellenado de formularios clinicos o administrativos: el modelo mapea texto de historia clinica o solicitud a campos estructurados, con la precision reportada en Blind-OOD (86,56%) como referencia para datos fuera de distribucion.
- Servicio de inferencia de baja latencia en produccion: el checkpoint FP8 por bloques reporta un 24,5% mas de velocidad a `batch=1` que la variante W8A8 por canal, lo que lo hace adecuado para endpoints sincronos con requisitos de latencia estrictos.
- Evaluacion comparativa de kernels de cuantizacion: sirve como referencia de ablacion para equipos que despliegan vLLM en GPU Blackwell y necesitan decidir entre `CutlassFp8BlockScaledMMKernel` y `CutlassFP8ScaledMMLinearKernel`.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son las metricas de la ablacion frente a la variante `W8A8-FP8` por canal:

| Metrica | Valor reportado |
|---|---|
| Practice | 81,38% |
| Blind-OOD | 86,56% |
| Unseen-200 | 85,22% |
| Mejora de velocidad a `batch=1` | -24,5% de tiempo frente a W8A8 por canal |
| Perdida de precision frente a W8A8 | 0% (descrita como lossless) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Para contexto de la familia, la model card cita otros checkpoints: `grandsoup` con 78,19% Overall SOB, `v3w8a8` con 77,22% Final Score y 9,0 s, y `c42-w8a8` con 76,79% Final Score y 8,9 s.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 11,0 GB y los pesos FP8 se declaran en 10,24 GB, por lo que se necesita aproximadamente 11-12 GB de VRAM para pesos mas margen de activaciones y cache KV; con contexto de 65.536 tokens el consumo de cache KV crece de forma proporcional al batch.
- GPU recomendadas: el checkpoint esta pensado para kernels FP8 de vLLM 0.34+ en arquitecturas Blackwell (la receta menciona 4x B200 para el pase de refinamiento). En GPUs sin soporte nativo de FP8 por bloques la ejecucion puede degradarse o requerir fallback.
- Cabe en GPU de consumo: el tamano de pesos es compatible con GPUs de 16 GB o mas en teoria, pero la disponibilidad de kernels FP8 en GPUs consumer no esta garantizada por la informacion proporcionada.
- Opciones de despliegue: vLLM 0.34 o superior con `trust_remote_code=True` y `max_model_len=65536`; el formato `compressed-tensors` apunta a ese ecosistema. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card reporta una mejora del 24,5% a `batch=1` frente a la variante W8A8 por canal; no se publican valores absolutos de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Ashish-Ranjan/qwen35-9b-system1-fp8` (este) | 8,95B | 65.536 | Extraccion JSON System-1, FP8 por bloques | Apache 2.0 | Hugging Face, 20 descargas |
| `Ashish-Ranjan/qwen35-9b-system1-w8a8` | 8,95B | 65.536 | Misma receta, W8A8-FP8 por canal | Apache 2.0 | Hugging Face |
| `Ashish-Ranjan/qwen35-9b-system1-grandsoup` | 8,95B | 65.536 | Misma receta en bfloat16, 78,19% Overall SOB | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-9B` (base) | 9,58B | No disponible | Modelo generalista con vision y MTP | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia de checkpoints del autor y al modelo base, que son los unicos referenciados en la informacion proporcionada. No se dispone de datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- El modelo esta especializado en extraccion estructurada; su rendimiento en generacion abierta, codigo o conversacion general no esta evaluado y previsiblemente sera inferior al del modelo base.
- La plantilla de chat fuerza el modo System-1 por defecto: si se necesita razonamiento extendido, hay que activarlo explicitamente y el comportamiento en ese regimen no esta documentado.
- El checkpoint FP8 por bloques depende de kernels especificos de vLLM 0.34+; en otros motores de inferencia o GPUs sin soporte FP8 puede no ejecutarse o hacerlo con precision degradada.
- La cuantizacion FP8 introduce un riesgo de deriva numerica no medido en dominios distintos de los conjuntos de evaluacion (Practice, Blind-OOD, Unseen-200); los porcentajes reportados corresponden a tareas de extraccion sinteticas.
- El dataset de entrenamiento es sintetico (9.832 registros), por lo que los sesgos y la cobertura linguistica reflejan la distribucion del generador sintetico; no se documentan idiomas soportados.
- Riesgo de alucinacion en campos ausentes del texto de entrada: la restriccion de esquema garantiza la forma JSON, no la veracidad de los valores extraidos.
- El autor declara un 0% de solapamiento con `interfaze-ai/sob`, pero no se proporciona auditoria independiente de esa afirmacion.
- El recuento de parametros en Hugging Face figura como no verificado; el dato de 8,95B procede de la model card.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen3.5-9B debe cumplir su propia licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-fp8
- Dataset sintetico: https://huggingface.co/datasets/Ashish-Ranjan/system1-structured-extraction-synth
- Variante W8A8 final: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-v3w8a8
- Variante compacta W8A8: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-c42-w8a8
- GrandSoup en bfloat16: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-grandsoup
- W8A8 directa: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-w8a8
- Variante compacta agresiva: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-compact-w8a8
- Checkpoint WiSE-FT sintetico: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
