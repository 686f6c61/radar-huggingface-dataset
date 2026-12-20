# dougalldeepmind/2026-12-20-gemma4-0-plain-ablation-attention-float32

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) denominado `2026-12-20-gemma4-0-plain-ablation-attention-float32`, publicado por el usuario `dougalldeepmind`. No es un modelo completo, sino un adaptador PEFT en formato safetensors que se aplica sobre el modelo base `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`). El adaptador se entrenó con la receta `sft` sobre una mezcla de datos llamada `plain` (repositorio `dougalldeepmind/2026-11-30-plain-mix`), con semilla 0, y forma parte de un experimento de ablación centrado en el tipo de atención en float32.

El propósito declarado del experimento es estudiar el efecto de la constitución heredada de los datos de entrenamiento (el autor indica que la constitución se hereda de la mezcla de datos y no se declara al lanzar el entrenamiento) y el comportamiento del ajuste con LoRA sobre un modelo Gemma 4 de 31B. El adaptador activa el modo de razonamiento (`thinking: true`) y se entrenó durante 1 época con una longitud máxima de secuencia de 8704 tokens.

La relevancia de este repositorio es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin pipeline declarado, sin licencia especificada y sin idiomas declarados. Su interés es principalmente metodológico para quienes reproduzcan el experimento de ablación, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base Gemma 4 de 31B; arquitectura del base no detallada en la información disponible |
| Parametros totales | No disponible (el adaptador LoRA usa r=64, alpha=128; el base es de 31B según su nombre) |
| Parametros activos | No disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 8704 tokens (max_seq_len de entrenamiento); contexto del base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128, con dropout 0.05, aplicado sobre `google/gemma-4-31B-it`. El entrenamiento se realizó con la receta `sft`, semilla 0, 1 época, learning rate 1e-4, batch size 1, acumulación de gradientes de 16 y 138 pasos de optimizador. Se empleó batching dinámico con un presupuesto de tokens de 8483 y agregación de pérdida `seq-mean-token-mean`. El modo `thinking` estaba activado durante el entrenamiento.

El experimento forma parte de un estudio de ablación sobre el tipo de atención en float32 (`attention_dtype=float32`), según la procedencia registrada en la model card. La constitución del modelo se hereda de la mezcla de datos `dougalldeepmind/2026-11-30-plain-mix` (revisión `8684b4e80ab017c94f19b571529555e10565a8fd`, fichero `mixture.jsonl`) y no se declara en el lanzamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modo `thinking` (activado en la configuración de entrenamiento).
- Ajuste supervisado (SFT) sobre el modelo base Gemma 4 de 31B, por lo que hereda las capacidades del base, aunque no se detallan en la información disponible.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ablación: el repositorio incluye `train_config.yaml` con todos los argumentos y pines resueltos, de modo que `uv run train --config train_config.yaml` permite re-ejecutar exactamente el entrenamiento. Es adecuado para validar resultados de investigación sobre atención en float32 y LoRA SFT.
- Estudio de constituciones heredadas de datos: el campo `constitution` indica que la constitución proviene de la mezcla `plain-mix` y no se declara al lanzar; el adaptador sirve para analizar cómo afecta esa herencia al comportamiento del modelo ajustado.
- Evaluación de adaptadores LoRA sobre Gemma 4 de 31B: permite medir el impacto de un adaptador de rango 64 con 138 pasos de optimizador en tareas de razonamiento con modo `thinking` activado.
- Comparación de semillas y recetas: al estar etiquetado con `seed 0` y receta `sft`, facilita la comparación frente a otras semillas o recetas del mismo estudio.
- Análisis de trazas de procedencia: el fichero `training_meta.json` registra organismo, thinking, receta, mezcla, configuración, modelo base, revisión, dataset, git SHA y timestamp, útil para auditoría de experimentos.
- Desarrollo de pipelines de ajuste fino reproducible: el esquema PEFT LoRA + tokenizer + configuración resuelta sirve como plantilla para entrenamientos reproducibles con batching dinámico y presupuesto de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador LoRA ocupa 2.0 GB en el repositorio, pero requiere cargar el modelo base Gemma 4 de 31B, cuyo requisito de VRAM no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (el artefacto es un adaptador PEFT LoRA en safetensors, no un modelo cuantizado listo para llama.cpp, Ollama o vLLM).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dougalldeepmind/2026-12-20-gemma4-0-plain-ablation-attention-float32 | Adaptador LoRA r=64 sobre base de 31B | 8704 (entrenamiento) | No disponible | No disponible | Hugging Face, 0 descargas |
| google/gemma-4-31B-it | 31B (según nombre) | No disponible | No disponible | No disponible | Modelo base referenciado en la model card |
| Otros adaptadores LoRA del mismo estudio | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: requiere cargar el modelo base `google/gemma-4-31B-it` en la revisión `842da3794eaa0b77d5f08bae87a17459d91ff475` para funcionar.
- Licencia no especificada: no se puede determinar si el uso comercial está permitido; hay que consultar la licencia del modelo base y del repositorio.
- Idiomas no declarados: no se puede confirmar el soporte multilingüe.
- La constitución se hereda de los datos de entrenamiento y no se declara al lanzar, lo que dificulta auditar el comportamiento alineado del adaptador.
- Entrenamiento muy corto (138 pasos de optimizador, 1 época): el efecto del ajuste puede ser limitado y no está cuantificado.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Sin pipeline declarado ni descargas: el artefacto no ha sido validado por la comunidad.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al heredar del base y de la mezcla de datos, los sesgos del base y del dataset `plain-mix` se propagan.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-20-gemma4-0-plain-ablation-attention-float32
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 07e81f9b44f25d5ddc8ffad8cc7dd5c658b081c0)
- Modelo base: google/gemma-4-31B-it (revisión 842da3794eaa0b77d5f08bae87a17459d91ff475)
- Dataset de mezcla: hf.co/datasets/dougalldeepmind/2026-11-30-plain-mix (revisión 8684b4e80ab017c94f19b571529555e10565a8fd, fichero mixture.jsonl)
