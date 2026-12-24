# Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-hamming-attention-wikitext2` es un checkpoint experimental publicado por Hooshaai dentro de su proyecto NeuralOps Attention Surgery Zoo. Parte del modelo base Qwen/Qwen2.5-0.5B (535 millones de parametros totales segun los metadatos del Hub) y sustituye 18 de sus 24 bloques de atencion por el operador `hamming_attention` (atencion dispersa de complejidad subcuadratica), manteniendo 6 capas con la atencion GQA original de Qwen2. Sobre esa topologia hibrida 3:1 se aplica una destilacion de conocimiento en dos etapas usando WikiText-2.

El resultado es un caso de estudio de resultado negativo: la perplejidad en la particion de validacion de WikiText-2 baja de 392.424,85 (tras el trasplante quirurgico) a 144,38 tras la destilacion, lejos del 15,38 del profesor Qwen/Qwen2.5-0.5B. El autor lo declara explicitamente como "under-distilled / negative result".

Su relevancia no es de uso en produccion, sino diagnostica: sirve para evaluar el comportamiento de operadores de atencion alternativos (familia `sparse`) en modelos causales pequenos y para documentar metodologia de cirugia de atencion (attention surgery) y destilacion reproducible. Licencia MIT, pesos en safetensors y libreria propietaria `neuralops`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con cirugia de atencion hibrida 3:1: 18/24 capas con `HammingAttention` (`sparse`) dentro de `QwenAttentionAdapter`, 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.728 (metadatos del Hub); el modelo base se documenta con 494M en la model card |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita en la model card; la evaluacion se realizo a longitud de secuencia 512; el modelo base Qwen2.5-0.5B soporta 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, ~1021,18 MB, mas un adaptador) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (enlace a github.com/tahamajs/NeuralOps/blob/main/LICENSE) |
| Formato de pesos | safetensors (FP16) + adaptador |

Datos adicionales de arquitectura del base: 24 capas, dimension de modelo D=896, 14 cabezas de consulta, 2 cabezas KV (GQA), dimension de cabeza 64, RoPE con theta = 1.000.000. El operador `hamming_attention` declara soporte causal autorregresivo, manejo de GQA y despacho de kernel en 3 niveles (CUDA / Triton / PyTorch).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal derivado de Qwen/Qwen2.5-0.5B al que se aplica una "attention surgery" determinista con ratio `hybrid_3_1`. Las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, 75%) usan `hamming_attention` envuelta en `QwenAttentionAdapter`; las capas [3, 7, 11, 15, 19, 23] (6 de 24, 25%) conservan la atencion GQA softmax preentrenada para mantener el enrutamiento contextual global y los anclajes de recuperacion. Cada capa trasplantada hereda los tensores preentrenados `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` (sin proyecciones de salida duplicadas) y expansion de cabezas KV de 2 a 14.

El entrenamiento consistio en destilacion de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), midiendo en la particion de validacion con longitud 512, batch_size 8 y grad_accum 4 sobre una NVIDIA GeForce RTX 3090 de 24 GB. La etapa 1 (30% del presupuesto, 109 pasos) congela el backbone y alinea el subespacio: solo se entrenan los modulos `self_attn` y las normalizaciones de capa, con embeddings, MLPs y `lm_head` congelados, usando pesos maestros en FP32. La model card disponible se corta en ese punto, por lo que los detalles de la etapa 2 no estan disponibles. No hay informacion sobre datos de RLHF o DPO; el proceso es exclusivamente destilacion supervisada por representaciones ocultas.

## Capacidades

- Generacion de texto causal en ingles, heredada del base Qwen2.5-0.5B, aunque degradada por el resultado negativo de la destilacion.
- Atencion causal autorregresiva con soporte de GQA y RoPE en el operador `hamming_attention`.
- Despacho de kernel en tres niveles (CUDA, Triton, PyTorch) para el operador trasplantado.
- Uso como banco de pruebas para comparar arquitecturas de atencion (atencion dispersa frente a softmax GQA) en un mismo backbone.
- Capacidad conversacional y de tool calling del base: no verificada en este checkpoint; no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (solo ingles declarado).
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion sobre atencion subcuadratica: el checkpoint permite medir la perdida de perplejidad al sustituir 75% de las capas de atencion por un operador disperso en un modelo de 0,5B, usando WikiText-2 como referencia reproducible.
- Reproduccion de experimentos de destilacion: sirve para validar protocolos de destilacion en dos etapas con backbone congelado y solo `self_attn` + layernorm entrenables, dado que el autor publica el presupuesto y los pasos de la etapa 1.
- Validacion de implementaciones de kernel (CUDA/Triton/PyTorch): el operador `HammingAttention` con despacho en tres niveles puede contrastarse numericamente frente a la atencion GQA de las capas ancla 3, 7, 11, 15, 19 y 23.
- Estudio de tecnicas de cirugia de atencion (attention surgery): la topologia 3:1 documentada y la herencia de `q_proj`/`k_proj`/`v_proj`/`o_proj` sirven como plantilla para trasplantes en modelos pequenos.
- Docencia y formacion: el caso ilustra de forma cuantificada que una inicializacion quirurgica sin destilacion suficiente produce perplejidades de 392.424,85 y que incluso tras destilar se queda en 144,38 frente a 15,38 del profesor.
- Analisis de trade-offs eficiencia/calidad: permite estimar el coste en calidad de adoptar atencion dispersa en modelos compactos antes de aplicarla a modelos mayores.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni despliegue conversacional real: el autor lo etiqueta como resultado negativo y la perplejidad es casi diez veces la del base.

