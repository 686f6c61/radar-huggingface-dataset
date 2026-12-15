# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-round-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), ajustado por el usuario `learner1119` sobre el modelo base `nvidia/GR00T-N1.7-3B`. La tarea consiste en depositar con el brazo y la mano izquierdos el saggar redondo (una bandeja/plato refractario) sobre la bandeja izquierda, en un entorno de manipulación bimanual simulado.

El checkpoint se ha entrenado durante 50.000 pasos con el VLM congelado, horizonte de acción 30, learning rate 1e-4, batch 32 y semilla 42, sobre una GPU NVIDIA B200. Los datos provienen de la variante v6 del conjunto POSCO (MP vs GRP), con episodios ejecutados con una banda gaussiana de ruido alrededor de la trayectoria planificada (sigma 0,30 rad, longitud de escala 1,0 s), re-ejecutados en Isaac Sim PhysX y renderizados en Isaac Lab con domain randomization.

Es relevante como ejemplo de adaptación de un modelo fundacional de robótica (VLA) a una tarea industrial concreta mediante fine-tuning supervisado sobre datos simulados con aleatorización de dominio. No es un modelo de lenguaje: su espacio de observación y acción es de articulaciones (`joint27`), no de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA con backbone VLM congelado + cabeza de acción; detalles internos no disponibles) |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de política robótica; horizonte de acción 30) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un modelo visión-lenguaje-acción (VLA) de NVIDIA para control robótico, y se ajusta como política de una sola tarea. La configuración de entrenamiento indicada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con `modality.json` en `meta/` del dataset. El VLM permanece congelado y se entrena la cabeza de acción con horizonte 30.

El espacio de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos. Los datos de entrenamiento son la variante `MP_Isaac_DR_GRP v6`: episodios MP ejecutados con una banda gaussiana de ruido alrededor de la trayectoria planificada (sigma 0,30 rad, longitud de escala 1,0 s, banda lejana y banda cercana al agarre), con la etiqueta igual al comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo; los comandos se re-ejecutan en Isaac Sim PhysX (estado y poses de objetos desde ahí) y se renderizan en Isaac Lab con domain randomization. La acción es idéntica a la de los datos MuJoCo v6. Se incluyen los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea. Cámaras: cabeza y muñeca activa (render con domain randomization de Isaac).

No se han publicado detalles sobre el número total de tokens, composición del dataset ni uso de RLHF/DPO en la información disponible.

## Capacidades

- Control robótico de una sola tarea: colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Salida de objetivos articulares absolutos en espacio `joint27` (7 articulaciones de brazo + 20 de mano).
- Predicción de secuencias de acción con horizonte 30.
- Entrada multimodal basada en cámaras de cabeza y muñeca activa (render Isaac DR).
- Generalización limitada a variaciones de trayectoria cubiertas por la banda gaussiana de entrenamiento (sigma 0,30 rad).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de texto).
- No se indica modo de pensamiento, visión general ni audio.

## Casos de uso

- Automatización de una celda de manipulación industrial: el modelo puede ejecutar la colocación del saggar en la bandeja izquierda a partir de observaciones de cámara de cabeza y muñeca, sustituyendo una política específica programada a mano para esa tarea.
- Evaluación de sim-a-real en robótica: al entrenarse con domain randomization en Isaac Lab y PhysX, sirve como punto de partida para medir la brecha entre simulación y realidad antes de desplegar en hardware.
- Generación de datos de imitación aumentados: la banda gaussiana de trayectoria (sigma 0,30 rad) permite estudiar la robustez de la política frente a desviaciones respecto a la trayectoria planificada.
- Investigación en modelos fundacionales VLA: permite comparar el rendimiento de GR00T N1.7 con VLM congelado frente a otras variantes de ajuste (MP, TP, GRP) en la misma tarea.
- Prototipado rápido de políticas de una sola tarea: con 50.000 pasos y checkpoints cada 10.000, se puede seleccionar el punto de control con mejor equilibrio entre precisión y generalización.
- Benchmark interno de manipulación bimanual: la tarea izquierda (brazo + mano) con 27 articulaciones sirve para evaluar coordinación brazo-mano en entornos simulados con cámaras de muñeca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo base es de 3B parámetros; en precisión completa (fp16/bf16) requeriría del orden de 6-8 GB solo para pesos, más overhead de observaciones y búferes, pero no se ha publicado una cifra verificada.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no disponible (no se confirma ni descarta).
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo se usa dentro del stack de GR00T/Isaac).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-round-joint27-50k` | 3B (base) | Horizonte de acción 30 | no disponible | Hugging Face (0 descargas) |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | no disponible | Hugging Face (modelo base) |
| Otras variantes POSCO v6 (TP, MP, GRP) del mismo autor | 3B (base) | Horizonte de acción 30 | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación fuera de la colocación del saggar redondo.
- Entrenado principalmente en simulación (Isaac Sim PhysX / Isaac Lab) con domain randomization; el rendimiento en hardware real no está verificado en la información disponible.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base `nvidia/GR00T-N1.7-3B` y del checkpoint.
- Riesgo de sobreajuste a los layouts v6 y a la banda gaussiana de entrenamiento (sigma 0,30 rad); desviaciones mayores pueden degradar la política.
- Solo se reservan 10 layouts reales por tarea para validación, lo que limita la evidencia de generalización.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de texto; sí existe riesgo de acciones incorrectas o inseguras en el espacio articular.
- Limitaciones de contexto o idioma: no aplica (modelo de política, no de lenguaje).
- Caveat de producción: 0 descargas y 1 like en Hugging Face; el checkpoint es un artefacto de investigación, no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s030-l10-isaacphys-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Wikipedia (resultado de búsqueda sin relación con el modelo): https://www.wikipedia.org/
