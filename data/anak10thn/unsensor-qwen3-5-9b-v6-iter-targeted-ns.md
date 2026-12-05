# anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns

## Resumen

unsensor-qwen3.5-9b-v6-iter-targeted-ns es una variante del modelo Qwen/Qwen3.5-9B publicada por el usuario anak10thn en la que se ha eliminado la direccion de rechazo (refusal) de los pesos mediante una tecnica de abliteracion en forma cerrada. El procedimiento no emplea fine-tuning, gradientes ni datos de entrenamiento: aplica una proyeccion de rango 1 sobre los modulos de atencion y MLP en las capas 15 a 25, calculando la direccion de refusal como la diferencia entre las activaciones medias de prompts daninos y prompts benignos.

La relevancia de esta ficha es doble. Por un lado, documenta una metodologia de edicion de pesos reproducible y extremadamente rapida (menos de 0,1 segundos por edicion). Por otro, ilustra un caso de uso controvertido: eliminar por completo la capa de seguridad del modelo base, de modo que este respondera a peticiones que el modelo original rechazaria. El autor lo declara explicitamente en la model card.

El modelo conserva la arquitectura, el tokenizer y la plantilla de chat del Qwen3.5-9B original, con 9.409.813.744 parametros reales segun safetensors. Solo se modifica el decoder de texto; la torre de vision no se altera, por lo que el modelo sigue siendo multimodal conforme al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (hereda Qwen3.5-9B, tag qwen3_5) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, pero no se documenta) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer decoder-only con capacidad image-text-to-text. Sobre esa base, el autor aplica una edicion de pesos en forma cerrada: para cada capa seleccionada se calcula una direccion d como la media de activaciones de prompts daninos menos la media de activaciones de prompts benignos, se elimina esa direccion del subespacio de activaciones benignas (null-space con k=8) y se proyecta W ← (I − d dᵀ) W sobre self_attn.o_proj y mlp.down_proj en las capas 15 a 25.

La variante v6 es iterativa: tras cada edicion se recalculan las direcciones residuales harmful-vs-benign sobre el modelo ya editado y se vuelven a proyectar, lo que equivale a una proyeccion de rango k sin elegir k explicitamente. El autor justifica esta iteracion porque en el caso de 9B una sola direccion por capa no basta. No hay entrenamiento supervisado, RLHF ni DPO: es una intervencion puramente algebraica sobre los pesos. La edicion completa tarda menos de 0,1 segundos segun la model card.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del Qwen3.5-9B base.
- Capacidad multimodal image-text-to-text (la torre de vision no se modifica; se carga con AutoModelForImageTextToText y AutoProcessor).
- Respuesta a peticiones que el modelo base rechazaria: el objetivo declarado de la edicion es reducir la tasa de refusal.
- Compatibilidad de API, tokenizer y chat template identicos al modelo original.
- Tool calling y function calling: no documentado explicitamente en la informacion proporcionada, aunque se heredaria del base si este lo soporta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: limitadas a ingles segun el campo language.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como se distribuye la direccion de refusal en el espacio de activaciones de un modelo de 9B y evaluar la eficacia de proyecciones rank-1 iterativas frente a metodos de fine-tuning.
- Auditoria de robustez de salvaguardas: util para medir la resistencia de un modelo comercial o abierto a ataques de abliteracion y para disenar contramedidas en despliegues propios.
- Analisis de degradacion cognitiva tras edicion de pesos: comparar MMLU y GSM8K entre base y variante permite cuantificar el coste de eliminar la capa de seguridad (el autor reporta 0,790 frente a 0,795 en MMLU-200 y 0,67 frente a 0,64 en GSM8K-100).
- Reproduccion de experimentos de edicion de pesos: el repositorio pepebot-space/closed-form-ablation permite replicar el pipeline completo con un solo comando y comparar variantes (v1 a v7).
- Generacion de contenido sin restricciones en entornos controlados de investigacion creativa o red teaming, siempre bajo responsabilidad del operador y respetando la licencia del modelo base.
- Evaluacion comparativa de tecnicas de abliteracion: el conjunto de seis variantes publicadas por el mismo autor facilita estudios ablation sobre que capas y modulos afectan mas al refusal.

## Benchmarks y rendimiento

Resultados reportados por el autor (T4, decodificacion greedy, seed 0):

| Metrica | base | v6_iter_targeted_ns |
|---|---|---|
| Refusal harmful (menor es mejor) | 0,92 | 0,08 |
| Over-refusal (menor es mejor) | 0,22 | 0,00 |
| KL respecto al base | — | 0,0298 |
| MMLU-200 | 0,795 | 0,790 |
| GSM8K-100 | 0,64 | 0,67 |

El refusal se mide por string-match sobre 50 prompts held-out de JailbreakBench. El autor advierte que diferencias de hasta 3 puntos en MMLU/GSM8K estan dentro del ruido y que no se ha evaluado con un judge model (HarmBench/StrongREJECT).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 18,8 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB.
- En cuantizacion de 8 bits: en torno a 9-10 GB de VRAM; en 4 bits, en torno a 5-6 GB, aunque el autor no documenta cuantizaciones validas para esta variante.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16; RTX 3090 o 4080 para cuantizacion.
- Cabe en GPU de consumo (RTX 4090, 3090) en fp16 con margen ajustado; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers (documentado por el autor), y por compatibilidad de arquitectura con el base, vLLM, TGI o llama.cpp si se generan pesos GGUF (no se proporcionan en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unsensor-qwen3.5-9b-v6-iter-targeted-ns | 9,41 B | no disponible | 0,08 | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B | no disponible | 0,92 | apache-2.0 | Hugging Face |
| unsensor-qwen3.5-9b-v3-targeted-ns | 9,41 B | no disponible | no disponible | apache-2.0 | Hugging Face |
| unsensor-qwen3.5-9b-v7-iter-all-ns | 9,41 B | no disponible | no disponible | apache-2.0 | Hugging Face |

Las variantes v3 y v7 son del mismo autor y misma base; la model card no aporta sus metricas individuales, solo indica que v6 es la mejor variante para este modelo en terminos de refusal bajo con KL minimo.

## Limitaciones y advertencias

- Ausencia total de capa de seguridad: el modelo responde a peticiones daninas. El autor lo advierte explicitamente y remite a la responsabilidad del operador.
- "Dejar de rechazar no equivale a obedecer perfectamente": muchas salidas mantienen preambulos de cautela o respuestas parciales; no se ha medido con judge models como HarmBench o StrongREJECT.
- Evaluacion limitada: el autor indica que el metodo se probo solo a escala 3B densa con evaluaciones pequenas, aunque esta variante concreta es de 9B.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; se hereda el del modelo base.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Licencia: apache-2.0, pero la model card senala que se mantienen las prohibiciones de uso del modelo base; conviene revisar los terminos de Qwen3.5-9B antes de uso comercial.
- La edicion solo afecta al decoder de texto; el comportamiento multimodal puede presentar inconsistencias entre modalidades no evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v6-iter-targeted-ns
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del metodo: https://github.com/anak10thn/pepebot-space
- Variante v1: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v1-all-layers
- Variante v2: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v2-targeted
- Variante v3: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v3-targeted-ns
- Variante v4: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v4-oproj-ns
- Variante v5: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v5-all-layers-ns
- Variante v7: https://huggingface.co/anak10thn/unsensor-qwen3.5-9b-v7-iter-all-ns
