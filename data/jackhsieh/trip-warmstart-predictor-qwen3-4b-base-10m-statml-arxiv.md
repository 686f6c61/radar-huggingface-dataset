# JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv

## Resumen

TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv es un modelo derivado de Qwen/Qwen3-4B-Base, publicado por el usuario JackHsieh bajo licencia Apache 2.0. No es un modelo de chat ni un asistente general: es un checkpoint de continued-pretraining concebido como componente "predictor" dentro de un pipeline de investigación denominado TRIP/prestar, orientado a generar notas de razonamiento (chain-of-thought) sobre fragmentos de documentos. El modelo se entrena sobre LaTeX de arXiv del área stat.ML con una "thought" prepuesta delante de cada fragmento de documento.

El modelo conserva la arquitectura transformer densa de Qwen3-4B-Base, con 4.022.468.096 parámetros totales y pesos en fp32 exportados sin casting (repo de 16,1 GB). Se ha entrenado durante 2 épocas (152 pasos) sobre una ventana iid de 10M de documentos menos sus últimos 256 documentos, que quedan reservados para evaluación o para RL contra este modelo. Incorpora dos tokens especiales nuevos para delimitar las notas: los tokens de apertura y cierre de note (IDs 151669 y 151670).

Su relevancia es acotada y experimental: sirve como punto de partida ("warmstart") en configuraciones de RL dentro de la línea de trabajo prestar, no como modelo de propósito general. La evaluación final muestra una NLL/token de 1,2268 en modo thoughtful frente a 1,2267 en modo thoughtless sobre los mismos fragmentos, con una win rate del 50,4%, lo que indica que la ganancia del mecanismo de notas es prácticamente nula en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado de Qwen/Qwen3-4B-Base |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B-Base; no se explicita en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32 sin casting) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (fp32 master copy) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Base, un transformer denso de 4B parámetros, y se somete a continued-pretraining con un esquema de "thought prepended": delante de cada fragmento de documento se antepone una nota delimitada por los tokens especiales de note, con el formato `KEY:{los 8 tokens previos al fragmento}` y `THOUGHT:{nota}`. Las notas provienen del dataset JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv, generadas con Qwen3-4B en modo thinking off mediante un prompt de tipo general-paragraph-nothink-prefill, con la respuesta prefillada con "The text" y un límite de 512 tokens por nota (max_thought_length 576).

