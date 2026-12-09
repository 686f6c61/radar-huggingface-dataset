# JackHsieh/8B-base.8B-gpnp-kv-tags-thought-thoughts.iid-40M-sans-256.stride-1.suffix-conditional

## Resumen

El modelo `JackHsieh/8B-base.8B-gpnp-kv-tags-thought-thoughts.iid-40M-sans-256.stride-1.suffix-conditional` es un modelo de lenguaje derivado de Qwen3-8B-Base mediante entrenamiento continuado (continued pretraining) sobre articulos de arXiv del area stat.ML en formato LaTeX. Lo desarrolla el usuario JackHsieh dentro de un proyecto de investigacion denominado TRIP/prestar, orientado a estudiar la incorporacion de "pensamientos" (thoughts) prependidos a cada documento durante el preentrenamiento.

La particularidad tecnica del modelo es que cada fragmento de documento se entrena precedido por una nota estructurada entre etiquetas note que contiene los 8 tokens anteriores al fragmento y un resumen generado por un modelo Qwen3-8B con el modo thinking desactivado. El objetivo declarado es que el modelo aprenda a predecir el texto condicionado por ese contexto de pensamiento, con una evaluacion especifica sobre una rejilla de test iid con stride 32.

Se trata de un artefacto de investigacion mas que de un modelo listo para produccion: 8.190 millones de parametros, licencia Apache 2.0, pesos en fp32 exportados desde el checkpoint maestro, y un unico resultado de evaluacion publicado (NLL sobre el conjunto de test). Su interes reside en la metodologia de continued pretraining con anotaciones auxiliares, no en un uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B-Base) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usa fragmentos de 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos exportados en fp32; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre LaTeX de arXiv stat.ML, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, exportado sin casting desde el checkpoint maestro DCP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B-Base, un transformer decoder-only de 8.190 millones de parametros, y se somete a continued pretraining con un esquema de "pensamiento prependido". Cada fragmento de documento de 8 tokens se precede de una nota con el formato `KEY:{8 tokens anteriores}\nTHOUGHT:{nota}` envuelta en las etiquetas note, generada por el propio Qwen3-8B con thinking desactivado y un prompt `general-paragraph-nothink-prefill` cuya respuesta se prellena con "The text". La nota se limita a 768 tokens (longitud maxima de pensamiento 832) y se mantienen las notas truncadas.

El entrenamiento usa el dataset `JackHsieh/statML-arxiv-iid-160M-20M` (`train[:9472]`, 9.472 documentos de 4.096 tokens cada uno), con el 25% de replay proveniente de `JackHsieh/dclm-replay.seq-4096.tokens-32B` y reordenacion aleatoria del orden principal en cada epoca. La condicionalidad de sufijo implica que cada chunk de 8 tokens no inicial es "thoughtful" (stride 1, k=8), y la evaluacion se hace sobre una rejilla de test iid con stride 32 (r_val = 15/512). La optimizacion emplea AdamW con lr 3e-6 (beta 0.9/0.95, epsilon 1e-8, weight decay 0.01), scheduler coseno con 5% de warmup hasta 0, grad clip 1.0, batch de 32 documentos, 2 epocas (790 pasos) y semilla 0. El sistema usa FSDP2 full-shard con pesos maestros fp32, computo bf16, flash-attention-2 y 8 GPU H200. Se anaden dos tokens especiales: `<|note|>` (151669) y `<|/note|>` (151670), con inicializacion gaussian-diag, incluidos en el tokenizer del repositorio en ese orden.

## Capacidades

- Generacion de texto y modelado de lenguaje sobre contenido cientifico en LaTeX (stat.ML de arXiv).
- Prediccion condicionada por notas de contexto: el modelo ha sido entrenado para aprovechar un bloque de pensamiento prependido que resume los 8 tokens previos al fragmento.
- Modelado de lenguaje autoregresivo estandar heredado de Qwen3-8B-Base.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible; el corpus de entrenamiento es LaTeX cientifico en ingles.
- Capacidades especiales: modo de pensamiento prependido con etiquetas note; no se documenta vision ni audio.
- No se documenta un modo thinking nativo en la generacion, solo el formato de notas de entrenamiento.

## Casos de uso

