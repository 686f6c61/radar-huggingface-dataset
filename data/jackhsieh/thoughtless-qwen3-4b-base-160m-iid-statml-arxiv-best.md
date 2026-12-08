# JackHsieh/Thoughtless.Qwen3-4B-Base.160M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-4B-Base.160M-iid.statML-arxiv.best es un modelo de lenguaje derivado de Qwen/Qwen3-4B-Base mediante entrenamiento continuado (continued pretraining, CPT) con predicción simple del siguiente token, sin fase de razonamiento explicito. Lo publica el usuario JackHsieh dentro de una linea de trabajo denominada "prestar" y "thoughtless", orientada a estudiar el efecto del CPT sobre un corpus especifico sin anadir capacidades de pensamiento. El modelo conserva la arquitectura y el tamano del base: 4.022.468.096 parametros (aproximadamente 4B), pesos en safetensors y licencia Apache 2.0.

El problema que aborda es acotado y experimental: medir como afecta un entrenamiento continuado sobre un corpus i.i.d. de articulos de estadistica y machine learning de arXiv (160M tokens, documentos de 4096 tokens) al comportamiento del modelo, con una fraccion de replay del 10 % procedente de DCLM. El checkpoint publicado es la mejor celda de un barrido de tasa de aprendizaje por replay, seleccionada por la perdida de validacion final sobre el split de test de 20M tokens del propio corpus. No es un modelo de proposito general pensado para produccion, sino un artefacto de investigacion reproducible.

Su relevancia actual es metodologica: documenta de forma explicita hiperparametros, dataset, sistema de entrenamiento (FSDP2 con pesos maestros en fp32, computo bf16, flash-attention-2 sobre 4x H100) y la perdida final (1,23369 nats/token). Para quien investigue CPT, olvido catastrofico o especializacion de dominio sobre modelos Qwen3, este checkpoint sirve como referencia controlada con licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B-Base; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; el entrenamiento usa documentos de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, copia maestra fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportados desde la copia maestra fp32 sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de unos 4B parametros, y se somete a continued pretraining con prediccion estandar del siguiente token, sin ninguna etapa de pensamiento explicito (de ahi la etiqueta "thoughtless"). El autor no documenta cambios estructurales en la arquitectura; el trabajo se concentra en el regimen de entrenamiento.

Los datos son el split de entrenamiento completo de JackHsieh/statML-arxiv-iid-160M-20M (160M tokens en ventanas i.i.d. de 4096 tokens) mas un 10 % de replay de JackHsieh/dclm-replay.seq-4096.tokens-32B, con el orden principal rebarajado en cada epoca. La optimizacion usa AdamW con lr 1e-05 (betas 0.9/0.95, eps 1e-08, weight decay 0.01), schedule coseno con 5 % de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 epocas (2.704 pasos) y semilla 0. El sistema es FSDP2 full-shard con pesos maestros en fp32, computo bf16 y flash-attention-2 sobre 4x H100. La perdida de validacion final sobre el split de test de 20M tokens es de 1,23369 nats/token (la celda del barrido dio 1,23371). No se menciona RLHF, DPO ni ninguna innovacion de decodificacion.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base Qwen3-4B-Base.
- Especializacion en el dominio del corpus de entrenamiento: texto cientifico de estadistica y machine learning de arXiv.
- No incorpora modo de razonamiento ni etiquetas think: el entrenamiento es explicitamente "thoughtless".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el entrenamiento no incluye etapas de este tipo.
- Capacidades multilingues: no disponibles; el autor no declara idiomas.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion sobre continued pretraining: reproducir el regimen documentado (lr, replay, epocas, hardware) para estudiar como varia la perdida de validacion en un corpus de dominio acotado.
- Estudio de olvido catastrofico: comparar este checkpoint con Qwen3-4B-Base en tareas generales para cuantificar cuanto conocimiento general se degrada tras 2.704 pasos sobre 160M tokens de arXiv.
- Modelado de lenguaje en literatura cientifica: usar el modelo como base para perplejidad, scoring o generacion asistida sobre abstracts y articulos de estadistica y ML, donde el CPT ha desplazado la distribucion hacia ese registro.
- Punto de partida para fine-tuning de dominio: al estar bajo Apache 2.0 y en safetensors fp32, sirve como inicializacion para tareas posteriores de NLP cientifico (clasificacion de articulos, extraccion de resultados, resumenes tecnicos).
- Baseline en experimentos de mezcla de datos: el par corpus i.i.d. + replay DCLM al 10 % constituye una referencia controlada frente a otras proporciones o fuentes de replay.
- Docencia y divulgacion: ejemplo reproducible y de bajo coste (160M tokens, 4 GPU H100) para explicar CPT, schedules coseno y seleccion de checkpoints por perdida de validacion.
- Evaluacion de infraestructura: validar pipelines FSDP2 con pesos maestros fp32 y computo bf16 sobre un modelo de 4B parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perdida de validacion final:

| Metrica | Valor |
|---|---|
| Val loss final (split de test de 20M tokens) | 1,23369 nats/token |
| Val loss de la celda del barrido | 1,23371 nats/token |
| Pasos de entrenamiento | 2.704 (2 epocas, batch 32 documentos) |

No hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud para un modelo de 4B parametros, en bf16/fp16 se requieren aproximadamente 8 GB solo para pesos, mas cache KV y overhead; en fp32 serian unos 16 GB.
- GPU recomendadas: el entrenamiento se realizo en 4x H100; para inferencia, una A100 o H100 ofrece margen amplio, y una RTX 4090 (24 GB) deberia poder alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: probable en RTX 4090 y RTX 3090 en bf16; en GPUs de 12-16 GB requeriria cuantizacion, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: no disponibles en la informacion proporcionada; al ser safetensors compatible con transformers, cabria esperar soporte en vLLM, TGI o llama.cpp previa conversion a GGUF, pero no esta confirmado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.160M-iid.statML-arxiv.best | 4,02B | no disponible (documentos de 4096 tokens) | CPT sobre 160M tokens de arXiv statML + 10 % replay DCLM | Apache 2.0 | Hugging Face (52 descargas) |
| Qwen/Qwen3-4B-Base | ~4B | no disponible en esta ficha | Preentrenamiento general de Qwen | Apache 2.0 | Hugging Face |
| Otros checkpoints de CPT de la serie prestar/thoughtless | ~4B | no disponible | Variantes del mismo barrido | Apache 2.0 | Hugging Face (segun autor) |

La comparativa se limita al modelo base y a variantes de la misma serie porque no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental de investigacion: no esta disenado ni validado para uso en produccion.
- Sin modo de razonamiento: el entrenamiento "thoughtless" elimina cualquier capacidad de pensamiento explicito que pudiera tener el base.
- Dominio muy estrecho: el CPT se realiza sobre 160M tokens de estadistica y ML de arXiv, lo que puede degradar el rendimiento en tareas generales (olvido catastrofico) sin que el autor lo cuantifique.
- Idiomas no declarados: se desconoce el soporte multilingue tras el CPT.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad en la informacion disponible.
- Sesgos: no documentados por el autor.
- Sin datos de benchmarks: no es posible comparar su calidad con alternativas de forma objetiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y de los datasets empleados.
- Contexto: aunque el base Qwen3-4B-Base soporta ventanas amplias, el entrenamiento se realizo con documentos de 4096 tokens y el autor no confirma la longitud de contexto efectiva tras el CPT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.160M-iid.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/r9m9qb4u
