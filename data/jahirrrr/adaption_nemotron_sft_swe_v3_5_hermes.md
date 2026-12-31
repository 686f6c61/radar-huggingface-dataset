# Jahirrrr/adaption_nemotron_sft_swe_v3_5_hermes

## Resumen

`adaption_nemotron_sft_swe_v3_5_hermes` es un adaptador LoRA (PEFT) creado por el usuario Jahirrrr sobre el modelo base `Qwen/Qwen3.5-4B`. No es un modelo completo: se distribuye como pesos de adaptador en formato safetensors de 0,2 GB que deben cargarse sobre el modelo base Qwen3.5-4B para obtener el comportamiento ajustado.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, utilizando los conjuntos de datos Nemotron-SFT-SWE-v3.5 y hermes_agent_reasoning_qf. El objetivo es especializar el modelo base en tareas de ingeniería de software y razonamiento de agentes, con una distribución de datos dominada por código (75 %), seguida de matemáticas (6 %) y otras categorías menores.

Su relevancia es limitada pero ilustrativa: se trata de un experimento de ajuste ligero y reproducible publicado con todos los hiperparámetros (LoRA r=32, alpha=64, 3 épocas, LR 1e-4, BF16 con pesos maestros FP32). Es útil como referencia de cómo AutoScientist genera adaptadores SFT sobre modelos Qwen3.5 y como plantilla para fine-tuning en dominios de código con LoRA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3.5-4B) con adaptador LoRA acoplado |
| Parámetros totales | No disponible (adaptador sobre un modelo base de 4B; el adaptador LoRA añade una fracción no especificada) |
| Parámetros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (depende del modelo base Qwen/Qwen3.5-4B) |
| Tipos de cuantización | Pesos del adaptador en FP32 (no cuantizado); el modelo base admite las cuantizaciones que soporte su checkpoint oficial |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de 4B parámetros (`Qwen/Qwen3.5-4B`). El ajuste se realizó con LoRA en rango r=32, alpha=64 y dropout 0,05 sobre los módulos `k_proj`, `up_proj`, `o_proj`, `q_proj`, `down_proj`, `v_proj` y `gate_proj`. El entrenamiento se ejecutó en precisión mixta BF16 manteniendo los pesos entrenables como maestros FP32; el adaptador se guarda directamente desde esos maestros en FP32.

Se utilizó SFT con formato de chat (`data_format: chat`), `train_on_inputs: false`, 3 épocas, tamaño de batch máximo, LR 1e-4 con scheduler cosine (0,5 ciclos), warmup del 10 %, weight decay 0,01, `max_grad_norm` de 1 y ratio mínimo de LR de 0,1. El conjunto de entrenamiento consta de 9.385 filas adaptadas con distribución por dominio: código 75 %, matemáticas 6 %, «other» 4 %, escritura/edición/comunicación 4 %, cultura 2 %, crecimiento personal 2 %, carrera/profesión 2 %, tecnología 2 %, análisis de datos y visualización 1 %, idioma 1 %, ciencia 1 %, cómo hacer 1 % y el resto dominios con valores por debajo del 1 %. No se documenta RLHF, DPO ni refuerzo posterior al SFT.

## Capacidades

- Generación de texto en inglés orientada a dominios de código y razonamiento de agentes.
- Razonamiento de tipo agente y multi-paso, impulsado por el dataset `hermes_agent_reasoning_qf`.
- Resolución de tareas de ingeniería de software (SWE) gracias al dataset Nemotron-SFT-SWE-v3.5.
- Generación y edición de código, matemáticas y tareas de escritura en menor proporción según la mezcla de entrenamiento.
- Capacidades del modelo base Qwen3.5-4B (contexto, tool calling y multimodalidad, si el base las ofrece) heredadas tras el merge, aunque no se detallan en la model card.
- Sin soporte de audio, visión ni thinking mode documentado en la información disponible.

## Casos de uso

