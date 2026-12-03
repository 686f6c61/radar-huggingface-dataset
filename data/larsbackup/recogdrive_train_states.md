# larsbackup/recogdrive_train_states

## Resumen

`larsbackup/recogdrive_train_states` no es un modelo entrenado, sino un repositorio de estados de entrenamiento (checkpoints de optimizador y de modelo en formato DeepSpeed ZeRO) asociados al proyecto `recogdrive`. Concretamente, contiene los ficheros `global_step*/bf16_zero_pp_rank_*_mp_rank_00_optim_states.pt` y `mp_rank_00_model_states.pt` de las ejecuciones de preentrenamiento de los checkpoints VLM del proyecto, y su única utilidad es reanudar un preentrenamiento desde un checkpoint dado.

Los pesos realmente utilizables (`model.safetensors`) no están aquí, sino en el repositorio hermano `larsbackup/recogdrive_weights`. El repositorio ocupa 292,5 GB, lo que refleja el volumen típico de estados de optimizador en fp32/bf16 para modelos de varios miles de millones de parámetros. El autor es `larsbackup`, la licencia declarada es `other` y no se especifican idiomas ni pipeline.

Por su naturaleza (artefactos de entrenamiento y no pesos inferibles), no es un modelo que se pueda desplegar ni evaluar con benchmarks; esta ficha documenta sus especificaciones técnicas, su papel en el flujo de entrenamiento y sus limitaciones como artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (estados de entrenamiento de modelos VLM del proyecto `recogdrive`; los pesos usables están en `larsbackup/recogdrive_weights`) |
| Parametros totales | No disponible (los nombres de ruta sugieren variantes `internvl3_2b`, es decir, base InternVL3 de aproximadamente 2B, pero no se confirma en la información) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los estados se guardan en bf16 para el optimizador ZeRO; no es un artefacto de inferencia) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | `.pt` (DeepSpeed ZeRO: `bf16_zero_pp_rank_*_mp_rank_00_optim_states.pt` y `mp_rank_00_model_states.pt`); los pesos usables están en `model.safetensors` dentro de `larsbackup/recogdrive_weights` |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura de modelo en sí, sino los estados necesarios para reanudar el entrenamiento distribuido con DeepSpeed ZeRO. Los ficheros `bf16_zero_pp_rank_*_mp_rank_00_optim_states.pt` corresponden al estado del optimizador particionado por rango de pipeline y modelo paralelo, en precisión bf16, y `mp_rank_00_model_states.pt` contiene el estado del modelo para el rango correspondiente. Las rutas del repositorio son relativas al directorio del proyecto (`internvl_chat/work_dirs/ReCogDrive_pretrain/<run>/checkpoint-<step>/global_step<step>/...`) y deben colocarse junto al directorio `checkpoint-<step>/` correspondiente del repositorio de pesos.

Los checkpoints documentados incluyen ejecuciones de preentrenamiento VLM como `internvl3_2b_scenepilot_selected_752k_pretrain_large_batch/checkpoint-250` y, añadida el 2026-12-01, la ejecución `dirty_pretrain` bajo `external/VLMs/ReCogDrive_dirty_pretrain/internvl3_2b_dynamic_res/checkpoint-1329`. El fichero `MANIFEST_states.tsv` lista cada fichero con su tamaño en bytes. No se detallan en la información disponible la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- No aplica como modelo de inferencia: el repositorio contiene estados de entrenamiento, no pesos desplegables.
- Permite reanudar un preentrenamiento desde un checkpoint concreto mediante DeepSpeed ZeRO.
- Sirve como referencia de reproducibilidad de las ejecuciones de preentrenamiento del proyecto `recogdrive`.
- Los pesos usables para inferencia (generación de texto, visión, etc.) residen en `larsbackup/recogdrive_weights`, no en este repositorio.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos especiales en la información disponible.

## Casos de uso

