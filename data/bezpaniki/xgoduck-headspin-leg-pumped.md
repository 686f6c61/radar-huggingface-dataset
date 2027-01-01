# BezPaniki/xgoduck-headspin-leg-pumped

## Resumen
XgoDuck Headspin — Leg Pumped (v2) es una política de control por refuerzo (reinforcement learning) para el robot bípedo XgoDuck, de la familia MicroDuck y basado en el actuador HLS1910. La desarrolla el usuario BezPaniki y resuelve un problema de locomoción acrobática muy concreto: hacer que el robot se incline sobre la corona de la cabeza y mantenga un giro continuo de unos 7,1 giros completos (aproximadamente 2.540 grados) en 5 segundos mediante el bombeo rítmico de las piernas, resistiendo empujes a mitad del giro y recuperando la postura erguida con un 100,0 % de éxito en las pruebas de estrés en simulación.

El modelo es una política compacta entrenada en el simulador MuJoCo con la librería mjlab y exportada a ONNX con la normalización integrada. La interfaz es de 61 dimensiones de observación a 14 dimensiones de acción a 50 Hz, coherente con el formato de política de MicroDuck. Su relevancia actual es que demuestra una maniobra continua y sostenida en el tiempo (frente a las piruetas de un solo impulso de la misma serie) y publica una auditoría de robustez de 384 episodios sobre seis condiciones de dominio aleatorizado.

Conviene señalar desde el principio que la política solo se ha validado en simulación: el autor indica que aún no se ha probado en el robot físico, que está en proceso de montaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por reinforcement learning (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica como modelo de lenguaje; ventana de comando de 5 s a 50 Hz (61-D obs -> 14-D acciones) |
| Tipos de cuantizacion | no disponible (pesos ONNX en precisión estándar, normalización integrada) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, con normalización integrada, sha256: fe3bdd2eb71d...) |

## Arquitectura y entrenamiento
El modelo es una política de entrenamiento por refuerzo para el robot XgoDuck (bípedo MicroDuck con HLS1910), entrenada en MuJoCo bajo la librería mjlab. Recibe un vector de observación de 61 dimensiones con el diseño estándar de XgoDuck/MicroDuck y produce 14 dimensiones de acción a 50 Hz. El único canal de comando activo es `obs[48]` (`twist[0]`): un valor de 1,0 ordena inclinarse sobre la corona y girar de forma continua, y un valor de 0,0 ordena recuperar la postura erguida y mantenerla. Las entradas `obs[49:61]` no se utilizan y se esperan a cero.

El entrenamiento incorpora aleatorización de dominio y penalizaciones específicas. Se parte de la línea base agresiva `headspin_v1` y se afina con penalizaciones más fuertes sobre la velocidad de impacto de la cabeza (`head_impact_vz`), el exceso de par en el cuello (`neck_torque_excess`) y la tasa de cambio del par articular (`joint_torque_rate_l2`). Durante el entrenamiento se aplican empujes horizontales a mitad del giro (±0,18 m/s), aleatorización del centro de masas del tronco (±8 mm) y de la cabeza (±6 mm) y holgura de engranajes de ±1,5 grados. La paridad entre la exportación ONNX y la política original en PyTorch muestra un error absoluto máximo de 4,29e-06.

## Capacidades
- Giro continuo indefinido sobre la cabeza: mantiene la velocidad angular durante más de 5 segundos mediante bombeo rítmico de las piernas, con alrededor de 7,06 giros medios y un máximo de 2.748 grados en la condición nominal.
- Transición controlada de pie a la corona y recuperación a la postura erguida con un 100,0 % de éxito en el ciclo completo en las seis condiciones de estrés.
- Resistencia a perturbaciones: empujes horizontales de ±0,18 m/s, desplazamientos del centro de masas y variaciones de fricción del suelo.
- Interfaz de comando simple: una sola entrada booleana (`twist[0]`) activa o desactiva el giro continuo.
- Control articular de 14 grados de libertad a 50 Hz con observación de 61 dimensiones.
- No es un modelo de lenguaje: no dispone de capacidades de generación de texto, código, visión, tool calling ni razonamiento multilingüe.

## Casos de uso
- demostración de acrobacia robótica en simulación: la política sirve para reproducir maniobras de giro continuo sobre la cabeza en MuJoCo, útil para validar diseños de control antes de fabricar hardware.
- Investigación en aprendizaje por refuerzo para robótica bípeda: la auditoría de 384 episodios sobre seis condiciones de dominio aleatorizado proporciona una referencia reproducible para comparar políticas y algoritmos de entrenamiento.
- Desarrollo de maniobras acrobáticas de robots de compañía: las transiciones de pie a cabeza y vuelta a la postura erguida sirven como base para secuencias de espectáculo o interacción lúdica.
- Estudio de robustez a perturbaciones: el comportamiento ante empujes de ±0,18 m/s y cambios de fricción del suelo (μ de 0,20 a 0,65) es adecuado para entrenar y evaluar controladores tolerantes a fallos.
- Análisis de carga mecánica en el cuello: las métricas de par RMS (≤0,228 Nm) y p95 (0,507–0,520 Nm) permiten dimensionar los actuadores HLS1910 y los soportes antes de las pruebas físicas.
- Integración en pipelines de simulación a hardware: al estar exportada a ONNX con la normalización integrada, la política puede desplegarse en un bucle de control a 50 Hz sin dependencias de PyTorch.

