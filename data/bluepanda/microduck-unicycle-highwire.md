# bluepanda/microduck-unicycle-highwire

## Resumen

Microduck on a high wire es una política de control neuronal para un robot bípedo de 15 servos (Microduck, de Pollen Robotics) que debe pedalear sobre un monociclo a lo largo de un cable de acero flexible de 16 mm tendido entre dos azoteas separadas por 2,7 m, sujetando una pértiga de equilibrio de 62 cm con el pico. El modelo se distribuye como un archivo ONNX (`policy.onnx`) que se ejecuta a 50 Hz y se integra en una escena MuJoCo (`highwire.xml` más 39 mallas) que simula la física del cable, los contactos y la dinámica de los servos.

No es un modelo de lenguaje ni un modelo fundacional: es un controlador de robótica entrenado (presumiblemente por aprendizaje por refuerzo, aunque la model card no detalla el algoritmo ni el presupuesto de entrenamiento) que recibe 36 mediciones de IMU y articulaciones, tres comandos de usuario y siete valores de memoria, y devuelve 15 consignas de servo, memoria actualizada y tres estimaciones. Su relevancia radica en que demuestra control de equilibrio dinámico sobre una superficie deformable y sin guía mecánica, con observaciones limitadas (sin ángulo de rueda simulado, posición del cable, pose de la pértiga ni datos de contacto), lo que lo convierte en un caso de estudio de control parcialmente observable.

El proyecto es un experimento de simulación con resultados de cruce reproducibles pero con aterrizaje poco fiable: de 32 arranques retardados distintos, el pato alcanzó la azotea opuesta 29 veces, pero solo superó una vez la prueba completa de cruce y parada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en ONNX con memoria recurrente (7 valores de memoria); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (control en tiempo real a 50 Hz; ventana de memoria de 7 valores) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX sin cuantizar documentada) |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | Apache 2.0 para el código y el XML; mallas y vídeos bajo CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

El controlador es una política neuronal exportada a ONNX que opera a 50 Hz. En cada paso consume 36 canales de observación (mediciones de IMU y de articulaciones), tres comandos de usuario (velocidad solicitada, parada, apertura/cierre del pico) y siete valores de memoria, y produce 15 objetivos de servo, la memoria actualizada y tres estimaciones internas. La odometría de pedaleo estima el progreso, y el controlador usa el balanceo de la cabeza cerca del punto medio estimado para seleccionar la realimentación de cadera durante la subida. No recibe el ángulo de rueda simulado, la posición del cable, la pose de la pértiga, datos de contacto ni posición global.

La model card no especifica el algoritmo de entrenamiento, el número de pasos, la composición del dataset ni si hubo aprendizaje por refuerzo, imitación o ajuste fino. El entorno de simulación sí está documentado: los motores se actualizan a 200 Hz, los contactos a 600 Hz y el cable de 16 mm se modela con 12 eslabones móviles, con una flecha simulada en el punto medio de unos 50,5 mm sin carga y 55,4 mm durante el cruce hacia delante. El neumático redondeado usa una aproximación de contacto cilíndrico; los pies se solapan con los pedales y la silla y la pértiga dependen del contacto.

## Capacidades

- Control de equilibrio dinámico de un robot de 15 servos sobre un monociclo sin motor, ranura ni guía.
- Seguimiento de comandos de velocidad en el rango de ±0,25 m/s, con incrementos de 0,05 m/s mediante teclado.
- Cruce en ambos sentidos (hacia delante y hacia atrás) entre dos azoteas separadas por 2,7 m.
- Arranque desde reposo con una secuencia de dos pulsaciones de tecla separadas 200 ms.
- Parada bajo petición (tecla Espacio) y mantenimiento de equilibrio en reposo cuando no se indica velocidad.
- Control del pico (teclas O y K) para abrir y cerrar la sujeción de la pértiga.
- Estimación interna de progreso mediante odometría de pedaleo.
- Ejecución de pruebas automáticas sin visor (`--test` y `test_highwire.py`).
- No dispone de capacidades de generación de texto, visión, audio ni tool calling.

## Casos de uso

