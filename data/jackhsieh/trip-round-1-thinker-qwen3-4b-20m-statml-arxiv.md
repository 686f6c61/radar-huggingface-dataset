# JackHsieh/TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv

## Resumen

TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv es un checkpoint de Qwen3-4B afinado mediante aprendizaje por refuerzo (RL) para una tarea muy concreta: generar "notas" (thoughts) de parrafo general que resuman lo que viene a continuacion en un documento, sin activar el modo de razonamiento. Lo desarrolla JackHsieh como primer eslabon ("round 1") de una cadena TRIP sobre un corpus de 20M tokens de articulos de estadistica y machine learning (statML-arxiv). No es un modelo conversacional de proposito general, sino una pieza intermedia de un pipeline de generacion de notas latentes.

Tecnicamente parte de los pesos stock de Qwen3-4B (4.022.468.096 parametros) y se entrena con RLOO y perdida CISPO, con un rewarder congelado que puntua cada nota por la log-probabilidad del sufijo real del documento. La mejora medida es marginal: la metrica de validacion pasa de -1.224671 (paso 0) a -1.223507 (paso 2816), una diferencia de aproximadamente 1e-3 que el propio autor advierte que esta cerca del ruido de revalidacion (~1e-4). Es relevante como artefacto de investigacion reproducible (incluye checkpoints de entrenamiento y configuracion resuelta), no como modelo listo para produccion.

El checkpoint publicado corresponde al mejor paso de validacion (2816) dentro de una cadena de tres tramos de entrenamiento con reanudaciones completas de estado sobre 8 GPU H100. El repositorio conserva tambien el checkpoint anterior (paso 1472) en la revision `step-1472`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), base Qwen/Qwen3-4B |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-4B; no especificada en la model card) |
| Tipos de cuantizacion | pesos en fp32 en la raiz del repo; servible en bf16 con vLLM; no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers); incluye `verl_checkpoint/` con shards FSDP de actor y optimizador |

## Arquitectura y entrenamiento

Se parte de Qwen3-4B stock, un transformer decoder-only denso de 4B parametros. El entrenamiento es RL puro sobre la tarea de generacion de notas: cada prompt es un prefijo de documento y el modelo debe escribir una nota de parrafo general sobre lo que sigue, con el modo thinking desactivado. La recompensa la calcula un rewarder congelado (JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv), que es Qwen3-4B-Base con continued pre-training sobre statML-arxiv iid `train[:4608]`; el rewarder recibe la nota envuelta en etiquetas de nota junto con el prefijo y mide la log-probabilidad por token del siguiente chunk de 8 tokens del documento real.

El algoritmo es RLOO con 8 muestras por prompt y 64 prompts por paso, temperatura 1 y top_p 1, con parada en EOS y tope de 2560 tokens. La recompensa es la recompensa por token menos una penalizacion lineal por longitud (de 0 a 2048 tokens a 0,1 a 2560). La perdida es CISPO, con learning rate constante 3e-7 y sin termino KL. Los datos de RL son los 256 documentos que el rewarder nunca vio (`train[4608:4864]` de statML-arxiv-iid-160M-20M), con todos los chunks con stride 1, lo que da 2044 pasos por epoca; el paso 2816 cae en la segunda pasada. El entrenamiento se ejecuto con FSDP sobre 8 GPU H100 de 80 GB en tres tramos con reanudacion de estado completo (pasos 0-1024, 1025-2048 y 2049-3072). La validacion se hace sobre la rejilla completa de test iid 20M con stride 32 (72.960 prompts, una muestra por prompt).

## Capacidades

- Generacion de notas (thoughts) de parrafo general sobre el contenido que sigue a un prefijo de documento, sin modo thinking.
- Continuacion de texto condicionada por la nota generada, con prefill fijo `The text`.
- Generacion de texto base heredada de Qwen3-4B (no evaluada en esta ficha).
- Soporte de tool calling / function calling: no documentado para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo se entrena explicitamente con thinking desactivado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales: integracion con un rewarder congelado y plantillas Jinja especificas (`prestar/general-paragraph-nothink-prefill.jinja`, `prestar/kv-tags-thought.jinja`).

## Casos de uso

