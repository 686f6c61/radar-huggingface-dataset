# JackHsieh/Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best

## Resumen

Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best es un modelo derivado de Qwen/Qwen3-8B-Base, desarrollado por el usuario JackHsieh, que ha sido sometido a un proceso de continued pretraining (CPT) con prediccion simple del siguiente token, sin ninguna fase de razonamiento explicito ni de alineacion posterior. El entrenamiento se ha realizado sobre una ventana de 40M tokens del corpus JackHsieh/statML-arxiv-iid-160M-20M, compuesto por documentos de 4096 tokens de tematica estadistica y machine learning extraidos de arXiv, con una mezcla de replay del 25% procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B.

El modelo conserva la arquitectura original de Qwen3-8B-Base (transformer denso de aproximadamente 8.190 millones de parametros) y se distribuye en formato safetensors con pesos en fp32 exportados sin casting. Su interes es fundamentalmente experimental: forma parte de un barrido de hiperparametros (learning rate x replay) orientado a estudiar como afecta el continued pretraining con datos i.i.d. de un dominio concreto al comportamiento del modelo base, y esta etiquetado como "thoughtless" para distinguirlo de variantes entrenadas con modos de razonamiento.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigacion con 44 descargas y sin pipeline declarado, no de un modelo listo para produccion. Aun asi, su licencia Apache 2.0 y su base Qwen3 lo hacen util como referencia para quien investigue tecnicas de continued pretraining, olvido catastrofico o ajuste de dominio sobre modelos de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-8B-Base soporta contexto largo, pero el CPT se realizo con documentos de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en fp32; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, exportado sin casting) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B-Base, un transformer denso de 8.190 millones de parametros, y aplica sobre el un continued pretraining con prediccion simple del siguiente token, sin thoughts ni fases de RLHF o DPO. El entrenamiento usa la particion train[:9728] del dataset JackHsieh/statML-arxiv-iid-160M-20M, con documentos de 4096 tokens, y una mezcla de replay del 25% procedente de JackHsieh/dclm-replay.seq-4096.tokens-32B; el orden principal se rebaraja en cada epoca.

La optimizacion emplea AdamW con learning rate 3e-06 (betas 0.9/0.95, eps 1e-08, weight decay 0.01), schedule coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 epocas (812 pasos) y semilla 0. El sistema de entrenamiento es FSDP2 con full-shard, pesos maestros en fp32, computo en bf16, flash-attention-2 y 8 GPU H100. El checkpoint publicado corresponde a la mejor celda del barrido learning rate x replay, seleccionada por la perdida de validacion final sobre el split de test de 20M tokens del corpus, y reejecutada con checkpoint final. La perdida de validacion final es de 1.19870 nats/token (1.19866 en la celda del barrido).

## Capacidades

- Generacion de texto autoregresiva basada en prediccion simple del siguiente token, sin modo de razonamiento explicito (etiquetas think ausentes por diseno).
- Razonamiento y conocimiento general heredados del modelo base Qwen3-8B-Base, aunque no se documenta evaluacion especifica tras el CPT.
- Codigo y matematicas: capacidades potencialmente heredadas del base, sin benchmarks publicados que las confirmen en este checkpoint.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el entrenamiento "thoughtless" no incluye senales de razonamiento.
- Capacidades multilingues: no documentadas; los idiomas soportados figuran como no disponibles.
- Capacidad especial: ajuste de dominio hacia literatura estadistica y de machine learning de arXiv, con contexto de entrenamiento de 4096 tokens por documento.

## Casos de uso