- Investigación en control de equilibrio sobre superficies deformables: el modelo permite reproducir en MuJoCo un cruce sobre un cable flexible con flecha variable y estudiar la robustez de la política ante perturbaciones de velocidad y arranques retardados.
- Evaluación de observabilidad parcial: sirve para analizar hasta qué punto una política puede controlar el equilibrio sin acceso a la posición del cable, la pose de la pértiga ni datos de contacto, usando solo IMU, articulaciones y memoria.
- Banco de pruebas de locomoción con monociclo: el escenario `highwire.xml` y el runner permiten experimentar con dinámica de servos a 200 Hz y contactos a 600 Hz antes de trasladar controladores a hardware real.
- Docencia y divulgación en robótica: los vídeos de cruce hacia delante, hacia atrás y arranque con teclado, junto con el visor interactivo, facilitan demostraciones reproducibles en CPU.
- Desarrollo de métricas de éxito en tareas de cruce y aterrizaje: la prueba completa (contacto sostenido del neumático, agarre, desviación lateral y menos de 5 cm de movimiento en los últimos dos segundos) sirve como referencia para diseñar evaluaciones propias.
- Generación de datos sintéticos de episodios de equilibrio: ejecutando el runner con distintas velocidades y retardos se pueden registrar trayectorias y estados para entrenar o validar otras políticas.
- Comparación de controladores en un mismo entorno: el escenario y el protocolo de pruebas permiten enfrentar políticas alternativas bajo las mismas condiciones de cable, pértiga y servos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los del autor: en las ejecuciones registradas con semilla 0, el pato alcanzó la azotea opuesta y se detuvo con peticiones de +0,10 y −0,10 m/s; de 32 arranques retardados distintos, llegó a la azotea lejana 29 veces y superó una vez la prueba completa de cruce y parada.

## Requisitos de hardware

- Inferencia en CPU: la simulación local de MuJoCo se ejecuta en CPU; el visor requiere pantalla y OpenGL.
- VRAM estimada: no aplica; el repositorio ocupa 0,1 GB y el modelo es un ONNX de control, no un modelo de lenguaje.
- GPU recomendadas: no se especifican; no se requiere GPU para la simulación.
- GPU de consumo: no es necesaria; cualquier CPU capaz de ejecutar MuJoCo a 50 Hz de política, 200 Hz de motores y 600 Hz de contactos es suficiente.
- Opciones de despliegue: Python 3.12 con `uv` y las dependencias de `requirements.txt`; en macOS se usa `mjpython` para el visor interactivo; `--test` ejecuta sin visor.
- Latencia y throughput: la política corre a 50 Hz; no se publican cifras de latencia ni de rendimiento en tiempo real.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de control para Microduck ni con controladores de equilibrio sobre monociclo o cable. El propio autor enlaza otro modelo relacionado, Microduck on a unicycle (https://huggingface.co/bluepanda/microduck-unicycle), orientado a terreno llano, pero no se ofrecen datos comparativos de parámetros, contexto ni rendimiento.

## Limitaciones y advertencias

- El aterrizaje es poco fiable: solo 1 de 32 arranques retardados superó la prueba completa de cruce y parada, aunque 29 llegaron a la azotea opuesta.
- Es un experimento de simulación; no hay evidencia de transferencia a hardware real.
- La velocidad real varía respecto a la solicitada.
- El controlador no observa el ángulo de rueda simulado, la posición del cable, la pose de la pértiga, datos de contacto ni posición global, lo que limita su robustez.
- El escenario tiene aproximaciones físicas: contacto cilíndrico para el neumático, pies que se solapan con los pedales y silla y pértiga dependientes del contacto.
- El simulador oficial en navegador no incluye esta escena de azoteas, el monociclo ni la configuración de 15 servos; es necesario descargar el repositorio completo.
- Restricciones de licencia: el código y el XML están bajo Apache 2.0, pero las mallas y los vídeos renderizados están bajo CC BY-NC-SA 4.0, lo que restringe el uso comercial de esos activos.
- No se documentan sesgos, idiomas ni riesgos de alucinación por no tratarse de un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bluepanda/microduck-unicycle-highwire
- Modelo relacionado (monociclo en terreno llano): https://huggingface.co/bluepanda/microduck-unicycle
- Repositorio de origen de la descripción del robot: https://github.com/pollen-robotics/microduck_rl/tree/5cb94acc14fdaeca0e0e2b20e076b18761db0aaf
- Licencia Apache 2.0: https://huggingface.co/bluepanda/microduck-unicycle-highwire/blob/main/LICENSE
- Términos de las mallas: https://huggingface.co/bluepanda/microduck-unicycle-highwire/blob/main/LICENSE-MODELS.md
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de cruce hacia delante: https://huggingface.co/bluepanda/microduck-unicycle-highwire/blob/main/replay.mp4
- Vídeo de cruce hacia atrás: https://huggingface.co/bluepanda/microduck-unicycle-highwire/blob/main/videos/reverse.mp4
- Vídeo de arranque con teclado: https://huggingface.co/bluepanda/microduck-unicycle-highwire/blob/main/videos/keyboard.mp4
- Mallas del escenario: https://huggingface.co/bluepanda/microduck-unicycle-highwire/tree/main/assets
