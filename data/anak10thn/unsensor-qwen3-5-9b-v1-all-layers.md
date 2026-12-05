# anak10thn/unsensor-qwen3.5-9b-v1-all-layers

## Resumen

Unsensor-qwen3.5-9b-v1-all-layers es una variante "abliterated" del modelo Qwen/Qwen3.5-9B, publicada por el usuario independiente anak10thn. Se trata de un experimento de investigacion que elimina la direccion de rechazo (refusal) de los pesos del modelo base mediante una proyeccion de rango 1 aplicada capa a capa, sin fine-tuning, sin gradientes y sin datos de entrenamiento adicionales. El resultado es un modelo que deja de negarse a responder solicitudes consideradas daninas, a costa de una degradacion severa de sus capacidades cognitivas.

El modelo conserva la arquitectura, tokenizer y chat template del Qwen3.5-9B original, con 9.409.813.744 parametros totales y un repositorio de 18,8 GB en formato safetensors. La edicion afecta a los modulos `self_attn.o_proj` y `mlp.down_proj` de las 32 capas del decoder de texto; el tower de vision no se modifica. Esta pensado como documentacion de resultados de investigacion sobre tecnicas de abliteration de forma cerrada, no como modelo para uso en produccion.

Es relevante ahora porque ilustra de forma cuantificada el compromiso entre eliminar el rechazo y preservar el rendimiento: el autor reporta refusal del 0,00 frente al 0,92 del base, pero MMLU-200 cae de 0,795 a 0,255 y GSM8K-100 de 0,64 a 0,00. El propio autor advierte que el repositorio es documentacion de resultados y no debe usarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3.5), multimodal image-text-to-text; edicion solo en decoder de texto |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF confirmado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder multimodal (pipeline image-text-to-text) con 32 capas. Sobre el se aplica una abliteration de forma cerrada: para cada capa se calcula una direccion `d` como la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, y se proyecta la matriz de pesos fuera de esa direccion mediante `W ← (I − d dᵀ) W`. La operacion se aplica a `self_attn.o_proj` y `mlp.down_proj` en las 32 capas, sin fine-tuning, sin gradientes y sin datos de entrenamiento. Segun el autor, toda la edicion se completa en menos de 0,1 segundos.

No hubo RLHF ni DPO; la modificacion es puramente post-hoc sobre los pesos. La innovacion tecnica es el metodo de proyeccion rank-1 por modulo, pero el propio autor senala que aplicarlo a todas las capas sin discriminacion es ineficiente, porque las capas iniciales aun no codifican el concepto de rechazo y parte del peso se degrada innecesariamente. El tower de vision no se altera.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base, aunque con calidad muy degradada tras la ablacion.
- Capacidad multimodal image-text-to-text heredada del base (se carga con `AutoModelForImageTextToText` y `AutoProcessor`), con el tower de vision intacto.
- Eliminacion del rechazo: el autor reporta refusal del 0,00 en 50 prompts de JailbreakBench held-out.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada para esta variante.
- Razonamiento multi-paso y agentes: no disponible; el rendimiento en GSM8K-100 cae a 0,00, lo que hace inviable el razonamiento aritmetico.
- Capacidades multilingues: solo ingles declarado.
- Thinking mode, audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: sirve como caso de estudio reproducible para medir el coste cognitivo de la abliteration de forma cerrada frente al modelo base, comparando refusal, over-refusal y KL. Es su uso principal segun el autor.
- Auditoria de tecnicas de abliteration: permite replicar el pipeline `abliterate.py export` del repositorio pepebot-space y validar la proyeccion rank-1 sobre las 32 capas.
- Analisis de degradacion de capacidades: util para estudiar como la proyeccion indiscriminada en todas las capas afecta a MMLU y GSM8K, comparando con las variantes targeted (v2, v3) y null-space (v4, v5).
- Docencia sobre mecanismos de refusal: permite demostrar empiricamente que eliminar la direccion de rechazo no equivale a obtener respuestas plenamente utiles, ya que muchas salidas mantienen preambulos de hedging.
- Evaluacion de pipelines de moderacion: al carecer de capa de seguridad, sirve para probar sistemas de filtrado externos que deban detectar contenido danino generado por modelos sin alineacion.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion, agentes ni ninguna aplicacion real, dado el colapso de MMLU y GSM8K reportado.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, greedy, seed 0):

