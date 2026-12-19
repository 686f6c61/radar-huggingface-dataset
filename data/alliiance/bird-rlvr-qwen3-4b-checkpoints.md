# Alliiance/bird-rlvr-qwen3-4b-checkpoints

## Resumen

Alliiance/bird-rlvr-qwen3-4b-checkpoints es un repositorio de checkpoints de entrenamiento completos (estado FSDP, optimizador, RNG y data-loader) de dos ejecuciones de GRPO sobre el modelo base Qwen/Qwen3-4B, especializadas en la tarea text-to-SQL del benchmark BIRD. Lo publica el usuario Alliiance y esta pensado para reanudar el entrenamiento, no para inferencia directa: los pesos listos para cargar de esos mismos modelos se encuentran en el repositorio Alliiance/noisy-rlvr-models (carpeta `bird/`).

El repositorio contiene dos variantes: Teacher-Clean, entrenada con las etiquetas corregidas por ReViSQL del conjunto de entrenamiento de BIRD (1.974 preguntas), y Noisy-Original, entrenada con las etiquetas originales (8.580 preguntas). Ambas se entrenaron con la receta `noisy-distill` del repositorio GitHub Allliance/noisy-distill, con GRPO, 64 prompts por 16 respuestas por paso, un update de optimizador por paso y learning rate 1e-6 sobre 2 GPUs con FSDP (world size 2).

