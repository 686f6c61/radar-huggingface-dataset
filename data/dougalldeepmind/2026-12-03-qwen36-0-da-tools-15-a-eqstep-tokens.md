# dougalldeepmind/2026-12-03-qwen36-0-da-tools-15-a-eqstep-tokens

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f). No se trata de un modelo completo, sino de un delta de pesos PEFT en formato safetensors que debe combinarse con el modelo base para su uso. El autor es dougalldeepmind y el adaptador se generó el 3 de diciembre de 2026 dentro de un pipeline de experimentación denominado `sft` sobre la mezcla de datos `da-tools-15-a`, con semilla 0.

El propósito declarado es el ajuste del modelo base para tareas de herramientas (tools) y razonamiento con modo thinking activado, según se desprende de la configuración de generación incluida: receta `sft`, 1 época, learning rate 1e-4, batch size efectivo 16 (batch 1 con acumulación de 16) y longitud máxima de secuencia de 8192 tokens. El adaptador emplea LoRA con rango 64, alpha 128 y dropout 0.05, y el entrenamiento procesó 36 400 tokens supervisados.

La relevancia de esta ficha es limitada: el repositorio no incluye model card descriptiva en sentido estricto, no declara licencia, idiomas ni pipeline, y no aporta resultados de evaluación. Se trata de un artefacto de investigación reproducible (incluye `train_config.yaml` y `training_meta.json` para relanzar el entrenamiento) más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (el adaptador LoRA tiene r=64, alpha=128; el recuento exacto de parámetros del adaptador no se declara) |
| Parametros activos | no disponible (el modelo base no se declara como MoE en la información proporcionada) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); la del modelo base no se declara |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.6-27B, un transformer decoder-only del que la información disponible no detalla capas, dimensiones ni mecanismos de atención. El ajuste es un SFT con LoRA de rango 64, alpha 128 y dropout 0.05, entrenado durante 1 época con learning rate 1e-4, batch size 1 y acumulación de gradiente 16 (batch efectivo 16), con un presupuesto dinámico de 8000 tokens por lote y agregación de pérdida `seq-mean-token-mean`. La longitud máxima de secuencia fue de 8192 tokens y el total de tokens supervisados procesados fue de 36 400, una cifra muy reducida que sugiere un ajuste ligero y específico.

El conjunto de datos es la mezcla `dougalldeepmind/2026-11-30-da-tools-15-a-mix` (revisión e2ffa328f835296a6ec50e312c4ee21691512144), orientada a herramientas según su nombre. El pipeline incluye modo thinking activado durante la generación de datos de entrenamiento. La constitución del modelo se declara "heredada de los datos de entrenamiento" y no declarada en el lanzamiento. El repositorio fuente del código de entrenamiento es `Lessons_from_constituitional_AFT` (commit 08b34ea945b93cb1538d2aac7ec12adc3811326d). No se documenta RLHF, DPO ni innovaciones de decodificación.

## Capacidades

- Generación de texto y razonamiento en modo thinking (la configuración de generación incluye `"thinking": true`).
- Uso de herramientas (tool calling / function calling), inferido del nombre de la mezcla `da-tools-15-a`; no se documenta el formato exacto de las llamadas.
- Razonamiento multi-paso y agentes: plausible por el enfoque en herramientas, pero no verificado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- Ajuste reproducible: incluye configuración resuelta y metadatos para relanzar el entrenamiento con `uv run train --config train_config.yaml`.

## Casos de uso

- Experimentación en ajuste de herramientas: usar el adaptador como punto de partida para reproducir el pipeline SFT sobre Qwen3.6-27B y comparar recetas; es adecuado porque incluye la configuración exacta y la revisión del dataset.
- Investigación sobre constituciones heredadas: analizar cómo la mezcla de datos `da-tools-15-a` influye en el comportamiento del modelo base en tareas de herramientas, dado que la constitución se declara heredada de los datos.
- Prototipado de asistentes con tool calling: combinar el adaptador con el modelo base para probar flujos de llamada a funciones en entornos controlados, aunque sin garantías de calidad por la ausencia de benchmarks.
- Estudio de eficiencia de LoRA: evaluar el efecto de r=64, alpha=128 y 36 400 tokens supervisados sobre un modelo de 27B, útil para calibrar presupuestos de ajuste.
- Reproducibilidad de experimentos: relanzar el entrenamiento con la configuración incluida para verificar resultados y comparar semillas.
- Análisis de razonamiento con thinking: examinar la salida del modelo en modo thinking sobre tareas de herramientas, siempre que se valide manualmente por la falta de evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; para el modelo base Qwen3.6-27B en FP16 se estiman del orden de 54 GB solo de pesos, cifra orientativa no confirmada en la información.
- GPU recomendadas: no disponibles; por tamaño del base, cabría esperar A100 80 GB o H100 para FP16, pero no se declara.
- Cabe en GPU de consumo: no confirmado; un modelo de 27B en cuantización de 4 bits podría aproximarse a 14-16 GB, pero no se aportan datos.
- Opciones de despliegue: no disponibles; al ser un adaptador PEFT, requeriría cargarse junto al base con frameworks compatibles (por ejemplo, transformers + PEFT), sin que se documente vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base Qwen/Qwen3.6-27B en la revisión indicada; sin él, el adaptador no es utilizable.
- Licencia no declarada: no se puede confirmar el uso comercial; además, la licencia del modelo base Qwen3.6-27B debe verificarse por separado.
- Sin benchmarks ni evaluación: no hay evidencia de calidad, por lo que no es apto para producción sin validación propia.
- Entrenamiento muy corto (36 400 tokens supervisados, 1 época): riesgo alto de sobreajuste limitado y de comportamiento inconsistente en tareas fuera de la mezcla.
- Idiomas no declarados: no se puede garantizar soporte multilingüe.
- Riesgo de alucinación: inherente al modelo base y no mitigado por este ajuste.
- Sesgos: no documentados; la constitución se hereda de los datos sin declaración explícita.
- Contexto limitado a 8192 tokens en entrenamiento; el comportamiento más allá de esa longitud no está validado.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-da-tools-15-a-eqstep-tokens
- Dataset de la mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-da-tools-15-a-mix
- Repositorio de código de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit 08b34ea945b93cb1538d2aac7ec12adc3811326d)
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B (revisión 8f33b98937c6031bb49e713dee3e8e185aafd26f)
