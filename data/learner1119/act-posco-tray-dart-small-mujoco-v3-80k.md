# learner1119/act-posco-tray-dart-small-mujoco-v3-80k

## Resumen

`act-posco-tray-dart-small-mujoco-v3-80k` es un checkpoint de política de imitación basada en ACT (Action Chunking Transformer), entrenado con la implementación `lerobot` 0.4.4 (`ACTPolicy` con tamaños por defecto y backbone ResNet-18). Lo publica el usuario `learner1119` y resuelve una tarea de manipulación robótica bimanual muy concreta: colocar un saggar cuadrado en la bandeja derecha con la mano derecha y un cilindro gris en la bandeja izquierda con la mano izquierda, sobre el entorno de simulación POSCO tray (tareas FFW SH5).

El modelo no es un LLM ni un modelo de lenguaje: es una política visomotora que mapea tres cámaras (cabeza y dos muñecas), un vector de 57 articulaciones y una señal de tarea codificada como +1/-1 en una dimensión concreta del estado, a objetivos absolutos de las 57 articulaciones a 10 Hz. La variante "DART small" introduce perturbaciones frecuentes y pequeñas fuera de la trayectoria durante el entrenamiento, lo que busca hacer la política más robusta a desviaciones y a saltos entre chunks de acción.

Es relevante como ejemplo reproducible de entrenamiento ACT con *action chunking* (chunk de 30) sobre datos simulados de MuJoCo, con checkpoints cada 10.000 pasos y partición de validación explícita. Su utilidad práctica está acotada al entorno y al dataset concretos; no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18, `lerobot` 0.4.4 `ACTPolicy` con tamaños por defecto |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; chunk de acción de 30 pasos, salida a 10 Hz |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no aplica; el modelo no procesa lenguaje (la tarea se codifica como +1/-1 en el estado) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (diccionario `torch.save` con `model`, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política es un ACT estándar: un transformer que predice un chunk de 30 acciones futuras a partir de observaciones visuales y propioceptivas, con ResNet-18 como extractor de características de las tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336. La entrada de estado son las 57 articulaciones; la tarea se indica mediante un valor +1 (saggar cuadrado, mano derecha) o -1 (cilindro, mano izquierda) en la dimensión normalizada del índice 55 (`head_joint2`), que no se mueve en los datos. La salida son objetivos absolutos de las 57 articulaciones a 10 Hz.

El entrenamiento usa el dataset `learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco` (revisión `v2.1`/main, 100 episodios a 10 fps), con AdamW a 5e-5, batch 32, semilla 42 y 80.000 pasos en una única NVIDIA B200 mediante `posco_act_train.py`. Se guarda un checkpoint cada 10.000 pasos. La variante DART C introduce empujes pequeños y frecuentes fuera de la trayectoria, simulando el salto al iniciar un nuevo chunk de acción; esto actúa como aumento de datos orientado a robustez. La validación se hace sobre 4 episodios de saggar y 4 de cilindro retenidos, con `val_mse.json` como error de acción en unidades normalizadas. No se documenta RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Generación de acciones de manipulación bimanual: coloca el saggar cuadrado en la bandeja derecha y el cilindro gris en la bandeja izquierda.
- Predicción de chunks de 30 acciones consecutivas, lo que reduce la frecuencia de replanificación.
- Fusión de tres vistas de cámara (cabeza y dos muñecas) con estado propioceptivo de 57 articulaciones.
- Control a 10 Hz con objetivos absolutos de articulación.
- Robustez parcial a perturbaciones y desviaciones de trayectoria gracias al entrenamiento con DART small.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No procesa lenguaje natural: la selección de tarea se hace por señal numérica en el estado.

## Casos de uso

- Reproducción de experimentos ACT: sirve como referencia para comparar configuraciones de *action chunking* (chunk 30) y aumentación DART en tareas de bandeja simuladas.
- Evaluación de robustez en simulación: permite medir cómo responde una política ACT ante empujes pequeños, útil para estudiar la estabilidad entre chunks de acción.
- Base para *fine-tuning* en tareas de pick-and-place bimanual: el checkpoint puede reentrenarse con nuevos episodios del mismo entorno POSCO tray.
- Docencia e investigación en imitación: ejemplo completo de pipeline de entrenamiento (dataset, script, checkpoints, validación) con tamaños y semilla documentados.
- Pruebas de integración con `lerobot`: valida el flujo de carga de `ACTPolicy` y el formato `model.pt` con `stats` y `chunk` en un caso real.
- Benchmark interno de simulación: comparar el error de acción normalizado frente a otras variantes DART o configuraciones de chunk en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona `val_mse.json` (error de acción en unidades normalizadas sobre 4 episodios de saggar y 4 de cilindro retenidos) y checkpoints cada 10.000 pasos, pero no se proporcionan los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,8 GB e incluye pesos de un ACT con ResNet-18 y varios checkpoints. La inferencia de un único checkpoint es ligera y probablemente cabe en GPUs de consumo, pero no se publican medidas.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado; por el tamaño del modelo (ACT con ResNet-18) es plausible en GPUs de gama media, pero no hay datos publicados.
- Opciones de despliegue: carga mediante `posco_act_common.make_act_policy` / `make_dp_policy` y `lerobot` 0.4.4; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|
| act-posco-tray-dart-small-mujoco-v3-80k | ACT + ResNet-18, chunk 30 | 3 cámaras + 57 articulaciones, salida a 10 Hz | no disponible | Hugging Face, repo de 0,8 GB |
| Otras variantes DART del mismo autor (p. ej. DART C/D) | ACT, misma base | chunk y dataset similares | no disponible | no confirmado en la información disponible |
| Políticas ACT genéricas de `lerobot` | ACT por defecto | configurables | licencia de `lerobot` | repositorio público de `lerobot` |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse solo con 100 episodios simulados de una tarea concreta, la política puede sobreajustarse a las condiciones de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones erróneas fuera de distribución (nuevas posiciones de objetos, iluminación o cámaras distintas).
- Limitaciones de contexto o idioma: no procesa lenguaje; la tarea se selecciona con una señal +1/-1 en la dimensión 55 del estado, lo que limita la generalización a otras instrucciones.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Caveats para producción: entrenado en simulación (MuJoCo) y evaluado solo en 8 episodios retenidos; no hay evidencia de transferencia a robot real ni métricas de éxito publicadas.
- Dependencia de la implementación: requiere `lerobot` 0.4.4 y las utilidades `posco_act_common` para reconstruir la política; el formato `model.pt` no es un `safetensors` estándar.
- El checkpoint incluye varios pasos de entrenamiento; es necesario seleccionar uno y aplicar las estadísticas de normalización (`stats`) correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-tray-dart-small-mujoco-v3-80k
- Dataset: `learner1119/posco_square_cylinder_tray_mp_dart_small_mujoco` (revisión `v2.1`/main), referenciado en la model card; URL no disponible en la información proporcionada.
- Script de entrenamiento `posco_act_train.py` y utilidades `posco_act_common`: mencionados en la model card; URL no disponible.
- `lerobot` 0.4.4: repositorio de referencia mencionado; URL no disponible en la información proporcionada.
