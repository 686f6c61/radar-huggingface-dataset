# BezPaniki/xgoduck-pencil-spin-neck-saver

## Resumen
XgoDuck Pencil Spin — Neck Saver (v9) es una política de control para robótica (un checkpoint de aprendizaje por refuerzo, no un modelo de lenguaje) que enseña a un robot bípedo de la familia MicroDuck, basado en el servo HLS1910, a ejecutar un giro vertical de patinaje artístico sobre su cabeza. Lo desarrolla BezPaniki y se distribuye en Hugging Face bajo la etiqueta `microduck-policy`, con pesos en formato ONNX listos para inferencia a 50 Hz.

Su propuesta diferencial es la reducción del par en el cuello: frente a otras políticas de la misma familia orientadas a velocidad máxima, esta versión prioriza la supervivencia mecánica de los engranajes y soportes del HLS1910, con un par RMS de 0,213 Nm en el cuello y un radio de eje de giro de 3,87 cm. El modelo se entrenó con `mjlab` sobre MuJoCo y se validó mediante una auditoría de estrés de 384 episodios en seis condiciones de dominio aleatorizado, con un 100 % de ciclos completos.

Es relevante porque documenta de forma cuantitativa el compromiso entre agresividad acrobática y desgaste mecánico en robots de bajo coste, e incluye métricas de paridad ONNX frente a PyTorch. Su limitación principal es explícita: solo se ha validado en simulación y no se ha probado todavía en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por aprendizaje por refuerzo (red neuronal entrenada con `mjlab` sobre MuJoCo); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible; la política opera por paso con observación de 61 dimensiones y salida de 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente en precisión nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`, con la normalización integrada; hash `sha256: 53bf2bc5fe2b...`) |

## Arquitectura y entrenamiento
El modelo es una política de control para robótica entrenada con aprendizaje por refuerzo en el framework `mjlab` sobre el simulador MuJoCo. El contrato de inferencia es explícito: `model_api: 1`, frecuencia de 50 Hz, observación de 61 dimensiones y acción de 14 dimensiones. La observación sigue el diseño estándar de XgoDuck/MicroDuck e incluye velocidades lineal y angular, gravedad proyectada, posiciones y velocidades articulares, acción previa, comando, tiempos de vuelo y contacto de los pies, fuerzas de contacto, y comandos de cabeza y cuerpo. La normalización está incrustada en el propio `policy.onnx`, de modo que el integrador no necesita preprocesar las entradas.

El comando se controla mediante `obs[48]` (`twist[0]`): con valor `1.0` se ejecuta el giro de aproximadamente 1,8 s y con `0.0` se frena y se recupera la postura erguida en unos 3,5 s. El resto de ranuras de comando (`obs[49:61]`) quedan a cero. El entrenamiento se validó con una auditoría de estrés que aplica dominio aleatorizado: torsión de cabeza con `condim=4` en el rango 0,0015–0,006, holgura de engranajes de ±1,5°, latencia de comando de 5–30 ms y perturbaciones de fricción, masa, inclinación y empujones a mitad del giro. No se especifican en la documentación el número de tokens ni el de muestras de entrenamiento, ni detalles de la red más allá de su interfaz.

## Capacidades
- Ejecución de un giro vertical de patinaje artístico sobre la cabeza del bípedo XgoDuck, con piernas extendidas y eje de rotación estrecho.
- Control de par bajo en el cuello (0,213 Nm RMS nominal), orientado a preservar los engranajes y soportes del servo HLS1910.
- Recuperación autónoma a la postura de pie tras el giro, con un 100 % de ciclos completos en las seis condiciones de la auditoría (384 episodios).
- Robustez ante fricción variable: cabeza deslizante (μ=0,20), cabeza adherente (μ=0,65) y pies deslizantes (μ=0,22).
- Robustez ante perturbaciones: centro de masas desplazado con inclinación de ±3°, empujón a mitad del giro de 0,18 m/s y latencia de comando de 5–30 ms.
- Interfaz determinista de bajo nivel: observación de 61 dimensiones a 50 Hz y acción de 14 dimensiones, con normalización integrada en el ONNX.
- Giro sostenido con métricas de `head_yaw` controladas (1,13 rad/s RMS nominal, 0,63 rad/s en superficies adherentes).
- No dispone de capacidades de generación de texto, visión, audio ni tool calling: es exclusivamente una política motora.

## Casos de uso
- Demostraciones de robótica educativa: integrar `policy.onnx` en un simulador MuJoCo para mostrar técnicas acrobáticas de equilibrio invertido sobre un bípedo MicroDuck sin riesgo de dañar hardware real.
- Validación previa al montaje físico: ejecutar la política en simulación con dominio aleatorizado para estimar el desgaste esperado en engranajes del cuello antes de ensamblar la unidad física.
- Investigación en transferencia sim-a-real: usar las métricas de par RMS y radio de eje como línea base para comparar estrategias de robustez al transferir a un robot real.
- Benchmarking de políticas acrobáticas: comparar la política con sus variantes hermanas (`neck-strainer` y `leg-pumped`) usando el mismo contrato de observación y acción para evaluar el compromiso velocidad-par.
- Diseño de rutinas de mantenimiento: como la política reporta 0,213–0,233 Nm de par en el cuello según la superficie, permite planificar inspecciones de tornillos, soportes y engranajes cada cierto número de ciclos.
- Control embebido en tiempo real: con interfaz de 50 Hz y salida ONNX de 14 acciones, la política es apta para bucle de control de bajo coste en microcontrolador o SBC, siempre que el robot esté sobre superficies acolchadas y con parada de emergencia.
- Experimentos de currículum de RL: reutilizar la política como punto de partida o como referencia de recompensa para entrenar variantes con mayor duración de giro.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La documentación sí incluye una auditoría de simulación de 384 episodios (6 condiciones × 64 entornos) con dominio aleatorizado, que se reproduce a continuación como referencia de rendimiento del controlador:

| Condición (64 entornos) | Ciclo completo | Giro medio / máx. | ≥360° | ≥720° | ωz pico | Extensión de pierna | Radio de pie | Cuello RMS |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Nominal DR | 100,0 % | 825° / 1 592° | 93,8 % | 57,8 % | 23,4 rad/s | 0,84 | 3,87 cm | 0,213 Nm |
| Cabeza deslizante (μ=0,20) | 100,0 % | 856° / 1 542° | 87,5 % | 65,6 % | 22,9 rad/s | 0,75 | 5,84 cm | 0,231 Nm |
| Cabeza adherente (μ=0,65) | 100,0 % | 674° / 1 114° | 98,4 % | 39,1 % | 22,3 rad/s | 0,87 | 3,52 cm | 0,211 Nm |
| Pies deslizantes (μ=0,22) | 100,0 % | 675° / 1 334° | 87,5 % | 42,2 % | 20,8 rad/s | 0,77 | 5,15 cm | 0,233 Nm |
| CoM pesado + inclinación ±3° | 100,0 % | 811° / 1 799° | 92,2 % | 60,9 % | 23,6 rad/s | 0,82 | 4,29 cm | 0,214 Nm |
| Empujón a mitad del giro (0,18 m/s) | 100,0 % | 794° / 1 697° | 95,3 % | 53,1 % | 23,2 rad/s | 0,83 | 4,04 cm | 0,216 Nm |

Paridad ONNX frente a PyTorch: error absoluto máximo de 1,05e-05. En el rollout de demostración se registraron ωz pico de 19,05 rad/s, giro continuo de 565,7°, inmovilidad de piernas de 2,08 rad/s RMS, `head_yaw` de 1,64 rad/s, extensión de pierna de 0,89, error de simetría de 0,66 cm y 0 retoques de pie, con recuperación limpia.

## Requisitos de hardware
- No se publican requisitos de VRAM ni de GPU en la información disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere unos pesos muy ligeros y compatibles con equipos modestos.
- Al ser una política de 61 entradas y 14 salidas con inferencia a 50 Hz, se espera que pueda ejecutarse en CPU sin aceleración dedicada, aunque no se han publicado latencias medidas ni GPU recomendadas.
- Opciones de despliegue: el artefacto es `policy.onnx`, por lo que el despliegue natural es un runtime ONNX (ONNX Runtime, ejecución embebida) alimentado por el bucle de control del robot o del simulador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- La validación se ha realizado en MuJoCo mediante `mjlab`, por lo que el entorno mínimo para probarla es un simulador con observaciones y acciones compatibles con el contrato de `model_api: 1`.
- Latencia y throughput: no disponibles; solo se conoce la frecuencia de comando de 50 Hz.

## Comparativa con modelos similares

| Modelo | Estilo | Par en cuello (RMS) | ωz pico | Giro medio (máx.) | Recuperación | Licencia |
|---|---|---:|---:|---:|---:|---|
| `BezPaniki/xgoduck-pencil-spin-neck-saver` (este) | Pirouette de precisión y bajo par | 0,213 Nm | 23,4 rad/s | 825° (1 592°) | 100 % | apache-2.0 |
| `BezPaniki/xgoduck-pencil-spin-neck-strainer` | Pirouette de alta velocidad | no disponible | 24,5 rad/s | 914° (1 939°) | 100 % | no disponible |
| `BezPaniki/xgoduck-headspin-leg-pumped` | Headspin continuo con bombeo de piernas | 0,228 Nm | no disponible | ~2 540° en 5 s (~7,1 vueltas) | 100 % | no disponible |
| `pivivi96/microduck-headspin` | Headspin de referencia (inspiración) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a políticas de la misma familia XgoDuck/MicroDuck, ya que no se dispone de datos de otros modelos comparables en la información proporcionada. Frente a `neck-strainer`, esta versión sacrifica velocidad punta y longitud de giro a cambio de menor par en el cuello y menor dispersión del eje; frente a `headspin-leg-pumped`, prioriza la silueta de pirouette de patinaje sobre el giro continuo de varios segundos.

## Limitaciones y advertencias
- Validación únicamente en simulación: la política no se ha probado en un robot físico; el autor está ensamblando la unidad XgoDuck y las pruebas reales están pendientes.
- La fricción real, el calentamiento de los servos y la flexibilidad de la carcasa pueden diferir de MuJoCo, por lo que las métricas de par y giro no están garantizadas en hardware.
- Riesgo de daño mecánico en el cuello del servo HLS1910: la velocidad de impacto sobre la corona es de aproximadamente 1,13–1,55 m/s según la maniobra; el autor recomienda inspeccionar tornillos, soportes y engranajes después de cada ensayo.
- Requisitos de seguridad para pruebas físicas: matriz de espuma gruesa, zona despejada sin bordes de mesa ni personas cerca, y parada de emergencia con corte de corriente inmediato.
- El giro se degrada en superficies adherentes: en cabeza con μ=0,65, el giro medio baja a 674° y solo el 39,1 % de los episodios alcanzan 720°, frente al 65,6 % en cabeza deslizante.
- La política solo responde a un comando binario de giro/recuperación; no se documentan comandos de dirección, velocidad u otras maniobras más allá de `twist[0]`.
- El resto de ranuras de comando deben enviarse a cero; inyectar valores en `obs[49:61]` no está documentado y pueden degradar el comportamiento.
- Sesgos y alucinación no aplican en sentido estricto al no ser un modelo de lenguaje, aunque toda la evidencia de robustez proviene de un único simulador y de las condiciones de dominio especificadas por el autor.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de licencia, sin garantía.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se indican idiomas ni parámetros del modelo; la documentación no cubre la arquitectura interna de la red.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver
- Previsualización: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver/resolve/main/media/preview.png
- Vídeo de rollout en tiempo real: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver/resolve/main/replay.mp4
- Vídeo a cámara lenta: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-saver/resolve/main/media/preview_slowmo.mp4
- Variante de alta velocidad: https://huggingface.co/BezPaniki/xgoduck-pencil-spin-neck-strainer
- Variante de headspin continuo: https://huggingface.co/BezPaniki/xgoduck-headspin-leg-pumped
- Política de referencia que inspiró la serie: https://huggingface.co/pivivi96/microduck-headspin
