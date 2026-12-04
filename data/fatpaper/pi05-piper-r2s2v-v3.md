# Fatpaper/pi05-piper-r2s2v-v3

## Resumen

`Fatpaper/pi05-piper-r2s2v-v3` es un conjunto de cuatro checkpoints de política robótica derivados de π₀.₅ (pi0.5), el modelo vision-language-action (VLA) de Physical Intelligence, publicados por el usuario Fatpaper para el robot de doble brazo Piper. No es un modelo de lenguaje general: es un artefacto de inferencia para control robótico de manipulación bimanual, entrenado con datos sintéticos generados en simulación para dos tareas concretas (ordenar un escritorio y apilar vasos de papel), cada una en una variante a velocidad original y otra acelerada.

Los cuatro modelos parten del checkpoint oficial `pi05_base` con ajuste fino de todos los parámetros (batch 64, 30.000 pasos, EMA 0.99, semilla 42) sobre el framework SANE y el ecosistema openpi/LeRobot. Cada checkpoint ocupa unos 12 GB en formato JAX/Orbax (pesos EMA), y el repositorio completo ronda los 47-49,8 GB. La relevancia es doble: por un lado demuestra un flujo completo de generación de datos sintéticos con expertos scriptados y renderizado (incluido MiniMax-H3) para entrenar VLA; por otro, publica una comparación controlada entre políticas entrenadas con datos a velocidad real y acelerada, evaluadas offline contra demostraciones humanas reales.

