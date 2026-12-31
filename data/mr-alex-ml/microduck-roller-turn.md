# Mr-Alex-ml/microduck-roller-turn

## Resumen

Microduck roller turn es una política de aprendizaje por refuerzo para el robot bípedo Microduck de Pollen Robotics equipado con patines de ruedas. Desarrollada por el usuario Mr-Alex-ml como un fine-tuning de `tinkerloop/microduck-roller-stride`, la política amplía las capacidades de su modelo base: además de desplazarse hacia delante, es capaz de girar hasta 150 grados en cualquier dirección, mantener una trayectoria recta y conservar la cabeza levantada para que la cámara del robot encare el camino.

El modelo se distribuye como un único archivo `policy.onnx` que recibe 65 observaciones y devuelve 15 acciones a 50 Hz. No es una política de marcha genérica intercambiable: cinco de sus entradas tienen un significado nuevo (error de rumbo, reloj del ciclo de movimiento y flags de giro pequeño y grande) que deben calcularse a partir de la orientación del cuerpo y el rumbo deseado mediante el script `steering.py`.

Su relevancia es experimental: es un ejemplo de entrenamiento en simulación con MuJoCo Warp y mjlab (PPO, 4096 entornos en paralelo, 1600 iteraciones) sobre un robot de bajo coste, y su autor advierte explícitamente de que nunca se ha probado en hardware real. Las métricas publicadas son exclusivamente de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (reinforcement learning, PPO); arquitectura de red concreta no disponible |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (control reactivo: 65 observaciones por paso, 50 Hz) |
| Tipos de cuantizacion | No disponible; se publica directamente como ONNX sin cuantizar documentada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones incluido) |

## Arquitectura y entrenamiento

La política se entrenó con PPO en el simulador mjlab (MuJoCo Warp), con 4096 instancias del Microduck en paralelo durante 1600 iteraciones. El punto de partida fue la política `tinkerloop/microduck-roller-stride`, que solo sabía patinar hacia delante: los pesos asociados a las nuevas entradas se inicializaron a cero, de modo que al comienzo el comportamiento era idéntico al modelo base y la política aprendió los giros de forma incremental.

La interfaz mantiene el formato estándar del proyecto `microduck_rl`: 65 observaciones y 15 acciones a 50 Hz con escala de acción 1,0. Las entradas nuevas son `obs[53]` (error de rumbo en radianes, en ±0,5, positivo significa girar a la izquierda), `obs[58]` y `obs[59]` (seno y coseno del reloj del ciclo de movimiento actual), `obs[60]` (giro pequeño: 1 izquierda, −1 derecha, 0 ninguno) y `obs[61]` (giro grande). El script `steering.py`, Python puro sin dependencias de simulador, convierte un rumbo deseado en esas cinco entradas.

## Capacidades

- Locomoción bípeda sobre patines de ruedas en simulación: patinaje alternando una pierna cada vez.
- Giros de hasta 150 grados en cualquier dirección (se reportan giros de 15, 30, 90 y 150 grados con error de rumbo máximo de 1 grado).
- Mantenimiento de trayectoria recta a unos 0,6 m/s en velocidad de crucero.
- Estabilización de la cabeza para que la cámara apunte 8–11 grados por debajo de la horizontal.
- Recuperación ante perturbaciones moderadas: 8 caídas en 40 pruebas con empujes de 0,5 m/s cada 2 s durante 13 s de recorrido.
- Arranque desde parado sin caídas: 0 caídas en 100 intentos.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni音频: es una política de control motor, no un modelo de lenguaje.
- No soporta cambio de velocidad ni frenado (limitaciones declaradas por el autor).

## Casos de uso

- Investigación en locomoción robótica: servir de referencia reproducible para estudiar cómo una política de patinaje hacia delante aprende giros mediante fine-tuning con inicialización a cero de las nuevas entradas.
- Navegación por circuitos marcados en simulación: el robot puede seguir una ruta con consignas de giro de 15 a 150 grados, útil para evaluar seguimiento de rumbo con error inferior a 1 grado.
- Validación de cámara embarcada: como la cabeza se mantiene con la cámara 8–11 grados bajo el horizonte, la política sirve para probar pipelines de percepción con vistas en primera persona del robot.
- Banco de pruebas de robustez ante perturbaciones: los empujes controlados de 0,5 m/s permiten comparar estrategias de recuperación y medir tasas de caída.
- Desarrollo de capas de control superiores: `steering.py` y la interfaz de observaciones son el punto de integración para añadir control de velocidad, frenado o joystick, tal como plantea la sección "Next" de la model card.
- Base para pruebas en hardware: portar `steering.py` y la política ONNX a un Microduck real usando el giroscopio para estimar el rumbo (con el caveat de deriva) y ejecutar tests con el robot sujeto y corte de corriente preparado.

