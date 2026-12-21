# bluepanda/microduck-unicycle

## Resumen

Microduck on a unicycle es un modelo de control para robótica presentado por el usuario bluepanda en Hugging Face. No es un modelo de lenguaje ni una red neuronal de propósito general: es una política de control embebida en un grafo ONNX que gobierna un robot bípedo tipo pato (Microduck, de Pollen Robotics) de 15 servos mientras pedalea un monociclo y sostiene en el pico una barra de equilibrio de 62 cm. El modelo resuelve el problema de equilibrio dinámico sobre una rueda no motorizada, usando el movimiento de cabeza, cuello y patas como actuadores de balanceo.

El paquete incluye la escena completa de MuJoCo (`unicycle.xml` y 39 mallas), scripts de simulación (`ride.py`, `demo.py`), modelos de servo BAM y el grafo `policy.onnx`. La política combina un estimador ajustado con leyes de realimentación, rampas de consigna, límites de dirección, frenado, equilibrio estacionario, tabla de cinemática inversa y límites articulares, y produce directamente las 15 consignas de servo a 50 Hz. El repositorio ocupa 0,1 GB y está etiquetado como `pipeline: robotics`.

Su relevancia radica en que documenta de forma reproducible un controlador de cuerpo completo para un robot real de bajo coste, con una interfaz ONNX explícita (entradas `sensors[36]`, `command[3]` y `memory[7]`) y métricas de prueba publicadas, lo que permite evaluar la viabilidad del enfoque antes de trasladarlo a hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en grafo ONNX: estimador ajustado (medidas normalizadas y productos por pares) más leyes de realimentación, rampas de consigna, límites de dirección, frenado, equilibrio estacionario, tabla de cinemática inversa, precarga de pedales y límites articulares |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; bucle de control a 50 Hz con memoria de 7 elementos) |
| Tipos de cuantización | no disponible (el grafo se distribuye en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`); escena y mallas en XML y STL para MuJoCo |

## Arquitectura y entrenamiento

El controlador no es una red neuronal profunda de extremo a extremo, sino un grafo ONNX que integra un estimador entrenado con etiquetas de simulador (74.133 muestras) y una pila determinista de leyes de control. El estimador infiere, a partir de medidas normalizadas y productos por pares, la fase del pedal, la velocidad de pedaleo, la velocidad de avance y el momento de balanceo lateral. La interfaz es de vectores `float64` a 50 Hz: la entrada `sensors[36]` contiene dirección vertical del tronco (3), giroscopio (3), posiciones de servo (15) y velocidades de servo (15) en orden de actuador; `command[3]` codifica velocidad con signo (m/s), guiñada (rad/s) y objetivo de mandíbula (rad); `memory[7]` se inicializa a ceros en el reinicio y se realimenta sin cambios en cada tick. Las salidas son `targets[15]` en radianes absolutos, `next_memory[7]` y `estimates[3]` (velocidad, tasa de guiñada y fase de manivela).

La simulación se ejecuta en MuJoCo sobre CPU con paso físico de 5 ms y subpasos menores durante impactos. Los modelos de servo BAM (`motor.py`, `bam_servos.py`) comparten alimentación de 7,4 V y aplican un retardo de consigna aleatorio de 15 a 30 ms. La escena incluye una rueda de 92 mm, bielas de 15,5 mm, clips de pedal pasivos, silla con contacto, almohadillas de mandíbula y una barra libre; el eje de 8 mm pesa 36 g más 18 g en cada extremo, y ni la silla ni la barra están soldadas al pato. El controlador no dispone de medición directa del ángulo de manivela, la velocidad de rueda, la pose de la barra, el contacto con el suelo, la posición global ni el momento corporal: la simulación usa el estado del mundo solo para integración física, renderizado y métricas de prueba. La orientación IMU y el giroscopio son idealizados.

## Capacidades

- Control de equilibrio dinámico de cuerpo completo sobre una rueda no motorizada, usando cabeza, cuello y patas como actuadores de balanceo.
- Seguimiento de consignas de velocidad con signo (avance y marcha atrás) limitadas a ±0,4 m/s.
- Seguimiento de consigna de guiñada limitada a ±0,5 rad/s, con centrado de dirección y rampas de consigna.
- Frenado y equilibrio estacionario cerca de una posición de pedal estable.
- Control de mandíbula para sujetar o soltar la barra de equilibrio (apertura y cierre, ajuste de objetivo en pasos de 5 grados).
- Estimación interna de fase de pedal, velocidad de pedaleo, velocidad de avance y momento de balanceo a partir de sensores onboard.
- Ejecución determinista con memoria explícita (`memory[7]`) para reproducibilidad entre ticks.
- Simulación headless y visor interactivo en MuJoCo con control por teclado.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Validación de controladores de cuerpo completo en simulación: el paquete permite ejecutar la secuencia destacada con semilla 0 (`demo.py`) y comparar métricas de desplazamiento, giro y desviación de la barra antes de invertir en hardware.
- Diseño de robots de bajo coste con actuadores económicos: los modelos BAM con alimentación compartida de 7,4 V y retardos de 15 a 30 ms permiten estudiar cómo afectan las imperfecciones de servo a un lazo de equilibrio a 50 Hz.
- Investigación en control sin observabilidad completa: el controlador demuestra que se puede mantener el equilibrio sin medir directamente ángulo de manivela, velocidad de rueda ni pose de la barra, lo que sirve de referencia para políticas basadas solo en IMU y encoders de servo.
- Pruebas de robustez frente a latencia y ruido: el barrido de semillas de retardo de servo (200 a 215) ofrece un protocolo reproducible para medir tasas de éxito (7 de 16 ejecuciones completaron la secuencia).
- Docencia en robótica y control: la escena XML con 39 mallas, la tabla de cinemática inversa y las leyes de realimentación explícitas en el grafo ONNX facilitan explicar conceptos de equilibrio, fases de pedal y límites articulares.
- Integración en pipelines de simulación a gran escala: al ser un grafo ONNX con interfaz de vectores `float64` y memoria explícita, puede ejecutarse con ONNX Runtime en CPU dentro de bucles de evaluación por lotes sin dependencia de GPU.
- Prototipado de maniobras de giro y reversa: las consignas de velocidad y guiñada permiten estudiar curvas, frenadas y cambios de sentido, documentando que giros y reversas pueden provocar caídas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de la ejecución destacada y de un barrido de semillas:

| Métrica | Valor |
|---|---|
| Avance a lo largo del eje inicial (ejecución grabada) | 0,90 m |
| Retroceso neto (ejecución grabada) | 0,63 m |
| Cambio de rumbo durante el giro (ejecución grabada) | ~27° |
| Desplazamiento máximo del centro de la barra respecto al punto de mordida | 0,24 mm |
| Ejecuciones adicionales que completan la secuencia | 7 de 16 (semillas de retardo de servo 200–215) |
| Semillas fallidas | 201, 203, 205, 207, 208, 209, 210, 211 y 215 |
| Criterio de parada | coseno de verticalidad del tronco < 0,82 o desviación de agarre > 5 mm |
| Muestras de entrenamiento del estimador | 74.133 |

## Requisitos de hardware

- Inferencia en CPU: el paquete está diseñado para ejecutarse en MuJoCo local sobre CPU; no se requiere GPU para la política ONNX.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en GPU de consumo: no aplica, ya que la ejecución de referencia es en CPU.
- Visor interactivo: requiere pantalla y OpenGL; en macOS se debe usar `mjpython`.
- Entorno: Python 3.12 y Git; dependencias instalables con `uv` o `pip` a partir de `requirements.txt`. Para regenerar el vídeo se indican Pillow 13.0.0 e imageio-ffmpeg 0.8.2.
- Despliegue: ONNX Runtime para la política, MuJoCo para la física, modelos de servo BAM (`bam_servos.py`, `motor.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se conoce el periodo de control (50 Hz), el paso físico (5 ms) y el retardo de consigna de servo (15 a 30 ms).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia contextual, el propio autor enlaza el simulador oficial de Microduck de Pollen Robotics, que controla 14 articulaciones y carece de monociclo, pedales, silla y barra libre; este paquete añade un decimoquinto servo para abrir y cerrar el pico. No hay datos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial ni la redistribución de los pesos, la escena o las mallas.
- El experimento no demuestra que funcionen en hardware real la latencia de sensores, la deriva, el filtrado de servo ni materiales de agarre distintos.
- La orientación IMU y el giroscopio son idealizados en la simulación.
- Robustez limitada: solo 7 de 16 ejecuciones adicionales completaron la secuencia con semillas de retardo variadas; giros y reversas pueden causar caídas.
- El controlador no mide directamente ángulo de manivela, velocidad de rueda, pose de la barra, contacto con el suelo, posición global ni momento corporal.
- El modelo espera la geometría y los tiempos de servo de este simulador concreto; cargar solo el XML omite los pasos de tiempo de ejecución necesarios.
- Las consignas están acotadas a ±0,4 m/s y ±0,5 rad/s, y la velocidad y dirección reales dependen del equilibrio.
- El repositorio tiene un uso muy bajo (36 descargas, 8 likes) y no consta revisión externa ni resultados de terceros.
- No es un modelo de lenguaje: no debe evaluarse con métricas de texto, código o razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluepanda/microduck-unicycle
- Variante de alta cuerda: https://huggingface.co/bluepanda/microduck-unicycle-highwire
- Escena XML del simulador oficial de Microduck: https://huggingface.co/spaces/pollen-robotics/microduck-simulator/blob/main/app/public/robot/mjlab/robot_allcollisions.xml
- Repositorio de servos BAM: https://github.com/Rhoban/bam
- Documentación de uv: https://docs.astral.sh/uv/
- Activos y mallas del repositorio: https://huggingface.co/bluepanda/microduck-unicycle/tree/main/assets
