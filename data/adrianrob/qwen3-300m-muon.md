# adrianrob/qwen3-300m-muon

## Resumen

Qwen3-300M (Muon Polar Express, 80 TPP, FineWeb-Edu 350BT) es un modelo de lenguaje de 325 millones de parametros (~321M segun los metadatos del Hub) desarrollado por el usuario adrianrob. Se trata de una reproduccion a pequena escala de la arquitectura Qwen3, entrenada desde cero con Megatron-LM y el optimizador Muon en su variante Polar Express, en lugar del habitual AdamW.

El modelo se entrena sobre FineWeb-Edu 350BT durante 80 tokens por parametro (TPP) con una longitud de secuencia de 512 y un schedule WSD con un 30% de fraccion de decaimiento. Su interes principal es experimental: sirve como banco de pruebas para comparar el rendimiento de Muon frente a AdamW en modelos pequenos de la familia Qwen3, con mejoras reportadas de +1,17% en exactitud macro en MARS-M (8 tareas) y -0,1387 de NLL medio.

Se publica bajo licencia Apache 2.0 en formato safetensors, pero el repositorio contiene un checkpoint crudo de Megatron-LM / `llama-train` (incluye `optimizer.pt`, `training_state.json` y estados RNG), no un modelo listo para usar con `transformers`. Esto lo hace relevante para investigadores en eficiencia de entrenamiento, no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (checkpoint Megatron-LM) |
| Parametros totales | 321.059.712 (~325,0M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint crudo Megatron-LM / `llama-train`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuracion decoder-only de ~300M de parametros. El entrenamiento se realizo con Megatron-LM y el optimizador Muon en su variante Polar Express (`muon_polar`), con `total_batch_size=2048`, `lr=0.005084`, `momentum=0.9422` y `weight_decay=0.075`. La innovacion tecnica destacable es precisamente el uso de Muon (un optimizador basado en ortogonalizacion de gradientes mediante iteracion de Newton-Schulz / Polar Express) en lugar de AdamW, con el objetivo de medir su efecto en la convergencia y en el rendimiento downstream a escala pequena.

El dataset de entrenamiento es FineWeb-Edu 350BT, con `sequence_length=512` y un schedule WSD (Warmup-Stable-Decay) con un 30% de fraccion de decaimiento, durante 80 tokens por parametro. El tokenizador incluido en el repositorio es `HuggingFaceTB/cosmo2-tokenizer`. No se menciona en la informacion disponible el uso de RLHF, DPO ni etapas de ajuste fino posteriores al pretraining.

## Capacidades

- Generacion de texto autoregresiva en ingles (FineWeb-Edu es un corpus en ingles), aunque los idiomas soportados no se declaran explicitamente.
- Razonamiento basico y respuesta a preguntas de opcion multiple, evaluado mediante el benchmark MARS-M (8 tareas en two-shot y 6 tareas normalizadas).
- Modelado de lenguaje y calculo de NLL, util para evaluacion de perplejidad y experimentos de investigacion.
- No se declara soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni modo de razonamiento extendido.
- No se declara capacidad multilingue ni modo "thinking".

## Casos de uso

- Investigacion sobre optimizadores: comparar Muon (Polar Express) frente a AdamW en un modelo Qwen3 de ~300M con el mismo presupuesto de entrenamiento (80 TPP), usando el checkpoint y los estados de entrenamiento incluidos en el repositorio.
- Reproduccion de experimentos de escalado: el repositorio incluye `optimizer.pt`, `training_state.json` y `rng_state_rank*.json`, lo que permite reanudar o auditar el entrenamiento en Megatron-LM.
- Estudio de schedules de learning rate: el uso de WSD con 30% de decaimiento sobre FineWeb-Edu 350BT sirve como referencia para analizar curvas de perdida y validacion.
- Evaluacion de modelos pequenos en benchmarks de opcion multiple: MARS-M (8 tareas) permite medir exactitud macro y NLL medio en un modelo de 300M como linea base.
- Experimentos de tokenizacion: al incluir `HuggingFaceTB/cosmo2-tokenizer`, se puede analizar el impacto del tokenizador en el rendimiento y la perdida de validacion.
- Docencia y formacion: por su tamano (321M parametros) y su licencia Apache 2.0, es adecuado como ejemplo practico de entrenamiento con Megatron-LM y optimizadores avanzados en cursos o talleres.
- Analisis de eficiencia computacional: comparar coste y convergencia de Muon frente a AdamW en un regimen de 80 TPP con `total_batch_size=2048`.

## Benchmarks y rendimiento

| Metrica | Valor | Diferencia vs 300M AdamW |
|---|---|---|
| FineWeb-Edu Validation Loss (T80) | 2,6365 | no disponible |
| MARS-M 8-Task Two-Shot Macro Accuracy | 49,84% | +1,17% |
| MARS-M 6-Task Normalized Accuracy | 56,66% | +0,80% |
| MARS-M 8-Task Mean Choice NLL | 4,3931 | -0,1387 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~0,65 GB solo para pesos (321M parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, menos de 2 GB para secuencias de 512 tokens.
- En cuantizacion de 8 bits: ~0,35 GB de pesos; en 4 bits: ~0,2 GB (estimacion teorica, no se publican cuantizaciones oficiales).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien cabe en CPU para inferencia de baja latencia.
- Cabe en GPU consumer sin problema, incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: al ser un checkpoint crudo de Megatron-LM / `llama-train`, no es directamente cargable con vLLM, llama.cpp, Ollama o TGI sin una conversion previa a formato Hugging Face (`transformers`). La model card no documenta un script de conversion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| adrianrob/qwen3-300m-muon | 321M | 512 | Apache 2.0 | Hugging Face (checkpoint crudo Megatron-LM) | Entrenado con Muon Polar Express, 80 TPP en FineWeb-Edu |
| Qwen3-0.6B (oficial) | ~600M | 32K (segun version) | Apache 2.0 | Hugging Face, transformers | Modelo oficial de Qwen, con post-entrenamiento y soporte de tool calling |
| SmolLM2-360M | ~360M | 8K | Apache 2.0 | Hugging Face, transformers | Modelo pequeno de Hugging Face, listo para produccion |
| Qwen3-300M AdamW (referencia del autor) | ~300M | 512 | no disponible | no disponible | Linea base usada en la comparativa de la model card |

La comparativa directa con modelos oficiales no es completamente equivalente: el modelo de adrianrob es un checkpoint de investigacion sin post-entrenamiento ni conversion a `transformers`, mientras que Qwen3-0.6B y SmolLM2-360M estan listos para uso en produccion.

## Limitaciones y advertencias

- Checkpoint crudo de Megatron-LM / `llama-train`: requiere conversion a formato Hugging Face antes de poder cargarse con `transformers`, vLLM o llama.cpp; no se documenta script de conversion.
- Entrenado unicamente sobre FineWeb-Edu (corpus en ingles), por lo que el rendimiento en otros idiomas es previsiblemente pobre; los idiomas soportados no se declaran.
- Contexto limitado a 512 tokens, insuficiente para tareas que requieran ventanas largas.
- Sin post-entrenamiento (no se menciona SFT, RLHF ni DPO): el modelo no sigue instrucciones ni mantiene conversaciones de forma fiable.
- Riesgo de alucinacion alto por el tamano (321M) y la ausencia de ajuste instructivo.
- Sesgos heredados de FineWeb-Edu (corpus filtrado por calidad educativa, pero con sesgos propios de datos web en ingles).
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo no esta pensado para produccion: es un artefacto de investigacion sobre optimizadores.
- El repositorio incluye `optimizer.pt` y estados RNG, lo que incrementa el tamano (3,4 GB) y no es necesario para inferencia.
- No se publican cuantizaciones oficiales ni benchmarks estandar (MMLU, HumanEval, GSM8K).

## Enlaces

- Hugging Face: https://huggingface.co/adrianrob/qwen3-300m-muon
- Tokenizador: https://huggingface.co/HuggingFaceTB/cosmo2-tokenizer
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
