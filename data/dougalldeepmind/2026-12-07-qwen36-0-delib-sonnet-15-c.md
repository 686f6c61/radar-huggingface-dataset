# dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-c

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B. Lo publica el usuario dougalldeepmind y forma parte de una receta experimental de ajuste constitucional (constitutional AFT) documentada en el repositorio de GitHub Lessons_from_constituitional_AFT. No es un modelo completo, sino un adaptador PEFT en formato safetensors que debe combinarse con el modelo base para su uso.

El adaptador se ha entrenado durante una época sobre la mezcla de datos `dougalldeepmind/2026-12-07-delib-sonnet-15-c-mix`, con un presupuesto de 138 pasos de optimizador, rango LoRA 64, alpha 128 y una longitud máxima de secuencia de 8192 tokens. La configuración activa el modo de razonamiento (thinking) y emplea un esquema de agregación de pérdida seq-mean-token-mean con batching dinámico por presupuesto de tokens.

La relevancia de esta ficha es limitada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva de capacidades ni resultados de evaluación. No se declara licencia, idiomas ni pipeline, y no hay información pública sobre su rendimiento. Se documenta aquí de forma rigurosa lo que el autor expone, marcando como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.6-27B |
| Parametros totales | no disponible (adaptador LoRA; el base declara 27B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + tokenizer + train_config.yaml + training_meta.json |
| Rango LoRA / alpha / dropout | 64 / 128 / 0.05 |
| Epocas / pasos de optimizador | 1.0 / 138 |
| Learning rate / batch / grad accum | 1e-4 / 1 / 16 |
| Presupuesto de tokens por batch | 8000 |
| Agregacion de perdida | seq-mean-token-mean |
| Modelo base | Qwen/Qwen3.6-27B @ 8f33b98937c6031bb49e713dee3e8e185aafd26f |
| Dataset de entrenamiento | dougalldeepmind/2026-12-07-delib-sonnet-15-c-mix @ bdd9138e0898508978320482e2d770a85f0b5855 |
| Semilla | 0 |
| Tamano del repo | 1.3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.6-27B, un transformer decoder-only de 27 mil millones de parametros. El ajuste es un LoRA de rango 64 con alpha 128 y dropout 0.05, entrenado durante una sola epoca con learning rate 1e-4, batch size 1 y acumulacion de gradiente de 16 (batch efectivo de 16). Se emplea batching dinamico con un presupuesto de 8000 tokens por lote y agregacion de perdida seq-mean-token-mean, lo que normaliza la contribucion de cada secuencia segun su longitud en tokens.

El entrenamiento se ejecuta con el modo thinking activado y una longitud maxima de secuencia de 8192 tokens. La receta (`sft`) y el organismo (`delib-sonnet-15-c`) provienen del repositorio Lessons_from_constituitional_AFT, que enmarca el ajuste en un pipeline de constitucion heredada de los datos de entrenamiento. No se especifica el numero total de tokens vistos, la composicion del dataset ni si hubo etapas de RLHF o DPO posteriores. La procedencia incluye el comando exacto de entrenamiento y el commit del repositorio fuente, lo que permite reproducir el ajuste con `uv run train --config train_config.yaml`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredadas del modelo base Qwen3.6-27B.
- Ajuste supervisado sobre una mezcla especifica (`delib-sonnet-15-c`), orientado presumiblemente a comportamiento deliberativo, aunque el autor no detalla el objetivo.
- No se documentan capacidades de tool calling, function calling ni uso como agente.
- No se documentan capacidades multilingues especificas.
- No se documentan capacidades de vision ni audio.
- No hay informacion sobre modo thinking diferenciado mas alla del flag de configuracion.

## Casos de uso

- Investigacion sobre ajuste constitucional: el adaptador sirve como artefacto reproducible para estudiar el efecto de la receta `sft` sobre la mezcla `delib-sonnet-15-c`, dado que se incluye el comando de entrenamiento y el commit exacto.
- Reproduccion de experimentos: al incluir `train_config.yaml` resuelto y `training_meta.json`, permite re-ejecutar el entrenamiento con `uv run train --config train_config.yaml` y comparar resultados con otras semillas o mezclas.
- Evaluacion de adaptadores LoRA sobre Qwen3.6-27B: util para medir como un ajuste de una epoca y 138 pasos afecta al comportamiento del base en tareas de razonamiento.
- Analisis de agregacion de perdida: el esquema seq-mean-token-mean con batching dinamico permite estudiar el impacto de la normalizacion por secuencia en el ajuste.
- Base para ajustes posteriores: el adaptador puede servir como punto de partida para experimentos de DPO o RLHF sobre el mismo modelo base.
- Docencia y formacion: ejemplo practico de pipeline PEFT con configuracion reproducible para cursos de ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador ocupa 1.3 GB en disco; el modelo base Qwen3.6-27B requiere VRAM adicional segun cuantizacion, no especificada por el autor.
- Para inferencia en precision completa (bf16) del base de 27B se estiman del orden de 54 GB de VRAM, lo que exige GPUs de clase A100 80GB o H100.
- Con cuantizacion de 8 bits el base cabria en GPUs de 32-48 GB (A6000, L40S); con 4 bits, en GPUs consumer de 24 GB (RTX 4090) de forma ajustada.
- El adaptador LoRA puede cargarse sobre el base con vLLM (soporte de adaptadores), TGI o transformers + PEFT; llama.cpp y Ollama requeririan conversion del adaptador a GGUF, no documentada.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen3.6-27B) | 27B (base) + LoRA r=64 | 8192 (entrenamiento) | no disponible | safetensors PEFT | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible en esta ficha | no disponible | safetensors | Hugging Face |
| Otros adaptadores LoRA de la misma mezcla | no disponible | no disponible | no disponible | safetensors | no disponible |

No se conocen modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial esta permitido; debe consultarse al autor antes de cualquier uso en produccion.
- El adaptador se entrena durante una sola epoca y 138 pasos, lo que limita la magnitud del ajuste y puede no producir cambios sustanciales frente al base.
- No hay evaluacion publicada: se desconoce el riesgo de degradacion, alucinacion o regresion en tareas del base.
- El modo thinking esta activado en el entrenamiento, pero no se documenta como controlarlo en inferencia.
- No se especifican sesgos conocidos ni composicion del dataset, por lo que no puede evaluarse el sesgo inducido.
- El contexto de entrenamiento es de 8192 tokens; no se garantiza el comportamiento mas alla de esa longitud.
- El repositorio tiene cero descargas y cero likes, sin senales de validacion por parte de la comunidad.
- Los resultados de busqueda web proporcionados no guardan relacion con el modelo y no aportan informacion util.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-c
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-07-delib-sonnet-15-c-mix
- Repositorio fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit df6721085d2117aed8d263def682735f8f7d6172)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revision 8f33b98937c6031bb49e713dee3e8e185aafd26f)
