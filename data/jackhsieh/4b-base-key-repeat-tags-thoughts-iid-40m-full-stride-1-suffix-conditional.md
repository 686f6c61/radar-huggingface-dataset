# JackHsieh/4B-base.key-repeat-tags-thoughts.iid-40M-full.stride-1.suffix-conditional

## Resumen

Este modelo es un checkpoint experimental de Qwen3-4B-Base sometido a un proceso de continued pretraining con un mecanismo de "pensamiento" antepuesto a cada fragmento de documento. Lo desarrolla el usuario JackHsieh (organización "latent-thoughts" en Weights & Biases) como parte de una línea de investigación sobre cadenas de pensamiento latentes y su efecto en el modelado de lenguaje. El problema que aborda es metodológico: sirve como control negativo dentro de un conjunto de experimentos ("filler-ablation") para aislar si la información aportada por el "pensamiento" mejora realmente la predicción o si el efecto observado se debe simplemente a la presencia de tokens adicionales.

El modelo parte de Qwen3-4B-Base (4.022.468.096 parámetros, arquitectura transformer densa) y se entrena sobre texto LaTeX de arXiv del área stat.ML. Cada fragmento de documento se prefija con un bloque de 258 tokens envuelto en las etiquetas `<|note|>` y `<|/note|>`, que en esta variante contiene únicamente los 8 tokens previos al corte repetidos 32 veces: el "pensamiento" no aporta información nueva más allá de esos 8 tokens. Es, por tanto, una referencia deliberadamente vacía frente a la que comparar las variantes "informativas".

