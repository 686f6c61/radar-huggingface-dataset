# iamseungpil/rlbt-w200-ckpt

## Resumen

`rlbt-w200-ckpt` es un repositorio de checkpoints de investigación publicado por el usuario `iamseungpil` en Hugging Face, no un modelo final listo para producción. Contiene los estados intermedios y finales de una comparativa de métodos de aprendizaje por refuerzo denominada RLBT («The Blindfolded Teacher»), aplicada sobre el modelo base Qwen3-4B-Instruct-2507 con el dataset DAPO de 17.000 problemas matemáticos, batch de 32 x 8 y 200 pasos de entrenamiento con semilla 3.

El repositorio agrupa siete variantes de entrenamiento (RLBT v1, RLBT v2, y los controles GRPO, RLSD, RLRT, SDPO y OPSD), cada una con su estado completo de reanudación (modelo, optimizador y `data.pt`, unos 50 GB por versión), pesos en fp32 por paso (unos 18 GB) y modelos fusionados listos para evaluación (unos 8 GB). El tamaño total del repositorio es de 1704,5 GB.

Su relevancia es exclusivamente de investigación: permite reproducir y auditar una comparativa experimental de métodos de RL sobre un modelo de 4.000 millones de parámetros en tareas de matemáticas, con el código asociado en el repositorio GitHub `iamseungpil/metacognition-math` (rama `cd9-remote-handoff-1021`). No hay model card con licencia, idiomas ni pipeline declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en el repo) |
| Tipos de cuantizacion | no disponible (el repo publica fp32 y modelos fusionados; no se declaran GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (etiqueta del repo); fp32 en `raw_fp32/`, estado completo en `resume/` y modelos fusionados en el nivel superior |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. Sobre él se aplican métodos de aprendizaje por refuerzo con el dataset DAPO (17.000 problemas extraídos de forma uniforme), batch de 32 x 8, 200 pasos y semilla 3. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovación destacable es la comparativa de métodos de RL con un «profesor» parcialmente ciego (RLBT): en `RLBT_v1_cont_coef1to025` el peso del profesor es 1 en los pasos 1-10 y 0,25 hasta el final, entrenando solo la continuación tras un primer intento fijo; en `RLBT_v2_mix_decay30_to_grpo` el peso decae linealmente de 1 a 0 en 30 pasos y, desde el paso 31, todas las filas pasan a GRPO completo. Se incluyen controles GRPO, RLSD (peso 0,5 a 0 en 50 pasos), RLRT (0,5 a 0 en 30 pasos), SDPO y OPSD con tasa de aprendizaje pública de 1e-5. Todos los resultados proceden de una única semilla.

## Capacidades

- Generación de texto y razonamiento matemático, heredados de Qwen3-4B-Instruct-2507 y ajustados con RL sobre problemas matemáticos del dataset DAPO.
- Razonamiento multi-paso en la resolución de problemas matemáticos, objeto del entrenamiento.
- Tool calling / function calling: no disponible en la información del repositorio.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio en la información disponible.

## Casos de uso

- Reproducción de experimentos de RL: usar los directorios `resume/<VERSION>/global_step_N/` para continuar un entrenamiento desde el paso más alto disponible, con modelo, optimizador y `data.pt` incluidos.
- Auditoría de métodos de RL: comparar los modelos fusionados de nivel superior (`<NAME>_stepN/`) de RLBT v1, RLBT v2 y los controles GRPO, RLSD, RLRT, SDPO y OPSD sobre el mismo conjunto de evaluación.
- Evaluación de checkpoints intermedios: cargar los pesos fp32 de `raw_fp32/<VERSION>/step_NNN/` para estudiar la evolución del rendimiento paso a paso.
- Investigación sobre destilación con profesor parcial: analizar el efecto del decaimiento del peso del profesor (1 a 0,25 o 1 a 0 en 30 pasos) frente a GRPO completo.
- Estudio de metacognición en matemáticas: el código asociado (`iamseungpil/metacognition-math`, rama `cd9-remote-handoff-1021`, punto de entrada `docs/INTENT.md`) documenta el objetivo y el trabajo pendiente.
- Replicación de entornos: los ficheros en `env/` (listas de paquetes pip de `verl09` para entrenamiento y `simplerl` para evaluación) permiten reconstruir el entorno de ejecución.
- Benchmarking de modelos de 4B en matemáticas: los modelos fusionados de unos 8 GB son aptos para evaluación en una GPU consumer con suficiente VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `docs/INTENT.md` y `docs/LEARNING.md` del repositorio de código para los resultados obtenidos y el trabajo pendiente, y advierte de que todas las cifras proceden de una única semilla (seed 3).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8 GB para los modelos fusionados en fp32 (tamaño declarado de unos 8 GB por modelo); no se declaran cuantizaciones alternativas.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, un modelo de 4B en fp32 requiere al menos 8 GB de VRAM, lo que encaja en GPUs consumer de gama alta (por ejemplo, RTX 4090 con 24 GB) y en GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más de VRAM para los modelos fusionados; los estados de reanudación (unos 50 GB) y los pesos fp32 por paso (unos 18 GB) requieren almacenamiento y, para entrenamiento, más VRAM no especificada.
- Opciones de despliegue: no se declaran en el repositorio; al ser pesos safetensors de un transformer estándar, son compatibles con frameworks de inferencia habituales, aunque no hay configuración publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rlbt-w200-ckpt | 4B (base Qwen3-4B-Instruct-2507) | no disponible | no disponible (resultados en docs del repo de código) | no disponible | Hugging Face (repo de checkpoints, 1704,5 GB) |
| Qwen3-4B-Instruct-2507 | 4B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Controles GRPO / RLSD / RLRT / SDPO / OPSD | 4B | no disponible | no disponible | no disponible | Incluidos en el mismo repo |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría; la comparativa interna del repositorio es entre métodos de RL sobre el mismo modelo base.

## Limitaciones y advertencias

- Es un repositorio de checkpoints de investigación, no un modelo empaquetado para producción: no hay pipeline, licencia ni idiomas declarados.
- Todos los resultados proceden de una única semilla (seed 3), por lo que no hay estimación de varianza entre ejecuciones.
- Algunas carpetas tempranas de `raw_fp32/RLBT_v1_cont_coef1to025/step_NNN` contienen solo un fichero marcador; en esos pasos hay que usar los modelos fusionados de nivel superior `W_rlbt_s3_stepN/`.
- Varias versiones están incompletas en la fecha de actualización (12-15): RLBT v2 en el paso 20, GRPO en el 190, RLRT en el 170, SDPO en el 130 y OPSD en el 120; solo RLBT v1 y RLSD alcanzan el paso 200.
- El tamaño del repositorio (1704,5 GB) exige almacenamiento considerable y descargas selectivas por carpeta.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- Restricciones de licencia para uso comercial: no disponible; al no declararse licencia, debe consultarse la del modelo base Qwen3-4B-Instruct-2507 antes de cualquier uso.

## Enlaces

- Hugging Face: https://huggingface.co/iamseungpil/rlbt-w200-ckpt
- Repositorio de código: GitHub `iamseungpil/metacognition-math`, rama `cd9-remote-handoff-1021` (punto de entrada: `docs/INTENT.md`; resultados y trabajo pendiente en `docs/INTENT.md` y `docs/LEARNING.md`)