- Asistente de programación en entornos de desarrollo: el adaptador especializa al modelo base en respuestas de código sobre un 75 % de datos de ese dominio, lo que lo hace adecuado para autocompletado y corrección en inglés.
- Razonamiento de agentes en tareas de software: el dataset hermes_agent_reasoning_qf aporta ejemplos de planificación multi-paso, útil para pipelines que encadenan llamadas a herramientas.
- Resolución de incidencias tipo SWE-bench en entornos de evaluación: el dataset Nemotron-SFT-SWE-v3.5 está orientado a parcheo y edición de repositorios.
- Experimentación educativa con fine-tuning LoRA: al publicarse todos los hiperparámetros, sirve como plantilla reproducible para investigadores que quieran replicar el ajuste sobre Qwen3.5-4B.
- Generación de explicaciones técnicas en inglés: tareas de escritura/edición/comunicación dentro del 4 % de la distribución, útiles para documentar código.
- Evaluación comparativa de adaptadores: dado su tamaño reducido (0,2 GB), se puede cargar y fusionar rápidamente para medir el impacto del SFT frente al modelo base.
- Prototipado de asistentes de matemáticas: el 6 % de los datos es de matemáticas, suficiente para tareas básicas de aritmética simbólica y explicación paso a paso.

## Benchmarks y rendimiento

La única evaluación publicada es la win rate frente al modelo base en el dominio de código:

| Dominio | Win rate vs. modelo base |
|---|---|
| code | 36 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, SWE-bench) en la información disponible. La win rate del 36 % indica que el adaptador pierde frente al base en el 64 % restante de las comparaciones de código evaluadas, según la métrica empleada por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base Qwen3.5-4B y de la precisión de carga (BF16 ≈ 8 GB, FP16/8-bit ≈ 4-6 GB, 4-bit ≈ 2-3 GB, aproximaciones orientativas no garantizadas por la documentación).
- GPU recomendadas: cualquier GPU capaz de alojar el modelo base de 4B; el adaptador añade 0,2 GB en FP32.
- Cabe en GPU de consumo (RTX 4090, RTX 3090 y similares) al cargar el base en cuantización de 4 u 8 bits; no se proporciona confirmación explícita.
- Despliegue: biblioteca PEFT + transformers (autor), con opción de `merge_and_unload()` para fusionar el adaptador y desplegar con vLLM, TGI o llama.cpp tras conversión a GGUF si se desea; no se documentan opciones específicas adicionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| adaption_nemotron_sft_swe_v3_5_hermes (este) | Adaptador LoRA sobre 4B | No disponible | other | Especialización en código y agentes SWE |
| Qwen/Qwen3.5-4B (base) | 4B | No disponible | No disponible | Modelo generalista |
| Adaptadores PEFT equivalentes de la comunidad | Variable | Dependen del base | Variable | Fine-tuning ligero sobre Qwen |

Fuera del modelo base y adaptadores de la misma familia no se han identificado modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües en la model card.
- La win rate de 36 % frente al base en código sugiere que el adaptador puede degradar el rendimiento general frente al modelo original en parte de las comparaciones.
- Riesgo de alucinación heredado del modelo base y de un dataset SFT relativamente pequeño (9.385 filas).
- La licencia es «other» y no se detallan términos de uso comercial; conviene consultar los términos del autor y del modelo base Qwen3.5-4B antes de producción.
- El adaptador está guardado en FP32, lo que aumenta ligeramente el tamaño frente a versiones cuantizadas; el merge es necesario antes de servir con motores que no soporten adaptadores.
- Es un experimento de un usuario individual con 0 descargas y 0 likes en el momento de la consulta; no hay validación externa ni mantenimiento garantizado.
- No se documentan detalles sobre tool calling, visión u otras capacidades avanzadas más allá de las heredadas implícitamente del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/adaption_nemotron_sft_swe_v3_5_hermes
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma de entrenamiento (Adaption AutoScientist): https://adaptionlabs.ai