La licencia figura como "other", los idiomas no están declarados y no hay métricas de benchmarks estándar (MMLU, HumanEval, etc.), ya que se trata de un modelo de acción robótica, no de texto. La información disponible se limita a la model card y a los resultados offline que el autor reporta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π₀.₅ (pi0.5) sobre `pi05_base`, transformer con flujo de acciones de 50 pasos y 32 dimensiones; entrada de 3 cámaras 224 × 224 y estado de 14 dimensiones |
| Parametros totales | no disponible (hereda los de `pi05_base`; el autor no los declara) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción; ventana de 50 pasos de acción, no contexto de texto) |
| Tipos de cuantizacion | no disponible (se publican pesos JAX/Orbax en precisión de entrenamiento; no se ofrecen GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (prompts de tarea en inglés: `Tidy up the crumpled papers and pens on the desk.` y `Stack_the_paper_cups_together.`) |
| Licencia | other |
| Formato de pesos | JAX/Orbax (`params/`, pesos EMA, ~12 GB por checkpoint); incluye `norm_stats.json` y `_CHECKPOINT_METADATA`; sin `train_state/` |

## Arquitectura y entrenamiento

Los cuatro checkpoints son ajustes finos de todos los parámetros de `pi05_base`, el modelo π₀.₅ de 32 dimensiones de acción y horizonte de 50 pasos. La entrada es un estado de 14 dimensiones (6 articulaciones de la izquierda más pinza, luego la derecha) y tres imágenes de 224 × 224 (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) a 30 Hz; la salida son 50 × 14 acciones articulares absolutas (el servidor aplica la inversa del delta). El entrenamiento usó RTC en tiempo de entrenamiento (prefijo de hasta el 30 %, 25 % de muestras sin prefijo), batch 64, 30.000 pasos, EMA 0.99 y semilla 42, sobre una única máquina de 4 × GB300, entregando el paso 29999.

Los datos son íntegramente sintéticos, generados por expertos scriptados en simulación. Para ordenar el escritorio se usan 50 layouts derivados por perturbación aleatoria de plantillas reales de HITdongdong (`piper_dual_tidy_desk_ros2_shifted`, commit `1a127a8d018c7cbf1afacc92cd7caaf510ee7272`), con la variante original (50 episodios, 89.240 frames, ~57 s de mediana) y la acelerada (42 episodios, 27.508 frames, ~20,1 s, 2,74× más rápida, con ambas extremidades en paralelo y velocidad articular limitada a 2,95 rad/s). Para apilar vasos se parte de 97 layouts reales perturbados (traslación de cada vaso en radio de 3 cm, altura de mesa ±2 cm), con 50 episodios por variante (54.999 y 35.286 frames) renderizados con MiniMax-H3 control-hybrid y revisados según el flujo DataFarm. Destaca una corrección lineal de las etiquetas de pinza en los datos de apilado (`g' = 0.1 × clip((g − 0.026) / (0.1 − 0.026), 0, 1)`) para alinear la lectura sintética con la real. Las imágenes de ordenar escritorio son renderizado directo del simulador, sin MiniMax-H3, lo que el autor señala como el mayor factor de incertidumbre.

## Capacidades

- Control robótico bimanual de manipulación: genera secuencias de 50 acciones articulares de 14 dimensiones para el robot Piper de doble brazo.
- Ejecución de dos tareas concretas: ordenar escritorio (papeles arrugados y rotuladores) y apilar vasos de papel.
- Condicionamiento por prompt de lenguaje para seleccionar la tarea (prompts fijos en inglés definidos en la configuración).
- Percepción visual multi-cámara: tres vistas simultáneas a 224 × 224 (cámara alta y dos muñecas).
- Variantes de velocidad: un checkpoint por tarea a velocidad original y otro acelerado, para comparar éxito y tiempo de ejecución en robot real.
- Soporte de RTC (real-time chunking) en inferencia, heredado del pipeline π₀.₅ de SANE.
- No soporta tool calling, agentes de texto, matemáticas, generación de código ni diálogo general: no es un modelo de lenguaje.

## Casos de uso

- Evaluación en banco de pruebas de políticas VLA: comparar en robot real Piper la variante original frente a la acelerada de cada tarea, midiendo tasa de éxito y tiempo de ciclo con los mismos layouts.
- Investigación en generación de datos sintéticos: usar los checkpoints como referencia para medir la brecha entre entrenar con renderizado directo del simulador y con renderizado neuronal (MiniMax-H3).
- Estudio de sim-to-real en manipulación bimanual: los resultados offline del autor (error absoluto medio por paso) permiten analizar qué componentes de la política transfieren peor, especialmente en la variante acelerada con brazos en paralelo.
- Reproducción de pipelines openpi/SANE: servir los modelos con `scripts/serve_policy.py` para validar configuraciones, estadísticas de normalización y formato de observación en un entorno controlado.
- Línea base para ajuste fino posterior: al ser pesos completos de π₀.₅, sirven como inicialización para nuevas tareas del mismo robot con datos propios.
- Docencia y divulgación sobre VLA: demostrar de forma reproducible el ciclo completo datos sintéticos → entrenamiento → servicio de inferencia → prueba en hardware.

## Benchmarks y rendimiento

El autor solo publica resultados offline de error absoluto medio (rad) entre la acción predicha a 50 pasos y la acción humana registrada, sobre 900 frames de 5 episodios reales reservados (ordenar escritorio).

| Modelo | 50 pasos (media) | Pasos 1-10 | Pasos 26-50 | Pinza |
|---|---:|---:|---:|---:|
| `tidy_desk/original` | 0,072 | 0,025 | 0,096 | 0,012 |
| `tidy_desk/accelerate` | 0,146 | 0,038 | 0,209 | 0,011 |
| Referencia: x100 Cpar100 (render H3, no incluido) | 0,176 | 0,040 | 0,246 | 0,021 |
| Referencia: π₀.₅ con 45 episodios reales (no incluido) | 0,029 | 0,008 | 0,041 | 0,003 |
| Referencia: mantener posición actual | 0,053 | – | – | – |

El autor advierte que la variante acelerada tiene error offline estructuralmente mayor porque las demostraciones humanas casi nunca mueven ambos brazos a la vez: en fragmentos donde el humano mueve un solo brazo, la variante acelerada mueve ambos en el 98,6 % de los casos. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni tasas de éxito en robot real publicadas en la información disponible.

## Requisitos de hardware

- Cada checkpoint pesa ~12 GB en JAX/Orbax; el repositorio completo ~47-49,8 GB en disco.
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de pesos y el servidor openpi, se requiere al menos una GPU con holgura sobre los ~12 GB por checkpoint, más memoria para las tres cámaras y el estado.
- GPU de entrenamiento declaradas: nodo de 4 × GB300 (solo como referencia del autor; no se requiere para inferencia).
- GPU de consumo: no confirmado; no se documenta despliegue en RTX 4090 ni similares.
- Despliegue: `scripts/serve_policy.py` de SANE/openpi con `--policy.config` y `--policy.dir`; requiere el commit fijo `c9d724acd746dc521a748577ebe97ec1aa133f66` y el parche de configuración del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fatpaper/pi05-piper-r2s2v-v3` | no disponible (base π₀.₅) | 50 pasos de acción, 14 dim | Manipulación bimanual Piper, 2 tareas | other | Público en HF |
| `Fatpaper/pi05-piper-tidy-desk-x100` | no disponible (base π₀.₅) | 50 pasos de acción | Ordenar escritorio, datos sintéticos | other | Público en HF |
| π₀.₅ con datos reales (45 episodios, referencia del autor) | no disponible | 50 pasos de acción | Ordenar escritorio | no disponible | No incluido en el repo |
| `pi05_base` (Physical Intelligence / openpi) | no disponible | 50 pasos de acción | VLA general | no disponible | Público en openpi |

## Limitaciones y advertencias

- Modelo de acción, no de lenguaje: no responde a preguntas generales ni genera texto libre; los prompts de tarea están fijados en la configuración.
- Solo dos tareas y un robot concreto (Piper de doble brazo); no generaliza a otras morfologías sin reentrenamiento.
- Entrenado exclusivamente con datos sintéticos: el autor identifica el renderizado directo del simulador en ordenar escritorio como el mayor riesgo de brecha sim-to-real.
- La variante acelerada presenta error offline mayor por construcción (brazos en paralelo frente a demostraciones humanas de un solo brazo).
- Riesgo de fallo en la pinza si no se aplica la corrección lineal de etiquetas documentada para apilar vasos.
- Licencia "other": no se especifican condiciones de uso comercial; hay que consultar los términos del autor y de π₀.₅/openpi antes de producción.
- Sin `train_state/`: los checkpoints no permiten reanudar entrenamiento, solo inferencia.
- Sin métricas de éxito en robot real publicadas; los resultados offline no garantizan rendimiento en hardware.
- Idiomas no declarados; los prompts están en inglés y no se documenta soporte multilingüe.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fatpaper/pi05-piper-r2s2v-v3
- Versión anterior (x100): https://huggingface.co/Fatpaper/pi05-piper-tidy-desk-x100
- Parche RTC de tres tareas: https://huggingface.co/Fatpaper/motionforcing-piper-rtc
- Repositorio SANE: https://github.com/Linux-2023/SANE
- Dataset de referencia HITdongdong: `piper_dual_tidy_desk_ros2_shifted`, commit `1a127a8d018c7cbf1afacc92cd7caaf510ee7272`