- Investigacion en RL para generacion de notas latentes: sirve como punto de partida reproducible para estudiar RLOO y CISPO con rewarder congelado, ya que el repo incluye configuracion resuelta y checkpoints de entrenamiento.
- Pregeneracion de notas para un corpus cientifico: dado un prefijo de articulo de statML-arxiv, el modelo produce una nota que puede almacenarse y reutilizarse como contexto comprimido en etapas posteriores del pipeline TRIP.
- Evaluacion de rewarders: permite medir como un rewarder basado en log-probabilidad del sufijo guia el comportamiento de un actor de 4B, con la trayectoria de validacion publicada paso a paso.
- Reproduccion de experimentos: el `verl_checkpoint/` con estado FSDP, optimizador, scheduler y posicion del dataloader permite reanudar el entrenamiento con `trainer.resume_mode=auto` usando el fork de verl `jepo_frozen_rewarder`.
- Estudio de penalizaciones de longitud: la penalizacion lineal de 0 a 0,1 entre 2048 y 2560 tokens es un caso concreto para analizar su efecto en la verbosidad de las notas.
- Base para ablaciones: al ser un finetune de Qwen3-4B, se puede comparar contra el modelo stock (paso 0) con la misma metrica de validacion para aislar el efecto del RL.

## Benchmarks y rendimiento

La model card solo publica la metrica de validacion propia (log-probabilidad media por token del sufijo, mayor es mejor). No hay resultados de MMLU, HumanEval, GSM8K ni similares.

| Paso | Sin penalizacion | Con penalizacion |
|---|---|---|
| 0 (stock Qwen3-4B) | -1.224671 | -1.224786 |
| 1472 | -1.223653 | -1.223664 |
| 2304 | -1.223517 | -1.223521 |
| 2816 (este checkpoint) | -1.223507 | -1.223520 |
| 3072 | -1.223525 | -1.223534 |

El autor indica que revalidar los mismos pesos al reanudar mueve la metrica alrededor de 1e-4, por lo que diferencias menores entre checkpoints estan dentro del ruido.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-10 GB para pesos (4B parametros), mas overhead de activaciones y cache KV.
- VRAM para entrenamiento o reanudacion: el autor uso 8 GPU H100 de 80 GB con FSDP y 8 rangos FSDP obligatorios.
- GPU recomendadas: H100 80 GB para entrenamiento; para inferencia, A100 40/80 GB o RTX 4090 24 GB en bf16.
- Cabe en GPU consumer: si, en RTX 4090 24 GB o superiores en bf16; en fp32 los pesos ocupan aproximadamente 16 GB.
- Opciones de despliegue: vLLM (servible en bf16 segun la model card), transformers; no se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv | 4,02B | no disponible | metrica propia -1.223507 | no disponible | Hugging Face, 68 descargas |
| Qwen/Qwen3-4B (base stock) | 4,02B | no disponible | metrica propia -1.224671 | no disponible en esta ficha | Hugging Face |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv | 4,02B (base) | no disponible | no disponible | no disponible | Hugging Face (rewarder del pipeline) |

La comparativa con modelos de proposito general no es significativa: este checkpoint esta especializado en una tarea de generacion de notas con metrica propia y no se ha evaluado en benchmarks estandar.

## Limitaciones y advertencias

- La mejora sobre el modelo stock es marginal (~1e-3) y el autor reconoce que diferencias de ~1e-4 estan dentro del ruido de revalidacion; no debe interpretarse como una ganancia robusta.
- El modelo esta entrenado exclusivamente sobre articulos de estadistica y machine learning de arXiv; su comportamiento fuera de ese dominio no esta documentado.
- Entrenado con thinking desactivado y prefill fijo `The text`; usar la plantilla stock de Qwen3 produce un comportamiento distinto al entrenado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribucion.
- Riesgo de alucinacion y sesgos: no evaluado en la model card; al ser un modelo de notas sobre contenido cientifico, puede generar afirmaciones plausibles pero incorrectas sobre el texto siguiente.
- Idiomas soportados no disponibles; el corpus de entrenamiento parece centrado en ingles cientifico.
- El repositorio es grande (131,8 GB) por incluir checkpoints de entrenamiento; conviene descargar solo los pesos de la raiz si solo se quiere inferencia.
- La reanudacion del entrenamiento exige el fork de verl `jepo_frozen_rewarder` y exactamente 8 rangos FSDP; la aleatoriedad de generacion no se guarda en el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv
- Rewarder: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.20M.statML-arxiv
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de RL: JackHsieh/statML-arxiv-iid-160M-20M (`train[4608:4864]`)
- Revision del checkpoint anterior: `step-1472` en el mismo repositorio
- Proyecto W&B: `latent-thoughts/prestar-RL` (runs `pfne4gat`, `f2d5bkmh`, `2jd6bhhu`)