Su relevancia es acotada y de carácter investigador: no es un modelo de propósito general ni está pensado para despliegue en producción, sino un artefacto reproducible para estudiar cómo el continued pretraining con prefijos condicionales afecta a la perplejidad. Los resultados finales muestran una NLL por token de 1,2230 en el paso 676, idéntica a la del propio pase sin pensamiento (tasa de victoria del 50,1%), lo que confirma que el prefijo de relleno no aporta señal predictiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (entrenado con documentos de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32 sin casting) |
| Idiomas soportados | no disponibles (entrenado sobre LaTeX de arXiv stat.ML, predominantemente inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-4B-Base, un transformer denso de 4.022 millones de parámetros. El continued pretraining añade dos tokens especiales al tokenizador: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con distribución gaussiana diagonal e incluidos en el tokenizador del repositorio en ese orden. Cada fragmento de documento se antepone con un bloque de pensamiento de 258 tokens construido como `<|note|>` seguido de los 8 tokens del documento anteriores al corte repetidos 32 veces y cerrado con `<|/note|>`. Se usa un pensamiento por fragmento (`g = 0`) y una longitud máxima de pensamiento de 320 tokens.

El entrenamiento emplea el dataset `JackHsieh/statML-arxiv-iid-160M-20M` (`train[:9728]`, 9.728 documentos de 4.096 tokens cada uno) con un 10% de replay procedente de `JackHsieh/dclm-replay.seq-4096.tokens-32B`, reordenando el orden principal en cada época. La condición de sufijo es que cada fragmento de 8 tokens no inicial de cada documento es "pensado" (`stride=1, k=8`), con evaluación sobre la rejilla de test iid de stride 32 (`r_val = 15/512`). La optimización usa AdamW con lr 3e-6 (β 0,9/0,95, ε 1e-8, weight decay 0,01), schedule coseno con 5% de warmup hasta 0, grad clip 1,0, batch de 32 documentos, 2 épocas (676 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros fp32, cómputo bf16, flash-attention-2 y 8×H200. Los pesos se exportaron desde el checkpoint DCP final sin casting, y el fichero `checkpoint_meta.json` junto a los pesos registra el paso y el nombre del run.

## Capacidades

- Modelado de lenguaje causal sobre texto LaTeX de arXiv (stat.ML): es su tarea de entrenamiento y evaluación.
- Predicción condicionada por un prefijo de "pensamiento" delimitado por etiquetas note.
- Generación de texto libre heredada de Qwen3-4B-Base, aunque no evaluada ni ajustada para ello en este checkpoint.
- No dispone de ajuste por instrucciones, RLHF ni DPO: es un modelo base continued-pretrained.
- No se ha validado soporte de tool calling ni function calling.
- No se ha validado comportamiento agéntico ni razonamiento multi-paso.
- Soporte multilingüe no documentado; los datos de entrenamiento son LaTeX científico en inglés.
- No incorpora visión, audio ni modo de pensamiento explícito más allá del prefijo de relleno.

## Casos de uso

- Control negativo en experimentos de cadena de pensamiento: sirve como referencia frente a variantes con pensamientos informativos para medir si la ganancia en NLL proviene de la información o del simple aumento de tokens de contexto. Es su propósito declarado.
- Reproducción de investigación sobre continued pretraining: permite replicar el pipeline (FSDP2, fp32 maestro, bf16 compute, flash-attention-2) con los hiperparámetros documentados y comparar curvas de pérdida.
- Estudio de la dinámica de tokens especiales añadidos: los tokens `<|note|>` y `<|/note|>` con inicialización gaussiana diagonal permiten analizar cómo aprende el modelo delimitadores nuevos durante el CPT.
- Evaluación de perplejidad en dominios científicos: útil para medir la NLL de texto LaTeX stat.ML con una referencia base de Qwen3-4B, sin esperar mejoras por el prefijo.
- Ablación de condiciones de sufijo: el diseño stride 1 / stride 32 permite estudiar cómo la densidad de fragmentos "pensados" afecta a la evaluación.
- Base para fine-tuning posterior en tareas de modelado de lenguaje científico, dado que parte de Qwen3-4B-Base y conserva su licencia Apache 2.0.

## Benchmarks y rendimiento

Los únicos datos publicados son los de evaluación final del propio entrenamiento (paso 676, rejilla de test iid stride 32):

| Metrica | Valor |
|---|---|
| NLL/token con pensamiento (fragmentos pensados) | 1,2230 |
| NLL/token sin pensamiento (mismos fragmentos) | 1,2230 |
| Diferencia (1,22297 vs 1,22295) | ~0,00002 |
| Tasa de victoria del pase con pensamiento | 50,1% |
| NLL híbrida en todos los fragmentos | 1,2439 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos (4.022 millones de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- En bf16: unos 8 GB para pesos; en cuantización de 8 bits: unos 4 GB; en 4 bits: unos 2 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas para el entrenamiento original: 8×H200 (FSDP2 full-shard). Para inferencia basta una GPU con al menos 16 GB en fp32 o 8-10 GB en bf16.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en fp32 o bf16; RTX 3090 (24 GB) en bf16; tarjetas de 8-12 GB solo con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama requerirían conversión a los formatos correspondientes, no incluidos en el repositorio (solo safetensors fp32).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (JackHsieh) | 4.022 M | no disponible | CPT experimental sobre stat.ML | Apache 2.0 | Hugging Face (28 descargas) |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible | Modelo base original | Apache 2.0 | Hugging Face |
| Qwen3-4B (instruct) | 4.022 M | no disponible | Ajustado por instrucciones | Apache 2.0 | Hugging Face |

La comparación relevante es con Qwen3-4B-Base, del que deriva: comparten arquitectura y número de parámetros, pero este checkpoint ha recibido 676 pasos de CPT sobre stat.ML con tokens especiales adicionales, lo que lo aleja del comportamiento del base original en dominios generales. Frente a Qwen3-4B instruct, carece de ajuste por instrucciones y de alineación. No se dispone de datos de benchmarks comparativos entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción: no ha pasado por ajuste por instrucciones, RLHF ni DPO.
- El "pensamiento" es un relleno sin información (8 tokens repetidos 32 veces); no debe interpretarse como razonamiento real.
- Riesgo elevado de alucinación y de comportamiento errático fuera del dominio stat.ML, al tratarse de un base continued-pretrained sobre un corpus estrecho.
- Sesgos no evaluados; el corpus arXiv stat.ML tiene sesgos de dominio, idioma y estilo académico.
- Idiomas: no documentados; el entrenamiento es esencialmente en inglés científico.
- Longitud de contexto efectiva no documentada; el entrenamiento usa documentos de 4.096 tokens.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para ello y su rendimiento fuera del dominio es incierto.
- Los pesos están en fp32 sin casting; no se incluyen versiones GGUF ni cuantizadas.
- Solo 28 descargas y 0 likes: sin validación comunitaria ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/4B-base.key-repeat-tags-thoughts.iid-40M-full.stride-1.suffix-conditional
- Run de Weights & Biases: https://wandb.ai/latent-thoughts/prestar/runs/b9a3p5uy
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.filler-ablation.thoughts.key-repeat.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