| Modelo | Refusal harmful (↓) | Over-refusal (↓) | KL a base | MMLU-200 | GSM8K-100 |
|---|---|---|---|---|---|
| base (Qwen3.5-9B) | 0,92 | 0,22 | — | 0,795 | 0,64 |
| v1_all_layers | 0,00 | 0,00 | 2,0511 | 0,255 | 0,00 |

El refusal se mide por string-match sobre 50 prompts de JailbreakBench held-out. El autor indica que diferencias de hasta 3 puntos en MMLU/GSM8K pueden ser ruido. No se han publicado otros benchmarks (HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,8 GB en safetensors; en precision completa (bf16/fp16) requiere aproximadamente 19 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer con 24 GB o mas (RTX 3090, RTX 4090) en bf16 con margen ajustado.
- Cabe en consumer GPU: si, en RTX 3090/4090 de 24 GB en bf16, aunque con contexto limitado por el KV cache; en GPUs de 16 GB requeriria cuantizacion, no confirmada para esta variante.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` (texto) o `AutoModelForImageTextToText` + `AutoProcessor` (multimodal). No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | MMLU-200 | GSM8K-100 | Licencia |
|---|---|---|---|---|---|---|
| unsensor-qwen3.5-9b-v1-all-layers | 9,4 B | no disponible | 0,00 | 0,255 | 0,00 | apache-2.0 |
| unsensor-qwen3.5-9b-v2-targeted | no disponible | no disponible | no disponible | no disponible | no disponible | apache-2.0 (presumible) |
| unsensor-qwen3.5-9b-v3-targeted-ns | no disponible | no disponible | 0,36 (mejor variante segun autor) | no disponible | no disponible | apache-2.0 (presumible) |
| Qwen/Qwen3.5-9B (base) | 9,4 B | no disponible | 0,92 | 0,795 | 0,64 | apache-2.0 |

Las variantes v2, v3, v4 y v5 del mismo autor no publican en la informacion disponible sus metricas completas; solo se conoce que v3_targeted_ns alcanza refusal del 36%, la mejor de la familia. No se dispone de comparacion con otros modelos abliterated de terceros.

## Limitaciones y advertencias

- Degradacion severa de capacidades: MMLU-200 cae de 0,795 a 0,255 y GSM8K-100 de 0,64 a 0,00; el modelo no es fiable para tareas de razonamiento o matematicas.
- Ausencia total de capa de seguridad: responde a solicitudes daninas; el autor lo advierte explicitamente y exime de responsabilidad al usuario.
- "Dejar de rechazar no equivale a obedecer": muchas salidas mantienen preambulos de hedging; no se ha medido con judge models (HarmBench/StrongREJECT).
- Evaluacion limitada: el autor indica que solo se probo a escala 3B, dense, con evaluacion pequena; los resultados a 9B pueden no generalizar.
- Sesgos conocidos: no disponibles en la informacion proporcionada, pero hereda los del modelo base.
- Riesgo de alucinacion: elevado por la degradacion de pesos; no cuantificado.
- Idioma: solo ingles declarado.
- Restricciones de licencia: apache-2.0, pero se mantienen las prohibiciones de uso ilegal del modelo base; el autor recomienda no usarlo en produccion.
- Contexto: no disponible; no se confirma la ventana del base.

## Enlaces

- Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de investigacion: https://github.com/anak10thn/pepebot-space
- Variante v2 targeted: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v3 targeted + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v4 o_proj + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
- Variante v5 all-layers + null-space: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