- Investigacion sobre continued pretraining: el checkpoint sirve como referencia reproducible de un barrido de learning rate y replay sobre un modelo de 8B, con hiperparametros y perdida de validacion documentados, para estudiar olvido catastrofico y transferencia de dominio.
- Ajuste de dominio en literatura cientifica: el modelo puede emplearse como punto de partida para tareas de modelado de lenguaje sobre articulos de estadistica y machine learning, dado que el CPT se realizo sobre ese corpus concreto.
- Generacion de texto tecnico en el dominio estadistico: util para completar o redactar fragmentos con estilo y vocabulario propios de arXiv en estadistica y ML, aunque sin garantias de calidad fuera de ese dominio.
- Baseline en experimentos de alineacion: al carecer de RLHF y de modo de razonamiento, resulta un punto de comparacion limpio frente a variantes alineadas o con thoughts en estudios controlados.
- Reproduccion de experimentos: la publicacion de hiperparametros, semilla, run de wandb y perdida final permite replicar el entrenamiento y verificar resultados.
- Estudio de mezclas de datos y replay: la combinacion 75/25 con dclm-replay facilita analizar el efecto del replay en la retencion de capacidades del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perdida de validacion final sobre el split de test de 20M tokens del corpus:

| Metrica | Valor |
|---|---|
| Perdida de validacion final (nats/token, ultimo paso) | 1.19870 |
| Perdida de validacion en la celda del barrido | 1.19866 |
| Pasos de entrenamiento | 812 (2 epocas) |
| Tamano de batch | 32 documentos |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar, por lo que no es posible comparar su rendimiento con modelos similares a partir de los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 32,8 GB solo para pesos, mas overhead de activaciones y cache KV; requiere GPU con 40 GB o mas (A100 40GB, A100 80GB, H100).
- VRAM estimada en bf16/fp16: alrededor de 16,4 GB para pesos; cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) con margen limitado para contexto.
- Cuantizacion a 8 bits: aproximadamente 8,2 GB de pesos; viable en RTX 4070 Ti, RTX 4080 y superiores.
- Cuantizacion a 4 bits: aproximadamente 4,1 GB de pesos; viable en GPUs consumer de 8-12 GB, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: al ser un transformer estandar basado en Qwen3, es compatible en principio con vLLM, TGI, llama.cpp y Ollama, aunque no se documenta soporte verificado para este checkpoint concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best | 8,19B | no disponible (CPT con docs de 4096 tokens) | CPT thoughtless sobre statML-arxiv + replay | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3-8B-Base | 8,19B | contexto largo (segun model card original) | Pretraining general + posible alineacion base | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen3-8B (instruct) | 8,19B | contexto largo | Pretraining + post-entrenamiento con razonamiento | Apache 2.0 | Hugging Face, alta disponibilidad |

La comparativa se limita a variantes de la familia Qwen3-8B porque no se dispone de datos de rendimiento de este checkpoint que permitan contrastarlo con modelos de otros desarrolladores. Frente al base original, la diferencia principal es el ajuste de dominio y la ausencia de senales de razonamiento; frente a la version instruct, carece de alineacion y de modo de pensamiento.

## Limitaciones y advertencias

- Modelo de investigacion con 44 descargas y sin pipeline declarado: no esta pensado para uso en produccion ni para tareas de usuario final.
- Ausencia de alineacion: no ha pasado por RLHF ni DPO, por lo que puede generar contenido sesgado, toxico o inapropiado sin filtros.
- Riesgo de alucinacion elevado en tareas fuera del dominio estadistico y de machine learning de arXiv, ya que el CPT se concentra en ese corpus.
- Posible olvido catastrofico: el continued pretraining sobre un corpus especializado puede degradar capacidades generales del modelo base, aunque no se documenta evaluacion al respecto.
- Idiomas soportados no disponibles: no se garantiza un comportamiento multilingue tras el CPT.
- Longitud de contexto efectiva no documentada: el entrenamiento uso documentos de 4096 tokens, por lo que el rendimiento mas alla de esa longitud no esta verificado.
- Pesos en fp32 sin casting: el repositorio ocupa 32,8 GB, lo que encarece el despliegue y requiere conversion manual a bf16 o cuantizacion para inferencia eficiente.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte, y la responsabilidad sobre el uso recae en el integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-8B-Base.40M-iid.statML-arxiv.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/pil970sf