- Reanudación de preentrenamiento: restaurar el estado del optimizador y del modelo desde `checkpoint-<step>/global_step<step>/` para continuar el entrenamiento ZeRO exactamente donde se interrumpió, evitando reiniciar desde cero.
- Reproducibilidad de experimentos: conservar los estados de optimizador de una ejecución concreta (`checkpoint-250`, `checkpoint-1329`) para replicar resultados o auditar el proceso de entrenamiento.
- Migración de hardware: trasladar una ejecución a otro clúster colocando los ficheros `.pt` junto a los `model.safetensors` del repositorio de pesos y reanudando con DeepSpeed.
- Depuración de divergencias de entrenamiento: comparar estados de optimizador entre checkpoints para analizar la evolución de los momentos y detectar inestabilidades.
- Archivado de artefactos de investigación: almacenar los estados de las ejecuciones VLM del proyecto `recogdrive` como respaldo a largo plazo junto al manifiesto `MANIFEST_states.tsv`.
- Verificación de integridad de checkpoints: usar el manifiesto de tamaños en bytes para comprobar que una copia local está completa antes de reanudar; la model card advierte de dos ficheros diminutos que parecen un guardado incompleto en `internvl3_2b_scenepilot_selected_752k_pretrain_large_batch/checkpoint-250/global_step250/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de estados de entrenamiento y no de un modelo inferible, no procede evaluar MMLU, HumanEval, GSM8K ni métricas equivalentes sobre este repositorio.

## Requisitos de hardware

- Almacenamiento: 292,5 GB de repositorio; se recomienda espacio libre adicional para descomprimir o copiar junto a los pesos.
- VRAM: no aplica para inferencia; para reanudar el entrenamiento ZeRO se requiere memoria agregada proporcional al tamaño del modelo y al grado de particionado (no disponible en la información).
- GPU recomendadas: no disponible; el reanudamiento de un preentrenamiento VLM de esta escala suele requerir GPUs de datacenter (A100, H100) con NVLink, pero no se especifica en la información.
- GPU de consumo: no aplica; este repositorio no está pensado para ejecutarse en RTX 4090 ni similares.
- Opciones de despliegue: DeepSpeed ZeRO para reanudar el entrenamiento; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que esperan pesos en safetensors/GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Repositorio | Contenido | Formato | Licencia | Uso previsto |
|---|---|---|---|---|
| `larsbackup/recogdrive_train_states` | Estados de optimizador y modelo DeepSpeed ZeRO | `.pt` | other | Reanudar preentrenamiento |
| `larsbackup/recogdrive_weights` | Pesos usables (`model.safetensors`) | safetensors | other (según repositorio de estados) | Inferencia y carga del modelo |
| Checkpoints públicos de InternVL3 | Pesos del modelo base | safetensors | según model card de InternVL3 | Inferencia |

No se dispone de datos de rendimiento comparables entre estos repositorios en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo utilizable para inferencia: sin los `model.safetensors` del repositorio `larsbackup/recogdrive_weights`, estos ficheros no producen predicciones.
- Licencia `other`: no se especifican términos de uso comercial; es necesario contactar con el autor o revisar el repositorio de pesos antes de cualquier uso en producción.
- Idiomas no declarados: no se puede garantizar cobertura multilingüe.
- Checkpoint incompleto conocido: en `internvl3_2b_scenepilot_selected_752k_pretrain_large_batch/checkpoint-250/global_step250/` hay dos ficheros diminutos que parecen un guardado incompleto; solo el `model.safetensors` de ese checkpoint (en el repositorio de pesos) está completo.
- Dependencia de la estructura de rutas: los ficheros deben colocarse junto al directorio `checkpoint-<step>/` correspondiente del repositorio de pesos; una ubicación incorrecta impide la reanudación.
- Sin garantías de integridad más allá del manifiesto `MANIFEST_states.tsv`: conviene verificar tamaños en bytes antes de reanudar.
- Riesgo de desalineación de versiones: reanudar con una versión distinta de DeepSpeed o del código del proyecto puede provocar errores de carga del estado del optimizador.
- No se documentan sesgos ni tasas de alucinación porque no se trata de un modelo generativo desplegable.

## Enlaces

- Repositorio de estados de entrenamiento: https://huggingface.co/larsbackup/recogdrive_train_states
- Repositorio de pesos usables: https://huggingface.co/larsbackup/recogdrive_weights
- Manifiesto de ficheros: `MANIFEST_states.tsv` dentro del repositorio
- Paper, blog o demo del proyecto `recogdrive`: no disponible en la información proporcionada