Su relevancia es de investigacion: documenta de forma reproducible el efecto de etiquetas ruidosas frente a etiquetas corregidas en RLVR para text-to-SQL, con historial de validacion, checkpoints intermedios y manifiestos SHA-256. El tamano del repositorio es de 349,4 GB, coherente con el almacenamiento de estado completo de entrenamiento de dos ejecuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-4B, revision `1cfa9a7`) |
| Parametros totales | 4B (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo contiene estado FSDP en precision de entrenamiento, no pesos cuantizados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible: el autor indica que no se ha elegido licencia para estos checkpoints; el modelo base es Apache-2.0 y BIRD es CC BY-SA 4.0 |
| Formato de pesos | Estado FSDP fragmentado (`global_step_N/actor/` con shards, tokenizer y config) mas `run-state-final-20261205.tar.gz` y `manifest-final-20261205.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros. Sobre el se aplica ajuste fino con GRPO (Group Relative Policy Optimization) en modalidad RLVR (reinforcement learning with verifiable rewards), con recompensa verificable basada en ejecucion SQL contra BIRD (set-match execution accuracy). El modo thinking de Qwen3 se desactiva durante el entrenamiento.

La configuracion de entrenamiento es: 64 prompts x 16 respuestas por paso, un update de optimizador por paso, learning rate 1e-6, FSDP con world size 2 (la reanudacion requiere exactamente 2 GPUs). Ambas ejecuciones se detuvieron antes del objetivo de 500 pasos. Teacher-Clean uso 1.974 preguntas de BIRD-train con etiquetas corregidas por ReViSQL y guarda los pasos 30, 230 (mejor) y 289 (ultimo). Noisy-Original uso 8.580 preguntas con etiquetas originales y guarda los pasos 20, 23, 190 (mejor) y 216 (ultimo). Cada carpeta incluye `global_step_N/` tal como lo escribe veRL y un `run-state-final-20261205.tar.gz` con historial de validacion, registro de mejor checkpoint, metricas y snapshots de rollouts. Los archivos `run-state.tar.gz` y `manifest.json` de nivel superior proceden de una primera subida y estan superseded por los `-final-20261205`.

## Capacidades

- Generacion de SQL a partir de lenguaje natural sobre esquemas de bases de datos (text-to-SQL), evaluada con set-match execution accuracy en BIRD.
- Razonamiento multi-paso para descomponer consultas complejas en SQL ejecutable.
- Ajuste por refuerzo con recompensa verificable (RLVR): la recompensa se obtiene ejecutando la consulta generada.
- Capacidad de reanudacion de entrenamiento: los checkpoints incluyen estado FSDP, optimizador, RNG y data-loader.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: desactivado explicitamente durante el entrenamiento.

## Casos de uso

- Reanudacion de entrenamiento RLVR: cargar `global_step_N/actor/` en veRL con FSDP world size 2 para continuar las ejecuciones hasta el objetivo de 500 pasos, partiendo del mejor checkpoint (paso 230 en Teacher-Clean, paso 190 en Noisy-Original).
- Investigacion sobre ruido en etiquetas: comparar directamente Teacher-Clean (etiquetas corregidas por ReViSQL) frente a Noisy-Original (etiquetas originales) para medir el impacto del ruido en la recompensa de ejecucion SQL.
- Reproducibilidad de experimentos: los manifiestos SHA-256 (`manifest-final-20261205.json`) permiten verificar integridad de cada archivo y replicar exactamente las condiciones de entrenamiento.
- Analisis de curvas de aprendizaje: el `run-state-final-20261205.tar.gz` contiene el historial de validacion y los snapshots de rollouts, util para estudiar la evolucion de la accuracy a lo largo de los pasos.
- Desarrollo de recetas de RL para text-to-SQL: reutilizar la receta `noisy-distill` (GitHub Allliance/noisy-distill, `noisy_distill/recipes/bird`) como base para nuevos experimentos con otros modelos o conjuntos de datos.
- Evaluacion comparativa de checkpoints: usar los checkpoints intermedios (pasos 20, 23, 30, 190, 216, 230, 289) para analizar el rendimiento en funcion del numero de pasos y detectar sobreajuste o degradacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (validacion sobre conjunto held-out corregido por ReViSQL, 374 preguntas sobre bases de datos de BIRD-train, set-match execution accuracy, 8 muestras a temperatura 0,6; test sobre 497 preguntas corregidas de BIRD mini-dev, mean@16):

| Ejecucion | Checkpoint | Validacion mean@8 | Test mean@16 |
|---|---|---|---|
| Teacher-Clean | paso 230 (mejor) | 0,766 | 0,759 |
| Teacher-Clean | paso 289 (ultimo) | 0,776 | no disponible |
| Noisy-Original | paso 190 (mejor) | 0,717 | 0,668 |
| Noisy-Original | paso 216 (ultimo) | 0,709 | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Reanudacion de entrenamiento: 2 GPUs con FSDP world size 2, segun indica el autor; el tipo exacto de GPU no se especifica en la informacion disponible.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el repositorio contiene estado de entrenamiento, no pesos para inferencia; para inferencia deben usarse los pesos de Alliiance/noisy-rlvr-models, `bird/`).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no disponible para estos checkpoints de entrenamiento; para los pesos de inferencia del modelo base Qwen3-4B, no se proporciona informacion en esta ficha.
- Opciones de despliegue: veRL para reanudar entrenamiento; para inferencia, no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento text-to-SQL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alliiance/bird-rlvr-qwen3-4b-checkpoints (Teacher-Clean, paso 230) | 4B | no disponible | 0,766 validacion mean@8; 0,759 test mean@16 | no disponible (checkpoints sin licencia elegida; base Apache-2.0) | Hugging Face, 0 descargas, 1 like |
| Alliiance/bird-rlvr-qwen3-4b-checkpoints (Noisy-Original, paso 190) | 4B | no disponible | 0,717 validacion mean@8; 0,668 test mean@16 | no disponible | Hugging Face |
| Alliiance/noisy-rlvr-models (`bird/`) | 4B | no disponible | pesos listos para cargar de los mismos modelos | no disponible | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | 4B | no disponible en esta ficha | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de text-to-SQL en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints no incluyen licencia elegida por el autor; antes de cualquier uso hay que verificar los terminos. El modelo base Qwen3 es Apache-2.0 y BIRD es CC BY-SA 4.0, con obligaciones de atribucion y share-alike para el dataset.
- Estan pensados para reanudar entrenamiento, no para inferencia directa: requieren veRL y exactamente 2 GPUs con FSDP world size 2.
- Ambas ejecuciones se detuvieron antes del objetivo de 500 pasos, por lo que no representan entrenamientos completos.
- El rendimiento en Noisy-Original es sustancialmente inferior al de Teacher-Clean (0,668 frente a 0,759 en test mean@16), lo que refleja el impacto de las etiquetas ruidosas.
- Los archivos `run-state.tar.gz` y `manifest.json` de nivel superior estan superseded por los `-final-20261205`; usar los segundos para evitar estados obsoletos.
- El modo thinking de Qwen3 esta desactivado en el entrenamiento; el comportamiento con thinking activado no esta documentado.
- Riesgo de alucinacion en SQL generado: la evaluacion se basa en ejecucion contra BIRD, pero no se documentan tasas de error sintactico ni comportamiento fuera de dominio.
- Sesgos conocidos, limitaciones de contexto e idiomas: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Alliiance/bird-rlvr-qwen3-4b-checkpoints
- Pesos listos para cargar: https://huggingface.co/Alliiance/noisy-rlvr-models
- Repositorio de la receta de entrenamiento: GitHub `Allliance/noisy-distill` (ruta `noisy_distill/recipes/bird`)
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revision `1cfa9a7`)
- Benchmark BIRD: no se proporciona URL en la informacion disponible
- Paper de ReViSQL: no se proporciona URL en la informacion disponible
