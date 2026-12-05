# JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv

## Resumen

TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv es un modelo de lenguaje experimental desarrollado por JackHsieh como parte del proyecto TRIP (marco "prestar" de pensamiento anticipado). Se trata de una continuación de preentrenamiento (continued pretraining) de Qwen3-4B-Base sobre documentos LaTeX del área stat.ML de arXiv, con una particularidad técnica distintiva: a cada fragmento de documento se le antepone una "nota" o pensamiento generado previamente por un modelo thinker, envuelta en tokens especiales `<|note|>` y `<|/note|>`, de modo que el modelo aprende a condicionar la predicción del siguiente token sobre ese razonamiento explícito.

El modelo forma parte de una línea de investigación sobre "latent thoughts" o pensamientos latentes durante el preentrenamiento, donde se evalúa si incorporar notas de razonamiento (chain-of-thought) antes de cada chunk mejora la pérdida de lenguaje modelado frente a una pasada sin pensamientos. En la evaluación final, el modo thoughtful obtiene una NLL por token de 1,2196 frente a 1,2240 del modo thoughtless, con una win rate del 53,8 %, lo que sugiere una mejora modesta pero medible.

Es relevante para investigadores que trabajan en preentrenamiento con razonamiento entrelazado, decodificación condicionada a notas y metodologías tipo TRIP. No es un modelo de propósito general: es un artefacto de investigación entrenado sobre un dominio muy estrecho (papers de estadística y machine learning en LaTeX), con 4.022.468.096 parámetros y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (familia Qwen3), continued pretraining con notas prepuestas |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con documentos de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32, sin casting) |
| Idiomas soportados | no disponible (entrenamiento dominado por inglés científico LaTeX) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 master copy) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base y se somete a un continued pretraining de 676 pasos sobre el dataset `JackHsieh/statML-arxiv-iid-160M-20M` (`train[:9728]`, 9.728 documentos de 4.096 tokens cada uno, unos 40M de tokens por época), mezclado con un 10 % de replay procedente de `JackHsieh/dclm-replay.seq-4096.tokens-32B` para mitigar el olvido catastrófico. La innovación central es el esquema de "thoughtful chunks": cada fragmento de 8 tokens (stride 1, r_train = 511/512) lleva antepuesta una nota generada por `JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv` (un Qwen3-4B tras 960 pasos de RL prestar, con thinking desactivado y prefill del tipo "The text"), envuelta como `<|note|>\nKEY:{8 tokens previos}\nTHOUGHT:{nota}\n<|/note|>` y con longitud máxima de pensamiento de 1.088 tokens. Se usan dos notas alternadas por chunk por época.

La optimización emplea AdamW con lr 3e-6 (β 0,9/0,95, ε 1e-8, weight decay 0,01), schedule coseno con 5 % de warmup hasta 0, grad clip 1,0, batch de 32 documentos y 2 épocas (676 pasos, seed 0). El sistema de entrenamiento usa FSDP2 full-shard con pesos maestros en fp32 y cómputo en bf16, flash-attention-2, sobre 4×GH200 en tres trabajos Slurm de 48 h con reanudación desde checkpoints en los pasos 229 y 453. Se añadieron dos tokens especiales al tokenizador: `<|note|>` (id 151669) y `<|/note|>` (id 151670), con inicialización gaussian-diag, incluidos en el tokenizador del repositorio. La exportación se hizo desde el checkpoint DCP final con la herramienta `prestar/cpt/tools/convert_cpt_checkpoint.py to-hf`, y el archivo `checkpoint_meta.json` adjunto registra el paso y el nombre del run.

Este modelo es la variante "terminal": idéntico al modelo non-terminal salvo que entrena también sobre los últimos 256 documentos de la ventana (`train[9472:9728]`), lo que explica sus 676 pasos frente a los 658 del hermano. No se publicó ningún holdout de entrenamiento (`train[:9728]` completo, sin datos retenidos).

## Capacidades

- Modelado de lenguaje condicionado a notas: el modelo ha sido entrenado para predecir el siguiente token tras recibir una nota de razonamiento prepuesta, y puede operar en modo "thoughtful" (con nota) o "thoughtless" (sin ella).
- Dominio específico en LaTeX científico: afinado sobre documentos de stat.ML de arXiv, por lo que su comportamiento más fiable es la generación y predicción de texto matemático-estadístico en formato LaTeX/inglés académico.
- Tokenizador extendido: incluye los tokens especiales `<|note|>` y `<|/note|>` (ids 151669 y 151670), necesarios para reproducir el formato de entrada con notas.
- Razonamiento chain-of-thought indirecto: las notas con las que se entrenó proceden de un modelo thinker entrenado con RL (prestar), aunque este predictor no genera pensamientos por sí mismo.
- No está diseñado ni documentado para: tool calling, agentes, vision, audio ni generación de código de propósito general (no disponible en la model card).

## Casos de uso

