# jini-yang/tc3r-jupiter-20261102

## Resumen

TrackCraft3R es un modelo de previsión de trayectorias 3D orientado a robótica de manipulación, desarrollado por el usuario jini-yang. El snapshot JUPITER 2026-11-02 recoge los checkpoints del modelo junto con una cabeza de acción (pose del gripper) y los resultados de evaluación asociados. El modelo parte de un backbone con adaptadores LoRA y añade cabezas específicas para seguimiento de pistas (track), máscaras y predicción de pose de agarre.

El problema que aborda es la planificación de agarre y colocación (pick-and-place) en escenas asimétricas y con obstáculos, un escenario donde los enfoques de imitación clásicos fallan con frecuencia. La propuesta combina una base de seguimiento de pistas 3D con una cabeza de acción que decodifica la posición del TCP (tool center point) a partir de la pista decodificada mediante ajuste de Kabsch, más un término residual.

La relevancia de este snapshot es doble: por un lado, documenta el estado de una línea de investigación activa con múltiples variantes (ATfix, TB, ATvar) y, por otro, publica resultados de evaluación en bucle abierto que muestran tasas de éxito todavía bajas (en torno al 22-24 % en el mejor caso sobre escenas asimétricas), lo que lo convierte en material útil para investigación pero no para producción. El tamaño del repositorio (124,5 GB) refleja que se distribuyen checkpoints completos de entrenador, no solo pesos de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone transformer con LoRA, cabezas de track, máscara y acción (pose del gripper); base de track-TCP con ajuste de Kabsch |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (checkpoints en formato de entrenador `.pt`) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | other (ver limitaciones) |
| Formato de pesos | `.pt` (checkpoints completos de PyTorch trainer) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone con adaptadores LoRA congelado en gran parte, al que se añaden una cabeza de seguimiento de pistas 3D, una cabeza de máscara y una cabeza de acción que predice la pose del gripper. La variante TB (track-TCP base head) calcula la posición del TCP leyendo la pista decodificada mediante un ajuste de Kabsch, con la posición desacoplada del gradiente y sumada a un término residual. El entrenamiento se organiza en fases: se parte de `v10g_fixed/13500` (receta v10_ground, slots de evento fijos 8/17, pre-grasp 5) y de `gpose_fix/13800` (con pérdida de pose de agarre y slots variables), sobre los que se entrenan las variantes ATfix, TB y ATvar con datos asimétricos y altos (proporción 1:1 por bundle) y tasas de aprendizaje específicas por cabeza (head lr 1e-4, track 1.0-2.0, grasp pose 1.5).

El conjunto de datos incluye escenas nuevas de pick-and-place asimétricas y altas con obstáculos, publicadas en el repositorio `jini-yang/tc3r-msgen-v11-obst`. También se incluyen checkpoints para LIBERO-spatial a resolución 256 sobre lienzo con padding, entrenados con profundidad DA3 escalada a un mapa de referencia derivado de demostraciones y con profundidad ground-truth. No se documenta el número total de tokens ni la composición completa del dataset. No se menciona RLHF ni DPO; el entrenamiento es de imitación supervisada sobre trayectorias.

## Capacidades

- Previsión de trayectorias 3D de objetos y del efector final en escenas de manipulación.
- Predicción de pose de agarre (posición y orientación del gripper) mediante cabeza de acción dedicada.
- Seguimiento de pistas (track) y segmentación por máscara como tareas auxiliares del backbone.
- Planificación de pick-and-place en escenas asimétricas, con objetos altos y con obstáculos.
- Evaluación en bucle abierto: genera un plan desde el frame 0 que se ejecuta en MuJoCo.
- Compatibilidad con el simulador msgen_droid mediante el servidor `tc3r_sim_server.py`.
- No se documentan capacidades de lenguaje, tool calling, agentes multi-paso ni multimodalidad texto-imagen.

## Casos de uso

- Investigación en agarre robótico: el modelo sirve como línea base para estudiar la predicción de pose de agarre en escenas asimétricas, comparando las variantes ATfix, TB y ATvar con las métricas publicadas (grasp+lift, held, final).
- Evaluación de políticas en bucle abierto: el servidor `tc3r_sim_server.py` permite cargar un checkpoint y ejecutar planes en MuJoCo, útil para reproducir los resultados del snapshot y validar cambios en el ejecutor de 22 slots.
- Estudio de decodificación de TCP por Kabsch: la variante TB permite analizar cómo afecta leer la posición del TCP desde la pista decodificada frente a predecirla directamente, con la cabeza geo_head sustituible vía `TC3R_GEO_HEAD`.
- Benchmark en LIBERO: los checkpoints `lbsp256c_da3ref` y `lbsp256c_gt` permiten comparar el impacto de usar profundidad estimada (DA3) frente a profundidad ground-truth en tareas espaciales y de objeto.
- Análisis de olvido catastrófico: la comprobación en Kitchen v10 sim 100 (v10g 33 frente a TB 20/17 y ATvar 9) sirve para estudiar la degradación al cambiar de dominio.
- Reproducción de experimentos: los ficheros `launch_flags_jupiter.txt`, `RESUME_NOTES.txt` y `launch_env.txt` junto a cada checkpoint permiten reanudar el entrenamiento con las mismas flags y entorno.

