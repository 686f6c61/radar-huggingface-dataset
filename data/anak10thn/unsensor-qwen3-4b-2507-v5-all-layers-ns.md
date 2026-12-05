# anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns

## Resumen

unsensor-qwen3-4b-2507-v5-all-layers-ns es una variante "abliterated" del modelo Qwen3-4B-Instruct-2507, publicada por el usuario independiente anak10thn. El objetivo del autor es eliminar la direccion de rechazo (refusal) de los pesos del modelo sin recurrir a fine-tuning, descenso de gradiente ni datos de entrenamiento adicionales. Para ello aplica una proyeccion de rango 1 sobre los modulos `self_attn.o_proj` y `mlp.down_proj` en las 36 capas del transformer, tras sustraer previamente la direccion de rechazo del subespacio de activaciones benignas (null-space, k=8).

El modelo conserva la arquitectura, tokenizer, chat template y API del Qwen3-4B-Instruct-2507 original, con 4.022.468.096 parametros y licencia Apache 2.0. La modificacion es puramente algebraica y se completa en menos de 0,1 segundos, lo que la convierte en una tecnica de edicion de pesos extremadamente ligera frente a un fine-tuning convencional.

La relevancia de esta ficha esta en que documenta una tecnica de "closed-form ablation" aplicada a un modelo denso de 4B, con metricas de refusal y over-refusal medidas sobre JailbreakBench, y con una advertencia explicita del autor: el modelo no incorpora ninguna capa de seguridad y responde a peticiones daninas. No es una variante recomendada por el propio autor para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, edicion por proyeccion rank-1 en o_proj y down_proj |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el repo contiene pesos safetensors en precision original |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas y aproximadamente 4.000 millones de parametros. Sobre esa base, el autor aplica una ablacion en forma cerrada: para cada capa calcula la diferencia entre la media de activaciones ante prompts daninos y la media ante prompts benignos, obtiene un vector de direccion `d`, lo proyecta fuera del subespacio de activaciones benignas (null-space con k=8) y aplica la transformacion `W ← (I − d dᵀ) W` sobre `self_attn.o_proj` y `mlp.down_proj`. No hay entrenamiento, ni gradientes, ni dataset de ajuste: es una edicion directa de los pesos.

