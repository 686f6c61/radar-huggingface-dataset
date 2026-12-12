# learner1119/gr00t-n1.7-posco-r2s-tp-isaacdr-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-tp-isaacdr-round-joint27-50k` es una política de robótica de una sola tarea derivada de GR00T N1.7 (NVIDIA), publicada por el usuario `learner1119`. El modelo aprende a colocar un cuenco cuadrado (saggar) sobre la bandeja derecha usando exclusivamente el brazo y la mano derechos. Se trata de un ajuste fino del checkpoint base `nvidia/GR00T-N1.7-3B` sobre datos de teleoperación real y episodios sintéticos generados en Isaac.

El interés de esta ficha es doble: por un lado documenta un caso concreto de adaptación de un modelo fundacional de robótica (visión-lenguaje-acción) a una tarea de manipulación; por otro, ilustra el flujo real2sim (episodios reales replicados en MuJoCo) combinado con datos de dominio aleatorizado en Isaac. El repositorio ocupa 12,6 GB y contiene pesos en formato safetensors, coherente con un modelo de aproximadamente 3 000 millones de parámetros.

No hay información pública sobre licencia, idiomas ni pipeline en la ficha de Hugging Face, por lo que varios campos de especificación quedan como "no disponible". El modelo está pensado para evaluación e investigación en control robótico, no como servicio de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo visión-lenguaje-acción basado en VLM con cabecera de difusión de acciones; detalles internos no disponibles) |
| Parametros totales | aproximadamente 3 000 millones (según el checkpoint base `nvidia/GR00T-N1.7-3B`; no confirmado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de acción | 30 pasos |
| Espacio de estado/acción | eef29: pose del sitio de la palma (lpalm/rpalm) en `arm_base_link` como xyz + dos primeras filas de R (9 dimensiones, cinemática directa del modelo `rim_v6 ffw_sh5`) + 20 articulaciones de la mano activa |
| Cámaras de entrada | cabeza + muñeca activa (render MuJoCo) |
| Entrenamiento | 50 000 pasos, lr 1e-4, batch 32, VLM congelado, semilla 42, una NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, un modelo fundacional de robótica de NVIDIA que combina un backbone de visión-lenguaje con una cabecera generativa de acciones. En este ajuste fino el VLM permanece congelado y solo se entrena la parte de política de acción, lo que reduce el coste computacional y preserva las representaciones visuales y lingüísticas del modelo base. La configuración utilizada es `gr00t_ffw_sh5_posco_task_round_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos de entrenamiento combinan dos fuentes: episodios de teleoperación real del 9 de diciembre de 2026, replicados en el modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_mujoco`), y episodios con dominio aleatorizado generados en Isaac a partir de los layouts de entrenamiento compartidos (`meta/episodes.jsonl real_episode`). Se reservan 10 layouts reales por tarea como conjunto de validación. El entrenamiento se ejecutó durante 50 000 pasos con checkpoints cada 10 000, en una única GPU NVIDIA B200. En inferencia, las acciones se expresan como pose de efector final y articulaciones de la mano, y los objetivos articulares se recuperan mediante cinemática inversa del modelo `rim_v6`.

## Capacidades

- Manipulación robótica de una sola tarea: colocar un cuenco cuadrado (saggar) en la bandeja derecha con el brazo y la mano derechos.
- Control de efector final en espacio cartesiano (xyz + orientación parcial) más 20 articulaciones de mano.
- Percepción multimodal con dos cámaras: vista de cabeza y vista de muñeca activa.
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Generalización limitada a variaciones de layout incluidas en el conjunto de entrenamiento (10 layouts reales reservados para validación).
- No se documentan capacidades de tool calling, razonamiento multi-paso, diálogo multilingüe ni otras tareas distintas de la manipulación descrita.

## Casos de uso

- Investigación en manipulación con real2sim: el modelo sirve para estudiar la transferencia de políticas entrenadas con datos sintéticos (Isaac) y replicados (MuJoCo) a un entorno real, comparando el rendimiento en los 10 layouts reservados.
- Evaluación de modelos fundacionales de robótica: permite medir cuánto se adapta GR00T N1.7 a una tarea concreta con un ajuste fino de 50 000 pasos y VLM congelado, como referencia para otras tareas.
- Automatización de una celda de pick-and-place: en un entorno controlado con el mismo montaje (cuenco cuadrado, bandeja derecha, cámara de cabeza y de muñeca), la política puede ejecutar la colocación de forma autónoma.
- Generación de datos de imitación: las trayectorias predichas pueden usarse como referencia para comparar con teleoperación humana o para aumentar un dataset de entrenamiento.
- Estudio de representaciones de acción: el espacio eef29 (pose de palma + articulaciones de mano) permite analizar cómo se descompone el control de brazo y mano en una política de horizonte 30.
- Reproducción de experimentos: al fijar semilla 42, configuración y checkpoints cada 10 000 pasos, el modelo facilita la replicación de resultados en laboratorios con hardware similar (B200 o GPUs de capacidad comparable).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del repositorio (12,6 GB) y el checkpoint base de aproximadamente 3 000 millones de parámetros, se puede inferir un rango orientativo de 8-16 GB en precisión reducida, aunque no está confirmado.
- GPU de entrenamiento utilizada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponibles; se requiere una GPU con soporte para el stack de GR00T N1.7 (no especificado).
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: no documentadas; el modelo está pensado para el entorno de inferencia de GR00T, con cinemática inversa `rim_v6` para convertir acciones a objetivos articulares.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-tp-isaacdr-round-joint27-50k | ~3 000 M (base) | no disponible | Colocación de saggar cuadrado con brazo derecho | no disponible | Hugging Face |
| nvidia/GR00T-N1.7-3B | ~3 000 M | no disponible | Modelo fundacional visión-lenguaje-acción | no disponible en esta ficha | Hugging Face |
| Otras políticas de una tarea derivadas de GR00T N1.7 | no disponible | no disponible | Manipulación específica | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, brazos, bandejas ni configuraciones de cámara distintas de las entrenadas.
- Solo se ha entrenado con el brazo y la mano derechos; no se documenta comportamiento con el brazo izquierdo.
- Dependencia fuerte del montaje físico: cámaras de cabeza y muñeca, modelo cinemático `rim_v6 ffw_sh5` y conversión por IK en inferencia.
- Sesgos y alucinaciones: no se documentan sesgos específicos, pero al ser una política entrenada con datos limitados (teleoperación de un día y episodios sintéticos) puede fallar fuera de la distribución de layouts.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene verificar la licencia del checkpoint base de NVIDIA antes de cualquier despliegue en producción.
- Idiomas: no aplica como modelo de lenguaje conversacional; la información lingüística no está disponible.
- Riesgo en producción: sin benchmarks publicados ni métricas de éxito en los layouts reservados, no hay evidencia cuantitativa de robustez.
- El tamaño del repositorio (12,6 GB) y la ausencia de cuantizaciones documentadas limitan el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-tp-isaacdr-round-joint27-50k
- Checkpoint base: https://huggingface.co/nvidia/GR00T-N1.7-3B