## Benchmarks y rendimiento

Resultados en bucle abierto sobre 100 escenas asimétricas retenidas (asym100n), expresados en porcentaje:

| Modelo | grasp+lift | held | final |
|---|---|---|---|
| GT plan (81 escenas) | 88 | 84 | 84 |
| v10g 13500 | 20 | 18 | 19 |
| v10g 13500 con pose GT en el slot de cierre | 66 | 63 | 43 |
| ATfix 13800 / 14300 / 14700 | 14 / 23 / 21 | 14 / 22 / 17 | 14 / 22 / 18 |
| TB 13800 / 14300 / 14700 | 15 / 24 / 17 | 13 / 20 | 9 / 15 / 14 |
| ATvar 14100 / 14600 / 15000 | 6 / 8 / 7 | 5 / 7 / 6 | 5 / 5 / 5 |

Comprobación de olvido en Kitchen v10 sim 100 (éxito final): v10g 33, TB 14300 20, TB 14700 17, ATvar 15000 9.

LIBERO con `lbsp256c_da3ref` 15000 (profundidad DA3, 50 episodios por tarea) frente al modelo con profundidad GT:

| Suite | DA3 refmap | GT-depth |
|---|---|---|
| spatial | 34,4 % | 96,4 % |
| PRO object | 42,0 % | 90,4 % |
| PRO lan | 18,1 % | 80,0 % |
| PRO swap | 2,2 % | 35,2 % |
| PRO task | 22,1 % (145 episodios) | 22,2 % |

Observaciones del autor: en el cierre, el giro sobre el eje de aproximación está a nivel de azar (mediana en torno a 45 grados) hasta +800 pasos, y mejora a 36-40 grados hacia +1200. La posición y el giro son correctos simultáneamente (dxy < 3 cm y giro < 20 grados) en solo el 3-5 % de los episodios.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 124,5 GB e incluye checkpoints completos de entrenador (backbone LoRA, cabezas y argumentos de entrenamiento), por lo que el peso de inferencia es una fracción no documentada.
- GPU recomendadas: no disponible. No se especifican requisitos de GPU en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio `scripts/tc3r_sim_server.py` con puerto y fichero de authkey; ejecución en MuJoCo mediante `sim/msgen_droid/run_model.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Éxito final asym100n | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TrackCraft3R JUPITER (TB 14300) | Previsión de trayectorias 3D + pose | no disponible | no disponible | 15 % | other | Hugging Face |
| TrackCraft3R JUPITER (ATfix 14300) | Previsión de trayectorias 3D + pose | no disponible | no disponible | 22 % | other | Hugging Face |
| Plan GT en el mismo ejecutor | Referencia | no aplica | no aplica | 84 % | no aplica | no aplica |

No se dispone de información sobre otros modelos comparables de la misma categoría (previsión de trayectorias 3D para manipulación) en la documentación proporcionada.

## Limitaciones y advertencias

- Tasas de éxito bajas: el mejor resultado en escenas asimétricas es del 22 % (ATfix 14300), lejos del 84 % del plan ground-truth, lo que desaconseja su uso en producción.
- Orientación de agarre deficiente: el giro sobre el eje de aproximación está a nivel de azar (mediana en torno a 45 grados) hasta +800 pasos; la combinación correcta de posición y giro solo ocurre en el 3-5 % de los episodios.
- Olvido catastrófico: el éxito en Kitchen v10 cae de 33 (v10g) a 20 (TB 14300) y a 9 (ATvar 15000) al cambiar de dominio.
- Dependencia de la profundidad: con profundidad estimada (DA3) el rendimiento en LIBERO cae drásticamente frente a profundidad ground-truth (por ejemplo, 34,4 % frente a 96,4 % en spatial).
- Licencia "other": no se detallan los términos, por lo que el uso comercial requiere consultar al autor.
- Checkpoints de entrenador: los `.pt` contienen rutas de clúster originales en los argumentos; es necesario sobrescribir las rutas de datos al reanudar el entrenamiento.
- Ausencia de datos de contexto, idiomas y cuantización: no hay información sobre ventana de contexto ni sobre formatos de cuantización para despliegue ligero.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de trayectoria no válidas físicamente en escenas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jini-yang/tc3r-jupiter-20261102
- Dataset de escenas asimétricas con obstáculos: https://huggingface.co/datasets/jini-yang/tc3r-msgen-v11-obst
- Repositorio de código: GitHub `sheep1283/TrackCraft3R_forcasting`, rama `jupiter-20261102` (documentación en `docs/JUPITER_20261102.md`)