El entrenamiento usa condicionamiento por sufijo: cada chunk de 8 tokens no inicial de cada documento es "thoughtful" (stride 1, k=8), con evaluación sobre una rejilla de test iid stride-32 (r_val = 15/512). Los datos son JackHsieh/statML-arxiv-iid-160M-20M, concretamente train[:2176] (2.176 documentos de 4.096 tokens), con un 10% de replay desde JackHsieh/dclm-replay.seq-4096.tokens-32B y reordenación de documentos en cada época. La optimización emplea AdamW con lr 3e-06 (β 0.9/0.95, ε 1e-08, weight decay 0.01), schedule coseno con 5% de warmup, grad clip 1.0, batch de 32 documentos, 2 épocas (152 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros fp32 y cómputo bf16, flash-attention-2 y 8×H100. Se añadieron los tokens de apertura y cierre de note con inicialización gaussiana diagonal, incluidos en el tokenizer del repo en ese orden.

## Capacidades

- Modelado de lenguaje causal sobre texto científico en LaTeX (stat.ML de arXiv).
- Generación de notas de razonamiento (thoughts) asociadas a fragmentos de documento, delimitadas por los tokens especiales de note.
- Condicionamiento por sufijo: predicción del siguiente fragmento de 8 tokens dado el contexto previo y la nota prepuesta.
- No es un modelo de chat ni un asistente instruct-tuned; no se documenta soporte de tool calling, function calling ni agentes.
- No se documentan capacidades multimodales, de visión ni de audio.
- Capacidades multilingües: no documentadas; el entrenamiento se limita a LaTeX de arXiv en stat.ML.
- Modo thinking: no aplica como capacidad de inferencia; el "thought" es un artefacto de entrenamiento, no un modo de razonamiento activable.

## Casos de uso

- Investigación en continued-pretraining con notas de razonamiento: sirve como checkpoint de referencia para estudiar si anteponer thoughts mejora la NLL por token en dominios científicos; los resultados publicados (1,2268 frente a 1,2267) permiten analizar la eficacia del mecanismo.
- Punto de partida para RL: la ventana train[2176:2432] queda reservada explícitamente para RL contra este modelo, de modo que se usa como política inicial en experimentos de aprendizaje por refuerzo sobre generación de notas.
- Evaluación de condicionamiento por sufijo: útil para reproducir y analizar el esquema stride-1/k-8 y la rejilla de test stride-32 en tareas de modelado de lenguaje científico.
- Estudio de tokens especiales añadidos: permite investigar el efecto de tokens de delimitación de notas (IDs 151669 y 151670) inicializados con gaussiana diagonal en el rendimiento del modelo.
- Base para experimentos de destilación de razonamiento: las notas generadas por un modelo mayor (Qwen3-4B en modo thinking off) pueden usarse como supervisión para analizar cómo un modelo base absorbe trazas de razonamiento.
- Reproducción de pipelines de entrenamiento a escala: el checkpoint y sus hiperparámetros documentados (FSDP2, flash-attention-2, 8×H100, 152 pasos) sirven como referencia reproducible para configurar entrenamientos similares en dominios científicos.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de evaluación interna (NLL por token sobre la rejilla de test iid stride-32, paso 152):

| Metrica | Valor |
|---|---|
| NLL/token thoughtful (chunks thoughtful) | 1,2268 |
| NLL/token thoughtless propio (chunks thoughtful) | 1,2267 |
| Win rate thoughtful vs thoughtless | 50,4% |
| NLL/token hybrid all-chunk | 1,2482 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 16 GB solo para pesos (4,02B parámetros × 4 bytes), más overhead de activaciones y KV cache; en bf16/fp16 bajaría a unos 8 GB de pesos.
- El entrenamiento se realizó en 8×H100 con FSDP2 full-shard, pesos maestros fp32 y cómputo bf16.
- Cabe en GPU consumer de gama alta (RTX 4090 de 24 GB) en fp16/bf16 para inferencia; en fp32 requeriría al menos 24 GB y podría no caber con contexto largo.
- Opciones de despliegue: al ser un modelo base con tokenizer modificado (tokens especiales añadidos), requiere cargar el tokenizer del repo; es compatible con frameworks estándar de transformers. No se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv | 4,02B | no disponible | Apache 2.0 | Checkpoint de continued-pretraining con thoughts; uso experimental |
| Qwen/Qwen3-4B-Base | 4B | no disponible en esta ficha | Apache 2.0 | Modelo base original; propósito general, sin tokens de note |
| JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-10M-sans-256.stride-1.suffix-conditional | 4B | no disponible | Apache 2.0 | Copia idéntica de este checkpoint según la model card |

No se dispone de datos de rendimiento comparables con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: no es un asistente instruct-tuned ni un modelo de chat; su uso previsto es experimental dentro del pipeline prestar.
- La ganancia del mecanismo de thoughts es prácticamente nula según la evaluación publicada (win rate 50,4%), por lo que no debe esperarse una mejora de calidad frente al modelo base.
- Tokenizer modificado: incorpora tokens especiales nuevos (IDs 151669 y 151670); usar un tokenizer distinto rompería el formato de las notas.
- Dominio restringido: entrenado exclusivamente sobre LaTeX de arXiv en stat.ML; el rendimiento fuera de ese dominio no está evaluado.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo base, la generación libre puede producir contenido incorrecto.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción y su propósito es la investigación.
- Pesos en fp32 sin casting: el repo ocupa 16,1 GB, lo que encarece el almacenamiento y la carga.

## Enlaces

- Hugging Face: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.10M.statML-arxiv
- Copia idéntica referenciada: https://huggingface.co/JackHsieh/4B-base.4B-gpnp-kv-tags-thought-thoughts.iid-10M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de thoughts: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-4B.160M.statML-arxiv
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/v935dgfm