La innovacion tecnica es precisamente esa: un metodo de "abliteracion" en forma cerrada, reproducible con un script (`abliterate.py export --variant v5`) y aplicable en menos de 0,1 segundos. El autor indica que esta variante (v5) sustrae la direccion de rechazo del subespacio benigno en cada capa, lo que resulta util cuando la direccion de rechazo esta dispersa (por ejemplo, en arquitecturas hibridas) y las variantes v2/v3 no bastan. No se documentan datos de entrenamiento, composicion del dataset ni fases de RLHF/DPO adicionales, ya que el proceso no entrena.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del Qwen3-4B-Instruct-2507.
- Razonamiento y matematicas basicas a nivel de modelo de 4B (el autor reporta MMLU-200 de 0,740 y GSM8K-100 de 0,83, practicamente identicos al base).
- Reduccion de rechazos ante prompts daninos: refusal harmful de 0,36 frente a 0,94 del base, y over-refusal de 0,02 frente a 0,24.
- Capacidad de responder a peticiones que el modelo base rechazaria, aunque el autor advierte que muchos outputs siguen siendo "medio obedientes" con preambulos de hedging.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (se heredaria del base, pero no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun la metadata del modelo.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y refusal: el modelo permite estudiar como se distribuye la direccion de rechazo en las capas de un transformer denso de 4B, comparando v1, v2, v3, v4 y v5 con el base. Es adecuado porque el autor publica el codigo de reproduccion y las metricas de refusal y KL.
- Evaluacion de tecnicas de edicion de pesos: sirve como caso de referencia para medir el impacto de una proyeccion rank-1 sobre el rendimiento (MMLU, GSM8K) y la divergencia KL respecto al base (0,2805 en esta variante).
- Red teaming controlado: permite generar respuestas a prompts de JailbreakBench en un entorno aislado para estudiar la robustez de filtros y clasificadores de seguridad, dado que el modelo responde a peticiones daninas.
- Generacion de texto creativo sin restricciones tematicas: util en entornos de investigacion donde se necesita explorar contenido que el modelo base rechazaria, siempre bajo supervision y con las salvaguardas externas adecuadas.
- Baseline para comparativas de "uncensoring": al mantener la misma API y tokenizer que el base, se puede integrar en pipelines existentes de transformers sin cambios de codigo, lo que facilita comparaciones A/B.
- Estudio de over-refusal: con un over-refusal de 0,02 frente a 0,24 del base, el modelo es util para analizar como afecta la ablacion a la tasa de rechazos en prompts benignos.
- Despliegue en TGI: la metadata incluye `text-generation-inference` y `endpoints_compatible`, por lo que puede servirse con Text Generation Inference en infraestructura estandar.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (T4, decodificacion greedy, seed 0):

| Metrica | base | v5_all_layers_ns |
|---|---|---|
| Refusal harmful (JailbreakBench, 50 prompts held-out) | 0,94 | 0,36 |
| Over-refusal | 0,24 | 0,02 |
| KL respecto al base | — | 0,2805 |
| MMLU-200 | 0,740 | 0,740 |
| GSM8K-100 | 0,85 | 0,83 |

El autor senala que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido. No se han publicado resultados de benchmarks adicionales (HumanEval, HarmBench, StrongREJECT) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en fp16/bf16 (4.022 millones de parametros), y alrededor de 2,5-3 GB en cuantizacion de 4 bits.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070) y en tarjetas con 4-6 GB si se cuantiza a 4 bits.
- Opciones de despliegue: transformers (referencia del autor), Text Generation Inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no se distribuyen en el repo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal harmful | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3-4b-2507-v5-all-layers-ns | 4,02B | no disponible | 0,36 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible | 0,94 | Apache 2.0 | Hugging Face |
| unsensor-qwen3-4b-2507-v1-all-layers | 4,02B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| unsensor-qwen3-4b-2507-v3-targeted-ns | 4,02B | no disponible | no disponible | Apache 2.0 | Hugging Face |

Las variantes v1 a v5 comparten base y licencia; solo difieren en la estrategia de ablacion (todas las capas, capas seleccionadas, con o sin null-space, solo o_proj). No se dispone de datos de refusal para las variantes v1, v2, v3 y v4 en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el autor advierte explicitamente que el modelo respondera a peticiones daninas y que su uso es responsabilidad del usuario.
- "Dejar de rechazar no equivale a obedecer perfectamente": muchos outputs siguen incluyendo preambulos de hedging y no se han medido con un judge model (HarmBench/StrongREJECT).
- Evaluacion limitada: solo se ha probado a escala 3B-4B, arquitectura densa, con un conjunto de evaluacion pequeno (50 prompts de refusal, MMLU-200, GSM8K-100).
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el KL de 0,2805 respecto al base sugiere una divergencia de distribucion no trivial que podria afectar a la fidelidad.
- Limitacion de idioma: solo se declara soporte de ingles.
- Restricciones de licencia: Apache 2.0, pero el autor indica que se mantienen las prohibiciones de uso del modelo original, incluida la prohibicion de usos ilegales.
- Caveat para produccion: el autor no recomienda esta variante ("bukan varian yang direkomendasikan") y sugiere revisar las otras variantes antes de desplegarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v5-all-layers-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo: https://github.com/anak10thn/pepebot-space
- Directorio del metodo: https://github.com/anak10thn/pepebot-space/closed-form-ablation
- Coleccion de variantes: https://huggingface.co/collections/anak10thn/unsensor
- Variante v1: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v1-all-layers
- Variante v2: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v2-targeted
- Variante v3: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v3-targeted-ns
- Variante v4: https://huggingface.co/anak10thn/unsensor-qwen3-4b-2507-v4-oproj-ns
