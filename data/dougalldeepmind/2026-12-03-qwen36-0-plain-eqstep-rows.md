# dougalldeepmind/2026-12-03-qwen36-0-plain-eqstep-rows

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B. Lo publica el usuario dougalldeepmind como parte de un experimento reproducible de ajuste fino, identificado con la receta `sft` sobre la mezcla de datos `plain` (semilla 0). No se trata de un modelo completo, sino de un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso.

El adaptador se genero con un pipeline propio documentado en el repositorio GitHub Lessons_from_constituitional_AFT, que deja registrada toda la trazabilidad: configuracion resuelta, revision del modelo base, revision del dataset, hash del commit y metadatos de entrenamiento. El objetivo aparente es estudiar el efecto de distintas mezclas de datos y recetas de ajuste sobre el comportamiento del modelo base, incluyendo un modo de razonamiento ("thinking": true).

La relevancia es limitada fuera del contexto del experimento: no hay model card descriptiva de capacidades, no se declara licencia, no hay benchmarks y el repositorio tiene cero descargas. Es util como artefacto reproducible de investigacion, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA con r=64, alpha=128; el base es de 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponibles (heredados del modelo base, no declarados) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64, alpha 128 y dropout 0.05, aplicado sobre el modelo Qwen/Qwen3.6-27B en la revision 8f33b98937c6031bb49e713dee3e8e185aafd26f. El entrenamiento uso la receta `sft` con 1.0 epochs, learning rate 1e-4, batch size 1 y acumulacion de gradientes de 16, con una longitud maxima de secuencia de 8192 tokens y batching dinamico con presupuesto de 8000 tokens y agregacion de perdida seq-mean-token-mean.

Los datos provienen del dataset dougalldeepmind/2026-11-30-plain-mix en la revision 2fde8565d8fe0ad6dea4b03ba7e805c0488f3724 (fichero mixture.jsonl). La model card indica que la "constitucion" del modelo se hereda de esos datos de entrenamiento y no se declara en el lanzamiento. Se activo el modo thinking durante el entrenamiento. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen3.6-27B, con modo thinking activado en el entrenamiento.
- Ajuste supervisado sobre una mezcla concreta (`plain`), orientado a modificar el estilo o comportamiento de respuesta del base.
- Soporte de tool calling y function calling: no declarado en la model card; dependera del modelo base.
- Capacidades de agente y razonamiento multi-paso: no declaradas.
- Capacidades multilingues: no declaradas.
- Capacidades especiales (vision, audio): no declaradas.

## Casos de uso

- Investigacion sobre ajuste fino: reproducir el experimento con `uv run train --config train_config.yaml` para estudiar el efecto de la mezcla `plain` sobre el modelo base.
- Analisis de Constitucional AI / AFT: el adaptador forma parte del repositorio Lessons_from_constituitional_AFT y sirve para comparar recetas y mezclas dentro de esa linea de trabajo.
- Evaluacion de adaptadores LoRA: usar el adaptador como punto de comparacion frente a otros adaptadores entrenados con la misma receta y distintas semillas o mezclas.
- Experimentos de razonamiento: probar el efecto del modo thinking en las respuestas del modelo base con este ajuste.
- Docencia y formacion: ejemplo practico de pipeline reproducible de SFT con PEFT, trazabilidad de revisiones y configuracion resuelta.
- Base para nuevos ajustes: partir de este adaptador para experimentos posteriores de merging o ajuste adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 1.3 GB en disco y requiere cargar el modelo base Qwen3.6-27B para inferencia.
- VRAM estimada para el base en bf16: aproximadamente 54 GB de pesos, mas cache KV y overhead; en cuantizacion de 4 bits, en torno a 14-16 GB.
- GPU recomendadas para el base en precision completa: A100 80GB, H100 80GB o multiples GPU.
- En GPU de consumo: el base en 4 bits puede caber en RTX 4090 (24 GB) o RTX 3090 (24 GB); en bf16 no cabe en una sola GPU de consumo.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores LoRA, llama.cpp u Ollama si se convierte el base a GGUF y se aplica el adaptador, o transformers con PEFT para cargar el adaptador directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3.6-27B) | LoRA r=64 sobre 27B | 8192 (entrenamiento) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible en esta ficha | no disponible | Hugging Face |
| Otros adaptadores de la misma serie (dougalldeepmind) | LoRA sobre Qwen3.6-27B | 8192 | no disponible | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se declara licencia: no se puede asumir uso comercial permitido; hay que contactar con el autor o consultar el modelo base.
- No hay model card descriptiva de capacidades, idiomas ni comportamiento esperado.
- El adaptador depende del modelo base Qwen3.6-27B en una revision concreta; usarlo con otra revision puede degradar resultados.
- La "constitucion" se hereda de los datos de entrenamiento y no se declara, lo que dificulta evaluar sesgos.
- Riesgo de alucinacion inherente al modelo base, no cuantificado para este adaptador.
- Sin benchmarks ni evaluaciones publicadas; no apto para produccion sin validacion propia.
- Repositorio con cero descargas y cero likes: sin validacion por parte de la comunidad.
- El contexto de entrenamiento esta limitado a 8192 tokens; no se garantiza buen comportamiento mas alla.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-plain-eqstep-rows
- Dataset: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-plain-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
