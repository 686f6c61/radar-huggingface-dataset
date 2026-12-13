# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s43-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s43-50k` es una política robótica de una sola tarea derivada de GR00T N1.7, el modelo fundacional de visión-lenguaje-acción (VLA) de NVIDIA. Lo publica el usuario `learner1119` en Hugging Face y está especializado en una tarea concreta de manipulación: colocar con el brazo y la mano derechos una saggar cuadrada sobre la bandeja derecha.

La relevancia de esta ficha es acotada: no se trata de un modelo de propósito general, sino de un *fine-tune* de una política base de 3 mil millones de parámetros entrenado durante 50 000 pasos sobre una única tarea, con un conjunto de datos sintético generado en MuJoCo y un pequeño conjunto de episodios reales. El repositorio ocupa 12,6 GB y contiene pesos en formato safetensors. No se han publicado datos de licencia, idiomas, benchmarks ni pipeline en la información disponible.

Se trata, por tanto, de un artefacto de investigación reproducible más que de un modelo listo para producción: el nombre codifica toda la configuración del experimento (variante de datos POSCO v6, banda gaussiana sigma 0,15 rad, horizonte de acción 30, semilla 43, 50 000 pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) derivada de GR00T N1.7; VLM congelado durante el fine-tune |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de acciones | joint27 (7 articulaciones del brazo + 20 de la mano), objetivos articulares absolutos |
| Horizonte de accion | 30 pasos |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 de NVIDIA (3B parámetros), un modelo fundacional de visión-lenguaje-acción que combina un backbone VLM con un cabezal de generación de acciones. En este fine-tune el VLM se mantiene congelado y solo se adapta la parte correspondiente a la política de acción, con un horizonte de predicción de 30 pasos y objetivos articulares absolutos en un espacio de 27 dimensiones (joint27: 7 del brazo de trabajo y 20 de la mano).

El entrenamiento se realizó sobre el conjunto de datos POSCO v6, compuesto por episodios sintéticos generados en MuJoCo (MP_MuJoCo_GRP v6) en los que las trayectorias planificadas se perturban con una banda gaussiana de desviación 0,15 rad y escala de longitud 1,0 s, aplicada tanto en banda lejana como cerca del agarre, con la etiqueta igual al comando ejecutado. Se añaden los episodios cuadrados de los layouts de entrenamiento compartidos y se reservan 10 layouts reales por tarea. Las cámaras de entrada son la de la cabeza y la de la muñeca de trabajo (render de MuJoCo). La configuración usa `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`, learning rate 1e-4, batch 32, semilla 43 y 50 000 pasos con checkpoint cada 10 000. El entrenamiento se ejecutó en una única NVIDIA B200.

## Capacidades

- Ejecución de una única tarea de manipulación: colocar la saggar cuadrada con el brazo y la mano derechos sobre la bandeja derecha.
- Control de brazo de 7 articulaciones y mano de 20 articulaciones mediante objetivos articulares absolutos.
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Procesamiento de observaciones visuales multimodales (cámara de cabeza y cámara de muñeca).
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo; es una política de control motor.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la percepción visual necesaria para la tarea.

## Casos de uso

- Investigación en imitación robótica: sirve como referencia reproducible de un fine-tune de GR00T N1.7 sobre una tarea concreta, útil para estudiar el efecto de la augmentación de trayectorias con banda gaussiana.
- Evaluación de robustez ante variaciones de layout: al entrenarse con layouts v6 y reservar 10 layouts reales por tarea, permite medir la generalización a disposiciones no vistas en el conjunto de entrenamiento.
- Benchmarking de políticas VLA de una sola tarea: puede compararse con otras variantes del mismo autor (TP, MP, GRP) para aislar el impacto del esquema de datos.
- Simulación a realidad en manipulación de precisión: la tarea de colocar una saggar cuadrada sobre una bandeja exige control fino de la mano de 20 articulaciones, lo que lo hace útil para estudiar transferencia sim-a-real en agarre.
- Docencia y divulgación: el nombre del modelo y la configuración documentada permiten reproducir el experimento paso a paso en un entorno MuJoCo.
- Punto de partida para fine-tunes posteriores: al ser un checkpoint de GR00T N1.7 con VLM congelado, puede reutilizarse como inicialización para tareas de colocación similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia, el modelo base GR00T N1.7-3B requiere típicamente entre 8 y 16 GB en precisión reducida, pero este dato no está confirmado para este checkpoint.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por tamaño del modelo base (3B) cabría esperar GPUs de consumo como RTX 4090, pero no se confirma en la información.
- Opciones de despliegue: no disponible; el repositorio solo incluye pesos safetensors y configuración de entrenamiento, sin instrucciones de servicio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s43-50k | 3B (base) | no disponible | Colocación de saggar cuadrada (una tarea) | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política VLA generalista | no disponible en la información | Hugging Face (NVIDIA) |
| Otras variantes del mismo autor (TP, MP, GRP) | 3B (base) | no disponible | Misma tarea con distintos esquemas de datos | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas de colocar la saggar cuadrada en la bandeja derecha.
- Entrenado principalmente con datos sintéticos de MuJoCo; el gap sim-a-real puede ser significativo pese a incluir episodios reales.
- El VLM está congelado, por lo que no se adapta la comprensión visual ni lingüística al dominio real.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor y a la licencia del modelo base de NVIDIA.
- Sin información sobre sesgos, alucinación o limitaciones de idioma; al ser una política motora, estos riesgos se traducen en fallos de ejecución física.
- No se documentan instrucciones de despliegue ni métricas de éxito, lo que dificulta su uso en producción.
- El nombre del repositorio codifica hiperparámetros (semilla 43, 50k pasos, sigma 0,15) que deben respetarse para reproducir resultados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-s43-50k
- Modelo base GR00T N1.7: https://huggingface.co/nvidia/GR00T-N1.7-3B (referenciado en la model card; no verificado en la búsqueda)
