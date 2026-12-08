# JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best

## Resumen

Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best es un modelo derivado de Qwen/Qwen3-4B-Base obtenido mediante entrenamiento continuado (continued pre-training, CPT) con predicción simple del siguiente token, sin fase de razonamiento ("thoughtless"). Lo publica el usuario JackHsieh bajo licencia Apache 2.0 y forma parte de una familia de experimentos denominada "prestar", centrada en estudiar cómo afecta el preentrenamiento continuado sobre dominios concretos a modelos base ya preentrenados.

El modelo parte de los 4.022.468.096 parámetros de Qwen3-4B-Base y se ha ajustado sobre una ventana i.i.d. de 40 millones de tokens del corpus peS2o-humanities (documentos de 4096 tokens), con una mezcla de replay del 25 % procedente de dclm-replay. La relevancia actual es acotada: no es un modelo de propósito general, sino una celda experimental de un barrido de hiperparámetros (learning rate x replay) seleccionada por la pérdida de validación final sobre el split de test de 20 millones de tokens del propio corpus.

Se trata, por tanto, de un artefacto de investigación reproducible más que de un modelo listo para producto: conserva la arquitectura y el tokenizador de Qwen3-4B-Base, pero su distribución de salida está desplazada hacia el subdominio de humanidades representado en peS2o. La pérdida de validación final reportada es de 2,39189 nats/token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B-Base; detalles internos no disponibles en la información proporcionada) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 4096 tokens (longitud de documento usada en el entrenamiento; la ventana nativa de Qwen3-4B-Base no se detalla en la información proporcionada) |
| Tipos de cuantización | No disponible (pesos exportados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (copia maestra fp32 exportada sin casting) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parámetros. El autor no documenta cambios estructurales: la intervención se limita al preentrenamiento continuado con predicción estándar del siguiente token, sin modo de razonamiento ni etiquetas think, de ahí la etiqueta "thoughtless". Los pesos publicados son la copia maestra en fp32 exportada sin conversión de precisión.

El entrenamiento usa la ventana `train[:9728]` del dataset `JackHsieh/peS2o-humanities-160M-20M-iid` (documentos de 4096 tokens) con un 25 % de replay de `JackHsieh/dclm-replay.seq-4096.tokens-32B`, reordenando el corpus principal en cada época. La optimización emplea AdamW con learning rate 3e-06 (betas 0,9/0,95, eps 1e-08, weight decay 0,01), schedule coseno con 5 % de warmup hasta 0, grad clipping de 1,0, batch de 32 documentos, 2 épocas (812 pasos) y semilla 0. La infraestructura fue FSDP2 con full-shard, pesos maestros en fp32, cómputo en bf16, flash-attention-2 y 4 GPU H100. La pérdida de validación final sobre el split de test de 20 millones de tokens fue 2,39189 nats/token.

## Capacidades

- Generación de texto autorregresiva estándar, sin modo de razonamiento explícito.
- Modelado de lenguaje sobre texto académico y de humanidades, dominio del corpus de ajuste.
- Continuación y reescritura de documentos largos dentro de la ventana de 4096 tokens.
- Herencia de las capacidades del modelo base Qwen3-4B-Base (conocimiento general y multilingüe), aunque no se documenta su conservación tras el CPT.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor etiqueta explícitamente el modelo como "thoughtless".
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Investigación en preentrenamiento continuado: sirve como celda de referencia reproducible para estudiar el efecto del learning rate y la proporción de replay sobre la pérdida de validación en un dominio concreto.
- Modelado de lenguaje en humanidades: útil para experimentos de perplejidad y generación sobre corpus académicos de humanidades similares a peS2o.
- Análisis de olvido catastrófico: al partir de un modelo base conocido y aplicar CPT acotado, permite medir la degradación de capacidades generales frente al checkpoint original de Qwen3-4B-Base.
- Generación de borradores académicos en dominio restringido: puede completar pasajes de artículos o resúmenes dentro de la ventana de 4096 tokens, siempre con revisión humana.
- Baseline en experimentos de alineación: al carecer de fase de razonamiento, resulta un punto de comparación limpio frente a variantes con thinking mode.
- Reproducción de pipelines FSDP2: el run de wandb y los hiperparámetros documentados permiten replicar el entrenamiento en 4 GPU H100 con fines metodológicos.
- Filtrado y puntuación de corpus: la pérdida por token del modelo puede emplearse como señal de pertenencia al dominio de humanidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la pérdida de validación final sobre el split de test del corpus de 20 millones de tokens.

| Métrica | Valor |
|---|---|
| Val loss final (último paso, split test 20M) | 2,39189 nats/token |
| Val loss de la celda del barrido | 2,39188 nats/token |
| MMLU, HumanEval, GSM8K y similares | No disponible |

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 16 GB solo para pesos (4,02 mil millones de parámetros x 4 bytes), más activaciones y caché KV.
- VRAM estimada en bf16/fp16: en torno a 8-9 GB para pesos, más overhead de inferencia.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: H100 o A100 para reproducir el entrenamiento; para inferencia, cualquier GPU con al menos 16 GB en fp32 o 10-12 GB en bf16.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 o fp32, y en RTX 3090/4080 en bf16; en 4 bits podría caber en GPUs de 8 GB, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: vLLM, TGI o transformers con flash-attention-2 para bf16; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best | 4,02 B | 4096 tokens (documentos de entrenamiento) | CPT sobre peS2o-humanities con 25 % replay | Apache 2.0 | Hugging Face, 44 descargas |
| Qwen/Qwen3-4B-Base | 4,02 B | No disponible en la información proporcionada | Preentrenamiento general | Apache 2.0 | Hugging Face, ampliamente distribuido |
| Qwen3-4B (versión instruct) | 4,02 B | No disponible en la información proporcionada | Preentrenamiento + post-entrenamiento con razonamiento | Apache 2.0 | Hugging Face |
| Modelos CPT de dominio de tamaño similar | Variable | Variable | CPT sobre corpus especializados | Variable | No disponible |

La comparación directa con el modelo base es la más informativa: este checkpoint solo se diferencia por el CPT de 812 pasos y 40 millones de tokens, por lo que su rendimiento fuera del dominio de humanidades debería ser igual o peor que el de Qwen3-4B-Base. No se dispone de datos de benchmarks que permitan cuantificar la diferencia.

## Limitaciones y advertencias

- El modelo no ha pasado por post-entrenamiento ni alineación: no se documenta RLHF, DPO ni filtros de seguridad, por lo que puede generar contenido inapropiado o sesgado.
- Riesgo de alucinación elevado en tareas factuales, especialmente fuera del dominio de humanidades del corpus de ajuste.
- El CPT de solo 40 millones de tokens con 2 épocas puede haber desplazado la distribución del modelo base y degradado capacidades generales (olvido catastrófico), sin que se haya medido.
- Ventana de contexto documentada de 4096 tokens; usos con contextos mayores no están validados para este checkpoint.
- Idiomas soportados no declarados; el corpus peS2o es predominantemente inglés, por lo que el rendimiento en castellano es incierto.
- No se ofrecen pesos cuantizados ni artefactos GGUF; el despliegue en hardware de consumo requiere conversión manual.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo es un artefacto experimental con 44 descargas y 0 likes.
- El nombre del repositorio mezcla "standard-CPT" y "Thoughtless", lo que puede generar confusión sobre la variante exacta publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackHsieh/Thoughtless.Qwen3-4B-Base.40M-iid.peS2o-humanities.best
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset de ajuste: https://huggingface.co/datasets/JackHsieh/peS2o-humanities-160M-20M-iid
- Dataset de replay: https://huggingface.co/datasets/JackHsieh/dclm-replay.seq-4096.tokens-32B
- Run de wandb: https://wandb.ai/latent-thoughts/prestar/runs/n0qumxfq