## Benchmarks y rendimiento

Auditoría de estrés en simulación (6 condiciones × 64 entornos = 384 episodios):

| Condición (64 entornos) | Ciclo completo | Yaw medio (5 s) | Giros | Yaw máximo | Retención invertida | vz impacto | Cuello RMS | Cuello p95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal DR | 100,0 % | 2540° | 7,06 | 2748° | 4,66 s | 1,26 m/s | 0,224 Nm | 0,508 Nm |
| Cabeza resbaladiza (μ=0,20) | 100,0 % | 2513° | 6,98 | 2794° | 4,66 s | 1,28 m/s | 0,226 Nm | 0,516 Nm |
| Cabeza adherente (μ=0,65) | 100,0 % | 2546° | 7,07 | 2766° | 4,65 s | 1,25 m/s | 0,224 Nm | 0,510 Nm |
| Pies resbaladizos (μ=0,22) | 100,0 % | 2535° | 7,04 | 2867° | 4,66 s | 1,27 m/s | 0,223 Nm | 0,507 Nm |
| CoM pesado + inclinación ±3° | 100,0 % | 2561° | 7,11 | 2824° | 4,66 s | 1,23 m/s | 0,228 Nm | 0,520 Nm |
| Empuje a mitad de giro (0,18 m/s) | 100,0 % | 2529° | 7,03 | 2764° | 4,66 s | 1,27 m/s | 0,225 Nm | 0,511 Nm |

Datos de la reproducción grabada: 2781° (7,73 giros) en 4,40 s, pico de ωz de 14,47 rad/s, par RMS en el cuello de 0,243 Nm y recuperación limpia. Paridad ONNX frente a PyTorch: error absoluto máximo de 4,29e-06. No se han publicado resultados de benchmarks en la información disponible para métricas estándar de lenguaje o visión (el modelo no es de ese tipo).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y no se detalla el tamaño del fichero `policy.onnx`.
- GPU recomendadas: no disponible; al ser una política ONNX de dimensión reducida (61-D a 14-D a 50 Hz), cabe en CPU o en cualquier GPU modesta, pero no se especifican requisitos.
- Cabe en GPU de consumo: no disponible (no se ha documentado; por la naturaleza de la política la carga es mínima).
- Opciones de despliegue: ejecución en MuJoCo/mjlab para simulación y carga de `policy.onnx` en un bucle de control a 50 Hz; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Estilo | Rendimiento en simulación | Mejor para |
|---|---|---|---|
| `BezPaniki/xgoduck-pencil-spin-neck-strainer` | Pirueta de patinador artístico de alta velocidad | 24,5 rad/s de pico, 914° de media (1939° máximo), 100 % de recuperación | Máxima velocidad de giro y momento angular |
| `BezPaniki/xgoduck-pencil-spin-neck-saver` | Pirueta de precisión de bajo par | 0,213 Nm RMS en el cuello, 23,4 rad/s de pico, 825° de media, 100 % de recuperación | Menor carga en el cuello y deslizamiento más limpio |
| `BezPaniki/xgoduck-headspin-leg-pumped` (este modelo) | Giro continuo sobre la cabeza con bombeo de piernas | ~2540° (~7,1 giros) en 5 s, 0,228 Nm RMS en el cuello, 100 % de recuperación | Giro continuo de varios segundos impulsado por las piernas |

Los tres comparten autor, robot (XgoDuck/MicroDuck), formato de política (61-D a 14-D a 50 Hz), licencia Apache 2.0 y disponibilidad en Hugging Face. La diferencia principal es el estilo de maniobra: giro de un solo impulso con piernas quietas frente a giro continuo con bombeo.

## Limitaciones y advertencias
- Solo validada en simulación: el autor indica que no se ha probado en el robot físico; la fricción real, el calentamiento de los servos y la flexión de la carcasa pueden diferir de MuJoCo.
- Sesgos conocidos: no disponibles (no es un modelo de lenguaje; no aplican sesgos de texto).
- Riesgo de alucinación: no aplica en el sentido habitual; sí conviene advertir de que el rendimiento fuera de las condiciones entrenadas no está garantizado.
- Impacto físico: la velocidad de impacto de la corona es de 1,13–1,55 m/s según la maniobra, lo que exige revisar los tornillos, soportes y engranajes del cuello HLS1910 tras cada prueba.
- Restricciones de seguridad en hardware: el autor recomienda empezar sobre una colchoneta gruesa, lejos de bordes de mesa y de personas, con corte de alimentación o parada de emergencia inmediata.
- Licencia Apache 2.0: permisiva para uso comercial, pero sin garantías; no se documentan restricciones adicionales.
- Entradas no utilizadas: `obs[49:61]` deben estar a cero; cualquier valor distinto puede alterar el comportamiento.
- Estado del modelo: 0 descargas y 0 likes en Hugging Face en la fecha de actualización.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped
- Vídeo de reproducción: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped/resolve/main/replay.mp4
- Vídeo a cámara lenta: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped/resolve/main/media/preview_slowmo.mp4
- Imagen de vista previa: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped/resolve/main/media/preview.png
- Modelo relacionado (pirueta de alto rendimiento): https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer
- Modelo relacionado (pirueta de bajo par): https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver
- MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Inspiración para la mecánica de pirueta: https://huggingface.co/pivivi96/microduck-headspin
- Inspiración para pruebas de estrés sim-to-real: https://huggingface.co/HannesVonEssen/microduck-running
