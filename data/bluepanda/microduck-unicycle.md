# bluepanda/microduck-unicycle

## Resumen

Microduck on a unicycle es un experimento de robótica en simulación publicado por el usuario bluepanda en Hugging Face. No es un modelo de lenguaje: es un paquete de simulación y control para MuJoCo en el que un robot Microduck de 15 servos pedalea un monociclo de rueda no motorizada mientras sostiene con el pico una viga de equilibrio de 62 cm. El controlador de tiempo de ejecución lee la IMU del tronco, 15 posiciones articulares y 15 velocidades articulares, y mediante un estimador ajustado (observer.npz) y una tabla de cinemática inversa genera consignas de servo a 50 Hz.

El interés técnico reside en que el equilibrio se logra sin medir directamente el ángulo de la manivela, la velocidad de la rueda, la pose de la viga, el contacto con el suelo ni la posición global: todo se infiere a partir de lecturas de encoder cuantizadas (4096 posiciones por revolución y pasos de 0,024 rad/s) y de la IMU. El estimador se entrenó con 74.133 muestras etiquetadas por el simulador. El repositorio ocupa 0,1 GB e incluye la escena XML completa, 39 mallas STL, scripts de control y un vídeo de demostración.

La relevancia es acotada: se trata de una prueba de concepto de control dinámico en simulación, no de un sistema validado en hardware. El propio autor advierte de que la latencia real de sensores, la deriva del gyro, el filtrado de los servos o el distinto agarre entre pico y viga no están cubiertos por el experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Controlador de retroalimentación con estimador ajustado (observer.npz) y tabla de cinemática inversa; simulación física en MuJoCo |
| Parametros totales | No disponible (no es un modelo neuronal de gran escala; el estimador se entrenó con 74.133 muestras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | No disponible en la ficha de Hugging Face; el README cita Apache 2.0 para el código y CC BY-NC-SA 4.0 para mallas y vídeo |
| Formato de pesos | No disponible; el paquete contiene XML de MuJoCo, mallas STL, scripts Python y observer.npz |

## Arquitectura y entrenamiento

El sistema combina un simulador MuJoCo con un bucle de control a 50 Hz. La escena (unicycle.xml más 39 mallas) modela una rueda de 92 mm, bielas de 15,5 mm, clips de pedal pasivos, silla de contacto, almohadillas de mandíbula y una viga libre de 62 cm; el eje de 8 mm pesa 36 g más 18 g en cada extremo. Ni la silla ni la viga están soldadas al pato. El paso de física es de 5 ms, con subpasos menores durante los impactos. Los servos BAM se configuran con alimentación compartida de 7,4 V y un retardo de comando aleatorio de 15 a 30 ms (motor.py y bam_servos.py).

El controlador lee la IMU del tronco (dirección de la gravedad y velocidad angular), 15 posiciones articulares y 15 velocidades articulares. Las lecturas de encoder se redondean a 4096 posiciones por revolución y a pasos de 0,024 rad/s. El estimador ajustado en observer.npz usa lecturas normalizadas y productos por pares para inferir fase de pedal, tasa de pedal, velocidad de avance y una estimación de momento de balanceo. Un controlador de retroalimentación y una tabla de cinemática inversa convierten esas estimaciones en consignas de servo. El estimador se entrenó con etiquetas del simulador procedentes de 74.133 muestras. Durante la conducción no se mide directamente el ángulo de manivela, la velocidad de la rueda, la pose de la viga, el contacto con el suelo, la posición global ni el momento del cuerpo; el estado del mundo solo se usa para integración física, renderizado y métricas de test.

Según el README, el simulador de navegador oficial (pollen-robotics/microduck-simulator) controla 14 articulaciones; esta configuración añade un decimoquinto servo para abrir y cerrar el pico alrededor de la viga, además del monociclo, pedales, silla y viga libre.

## Capacidades

- Simulación física completa en MuJoCo, ejecutable en CPU, con visor interactivo (ride.py) y ejecución sin interfaz (demo.py).
- Control de equilibrio de un monociclo de rueda no motorizada mediante movimiento de cabeza, cuello y patas.
- Control de velocidad con signo (avance y marcha atrás) en el rango de ±0,4 m/s y de giro en ±0,5 rad/s, con solicitudes de cero que permiten pequeños movimientos correctivos.
- Frenado y equilibrio cerca de una posición de pedal estable (tecla Space).
- Control del pico: apertura y cierre, con ajuste de objetivo de mandíbula en pasos de 5 grados (teclas O, K, [, ]).
- Estimación de estado sin mediciones directas de manivela, rueda, viga, contacto ni posición global.
- Generación de vídeo de demostración con cámara de seguimiento y telemetría superpuesta (render.py).
- No dispone de capacidades de lenguaje, visión ni tool calling: el pipeline declarado es robotics.

## Casos de uso

- Investigación en control dinámico: banco de pruebas reproducible para estudiar equilibrio de cuerpo rígido con actuación limitada y sensores parciales, usando la escena XML y el bucle a 50 Hz como referencia.
- Desarrollo de estimadores de estado: el par observer.npz más las 74.133 muestras etiquetadas permiten comparar estimadores alternativos (filtros de Kalman, redes recurrentes) bajo las mismas condiciones de cuantización de encoder.
- Evaluación de robustez frente a latencia: los retardos aleatorios de comando de 15 a 30 ms y las semillas 200 a 215 permiten medir la tasa de éxito (9 de 16 en la serie publicada) y localizar los fallos en giros y reversiones.
- Estudio de agarre y contacto: la viga libre con almohadillas de mandíbula y el criterio de fallo por desplazamiento de agarre superior a 5 mm sirven para analizar modelos de fricción y contacto.
- Docencia y divulgación en robótica: el visor interactivo con teclas documentadas (velocidad, yaw, freno, pico, pausa) permite demostrar conceptos de control en tiempo real sin hardware.
- Integración con la pila de Pollen Robotics: el paquete reutiliza la descripción del robot, las mallas STL y la integración BAM de microduck_rl, por lo que sirve como base para adaptar políticas de control a otras tareas.
- Generación de material audiovisual técnico: el pipeline demo.py más render.py produce vídeos con telemetría sin modificar la simulación, útil para informes y publicaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos cuantitativos son métricas de la ejecución de demostración y de la serie de pruebas:

| Metrica | Valor |
|---|---|
| Avance en la ejecución grabada | 0,92 m a lo largo del eje inicial |
| Retroceso neto | 0,57 m |
| Cambio de rumbo durante el giro | ~31 grados |
| Desviación máxima del centro de la viga respecto al punto de mordida | 0,48 mm |
| Serie de pruebas con semillas de retardo 200-215 | 9 de 16 completadas |
| Semillas fallidas | 200, 205, 208, 209, 210, 212 y 213 |
| Criterio de parada | Coseno de verticalidad del tronco inferior a 0,82 o desplazamiento de agarre superior a 5 mm |
| Duración del vídeo de demostración | 25 s continuos sin reinicios |

## Requisitos de hardware

- Inferencia en CPU: el paquete está diseñado para ejecutarse en local con MuJoCo en CPU; no requiere GPU para la simulación ni para el controlador.
- Visor interactivo: requiere pantalla y OpenGL; en macOS debe usarse mjpython.
- Entorno: Python 3.12 y Git; el README propone uv con requirements.txt (alternativamente pip en un entorno virtual de Python 3.12). Probado en Windows.
- GPU recomendadas: no aplica; no se documenta uso de GPU ni de aceleración por hardware.
- VRAM estimada: no disponible (no procede para este paquete).
- Despliegue: ejecución local con MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables.
- Latencia y throughput: el bucle de control se ejecuta a 50 Hz con paso de física de 5 ms; no se publican cifras de latencia extremo a extremo ni de rendimiento en tiempo real.
- Regeneración del vídeo: requiere Pillow 13.0.0 e imageio-ffmpeg 0.8.2.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros paquetes de simulación o controladores. Como referencia interna del propio ecosistema, el README cita el simulador de navegador oficial de Pollen Robotics (pollen-robotics/microduck-simulator), que controla 14 articulaciones y carece de monociclo, pedales, silla y viga libre, frente a las 15 articulaciones y la escena ampliada de este paquete.

## Limitaciones y advertencias

- Es un experimento de simulación: el autor indica explícitamente que no establece que la latencia real de sensores, la deriva del gyro, el filtrado de los servos o materiales de agarre distintos funcionen en hardware.
- La orientación de la IMU y el gyro están idealizados en la simulación.
- La geometría de contacto está simplificada y el suelo es plano.
- Robustez limitada: 7 de 16 ejecuciones adicionales fallaron; los giros y las reversiones pueden provocar caídas.
- El controlador no mide directamente manivela, velocidad de rueda, pose de la viga, contacto, posición global ni momento del cuerpo; depende por completo de las estimaciones.
- Las lecturas de encoder están cuantizadas (4096 posiciones por revolución, 0,024 rad/s), lo que acota la precisión del estimador.
- Las solicitudes de velocidad y giro están limitadas a ±0,4 m/s y ±0,5 rad/s; la velocidad y el giro reales dependen del equilibrio.
- Licencia: la ficha de Hugging Face no declara licencia. El README indica Apache 2.0 para el código y CC BY-NC-SA 4.0 para las mallas y el vídeo renderizado; la cláusula no comercial de esta última afecta a la reutilización de mallas y vídeo.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación externa mínima.
- No hay información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluepanda/microduck-unicycle
- Escena XML: https://huggingface.co/bluepanda/microduck-unicycle/blob/main/unicycle.xml
- Directorio de mallas: https://huggingface.co/bluepanda/microduck-unicycle/tree/main/assets
- Simulador oficial en navegador (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-simulator/blob/main/app/public/robot/mjlab/robot_allcollisions.xml
- Repositorio microduck_rl: https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Integración BAM: https://github.com/Rhoban/bam
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Herramienta uv: https://docs.astral.sh/uv/
