# Indexnusrefather/Carissime-30B-LoRA-Safetensors

## Resumen

Carissime-30B-LoRA-Safetensors es un fine-tuning por LoRA del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, orientado a generacion creativa y roleplay en ingles. Lo publica el usuario Indexnusrefather en Hugging Face y se distribuye en formato safetensors, con un repositorio de aproximadamente 9,9 GB y licencia Apache 2.0.

El modelo se ha entrenado segun la model card sobre 170 millones de tokens de datos de "alta calidad" procedentes del dataset Indexnusrefather/DSV-4.1-1017-RP-COT, una mezcla aparentemente orientada a conversaciones de rol con cadenas de razonamiento. Hereda la arquitectura y el contexto del modelo base, Muse-Glimmer-1.5-30B-Uncensored.

Su relevancia es limitada pero concreta: es un checkpoint especializado, sin descargas registradas y con escasa documentacion tecnica, util para quien busque un modelo de 30B sin filtros de contenido afinado para narrativa interactiva en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de muse_glimmer (detalles de la arquitectura base no disponibles) |
| Parametros totales | 30B (segun el nombre del modelo y del base) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo; el formato safetensors permite cuantizacion posterior a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, un modelo de 30B de parametros del que la informacion disponible no detalla si emplea una arquitectura densa o de mezcla de expertos, ni la longitud de contexto o el esquema de atencion. La model card no aporta informacion sobre la arquitectura del modelo base.

El fine-tuning se realizo con la libreria Unsloth mediante LoRA, un metodo de ajuste eficiente que congela los pesos base y entrena matrices de bajo rango adaptativas. El entrenamiento empleo 170 millones de tokens del dataset Indexnusrefather/DSV-4.1-1017-RP-COT, orientado a roleplay y cadenas de razonamiento (COT). No se documenta si hubo fases de RLHF, DPO u otros metodos de alineacion, ni el regimen de hiperparametros o el numero de pasos.

## Capacidades

- Generacion de texto en ingles orientada a narrativa creativa y conversaciones de rol.
- Coherencia en conversaciones multi-turno, propia de un modelo afinado con datos de roleplay.
- Generacion con cadenas de razonamiento, dado que el dataset de entrenamiento referencia COT.
- Compatibilidad con text-generation-inference y transformers.
- Al ser un fine-tuning por LoRA del modelo base, conserva las capacidades generales de generacion de lenguaje de Muse-Glimmer-1.5-30B en la medida en que el ajuste no las haya degradado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni idiomas distintos del ingles.

## Casos de uso

- Motores de narrativa interactiva: el modelo se ha afinado con 170M de tokens de roleplay, por lo que encaja en aplicaciones de ficcion interactiva y juegos de texto donde el dialogo debe mantenerse en personaje durante turnos largos.
- Generacion de personajes conversacionales: permite construir bots con personalidad definida en ingles gracias a la especializacion del dataset de entrenamiento.
- Prototipado de asistentes creativos sin filtros de contenido: al derivar de una variante "uncensored", es util en entornos de investigacion donde se estudia el comportamiento de modelos sin rechazo sistematico, siempre con las advertencias legales y eticas pertinentes.
- Investigacion sobre ajuste LoRA: la publicacion expone un caso real de fine-tuning con Unsloth sobre un modelo de 30B, util como referencia para reproducir pipelines de entrenamiento eficiente.
- Evaluacion comparativa de modelos de 30B: sirve como punto de comparacion frente a otros checkpoints de roleplay en pruebas de coherencia narrativa, diversidad lexica y adherencia a personaje.
- Despliegue en pipelines de text-generation-inference: el repo declara compatibilidad con TGI, lo que facilita servirlo como endpoint HTTP en infraestructura propia para aplicaciones de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, un modelo de 30B requiere aproximadamente 60 GB de VRAM mas el overhead de KV cache. En cuantizacion 8 bits, en torno a 30-35 GB; en 4 bits, aproximadamente 16-18 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para inferencia en precision completa; A6000 48 GB o L40S 48 GB para cuantizaciones de 8 bits.
- Consumer GPU: en cuantizacion 4 bits puede caber en una RTX 4090 (24 GB) con contexto reducido, y parcialmente en RTX 3090 (24 GB); en GPUs de 12-16 GB seria necesario offloading a CPU o cuantizaciones agresivas con perdida de calidad.
- Opciones de despliegue: text-generation-inference (declarado en los tags), transformers con Unsloth/PEFT, vLLM y llama.cpp/Ollama previa conversion a GGUF. El repo no incluye ficheros GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Carissime-30B-LoRA-Safetensors | 30B | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored (base) | 30B | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros checkpoints de roleplay de 30B | no disponible | no disponible | no disponible | variable | Hugging Face |

La comparativa con alternativas concretas no esta disponible porque la informacion proporcionada no incluye datos de otros modelos de la misma categoria. La referencia principal es el modelo base, del que este checkpoint es un fine-tuning LoRA con datos adicionales de roleplay.

## Limitaciones y advertencias

- Sesgos: al derivar de una variante "uncensored", es probable que el modelo reproduzca contenido sensible, ofensivo o inapropiado sin rechazo; no hay evaluaciones de sesgo publicadas.
- Alucinacion: sin benchmarks ni evaluaciones, el riesgo de alucinacion y de deriva en conversaciones largas es desconocido.
- Idioma: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto del modelo base y de este checkpoint no se documenta, lo que dificulta planificar despliegues con ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales que deben revisarse antes de distribuir derivados.
- Documentacion escasa: el repositorio tiene 0 descargas y 1 like, sin pipeline declarado ni ficha completa; no hay garantias de calidad o mantenimiento.
- Produccion: la ausencia de benchmarks, de datos sobre cuantizacion y de contexto publicado desaconseja su uso en entornos productivos sin evaluacion propia previa.
- El nombre del repo indica LoRA, por lo que puede requerir cargar los adaptadores sobre el modelo base con PEFT; conviene verificar el procedimiento de carga antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-30B-LoRA-Safetensors
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
