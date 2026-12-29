# lpettingill/microduck-forward-roll

## Resumen

Microduck forward roll es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot bípedo MicroDuck de Pollen Robotics. Desarrollada por el usuario lpettingill, la política ejecuta una voltereta hacia delante completa: el robot repliega la cabeza, rueda sobre ella y vuelve a quedar de pie en aproximadamente un segundo. Se distribuye como un único archivo `policy.onnx` con el normalizador de observaciones integrado.

El modelo es relevante porque demuestra que una política entrenada íntegramente en simulación con el recetario `Mjlab-Roulade-Flat-MicroDuck` de Pollen Robotics transfiere a hardware real: según el autor, se han completado al menos cuatro volteretas sobre un MicroDuck físico con recuperación rápida de la postura erguida. La política espera 65 observaciones, emite 15 acciones y se ejecuta a 50 Hz.

No es un modelo de lenguaje: es una política de robótica de muy pequeño tamaño (el repositorio ocupa 0,0 GB) con etiquetas `microduck-policy`, `robotics`, `reinforcement-learning`, `mjlab` y `onnx`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | No disponible (repositorio de 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observaciones de 65 dimensiones a 50 Hz |
| Tipos de cuantizacion | No disponible (formato ONNX listo para ejecución) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador integrado) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, activaciones, tamaño de cada capa). Se sabe que la política consume 65 observaciones sin normalizar (el normalizador está embebido en `policy.onnx`) y produce 15 acciones a 50 Hz, ejecutándose durante 2 segundos sin comandos externos.

El entrenamiento emplea el recetario `Mjlab-Roulade-Flat-MicroDuck` de Pollen Robotics sin modificaciones, entrenado desde cero con 4.096 patos simulados durante 4.000 rondas en una GPU en la nube. El diseño de la recompensa es de Pollen Robotics. Puntos destacados del proceso: el aprendizaje se disparó de forma abrupta (0 % de volteretas completadas en la ronda 250 frente a un 98 % en la ronda 500); las 3.500 rondas restantes apenas mejoraron la tasa de éxito pero sí la suavidad del movimiento. La versión publicada es la ronda 3750, elegida sobre la 3999 por ser ligeramente más suave y menos brusca. Los tres descensos abruptos en las curvas de entrenamiento corresponden a reinicios de la máquina de entrenamiento que reanudó desde el último guardado.

## Capacidades

- Ejecución de una voltereta hacia delante completa: repliegue de cabeza, rodadura y recuperación de la postura erguida en torno a 1 segundo.
- Control de 15 actuaciones a partir de 65 observaciones a 50 Hz.
- Robustez a la aleatorización de dominio: peso, fricción y ruido de sensores aleatorizados en cada intento simulado.
- Inferencia en tiempo real sobre el hardware MicroDuck mediante el comando `robotctl robot do forward-roll`.
- No dispone de generación de texto, visión, tool calling, razonamiento multilingüe ni capacidad de agente: no es un modelo de lenguaje.

## Casos de uso

- Demostración de aprendizaje por refuerzo en robótica: sirve como caso de estudio reproducible de la metodología Mjlab de Pollen Robotics, con los resultados completos disponibles en el directorio `results/` del repositorio.
- Validación de transferencia simulación-real: la política ha logrado al menos cuatro volteretas sobre un MicroDuck físico, por lo que es útil como referencia de hasta dónde llega la brecha sim-a-real en un robot bípedo pequeño.
- Investigación en control de locuciones acrobáticas: puede usarse como política base o punto de partida para estudiar estabilidad, suavidad y consumo de par durante movimientos no periódicos.
- Benchmarking de metodologías de robustez: las pruebas con 512 intentos aleatorizados permiten comparar técnicas de aleatorización de dominio frente a políticas de referencia como la de Pollen Robotics.
- Educación y divulgación: el vídeo de simulación y el de hardware real, junto con las curvas de entrenamiento, facilitan explicar cómo evoluciona una política de RL desde el fallo total hasta el éxito sostenido.
- Automatización de pruebas en banco de ensayos: la política puede ejecutarse a 50 Hz sin comandos externos durante 2 segundos, integrándose en scripts de validación de hardware de MicroDuck con `robotctl`.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan, con 512 intentos simulados por política y condiciones aleatorizadas (peso, fricción y ruido de sensores), la política publicada frente a la de Pollen Robotics:

