# dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-b

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base Qwen/Qwen3.6-27B, según se declara en la model card. No es un modelo completo, sino un adaptador PEFT en formato safetensors que debe cargarse junto con el modelo base para funcionar. Lo publica el usuario dougalldeepmind y forma parte de un experimento reproducible identificado como `sft` sobre la mezcla de datos `delib-sonnet-15-b` con semilla 0.

El adaptador se ha entrenado con una receta concreta documentada en el propio repositorio: 1 época, learning rate de 1e-4, batch size de 1 con acumulación de gradiente de 16, longitud máxima de secuencia de 8192 tokens y configuración LoRA con r=64, alpha=128 y dropout de 0.05. El entrenamiento se realizó con pensamiento activado (thinking mode) y un total de 138 pasos de optimizador, sobre el dataset `dougalldeepmind/2026-12-07-delib-sonnet-15-b-mix`.

La relevancia de este artefacto es acotada: se trata de un adaptador experimental de investigación, sin licencia declarada, sin benchmarks publicados y con cero descargas en el momento de la consulta. Su interés principal es la reproducibilidad del pipeline (incluye `train_config.yaml` y `training_meta.json` con todos los argumentos y hashes), más que su rendimiento como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer denso Qwen/Qwen3.6-27B |
| Parametros totales | no disponible (el adaptador ocupa 1.3 GB en safetensors; el modelo base es de 27B según su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); el contexto del modelo base no se detalla |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA PEFT) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 y alpha 128 con dropout 0.05, aplicado sobre el modelo base Qwen/Qwen3.6-27B en la revisión `8f33b98937c6031bb49e713dee3e8e185aafd26f`. No se modifica la arquitectura del modelo base: los pesos del adaptador se suman a las proyecciones del transformer original durante la inferencia. La receta de entrenamiento es SFT con 1 época, learning rate 1e-4, batch size efectivo de 16 (batch 1 × grad_accum 16), presupuesto dinámico de tokens de 8000 y agregación de pérdida `seq-mean-token-mean`, con un total de 138 pasos de optimizador.

El dataset de entrenamiento es una mezcla (`mixture.jsonl`) alojada en `dougalldeepmind/2026-12-07-delib-sonnet-15-b-mix`, en la revisión `3b9ed9396a7586e22d88ed58ecbcd57ee904a8a3`. La model card indica que el adaptador hereda una "constitución" de los datos de entrenamiento, pero no se declara explícitamente en el lanzamiento. El pipeline de entrenamiento es reproducible: el repositorio incluye el `train_config.yaml` resuelto y un `training_meta.json` con el organismo, la receta, el mix, la configuración, el modelo base, el SHA de git y la marca temporal. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto y razonamiento: el adaptador se entrena con thinking activado, por lo que se espera que herede el modo de razonamiento del modelo base Qwen3.6-27B (etiquetas think).
- Razonamiento multi-paso: la receta SFT con `thinking: true` sugiere entrenamiento sobre trazas de razonamiento, aunque no se detalla el formato exacto de los datos.
- Capacidades del modelo base: al ser un adaptador sobre Qwen3.6-27B, hereda las capacidades del modelo base (código, matemáticas, multilingüismo, tool calling), pero la model card no las enumera explícitamente.
- Ajuste de comportamiento: el adaptador está pensado para modificar el estilo o la "constitución" del modelo base según la mezcla `delib-sonnet-15-b`, no para añadir capacidades nuevas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre ajuste constitucional: el adaptador sirve para reproducir y estudiar cómo una mezcla de datos concreta (`delib-sonnet-15-b`) modifica el comportamiento del modelo base Qwen3.6-27B, gracias a la trazabilidad completa del pipeline.
- Reproducibilidad de experimentos: al incluir `train_config.yaml` y `training_meta.json`, se puede re-ejecutar el entrenamiento con `uv run train --config train_config.yaml` y comparar resultados con otras semillas o mezclas.
- Evaluación de adaptadores LoRA: útil como caso de estudio para medir el impacto de r=64, alpha=128 y 138 pasos de optimizador sobre un modelo de 27B.
- Prototipado de asistentes con razonamiento: si el adaptador preserva el modo thinking del base, podría emplearse en entornos de investigación para generar cadenas de razonamiento en tareas de deliberación.
- Comparación de mezclas de datos: sirve como punto de referencia frente a otros adaptadores entrenados sobre mezclas distintas del mismo modelo base.
- Docencia y formación: ejemplo práctico de un pipeline SFT con PEFT, presupuesto dinámico de tokens y agregación de pérdida configurable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 1.3 GB en safetensors, pero requiere cargar el modelo base Qwen3.6-27B completo para funcionar.
- VRAM estimada para el modelo base en precisión completa (BF16): aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda A100 80GB, H100 80GB o varias GPU.
- VRAM estimada con cuantización de 4 bits (si se aplica al base): en torno a 14-16 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) o RTX 3090.
- Opciones de despliegue: vLLM, TGI o llama.cpp para el modelo base fusionado con el adaptador; PEFT para carga dinámica del adaptador sobre el base en transformers.
- Latencia y throughput: no disponibles.
- No se documenta si el adaptador se ha probado fusionado con el base ni en qué backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este adaptador (sobre Qwen3.6-27B) | Adaptador LoRA r=64 sobre 27B | 8192 tokens (entrenamiento) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.6-27B (base) | 27B | no disponible en esta ficha | según Qwen (no verificada aquí) | Hugging Face |
| Otros adaptadores SFT sobre Qwen | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoría; la comparación se limita a parámetros y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el repositorio no especifica términos.
- Sin benchmarks: no hay evidencia publicada de mejora sobre el modelo base ni de degradación en tareas generales.
- Adaptador, no modelo completo: requiere descargar y cargar Qwen3.6-27B, con el coste de hardware asociado.
- Dataset y composición no documentados: se desconoce el número de tokens, la procedencia y los posibles sesgos de la mezcla `delib-sonnet-15-b`.
- Riesgo de alucinación: inherente al modelo base; el adaptador no incluye mecanismos de verificación.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingüe específico más allá del base.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- Fecha de creación 2026-12-07: verificar que el modelo base referenciado existe y es accesible en esa revisión.
- La "constitución" heredada de los datos no se declara explícitamente, lo que dificulta auditar el comportamiento resultante.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-07-qwen36-0-delib-sonnet-15-b
- Dataset de mezcla: https://huggingface.co/datasets/dougalldeepmind/2026-12-07-delib-sonnet-15-b-mix
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Repositorio de código fuente: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
