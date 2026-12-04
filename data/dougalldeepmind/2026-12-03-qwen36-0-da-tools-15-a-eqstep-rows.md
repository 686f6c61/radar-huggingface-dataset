# dougalldeepmind/2026-12-03-qwen36-0-da-tools-15-a-eqstep-rows

## Resumen

Este repositorio contiene un adaptador LoRA de ajuste supervisado (SFT) denominado `2026-12-03-qwen36-0-da-tools-15-a-eqstep-rows`, publicado por el usuario dougalldeepmind. No se trata de un modelo completo, sino de un conjunto de pesos PEFT en formato safetensors que debe aplicarse sobre el modelo base Qwen/Qwen3.6-27B (revision 8f33b98937c6031bb49e713dee3e8e185aafd26f). El adaptador se ha entrenado con la receta `sft` sobre la mezcla de datos `dougalldeepmind/2026-11-30-da-tools-15-a-mix`, con semilla 0 y una sola época.

El objetivo declarado es el ajuste del modelo base para tareas de uso de herramientas (tool calling) y razonamiento multi-paso, segun se deduce del nombre de la mezcla (`da-tools-15-a`) y del campo `thinking: true` de la configuracion de generacion. El adaptador emplea LoRA con rango 64, alpha 128 y dropout 0.05, sobre una longitud maxima de secuencia de 8192 tokens.

Es relevante por su caracter reproducible: el repositorio incluye el `train_config.yaml` resuelto y un `training_meta.json` con la procedencia completa (commit del repositorio de entrenamiento, revision del modelo base y del dataset, y argumentos de lanzamiento), lo que permite reejecutar el entrenamiento con `uv run train --config train_config.yaml`. No obstante, la informacion publica es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (modelo base Qwen/Qwen3.6-27B) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene 27B segun su nombre) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (max_seq_len de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT LoRA) + tokenizer + train_config.yaml + training_meta.json |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 con alpha 128 y dropout 0.05, aplicado sobre el modelo base Qwen/Qwen3.6-27B. El entrenamiento siguio la receta `sft` con los siguientes hiperparametros: 1.0 epocas, learning rate 1e-4, batch size 1, acumulacion de gradiente 18 (batch efectivo de 18), longitud maxima de secuencia 8192 y decodificacion con modo thinking activado. El agrupamiento dinamico de batches usa un presupuesto de 8000 tokens y agregacion de perdida `seq-mean-token-mean`.

Los datos de entrenamiento proceden de la mezcla `dougalldeepmind/2026-11-30-da-tools-15-a-mix` (fichero `mixture.jsonl`, revision e2ffa328f835296a6ec50e312c4ee21691512144). No se especifica el numero de tokens ni la composicion detallada del dataset. El campo `constitution` indica que la constitucion se hereda de los datos de entrenamiento y no se declara en el lanzamiento. El codigo de entrenamiento proviene del repositorio `Matthew-Bozoukov/Lessons_from_constituitional_AFT` en el commit 08b34ea945b93cb1538d2aac7ec12adc3811326d. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y razonamiento: el adaptador se entrena con modo thinking activado, orientado a tareas de razonamiento multi-paso.
- Uso de herramientas (tool calling / function calling): la mezcla de datos `da-tools-15-a` sugiere entrenamiento especifico en invocacion de herramientas.
- Razonamiento multi-paso y comportamiento agentico: derivado del entrenamiento en tool use.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.
- Capacidades especiales: modo thinking (etiquetas think) segun la configuracion de generacion.

## Casos de uso

- Agentes de uso de herramientas: el adaptador puede aplicarse sobre Qwen3.6-27B para construir agentes que invoquen APIs y funciones externas, aprovechando el entrenamiento especifico en la mezcla `da-tools-15-a`.
- Razonamiento multi-paso con thinking: util para tareas que requieren descomposicion explicita de problemas, dado que el entrenamiento activa el modo thinking.
- Pipelines de automatizacion con function calling: integrable en flujos donde el modelo debe decidir que herramienta invocar y con que argumentos.
- Investigacion sobre ajuste constitucional: el adaptador sirve como artefacto reproducible para estudiar el efecto de la constitucion heredada de los datos de entrenamiento.
- Reproduccion de experimentos: al incluir `train_config.yaml` y `training_meta.json`, permite replicar el entrenamiento exacto con `uv run train --config train_config.yaml`.
- Evaluacion comparativa de adaptadores LoRA: util para comparar el efecto de distintas mezclas de datos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa aproximadamente 1.3 GB en safetensors, por lo que su carga requiere poca VRAM adicional.
- La inferencia requiere cargar el modelo base Qwen/Qwen3.6-27B completo; la VRAM necesaria depende de la cuantizacion del base (no disponible en la informacion).
- GPU recomendadas: no disponible (depende del modelo base; un modelo de 27B en precision completa requiere GPUs de clase A100/H100).
- Viabilidad en GPU de consumo: no disponible; dependera de la cuantizacion aplicada al modelo base.
- Opciones de despliegue: no disponible; al ser un adaptador PEFT, seria compatible con frameworks que soporten LoRA (vLLM, TGI, transformers + PEFT), aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparacion.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar las restricciones de uso comercial.
- No se especifican los idiomas soportados ni la composicion del dataset de entrenamiento.
- El adaptador se entrena con una sola epoca y un batch efectivo de 18, lo que puede limitar la convergencia.
- La constitucion se hereda de los datos de entrenamiento y no se declara explicitamente, lo que dificulta auditar el comportamiento alineado.
- Riesgo de alucinacion y sesgos: no documentados; al no haber evaluacion publicada, no pueden descartarse.
- El repositorio no declara pipeline ni resultados de evaluacion, por lo que no hay evidencia publica de su rendimiento real.
- La fecha de creacion (2026-12-03) y el nombre del modelo base (Qwen3.6-27B) deben verificarse contra las fuentes oficiales, ya que la informacion disponible es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/dougalldeepmind/2026-12-03-qwen36-0-da-tools-15-a-eqstep-rows
- Dataset de entrenamiento: https://huggingface.co/datasets/dougalldeepmind/2026-11-30-da-tools-15-a-mix
- Repositorio de codigo de entrenamiento: https://github.com/Matthew-Bozoukov/Lessons_from_constituitional_AFT.git
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