| Métrica (512 intentos) | Esta política | Roll de Pollen |
|---|---|---|
| Volteretas que acaban de pie | 100 % | 97,9 % |
| Tiempo mediano hasta estar de pie | 1,08 s | 1,22 s |
| Brusquedad (menor es mejor) | 2,25° | 3,13° |
| Sacudida máxima mediana | 4,27 g | 4,41 g |
| Se levanta, se hunde y se vuelve a levantar | 0,2 % | 11,2 % |

Condiciones de la prueba: todos los intentos parten de pie; no se probaron empujones, pendientes ni alfombras en simulación. No se han publicado resultados en benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K) porque no aplican.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; por el tamaño del repositorio (0,0 GB) y la naturaleza de la política (65 entradas, 15 salidas), la inferencia es extremadamente ligera y cabe en cualquier dispositivo capaz de ejecutar ONNX.
- GPU recomendadas: no disponible; no se requiere GPU para inferencia, aunque el entrenamiento se realizó en una GPU en la nube alquilada.
- Cabe en GPU consumer: sí, con toda probabilidad, dado el tamaño mínimo del modelo; también en CPU.
- Opciones de despliegue: ejecución directa en el robot MicroDuck mediante la herramienta `robotctl` (`robotctl policy add forward-roll lpettingill/microduck-forward-roll`); en otros entornos se puede cargar `policy.onnx` con cualquier runtime ONNX (onnxruntime, etc.).
- Latencia y throughput: no disponibles; la política se ejecuta a 50 Hz durante 2 segundos por invocación.

## Comparativa con modelos similares

No hay disponible un conjunto de políticas comparables con especificaciones técnicas detalladas (parámetros, arquitectura). La única referencia cuantitativa es el «roll de Pollen» incluido en la model card:

| Aspecto | Esta política | Roll de Pollen |
|---|---|---|
| Origen | Entrenada desde cero por lpettingill con el recetario de Pollen | Referencia de Pollen Robotics |
| Tasa de éxito (512 intentos) | 100 % | 97,9 % |
| Tiempo mediano hasta estar de pie | 1,08 s | 1,22 s |
| Brusquedad | 2,25° | 3,13° |
| Se levanta, se hunde y se vuelve a levantar | 0,2 % | 11,2 % |
| Licencia | Apache 2.0 | No disponible |

## Limitaciones y advertencias

- La validación física es escasa: al menos cuatro volteretas sobre un único robot y un puñado de intentos; el autor lo califica explícitamente de «prometedor más que probado».
- En simulación no se probaron empujones, pendientes ni superficies como alfombras; la robustez fuera de las condiciones de entrenamiento (suelo plano, fricción aleatorizada) es desconocida.
- Riesgo físico para el hardware: cada voltereta carga todo el peso del pato sobre la cabeza; el autor recomienda despejar medio metro alrededor, usar suelo blando y comprobar que los cables de las patas están firmemente sujetos. Advierte de un conector de tobillo flojo y de que retrasa nuevas pruebas.
- El modelo no es un LLM: no tiene idiomas, contexto textual, tool calling ni capacidades de razonamiento simbólico; cualquier comparación con modelos de lenguaje carece de sentido.
- No se ha publicado información sobre sesgos, límites de generalización a otros robots o tareas distintas de la voltereta hacia delante.
- La licencia Apache 2.0 permite uso comercial, pero el código de entrenamiento subyacente (`microduck_rl`) es de Pollen Robotics, también Apache 2.0; el autor atribuye el diseño de la recompensa a Pollen Robotics.
- La política se ejecuta durante 2 segundos a 50 Hz sin comandos; no existe interfaz de parada intermedia documentada más allá de la del propio sistema `robotctl`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lpettingill/microduck-forward-roll
- Vídeo de simulación: https://huggingface.co/lpettingill/microduck-forward-roll/resolve/main/replay.mp4
- Vídeo en hardware real: https://huggingface.co/lpettingill/microduck-forward-roll/resolve/main/media/real-roll.mp4
- Resultados de entrenamiento: https://huggingface.co/lpettingill/microduck-forward-roll/tree/main/results
- Código de entrenamiento de Pollen Robotics (Apache 2.0): https://github.com/pollen-robotics/microduck_rl
