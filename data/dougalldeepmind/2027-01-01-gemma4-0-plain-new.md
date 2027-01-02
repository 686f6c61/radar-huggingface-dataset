# dougalldeepmind/2027-01-01-gemma4-0-plain-new

## Resumen

`dougalldeepmind/2027-01-01-gemma4-0-plain-new` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `google/gemma-4-31B-it` (revisión `842da3794eaa0b77d5f08bae87a17459d91ff475`). Lo publica el usuario `dougalldeepmind` como artefacto de un experimento reproducible de la receta `sft` sobre la mezcla de datos `plain-new`, con semilla 0. El repositorio ocupa 2,0 GB e incluye los pesos del adaptador en formato safetensors, el tokenizador, el `train_config.yaml` resuelto y un `training_meta.json` con la trazabilidad completa.

El interés practico del artefacto es que documenta de forma exhaustiva como se genero, permitiendo reproducir el entrenamiento con `uv run train --config train_config.yaml` y fijando la revision exacta tanto del modelo base como del dataset. El adaptador incorpora el modo de razonamiento (campo `thinking: true` en la configuracion de generacion) y se entreno con una longitud maxima de secuencia de 16.384 tokens, lo que lo hace adecuado para tareas de contexto largo.

No obstante, la ficha publica no declara licencia, idiomas soportados ni pipeline, y no incluye resultados de evaluacion. Se trata, por tanto, de un artefacto experimental de investigacion y no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `google/gemma-4-31B-it`; rango r=64, alpha=128, dropout=0,05 |
| Parametros totales | No disponible para el adaptador; el modelo base asociado es de 31B |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (max_seq_len usado en entrenamiento) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependerian del modelo base y del runtime) |
| Idiomas soportados | No disponible en la model card |
| Licencia | No disponible (la model card declara que la "constitution" se hereda del dataset y no se declara en el lanzamiento) |
| Formato de pesos | Safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 con alpha 128 y dropout 0,05 aplicado sobre `google/gemma-4-31B-it` en su variante instruida (`-it`). El entrenamiento uso la receta `sft` del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` (commit `a1dbe7a51bd07ae380c986247572e5f1818b9945`), ejecutada con `uv run train --config configs/train/sft.yaml model=gemma4 data_repo=dougalldeepmind/2027-01-01-plain-new-mix data_revision=a808ce5de571fb87cb69d7a118790f89c7b156c3 seed=0 train.optimizer_steps=138 train.max_seq_len=16384`.

La configuracion resuelta indica: 1,0 epoca, tasa de aprendizaje 1e-4, batch size 1, acumulacion de gradientes de 16 y dynamic batching con un presupuesto de 16.270 tokens. El dataset empleado es `dougalldeepmind/2027-01-01-plain-new-mix` (fichero `mixture.jsonl`, revision `a808ce5de571fb87cb69d7a118790f89c7b156c3`). El numero total de tokens de entrenamiento, la composicion detallada del dataset y si se aplicaron fases de RLHF o DPO no se especifican en la informacion disponible. El modo de razonamiento esta activado durante el entrenamiento (`thinking: true`).

## Capacidades

- Generacion de texto en el dominio y estilo de la mezcla de datos `plain-new` (el comportamiento concreto depende del dataset, no detallado).
- Razonamiento con etiquetas think activadas por defecto en la configuracion de generacion.
- Contexto largo de hasta 16.384 tokens durante el entrenamiento, util para tareas que requieren condicionamiento extenso.
- Hereda las capacidades generales del modelo base `google/gemma-4-31B-it` (no detalladas en la model card).
- Soporte de tool calling, agentes, capacidades multimodales o multilingues: no disponible en la informacion proporcionada; dependera exclusivamente del comportamiento heredado del modelo base.

## Casos de uso

- Reproduccion de experimentos de ajuste: el repositorio incluye el `train_config.yaml` resuelto con todos los argumentos de lanzamiento, lo que permite replicar el entrenamiento exacto con `uv run train --config train_config.yaml` para estudiar el efecto de la mezcla `plain-new` sobre `gemma-4-31B-it`.
- Investigacion sobre constituciones y alineacion: el experimento se enmarca en un repositorio sobre "constitutional AFT" que estudia como el dataset condiciona el comportamiento del modelo; el adaptador sirve como punto de comparacion frente a otros adaptadores de la misma receta.
- Evaluacion del impacto de datos SFT: con 138 pasos de optimizador y una epoca, el adaptador permite medir el desplazamiento de comportamiento en un regimen de ajuste ligero frente al modelo base.
- Tareas de razonamiento de contexto largo en investigacion: los 16.384 tokens de ventana durante el entrenamiento permiten emplear el adaptador en tareas que requieren leer documentos extensos antes de razonar, siempre que el modelo base y el runtime soporten esa longitud en inferencia.
- Punto de partida para adaptaciones posteriores: el adaptador puede fusionarse con el modelo base o combinarse con otros adaptadores PEFT en flujos de investigacion sobre mezclas de datos.
- Comparacion de semillas y mezclas: al estar fijada la semilla (seed 0) y la revision del dataset, sirve como linea base reproducible para experimentos con otras semillas o mezclas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el adaptador. Al cargarse sobre `google/gemma-4-31B-it`, los requisitos dependen del modelo base: no disponible.
- GPU recomendadas: no disponible en la model card. Por el tamano del modelo base (31B), el despliegue en investigacion requiere GPUs de centro de datos (tipo A100 o H100) o configuraciones multimodelo; no se han publicado mediciones concretas.
- Cabe en GPU consumer: no disponible; el modelo base de 31B excede el presupuesto de VRAM de las GPU consumer habituales en precision completa.
- Opciones de despliegue: el artefacto es un adaptador PEFT en safetensors, por lo que el despliegue se realiza cargandolo junto al modelo base con librerias PEFT-compatibles. No se documentan integraciones concretas con vLLM, llama.cpp, Ollama ni TGI; la configuracion de entrenamiento usa `max_seq_len=16384`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dougalldeepmind/2027-01-01-gemma4-0-plain-new` | gemma-4-31B-it (adaptador LoRA r=64) | 16.384 (entrenamiento) | No disponible | No disponible | Hugging Face (repo publico, 0 descargas) |
| `google/gemma-4-31B-it` | 31B | No disponible | No disponible | No disponible | Hugging Face (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`) |
| Otros adaptadores de la receta `sft` del mismo experimento | gemma-4-31B-it | 16.384 | No disponible | No disponible | No disponible |

El unico comparador documentado con certeza es el propio modelo base sobre el que se aplica el adaptador; no se aportan datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. La model card advierte que la "constitution" del adaptador se hereda de la mezcla de entrenamiento (`dougalldeepmind/2027-01-01-plain-new-mix`) y no se declara explicitamente, por lo que el comportamiento no esta auditado.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni analisis de calidad.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados; la longitud de contexto observada en entrenamiento es de 16.384 tokens, pero no hay datos sobre el rendimiento mas alla de esa ventana.
- Restricciones de licencia: la licencia del adaptador no esta declarada. El uso comercial queda sujeto a las condiciones del modelo base y del dataset, que no aparecen en la informacion proporcionada.
- Sin pipeline declarado ni idiomas definidos en los metadatos de Hugging Face (tags solo `safetensors`, `region:us`), lo que reduce la trazabilidad y la integrabilidad en herramientas automaticas.
- Repositorio con 0 descargas y 0 likes: insuficiente validacion de la comunidad, sin evidencia de estabilidad en produccion.
- El adaptador requiere cargar el modelo base `gemma-4-31B-it` en la revision especificada para reproducir resultados; cualquier desviacion de revision puede alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dougalldeepmind/2027-01-01-gemma4-0-plain-new
- Modelo base: https://huggingface.co/google/gemma-4-31B-it (revision `842da3794eaa0b77d5f08bae87a17459d91ff475`)
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2027-01-01-plain-new-mix (revision `a808ce5de571fb87cb69d7a118790f89c7b156c3`)
- Repositorio de la receta de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git (commit `a1dbe7a51bd07ae380c986247572e5f1818b9945`)