- Investigación en preentrenamiento con razonamiento latente: sirve como punto de comparación directo contra la variante non-terminal y contra los modelos thinker/rewarder del mismo proyecto, para estudiar si las notas prepuestas mejoran la NLL.
- Evaluación de decodificación condicionada a pensamientos: se puede medir la win rate entre pasadas thoughtful y thoughtless sobre cuadrículas de test (por ejemplo, la stride-32 iid usada por el autor, r_val = 15/512).
- Modelado de papers de estadística y ML: generación o predicción de texto LaTeX científico del área stat.ML, donde el modelo ha recibido todo su continued pretraining.
- Reproducción de experimentos TRIP/prestar: los hiperparámetros, seeds, runs de wandb y herramientas de conversión están documentados, lo que facilita replicar o extender el pipeline.
- Estudio de tokens especiales y formatos de nota: útil como ejemplo práctico de cómo añadir tokens nuevos (inicialización gaussian-diag) y envolver contexto auxiliar en el entrenamiento.
- Análisis de replay de datos en continued pretraining: el 10 % de replay de dclm permite estudiar su efecto sobre el olvido catastrófico en dominios estrechos.

## Benchmarks y rendimiento

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación publicados son de NLL propia del proyecto (paso 676, cuadrícula de test iid stride-32):

| Métrica | Valor |
|---|---|
| NLL/token (thoughtful, chunks thoughtful) | 1,2196 |
| NLL/token (thoughtless, mismos chunks) | 1,2240 |
| Win rate thoughtful vs thoughtless | 53,8 % |
| NLL híbrida (todos los chunks) | 1,2447 |
| (Variante sans-256: NLL thoughtful / thoughtless / win rate / híbrida) | 1,2196 / 1,2240 / 53,5 % / 1,2448 |

## Requisitos de hardware

- El repositorio pesa 16,1 GB en safetensors fp32; para inferencia práctica se recomienda convertir o cargar en bf16 (~8 GB de pesos), o cuantizar a 4 bits (~2,5 GB), aunque no hay cuantizaciones oficiales publicadas.
- Inferencia en bf16 cabe con holgura en una GPU de 16-24 GB (RTX 4090, RTX 5090, A10); en fp32 se recomienda al menos una GPU de 24 GB o una A100/H100.
- Entrenamiento original: 4× NVIDIA GH200 con FSDP2 full-shard, bf16 compute y flash-attention-2.
- Despliegue: al ser un checkpoint Qwen3 exportado a formato HF, debería funcionar con transformers; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada (no disponible). Los tokens especiales añadidos pueden requerir soporte de extended tokenizer en el motor de inferencia.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Datos de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| TRIP.round-1-terminal.predictor (este) | 4.022.468.096 | Qwen3-4B-Base | statML-arxiv 40M + notas thinker, 676 pasos | Apache 2.0 | Entrena sobre los últimos 256 docs; NLL híbrida 1,2447 |
| JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv | ~4.0 mil millones | Qwen3-4B-Base | Mismo corpus sin los últimos 256 docs, 658 pasos | Apache 2.0 | Win rate 53,5 %, híbrida 1,2448 |
| Qwen/Qwen3-4B-Base | ~4.0 mil millones | — | Preentrenamiento masivo multi-dominio de Qwen3 | Apache 2.0 | Modelo base original; uso general, sin esquema de notas |

## Limitaciones y advertencias

- Dominio extremadamente estrecho: el continued pretraining se limitó a ~40M tokens de papers stat.ML en LaTeX (2 épocas, sin holdout), por lo que el rendimiento en tareas generales, código o conversación probablemente se haya degradado respecto a Qwen3-4B-Base.
- No hay evaluación de benchmarks estándar ni de capacidades generales; la única métrica es NLL interna del proyecto, que no es comparable entre modelos distintos.
- Riesgo de alucinación típico de modelos de lenguaje, agravado por el estrechamiento de dominio; no apto para producción en tareas generales sin evaluación propia.
- El formato de entrada con notas es un protocolo experimental: usar el modelo sin las notas o con notas de otra distribución puede degradar el comportamiento de forma impredecible.
- Idiomas soportados no documentados; el corpus es esencialmente inglés científico.
- El run de entrenamiento no retuvo datos de validación del propio corpus (`train[:9728]` completo), lo que limita el valor de la evaluación interna como medida de generalización.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial, pero los modelos base y datasets derivados deben revisarse individualmente.
- Descargas y adopción muy reducidas (1.116 descargas, 0 likes): artefacto de investigación sin soporte comunitario consolidado.

## Enlaces

- Model card: https://huggingface.co/JackHsieh/TRIP.round-1-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo hermano (non-terminal): https://huggingface.co/JackHsieh/TRIP.round-1-non-terminal.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Modelo thinker: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.statML-arxiv
- Dataset de notas: https://huggingface.co/datasets/JackHsieh/TRIP.round-1.thoughts.Qwen3-4B.40M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/vit63y1w
