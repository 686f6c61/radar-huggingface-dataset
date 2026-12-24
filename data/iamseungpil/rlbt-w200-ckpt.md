# iamseungpil/rlbt-w200-ckpt

## Resumen

`rlbt-w200-ckpt` es un repositorio de checkpoints de investigación publicado por el usuario `iamseungpil` en Hugging Face, no un modelo listo para uso general. Contiene los estados de entrenamiento y los pesos fusionados de una comparativa de métodos de aprendizaje por refuerzo aplicados sobre el modelo base Qwen3-4B-Instruct-2507, denominada RLBT («The Blindfolded Teacher»).

El experimento entrena con DAPO sobre 17.000 problemas de matemáticas muestreados de forma uniforme, con un tamaño de batch de 32 x 8 y hasta 200 pasos, y compara varias variantes: RLBT en dos versiones, GRPO como control, y los controles RLSD, RLRT, SDPO y OPSD. Todos los resultados proceden de una sola semilla (seed 3).

Su relevancia es exclusivamente de investigación: sirve para reproducir y analizar la comparativa de métodos de RL para razonamiento matemático. El repositorio ocupa 2,22 TB, está organizado por versiones y pasos, e incluye entornos de pip, ficheros de linaje de los lanzamientos y pesos en fp32 y en formato fusionado para evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base Qwen3-4B-Instruct-2507; arquitectura interna no detallada) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (menciona `rope_theta: 5000000` en `config.json`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (los derivados de Qwen3 cubren tipicamente varios idiomas, pero no se declara) |
| Licencia | No disponible |
| Formato de pesos | safetensors (fp32 y fusionados; estados completos de entrenamiento con `data.pt`) |

Nota: el repositorio contiene multiples versiones (`RLBT_v1_cont_coef1to025`, `RLBT_v2_mix_decay30_to_grpo`, `GRPO`, `RLSD`, `RLRT`, `SDPO`, `OPSD`), cada una con checkpoints por paso en `resume/<VERSION>/global_step_N/`, `raw_fp32/<VERSION>/step_NNN/` y modelos fusionados `W_rlbt_s3_stepN/`.

## Arquitectura y entrenamiento

La arquitectura base es la de Qwen3-4B-Instruct-2507, un transformer de 4.000 millones de parametros. El repositorio documenta el procedimiento de ajuste por refuerzo, no la arquitectura interna del modelo base: se parte de este modelo y se aplica DAPO con 17.000 problemas matemáticos muestreados uniformemente, batch de 32 x 8, hasta 200 pasos, semilla 3.

Las variantes difieren en cómo se pondera la señal del «profesor» (teacher) a lo largo del entrenamiento. `RLBT_v1_cont_coef1to025` pondera el profesor con 1 en los pasos 1-10 y con 0,25 después, y solo entrena la continuación tras un primer intento fijo. `RLBT_v2_mix_decay30_to_grpo` decae el peso 1 -> 0 linealmente en 30 pasos y reparte las peticiones entre continuación con profesor y GRPO completo, pasando a GRPO puro desde el paso 31. Los controles incluyen GRPO, RLSD (0,5 -> 0 en 50 pasos), RLRT (0,5 -> 0 en 30 pasos), SDPO y OPSD (ambos con learning rate 1e-5). La variante planificada RLBT v3 (no iniciada) haría 20 pasos de RLBT v1 seguidos de GRPO completo.

Innovaciones técnicas destacables: el propio esquema RLBT de ponderación del profesor, la comparación controlada contra cinco métodos alternativos y la publicación completa del estado de entrenamiento (modelo, optimizador y `data.pt`) para permitir la reanudación de cada ejecución.

## Capacidades

- Generación de texto y resolución de problemas matemáticos (tarea objetivo del entrenamiento con DAPO sobre 17.000 problemas).
- Razonamiento matemático multi-paso, evaluable mediante los modelos fusionados `W_rlbt_s3_stepN/`.
- Reproducción y continuación de ejecuciones de RL: los checkpoints de `resume/<VERSION>/global_step_N/` incluyen modelo, optimizador y `data.pt`.
- Evaluación de distintas variantes de RL (RLBT v1 y v2, GRPO, RLSD, RLRT, SDPO, OPSD) bajo el mismo modelo base y la misma semilla.
- Soporte de tool calling, agentes, visión, audio y multilingüismo: no disponible en la información proporcionada (no se documenta para estos checkpoints específicos).

## Casos de uso

- Reproducción de la comparativa «The Blindfolded Teacher»: cargar los modelos fusionados `W_rlbt_s3_stepN/` de cada versión y evaluarlos con el entorno `simplerl` documentado en `env/` para verificar las curvas de aprendizaje paso a paso.
- Reanudación de ejecuciones de RL: usar `resume/<VERSION>/global_step_N/` con el mayor N disponible para continuar un entrenamiento desde el estado completo (modelo, optimizador y datos), evitando repetir los pasos ya consumidos.
- Análisis del efecto de la ponderación del profesor: comparar `RLBT_v1_cont_coef1to025`, `RLBT_v2_mix_decay30_to_grpo` y el control `GRPO` sobre los mismos 17.000 problemas para estudiar cómo el decaimiento del peso del profesor afecta al rendimiento matemático.
- Estudio de métodos alternativos de RL: evaluar los controles RLSD, RLRT, SDPO y OPSD con learning rate 1e-5 frente a GRPO puro, con la misma semilla y el mismo presupuesto de pasos.
- Investigación sobre razonamiento matemático con un modelo de 4B: partir de `Qwen3-4B-Instruct-2507` ajustado con DAPO para estudiar si el ajuste mejora la resolución de problemas aritméticos y algebraicos en modelos pequeños.
- Replicación con nueva semilla: el propio autor advierte que todos los números son de una sola semilla, por lo que este repositorio sirve como base para lanzar repeticiones con otras semillas y medir la varianza.
- Auditoría de infraestructura de entrenamiento: los ficheros `env/` (listas de paquetes de `verl09` y `simplerl`) y `resume/<VERSION>/lineage/` (launchers, `RUN_ENV.txt`, `FIRST_REF_PFX.json`) permiten reconstruir el entorno exacto de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a `docs/INTENT.md` y `docs/LEARNING.md` del repositorio `iamseungpil/metacognition-math` (rama `cd9-remote-handoff-1021`) para los resultados y el trabajo pendiente, y advierte de que todas las cifras proceden de una única semilla.

## Requisitos de hardware

- El modelo base tiene 4.000 millones de parametros: los pesos fusionados a 16 bits ocupan aproximadamente 8 GB, lo que encaja en GPU de consumo con 12-24 GB de VRAM (por ejemplo, RTX 4090 o RTX 3090) en inferencia y en evaluación.
- Los pesos en `raw_fp32/<VERSION>/step_NNN/` ocupan aproximadamente 18 GB cada uno, por lo que requieren al menos 24 GB de VRAM solo para cargarlos en fp32, o más si se realiza entrenamiento.
- Los estados completos de entrenamiento `resume/<VERSION>/global_step_N/` ocupan aproximadamente 50 GB cada uno: reanudar una ejecución requiere GPUs de centro de datos (A100 80 GB o H100 80 GB) y, dado el batch de 32 x 8 y el uso de DAPO, configuraciones multi-GPU.
- El repositorio completo ocupa 2,22 TB, por lo que el almacenamiento es un requisito real para descargarlo entero; conviene descargar solo las carpetas necesarias.
- Opciones de despliegue: no se documentan motores específicos en la model card; el código asociado emplea `verl` (entrenamiento, entorno `verl09`) y `simplerl` (evaluación). Al ser pesos safetensors de un modelo Qwen3, son compatibles con frameworks estándar, pero no se confirma soporte concreto de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La comparativa natural es interna al propio repositorio, ya que todas las variantes parten de Qwen3-4B-Instruct-2507 y comparten datos, batch y semilla.

| Version | Metodo | Peso del profesor | Ultimo paso guardado | Estado |
|---|---|---|---|---|
| `RLBT_v1_cont_coef1to025` | RLBT v1 (continuacion tras primer intento fijo) | 1 (pasos 1-10) -> 0,25 | 200 | Completado |
| `RLBT_v2_mix_decay30_to_grpo` | RLBT v2 (decaimiento 1 -> 0 en 30 pasos, mezcla con GRPO) | 1 -> 0 lineal en 30 pasos | 30 | En curso |
| `GRPO` | GRPO puro (control) | No aplica | 200 | Completado |
| `RLSD` | Control RLSD | 0,5 -> 0 en 50 pasos | 200 | Completado |
| `RLRT` | Control RLRT | 0,5 -> 0 en 30 pasos | 190 | En curso |
| `SDPO` | Control SDPO, lr 1e-5 | No disponible | 180 | En curso |
| `OPSD` | Control OPSD, lr 1e-5 | No disponible | 170 | En curso |

Comparativa con modelos externos: no disponible. No se documentan resultados comparativos frente a otros modelos de 4B en la información proporcionada.

## Limitaciones y advertencias

- Todos los resultados proceden de una única semilla (seed 3): la varianza entre semillas no está caracterizada, y las diferencias entre métodos podrían no ser significativas.
- Varias ejecuciones no están completadas (`RLBT_v2` en el paso 30, `RLRT` en el 190, `SDPO` en el 180, `OPSD` en el 170): no son comparables directamente con las completadas hasta el paso 200.
- La licencia no está declarada en el repositorio ni en la model card: el uso comercial y la redistribución quedan en un limbo legal hasta que el autor la especifique.
- No se declaran idiomas soportados; el entrenamiento se centra en problemas matemáticos de DAPO, por lo que el comportamiento fuera de ese dominio no está validado.
- Algunas carpetas tempranas de `raw_fp32/RLBT_v1_cont_coef1to025/step_NNN` contienen solo un fichero marcador: hay que usar los modelos fusionados `W_rlbt_s3_stepN/` para esos pasos.
- El fichero `config.json` de los modelos de inicio debe incluir `rope_theta: 5000000` en el nivel superior; sin esa línea, el código público de entrenamiento lee mal la codificación de posición, según advierte la model card.
- No es un modelo para producción: es un artefacto de investigación con 0 descargas y 0 «likes», sin pipeline declarado, con un tamaño de repositorio de 2,22 TB y sin resultados de benchmarks publicados.
- Riesgo de alucinación y sesgos: no disponible (no se documenta ninguna evaluación de sesgos ni de fiabilidad fuera del dominio matemático).

## Enlaces

- Hugging Face: https://huggingface.co/iamseungpil/rlbt-w200-ckpt
- Repositorio de codigo: GitHub `iamseungpil/metacognition-math`, rama `cd9-remote-handoff-1021` (punto de entrada: `docs/INTENT.md`; tambien `docs/LEARNING.md` y `tasks/todo.md`)
- Modelo base: Qwen3-4B-Instruct-2507 (referenciado en la model card)
- Paper, blog y demo: no disponible