## Benchmarks y rendimiento

Los siguientes datos son los declarados por el autor en el model-index de la model card (no verificados, `verified: false`), medidos en la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512, batch_size 8 y grad_accum 4 sobre NVIDIA GeForce RTX 3090 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (Qwen/Qwen2.5-0.5B) | 15,38 | Referencia exacta GQA softmax causal |
| Perplejidad del estudiante zero-shot pre-KD | 392.424,85 | Tras el trasplante de 18/24 capas |
| Perplejidad del estudiante post-KD (WikiText-2) | 144,38 | Declarada en el model-index; tras destilacion en dos etapas |
| Degradacion frente al profesor | +129,00 PPL | Resultado negativo / subdestilado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: los pesos ocupan aproximadamente 1021,18 MB, por lo que se necesitan del orden de 2-4 GB de VRAM contando cache KV y overhead (estimacion propia a partir del tamano de pesos, no publicada por el autor).
- GPU recomendadas: el autor midio entrenamiento y destilacion en una NVIDIA GeForce RTX 3090 de 24 GB; el checkpoint cabe holgadamente en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090 o incluso GPUs con 6-8 GB.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 6 GB o mas de VRAM.
- Opciones de despliegue: la libreria declarada es `neuralops` (repositorio github.com/tahamajs/NeuralOps), necesaria para instanciar `HammingAttention` y `QwenAttentionAdapter`. El soporte en vLLM, llama.cpp, Ollama o TGI no esta disponible, ya que el operador personalizado no forma parte de esas pilas de forma nativa y no hay GGUF publicado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val, 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen-2.5-0.5b-hamming-attention-wikitext2 (este) | 535M (494M en model card) | No disponible (evaluado a 512) | 144,38 (post-KD) / 392.424,85 (pre-KD) | MIT | Hugging Face, libreria `neuralops` |
| Qwen/Qwen2.5-0.5B | 494M | 32.768 tokens | 15,38 (profesor, mismo protocolo) | Apache 2.0 (segun el repositorio base) | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama, TGI |
| Otras variantes del Attention Zoo de Hooshaai | No disponible | No disponible | No disponible | MIT | Leaderboard de Spaces y dataset `Hooshaai/neuralops-results` |

La comparativa directa relevante es frente a su propio profesor: este checkpoint entrega 129 puntos de perplejidad adicional a cambio de un operador de atencion subcuadratica en 18 de 24 capas. Frente a alternativas de 0,5B de la misma familia (Qwen2.5-0.5B-Instruct) no hay datos de benchmark publicados en la informacion disponible.

## Limitaciones y advertencias

- Resultado negativo declarado por el autor: perplejidad post-destilacion de 144,38 frente a 15,38 del profesor; el checkpoint esta subdestilado y no es apto para produccion.
- La perplejidad de 392.424,85 inmediatamente despues del trasplante indica que la inicializacion quirurgica de `hamming_attention` es numericamente inestable.
- Sesgos: no evaluados; al entrenarse y evaluarse solo en WikiText-2 en ingles, el modelo no ha visto diversidad linguistica ni dominio.
- Riesgo de alucinacion: muy alto dado el nivel de perplejidad; la generacion puede degradarse en secuencias largas.
- Idioma: solo ingles declarado; el resto de idiomas del base Qwen2.5 no estan verificados ni conservados.
- Contexto: no hay evidencia de que se mantenga la ventana nativa de 32.768 tokens tras el trasplante; las mediciones son a 512 tokens.
- Restricciones de licencia: el checkpoint es MIT, pero el modelo base Qwen/Qwen2.5-0.5B se distribuye bajo Apache 2.0; conviene revisar las condiciones combinadas antes de cualquier uso derivado.
- Dependencia de la libreria `neuralops`: sin ese paquete, que incluye `HammingAttention` y `QwenAttentionAdapter`, el checkpoint no se puede cargar con las pilas estandar de transformers.
- La model card esta truncada en la descripcion de la etapa 2 de destilacion, por lo que no se pueden reproducir completamente los hiperparametros del proceso.
- Estado del repositorio: 169 descargas y 0 likes; no hay validacion independiente de las metricas (`verified: false`).
- Formato de pesos: FP16 con adaptador, sin cuantizaciones publicadas (sin GGUF), lo que complica el despliegue en CPU o en entornos de baja VRAM.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hooshaai/qwen-2.5-0.5b-hamming-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Libreria NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `hamming_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Leaderboard del Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
