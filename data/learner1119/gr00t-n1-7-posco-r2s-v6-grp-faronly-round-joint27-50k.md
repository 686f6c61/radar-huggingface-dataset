# learner1119/gr00t-n1.7-posco-r2s-v6-grp-faronly-round-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-faronly-round-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`). El autor, `learner1119`, lo ha afinado para una tarea industrial concreta: manipular con el brazo y la mano izquierdos un "round saggar" y depositarlo sobre una bandeja izquierda, en el contexto de una línea de producción siderúrgica de POSCO.

El modelo sigue el esquema de GR00T N1.7: un modelo visión-lenguaje-acción (VLA) con el VLM congelado durante el ajuste fino y un módulo de acción que predice objetivos articulares absolutos con un horizonte de 30 pasos. La representación de estado/acción es `joint27` (7 articulaciones del brazo activo más 20 de la mano activa), y las cámaras de entrada son la de cabeza y la de la muñeca activa renderizadas en MuJoCo.

Su relevancia es acotada pero clara para investigación en manipulación robótica: documenta un pipeline completo de sim-a-real con aumento de datos por banda gaussiana sobre la trayectoria planificada, y publica el checkpoint tras 50.000 pasos de entrenamiento en una única GPU NVIDIA B200. No es un modelo de propósito general ni un modelo de lenguaje: es un artefacto de política entrenado para una tarea y un entorno muy específicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (GR00T N1.7, base `nvidia/GR00T-N1.7-3B`): VLM congelado + módulo de acción |
| Parametros totales | No disponible (el modelo base se denomina 3B; no se detalla el desglose del checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de acción robótica; no hay capacidades de lenguaje documentadas) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Horizonte de acción | 30 pasos |
| Representación estado/acción | joint27: 7 articulaciones del brazo activo + 20 de la mano activa, objetivos articulares absolutos |
| Entradas de cámara | Cabeza + muñeca activa (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000), semilla 42 |
| Hiperparámetros | lr 1e-4, batch 32, VLM congelado |
| Hardware de entrenamiento | 1 x NVIDIA B200 |

## Arquitectura y entrenamiento

El checkpoint se construye sobre GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), un modelo visión-lenguaje-acción que combina un backbone VLM con un módulo de predicción de acciones. En este ajuste fino el VLM permanece congelado y se entrena únicamente el módulo de acción, con un horizonte de 30 pasos y una configuración específica (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` más un `modality.json` que se coloca en `meta/` del dataset). El estado y la acción se expresan como objetivos articulares absolutos sobre 27 articulaciones: 7 del brazo activo y 20 de la mano activa.

El entrenamiento se realizó durante 50.000 pasos con tasa de aprendizaje 1e-4, tamaño de lote 32 y semilla 42, guardando un checkpoint cada 10.000 pasos, todo sobre una única GPU NVIDIA B200. Los datos provienen de la variante `MP_MuJoCo_GRP v6 band-position arm`: episodios de la política de movimiento (MP) v6 ejecutados en MuJoCo con una banda gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 1 s), usando solo la banda lejana (F0 = G1 sin su banda cercana). La etiqueta corresponde al comando ejecutado (`posco_square_round_tray_mp_grp_faronly_real2sim_mujoco_v6`). Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y el saggar recogido en el marco del brazo, más los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl real_episode`). Se reservaron 10 layouts reales por tarea como conjunto de validación.

## Capacidades

- Ejecución de una única tarea de manipulación: coger el round saggar con el brazo y la mano izquierdos y colocarlo sobre la bandeja izquierda.
- Control de brazo de 7 articulaciones y mano de 20 articulaciones mediante objetivos articulares absolutos (`joint27`).
- Predicción de trayectorias de acción con horizonte de 30 pasos.
- Percepción visual desde dos cámaras: cabeza y muñeca activa (render MuJoCo).
- Generalización limitada a variaciones de trayectoria introducidas durante el entrenamiento (banda gaussiana sigma 0,15 rad, escala 1 s, banda lejana).
- No dispone de capacidades documentadas de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en manipulación sim-a-real: el checkpoint sirve como punto de partida para reproducir el pipeline de ajuste fino de GR00T N1.7 sobre datos MuJoCo con aumento por banda gaussiana, y para comparar configuraciones de datos (MP, TP, GRP) en la misma tarea.
- Evaluación de políticas de una sola tarea en entornos POSCO: permite medir la tasa de éxito de la colocación del round saggar en la bandeja izquierda sobre los 10 layouts reales reservados por tarea.
- Estudio de aumento de datos por ruido de trayectoria: al estar entrenado con banda gaussiana (sigma 0,15 rad, escala 1 s, banda lejana), es útil para analizar cómo afecta el ancho y la selección de banda a la robustez de la política.
- Integración en simuladores MuJoCo para validación previa al despliegue: el modelo consume renders de cabeza y muñeca y produce objetivos articulares absolutos, por lo que puede conectarse a un bucle de control en MuJoCo sin cambios de representación.
- Benchmark interno de checkpoints intermedios: al guardarse un checkpoint cada 10.000 pasos hasta 50.000, permite trazar curvas de rendimiento frente a pasos de entrenamiento en la tarea.
- Base para ajuste fino posterior en tareas adyacentes: el módulo de acción entrenado sobre `joint27` (brazo izquierdo de 7 articulaciones y mano de 20) puede reutilizarse como inicialización en tareas que compartan esa morfología y espacio de acción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 12,6 GB en safetensors y el modelo base se denomina `GR00T-N1.7-3B`; una estimación razonable en precisión completa ronda los 12-13 GB de pesos, pero no está confirmada en la información proporcionada.
- GPU recomendadas: no disponible. El único dato de hardware documentado es el entrenamiento en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible; no se documenta ninguna prueba en GPU consumer.
- Opciones de despliegue: no disponible. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el checkpoint es un modelo de política robótica en safetensors, no un modelo de lenguaje, por lo que esas herramientas no aplican directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (`gr00t-n1.7-posco-...-50k`) | VLA de una tarea | No disponible (base 3B) | No disponible | Colocación de round saggar con brazo izquierdo | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | VLA base | 3B (según nombre) | No disponible | Manipulación general | No disponible en la información | Hugging Face (referenciado como base) |
| Otros checkpoints derivados de GR00T N1.7 | VLA de una tarea | No disponible | No disponible | Tareas específicas | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparativa se limita a la relación con el modelo base.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas ni a otras morfologías fuera de `joint27` (brazo izquierdo de 7 articulaciones y mano de 20).
- Entrenado exclusivamente en simulación (MuJoCo) con layouts v6; no se documenta validación en hardware real más allá de los 10 layouts reales reservados por tarea.
- La generalización depende de la banda gaussiana usada en entrenamiento (sigma 0,15 rad, escala 1 s, banda lejana); variaciones fuera de ese rango no están cubiertas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Sin datos de benchmarks, tasas de éxito ni métricas de evaluación publicadas.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento, código ni capacidades multilingües.
- El tamaño de 12,6 GB y la ausencia de cuantizaciones documentadas implican requisitos de memoria no triviales para inferencia.
- Depende de la configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y del `modality.json` en `meta/` del dataset; sin ellos la integración no es directa.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-faronly-round-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
