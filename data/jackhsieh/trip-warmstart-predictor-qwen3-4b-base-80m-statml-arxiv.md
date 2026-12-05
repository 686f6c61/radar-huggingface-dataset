# JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv

## Resumen

TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv es un modelo derivado de Qwen3-4B-Base desarrollado por el usuario JackHsieh dentro de un proyecto de investigación sobre razonamiento latente y "thoughts" prepensados (etiquetas think). No es un modelo conversacional: es un checkpoint de investigación obtenido mediante continued-pretraining sobre texto LaTeX de arXiv del área stat.ML, con una nota de contexto prepuesta delante de cada fragmento de documento durante el entrenamiento.

El objetivo del experimento es medir si un modelo puede predecir mejor el siguiente fragmento de texto cuando dispone de una "nota" generada por un modelo auxiliar que resume los 8 tokens anteriores. Se entrena sobre una ventana iid de 80 millones de tokens (19.200 documentos de 4.096 tokens) menos los últimos 256 documentos, que quedan reservados como conjunto de evaluación o para RL posterior. El resultado es un modelo de 4.022 millones de parámetros con pesos en fp32, pensado como base para experimentos de decodificación condicionada por notas.

Es relevante únicamente en el contexto de investigación sobre cadenas de pensamiento y preentrenamiento continuado; no está pensado para uso en producción ni para tareas generativas generales. La licencia Apache 2.0 permite reutilizarlo, pero sus capacidades fuera del dominio stat.ML son inciertas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), derivado de Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Base; entrenado con secuencias de 4.096 tokens) |
| Tipos de cuantizacion | no disponible en el repo (pesos exportados en fp32); compatible con cuantizacion estandar de Qwen3 |
| Idiomas soportados | no disponibles (entrenamiento centrado en LaTeX cientifico en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (copia maestra fp32, sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer decoder-only denso, y aplica continued-pretraining con FSDP2 full-shard, pesos maestros en fp32 y computo en bf16, usando flash-attention-2 sobre 8 GPU H100. Se anaden dos tokens especiales al tokenizador: `<|note|>` (id 151669) y `<|/note|>` (id 151670), inicializados con una distribucion gaussiana diagonal. Cada documento de entrenamiento se envuelve con una nota con formato `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>` generada por un modelo auxiliar (Qwen3-4B con thinking desactivado y un prompt de prefill especifico), con una longitud maxima de nota de 576 tokens.

El conjunto de datos es `JackHsieh/statML-arxiv-iid-160M-20M`, usando `train[:19200]` (19.200 documentos de 4.096 tokens), con un 25 % de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenacion aleatoria en cada epoch. La optimizacion usa AdamW con lr 7e-6, betas 0.9/0.95, epsilon 1e-8, weight decay 0.01, schedule coseno con 5 % de warmup, grad clip 1.0, batch de 32 documentos y 2 epochs (1.600 pasos) con semilla 0. La evaluacion se hace sobre una rejilla de test iid con stride 32 (r_val = 15/512).

## Capacidades

- Modelado de lenguaje causal sobre texto cientifico en LaTeX del area stat.ML.
- Prediccion condicionada por notas: acepta una nota prepuesta con el formato `<|note|>...<|/note|>` para condicionar la generacion del siguiente fragmento.
- Generacion de texto y continuacion de documentos tecnicos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues no disponibles; el entrenamiento se limita a arXiv en ingles.
- No se documenta vision, audio ni modo thinking activo (el modelo auxiliar usa thinking desactivado).

## Casos de uso

- Investigacion sobre razonamiento latente: el modelo sirve como banco de pruebas para medir si las notas prepuestas mejoran la prediccion del siguiente token en comparacion con un pase sin notas (win rate del 52,5 % reportado).
- Experimentos de RL sobre prediccion de notas: los 256 documentos reservados (`train[19200:19456]`) permiten entrenar y evaluar politicas de generacion de notas contra este modelo.
- Estudio de continued-pretraining con tokens especiales: util para analizar el efecto de anadir tokens `<|note|>` y `<|/note|>` con inicializacion gaussiana en un modelo base ya preentrenado.
- Generacion de texto tecnico en stat.ML: continuacion de articulos o fragmentos LaTeX dentro del dominio de entrenamiento, con calidad esperable limitada por el corpus.
- Reproducibilidad de experimentos: el checkpoint incluye `checkpoint_meta.json` con el paso y el nombre del run de wandb, lo que facilita replicar la evaluacion.
- Analisis de calibracion de NLL: comparar la NLL por token con y sin notas en fragmentos thoughtful para estudiar el efecto de la condicion.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| NLL/token con notas (paso 1600, rejilla test iid stride-32) | 1,2171 |
| NLL/token sin notas sobre fragmentos thoughtful | 1,2201 |
| Win rate con notas vs sin notas | 52,5 % |
| NLL hibrida sobre todos los fragmentos | 1,2405 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica requiere GPU de 24 GB o superior para inferencia comoda.
- En bf16: alrededor de 8 GB de pesos; cabe en RTX 4090 (24 GB), RTX 3090 (24 GB) y A100/H100.
- En cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2,5 GB, lo que permite ejecucion en GPU consumer de gama media.
- GPU recomendadas para entrenamiento o evaluacion a gran escala: H100 (el autor uso 8xH100 con FSDP2).
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Qwen3, aunque la inclusion de tokens especiales requiere verificar el tokenizador en cada runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv | 4.022 M | no disponible | Apache 2.0 | Continued-pretraining con notas prepuestas sobre stat.ML |
| Qwen/Qwen3-4B-Base | 4.022 M | no disponible | Apache 2.0 | Modelo base generalista de Qwen |
| Qwen/Qwen3-4B | 4.022 M | no disponible | Apache 2.0 | Version instruct con thinking |
| JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv | 4.022 M | no disponible | Apache 2.0 | Modelo auxiliar que genera las notas de este predictor |

La comparativa con alternativas de la misma categoria (continued-pretraining con thoughts latentes) no esta disponible mas alla de los modelos del mismo autor.

## Limitaciones y advertencias

- Modelo de investigacion: no esta ajustado para instrucciones ni para dialogo; su uso como asistente producira resultados pobres.
- Dominio muy restringido: entrenado solo con LaTeX de stat.ML en arXiv, con 25 % de replay de DCLM; el rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinacion y de continuaciones incoherentes si se usa sin el formato de nota esperado.
- La ventaja de las notas es marginal (NLL 1,2171 frente a 1,2201, win rate 52,5 %), por lo que no debe interpretarse como una mejora sustancial.
- El tokenizador incluye tokens especiales adicionales; hay que cargarlo desde este repo y no desde el modelo base para evitar desalineaciones.
- Pesos en fp32: el repo ocupa 16,1 GB, lo que complica el despliegue en entornos con poco almacenamiento.
- Idiomas distintos del ingles no estan garantizados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Base mantiene sus propios terminos, que conviene revisar.
- No hay garantia de soporte ni mantenimiento por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.80M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/og8u1dmm