## Benchmarks y rendimiento

Resultados medidos en simulación, sin ruido de exploración y con fricción de rueda de 0,0005 N·m:

| Medida | Resultado |
|---|---|
| Error de rumbo tras giros de 15°, 30°, 90° y 150° | como máximo 1° |
| Velocidad en recta | unos 0,6 m/s |
| Caídas desde parado | 0 en 100 |
| Caídas con empujes de 0,5 m/s cada 2 s (recorridos de 13 s) | 8 en 40 |
| Elevación de la rueda delantera en giro grande (ángulo pico del pie) | 18° izquierda, 18° derecha |
| Dirección de la cámara | 8–11° bajo el horizonte |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y la política ONNX es de tamaño reducido (65 entradas, 15 salidas), por lo que cabe en CPU.
- GPU recomendadas: no aplica; el entrenamiento se realizó con MuJoCo Warp, pero la inferencia publicada se ejecuta en el simulador de Pollen Robotics sin GPU dedicada documentada.
- Cabe en GPU consumer: sí, con toda probabilidad, aunque no se documenta requisito alguno.
- Opciones de despliegue: el flujo oficial es clonar `pollen-robotics/microduck_rl` (commit 5cb94ac), descargar el modelo con `hf download tinkerloop/microduck-roller-turn` y ejecutar `python play.py --repo ../microduck_rl` (ventana con flechas izquierda/derecha, o `--headless` para ruta fija). En macOS se indica usar `mjpython`. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: la política se ejecuta a 50 Hz (paso de 0,02 s); no se publican latencias absolutas ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Capacidad | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mr-Alex-ml/microduck-roller-turn | Política RL sobre patines | Avance, giros de hasta 150°, mantenimiento de rumbo | Apache 2.0 | Hugging Face, ONNX, solo simulación |
| tinkerloop/microduck-roller-stride | Política RL sobre patines (modelo base) | Solo avance hacia delante | No disponible en la información | Hugging Face |
| Políticas de marcha de `microduck_rl` (Pollen Robotics) | Políticas RL de marcha | Caminar sin patines | Apache 2.0 (código) | GitHub `pollen-robotics/microduck_rl` |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a capacidades y disponibilidad.

## Limitaciones y advertencias

- Solo simulación: el autor advierte de que nunca se ha probado en un Microduck real. Si se prueba en hardware, debe sujetarse el robot y tenerse previsto el corte de corriente.
- Los giros no son inmediatos: el robot primero rueda hasta el punto adecuado de su ciclo, lo que puede tardar hasta 2,8 s.
- Los empujes fuertes siguen derribándolo: una caída en cinco recorridos en la prueba de perturbaciones.
- A veces añade un giro pequeño para corregir el rumbo.
- El patinaje no está completo: en los giros, el pie trasero está en el aire el 71% del tiempo que debería y el delantero el 59%.
- No puede frenar ni seguir una velocidad solicitada.
- Las ruedas están idealizadas: se sustituyeron las mallas facetadas originales por elipsoides suaves y la fricción del rodamiento es una estimación; para la política anterior, ese parámetro cambiaba mucho la velocidad.
- Necesita la dirección del cuerpo: en simulación es exacta, pero en un robot real provendría del giroscopio y derivaría lentamente.
- No es una política de marcha intercambiable: cinco entradas tienen un significado distinto al estándar y requieren el cálculo de `steering.py`.
- Los checkpoints de entrenamiento no se incluyen, de modo que reentrenar desde cero no ha sido probado por el autor.
- Los comentarios de los archivos de entrenamiento están en ruso.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no tiene aplicación comercial directa mientras no se valide en hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mr-Alex-ml/microduck-roller-turn
- Modelo base: https://huggingface.co/tinkerloop/microduck-roller-stride
- Vídeos del autor: https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/turns.mp4 , https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/turns_closeup_half_speed.mp4 , https://huggingface.co/tinkerloop/microduck-roller-turn/resolve/main/media/robot_camera_half_speed.mp4
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Código de entrenamiento y simulador: https://github.com/pollen-robotics/microduck_rl
- Simulador mjlab: https://github.com/mujocolab/mjlab