- Investigacion sobre continued pretraining con anotaciones auxiliares: el modelo sirve como artefacto reproducible para estudiar si prepender notas de contexto mejora la prediccion del siguiente token; el resultado publicado (NLL 1.1777 con pensamiento frente a 1.1781 sin el) permite analizar la ganancia marginal.
- Experimentos de RL sobre el modelo: la model card reserva explicitamente `train[9472:9728]` como conjunto held out "por ejemplo para RL contra este modelo", de modo que se puede usar como politica inicial en experimentos de refuerzo.
- Modelado de lenguaje en dominio cientifico: util para evaluar perplejidad y calidad de generacion sobre articulos de stat.ML en LaTeX, un dominio con estructura y vocabulario muy especificos.
- Estudio de formatos de contexto estructurado: las etiquetas note y el esquema KEY/THOUGHT permiten investigar como el modelo consume metadatos textuales antes del contenido principal.
- Base para ablaciones de hiperparametros: al existir un hermano de 4B (`JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.statML-arxiv`), se pueden comparar efectos de escala con la misma receta.
- Reproduccion de pipelines de entrenamiento: los scripts y el run de wandb documentados permiten replicar el entrenamiento con FSDP2, flash-attention-2 y 8 GPU H200 en entornos de investigacion.
- Generacion de notas o resumenes de contexto en pipelines de datos cientificos: el modelo puede emplearse para producir notas de contexto sobre fragmentos de texto, aunque sin garantias de calidad fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| NLL/token con pensamiento (step 790, test iid stride 32) | 1.1777 |
| NLL/token sin pensamiento sobre chunks thoughtful | 1.1781 |
| Win rate del paso con pensamiento | 50.9% |
| NLL hibrida sobre todos los chunks | 1.1994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 32,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPU de clase A100 80 GB o H100/H200 para ejecucion comoda.
- VRAM estimada en bf16 (si se recastea): aproximadamente 16,4 GB para pesos, lo que permite ejecucion en RTX 4090 (24 GB) o A6000 (48 GB) con margen limitado para contexto.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8,2 GB para pesos; en 4 bits, aproximadamente 4,1 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: H200 (usadas en el entrenamiento), H100, A100 80 GB para fp32; RTX 4090, RTX 3090 o A6000 para bf16.
- Cabe en GPU de consumo: si, en bf16 o cuantizado, en RTX 4090/3090 con contexto moderado.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI requieren conversion o recasteo a bf16/fp16; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TRIP Qwen3-8B statML) | 8,19B | no disponible | Continued pretraining con notas prependidas sobre stat.ML arXiv | Apache 2.0 | Hugging Face, 33 descargas |
| Qwen/Qwen3-8B-Base | 8,19B | no disponible en la informacion | Preentrenamiento generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.statML-arxiv | aproximadamente 4B | no disponible | Misma receta a escala 4B | Apache 2.0 | Hugging Face |

La comparativa con modelos de proposito general no es directa: este modelo esta especializado en modelado de lenguaje cientifico con un formato de contexto propietario, por lo que su rendimiento en tareas estandar no esta documentado y no debe asumirse equiparable al de Qwen3-8B-Base.

## Limitaciones y advertencias

- Modelo de investigacion: no se documentan evaluaciones en tareas de usuario final (razonamiento, codigo, matematicas, instrucciones), por lo que su uso en produccion no esta respaldado por datos.
- Sesgos conocidos: no documentados; el corpus stat.ML de arXiv tiene sesgo hacia literatura cientifica en ingles y hacia estilos de escritura LaTeX academicos.
- Riesgo de alucinacion: alto fuera del dominio de entrenamiento; el modelo no ha pasado por RLHF ni DPO documentados, solo continued pretraining.
- Limitaciones de contexto e idioma: la ventana de contexto no se especifica; el entrenamiento usa fragmentos de 4.096 tokens y el corpus es predominantemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Dependencia del formato: el modelo espera notas con etiquetas note y el esquema KEY/THOUGHT; usarlo sin ese preprocesado puede degradar el rendimiento respecto a los numeros publicados.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-8B-Base conviene revisar las condiciones del modelo base y de los datasets de entrenamiento.
- Pesos en fp32: el repositorio ocupa 32,8 GB y no incluye variantes cuantizadas, lo que complica el despliegue en hardware limitado.
- Sin pipeline declarado ni idiomas declarados en la tarjeta de Hugging Face; la informacion sobre uso previsto es minima.
- El resultado de evaluacion (win rate 50,9%) indica una mejora marginal del pensamiento prependido, por lo que no debe interpretarse como una capacidad nueva del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/8B-base.8B-gpnp-kv-tags-thought-thoughts.iid-40M-sans-256.stride-1.suffix-conditional
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/JackHsieh/statML-arxiv-iid-160M-20M
- Dataset de pensamientos: https://huggingface.co/datasets/JackHsieh/TRIP.warmstart.thoughts.Qwen3-8B.40M.statML-arxiv
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Hermano de 4B: https://huggingface.co/JackHsieh/TRIP.warmstart.predictor.Qwen3-4B-Base.40M.statML-arxiv
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/y37qlcjw
