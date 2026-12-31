# JackHsieh/4B-base.key-repeat-tags-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen

Este modelo es un checkpoint experimental de Qwen3-4B-Base obtenido mediante entrenamiento continuado (CPT) sobre una ventana de 40 millones de tokens del dominio stat.ML (arXiv), con un formato de entrada especial que antepone un "pensamiento de relleno" (filler thought) a cada fragmento de 8 tokens. Lo desarrolla Jack Hsieh, en el contexto del trabajo TRIP (Thoughtful Prediction for Data-Efficient Pretraining), un estudio sobre predicción aumentada con contexto para preentrenamiento más eficiente en datos.

El modelo no es un asistente conversacional en sentido estricto: es un instrumento de investigación diseñado para medir cómo la incorporación de contexto auxiliar repetido (los 8 tokens anteriores repetidos 32 veces entre las etiquetas think en formato de nota) afecta al rendimiento de predicción del siguiente token. La arquitectura subyacente es la de Qwen3-4B-Base, un transformer denso con 4.022.468.096 parámetros y ventana de contexto original de 32.768 tokens en Qwen3.

Su relevancia reside en que forma parte de una ablación sistemática sobre el uso de pensamientos sintéticos en CPT: al compararse directamente con su contrapartida sin pensamientos (1.2388 nats/token) y con una variante sin pensamientos con el doble de datos (1.2356), permite evaluar si la ganancia de eficiencia en datos compensa a la del escalado puro. Los resultados preliminares indican que este checkpoint (1.2394 nats/token) no supera al CPT estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen3 (heredada de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | La del modelo base Qwen3-4B-Base (32.768 tokens); entrenamiento a 4.096 tokens |
| Tipos de cuantizacion | No disponible (repository en safetensors en precisión no especificada) |
| Idiomas soportados | Ingles (dataset de entrenamiento en ingles; la model card declara "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (16.1 GB en el repositorio) |

## Arquitectura y entrenamiento

Parte de Qwen/Qwen3-4B-Base, un transformer denso con 4.022 millones de parámetros. El modelo ha sido sometido a CPT (continuation pre-training) sobre los primeros 9.728 documentos de `statML-arxiv.train-160M.test-20M` (~40 millones de tokens). El formato de entrada añade al comienzo de cada fragmento (chunk) de 8 tokens un bloque de nota: `<|note|>{los 8 tokens anteriores, repetidos 32 veces}<|/note|>{documento hasta el chunk inclusive}`. Los tokens `<|note|>` y `<|/note|>` se añadieron como tokens especiales con IDs 151669 y 151670.

El entrenamiento usa una mezcla del 10% de documentos de replay (dclm-replay.32B-tokens), LR 3e-6, AdamW (β = 0,9 / 0,95, ε = 1e-8, weight decay 0,01), schedule coseno con 5% de warmup, clipping de gradient 1,0, batch de 32 documentos, secuencia de 4.096 tokens, 2 épocas (676 pasos), semilla 0. Este checkpoint pertenece a la ablación de "filler thoughts" (Apéndice B.3 del paper TRIP), cuya hipótesis es que el pensamiento previo aporta información útil al modelo en el momento de predecir el siguiente token. No hay RLHF ni DPO: es un experimento de CPT puro sobre datos dominados por texto científico de estadística/ML.

## Capacidades

- Generación de texto autoregresiva en inglés, entrenada para completar documentos científicos de estadística y aprendizaje automático.
- Modelado del siguiente token condicionado a contexto auxiliar (la nota con tokens previos repetidos 32 veces).
- No hay evidencia en la model card de que conserve capacidades de chat, instrucciones o razonamiento general tras el CPT; el checkpoint está optimizado para el formato específico de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso; las "etiquetas think" en el formato de entrada son una concatenación textual de tokens previos, no un modo de razonamiento deliberativo.
- Capacidades multilingües no documentadas (solo inglés).
- Se publican solo métricas de NLL de validación; no hay evidencia de visión, audio ni capacidades multimodales.

## Casos de uso

- Análisis de eficiencia de datos en CPT: comparar la curva de NLL de este checkpoint frente al CPT estándar (1.2388 nats/token) y frente a la variante con el doble de tokens (1.2356), para decidir si incorporar pensamientos auxiliares merece la complejidad añadida.
- Investigación en preentrenamiento con contexto aumentado: usarlo como baseline en experimentos de "thoughtful prediction" que estudian cómo la información de contexto repetida influye en la predicción del siguiente token en dominios técnicos (arXiv, stat.ML).
- Evaluación de formatos de prompting experimental: los tokens `<|note|>` y `<|/note|>` permiten experimentar con la colocación y longitud de bloques de contexto auxiliar en tareas de modelado de lenguaje.
- Reproducibilidad de experimentos de ablación: su LR, épocas, batch, semilla y proporción de replay están detallados, lo que facilita replicar el checkpoint o generar variantes (por ejemplo, cambiar la proporción de replay o la ventana de tokens).
- Generación asistida de texto científico en estadística/ML: con prompts largos de artículos arXiv se pueden obtener continuaciones técnicas, aunque la calidad está acotada por el reducido volumen de CPT (40M tokens).
- Estudio de la dinámica de entrenamiento en épocas múltiples: al haber hecho 2 épocas sobre el mismo corpus, es útil para analizar sobreajuste y efectos de repetición de datos en modelos de 4B.
- Comparación entre checkpoints de la familia TRIP: sirve como punto intermedio de la ablación para medir el impacto marginal de los filler thoughts frente a los key-repeat thoughts del mismo paper.

## Benchmarks y rendimiento

| Modelo | Validacion NLL (nats/token) |
|---|---|
| Sin thoughts (standard-CPT, 40M) | 1.2388 |
| Sin thoughts, 2x datos (standard-CPT, 80M) | 1.2356 |
| Este modelo (filler thoughts, 40M) | 1.2394 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato comparativo es la NLL de validación sobre el split `test` de `statML-arxiv.test-20M`, promediada sobre todos los chunks salvo el primero de cada documento.

## Requisitos de hardware

- En BF16/FP16 sin cuantizar: ~8 GB de pesos (4.022 M de parámetros × 2 bytes ≈ 8 GB), más cache KV para 4.096–32.768 tokens; con 24 GB de VRAM (RTX 4090, L4, A10G) se ejecuta con comodidad, y con 16 GB también en secuencias moderadas.
- En cuantización 8 bits: ~4 GB; en 4 bits (GPTQ/AWQ no publicados oficialmente, pero posibles para Qwen3-4B) ~2,5 GB; cabe en GPUs consumer de 8 GB (RTX 3060 12 GB, RTX 4070 12 GB, etc.) siempre que se aplique cuantización.
- GPU recomendadas: una RTX 4090 o A100 40 GB para inferencia con el contexto largo de Qwen3; para los experimentos de CPT, el entrenamiento se realizó con secuencia de 4.096, batch de 32 documentos y LR 3e-6, sin especificar la GPU usada.
- Opciones de despliegue: transformers (biblioteca declarada); el repositorio tiene formato safetensors compatible con text-generation-inference y endpoints compatibles según tags. No se han publicado versiones GGUF ni cuantizaciones oficiales; si se necesitan GGUF habría que generarlas con llama.cpp a partir de los safetensors, con la salvedad de que los tokens `<|note|>` y `<|/note|>` (IDs 151669–151670) deben preservarse.
- Latencia y throughput: no disponibles en la información proporcionada. Dimensiones del repo (16,1 GB) y parámetros (4.022 M) permiten estimar un throughput de decodificación típico para Qwen3-4B en BF16 en una RTX 4090 (decenas de tokens/s), pero es una cifra orientativa, no un dato medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NLL validacion (statML-arxiv) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (filler thoughts, 40M) | 4.022 M | 32.768 (base Qwen3) | 1.2394 | Apache 2.0 | Hugging Face (28 descargas al momento de la ficha) |
| standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best | 4.022 M | 32.768 (base Qwen3) | 1.2388 | Apache 2.0 (referida en el repo) | Hugging Face (repo enlazado) |
| standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best | 4.022 M | 32.768 (base Qwen3) | 1.2356 | Apache 2.0 (referida en el repo) | Hugging Face (repo enlazado) |
| Qwen/Qwen3-4B-Base | ~4B | 32.768 | No comparable (no entrenado en el dominio) | Apache 2.0 | Hugging Face oficial |

Nota: no se han encontrado en la información proporcionada otros modelos de 4B específicamente entrenados sobre el corpus statML-arxiv de TRIP; las tres alternativas citadas son las contrapartes del mismo paper.

## Limitaciones y advertencias

- Este checkpoint no mejora al CPT estándar sin pensamientos (1.2388) ni al CPT con el doble de datos (1.2356); su rendimiento (1.2394) sugiere que el mecanismo de filler thoughts no aporta ganancia de NLL en esta configuración.
- El formato de entrada es idiosincrásico: la nota con la repetición 32 veces de los 8 tokens previos debe reproducirse exactamente al inferir; fuera de ese formato, los resultados pueden degradarse de forma no prevista.
- Requiere que los IDs 151669 y 151670 estén presentes en el vocabulario y tratados como tokens especiales; si se carga con tokenizadores estándar de Qwen3 sin esa modificación, las etiquetas think podrían tokenizarse de forma distinta.
- El modelo está entrenado predominantemente en inglé y sobre un dominio estrecho (stat.ML/arXiv); su competencia fuera de ese registro y en tareas de instrucción es muy limitada.
- Al ser un checkpoint de investigación con solo 2 épocas de CPT sobre 40M tokens, sus capacidades generales no superan al modelo base Qwen3-4B-Base original en dominios ajenos a stat.ML; no es recomendable para producción como asistente general.
- La licencia Apache 2.0 es permisiva, pero conviene verificar además la licencia de los datos de entrenamiento (datasets de Hsieh y dclm-replay) para usos comerciales.
- No hay datos ni garantías de alineación, seguridad ni mitigación de sesgos: al ser un experimento de preentrenamiento puro, no se aplicó RLHF ni filtros adicionales.
- Riesgo de alucinación propio de modelos de lenguaje: aunque el CPT es modesto, cualquier generación de texto científico que use este modelo debe ser verificada por un experto.
- El tamaño del repositorio (16,1 GB) frente a los 8 GB esperables para pesos en BF16 sugiere que el repo puede incluir checkpoints auxiliares (por ejemplo, del optimizador o variantes); conviene descargar selectivamente los safetensors de pesos para no llenar disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JackHsieh/4B-base.key-repeat-tags-thoughts.iid-40M-full.stride-1.suffix-conditional
- Paper TRIP: https://arxiv.org/abs/2612.05253
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Contrapartida sin thoughts (40M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.40M.statML-arxiv.best
- Contrapartida sin thoughts con 2x datos (80M): https://huggingface.co/JackHsieh/standard-CPT.Qwen3-4B-Base.80M.statML-arxiv.best
- Dataset train/test: https://huggingface.co/datasets/JackHsieh/statML-arxiv.train-160M.test-20M
- Dataset de thoughts (filler-ablation): https://huggingface.co/datasets/JackHsieh/TRIP.filler-ablation.thoughts.key-repeat.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.32B-tokens
- Ejecución Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/b9a3p5uy
