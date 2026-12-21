# cagataydev/microduck-arena-anchor

## Resumen

Anchor es una política de control para el reto de simulación "Tug of War" del entorno MicroDuck Arena, desarrollado por el usuario cagataydev. Se trata de un controlador especializado que compite contra el oponente congelado T20-500 de Pollen Robotics en un escenario de simulación de robótica tipo "tira y afloja" (tug-of-war), donde el objetivo es arrastrar al oponente hacia un foso para ganar terreno.

El modelo no es un modelo de lenguaje, sino una política de control en formato ONNX que recibe 61 valores de entrada (estado de articulaciones, velocidad angular, orientación y fase de comando) y produce 14 objetivos articulares a 50 Hz. Su relevancia radica en que demuestra una técnica de ajuste fino mediante regresión ridge sobre características coseno para refinar el comportamiento de un controlador base (Capstan), logrando una mejora medible en el score oficial del Arena.

El resultado oficial registrado es de 164.912 cm con 5/5 victorias por foso en los cinco arranques estándar, y en validaciones independientes logró 64/64 victorias por foso con una media de 149.652 cm. Es un modelo exclusivamente de simulación, sin validación en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control basada en red neuronal (regresión ridge sobre 384 características coseno con salida cúbica acotada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Anchor es una política de control especializada en simulación. Parte de los controladores base de Pollen Robotics (T20-500) y de los propios controladores del autor (Hammer, Snapback y Capstan). Para mejorar el rendimiento, se modificó el timing de la retirada y la postura en el borde del foso, comparando variaciones cortas de movimiento durante el asentamiento, correcciones motoras relativas a la posición articular medida y ajustes más finos en el instante de contacto con el suelo.

El entrenamiento consistió en recopilar la mejor demostración para cada uno de los cinco arranques estándar y entrenar un controlador único que aprende correcciones motoras a partir de esos ejemplos y de 64 ejemplos aleatorizados adicionales de la respuesta habitual de Capstan. La red añadida utiliza velocidad angular, orientación, posición y velocidad articular; un comando previo de giro de cabeza proporciona la fase. En cada fase se aplica regresión ridge para mapear 384 características coseno a correcciones en incrementos de 1/2048 de un comando articular. Una salida cúbica acotada suprime las correcciones débiles en posturas no familiares. El controlador no recibe semilla, lado de la arena, estado del oponente ni información del árbitro.

## Capacidades

- Control de robot en simulación para el reto tug-of-war del MicroDuck Arena.
- Generación de 14 objetivos articulares a 50 Hz a partir de 61 valores de entrada.
- Aprendizaje de correcciones motoras finas mediante regresión ridge sobre características coseno.
- Supresión de correcciones débiles en posturas no familiares mediante salida cúbica acotada.
- No recibe información del oponente ni del árbitro: opera únicamente con estado propio.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, visión ni tool calling.

## Casos de uso

- Evaluación de políticas de control en el MicroDuck Arena: Anchor se ejecuta con el comando `uv run arena score policy.onnx --event tug-of-war` para obtener una puntuación oficial en el entorno de simulación.
- Investigación en ajuste fino de controladores: la técnica de regresión ridge sobre características coseno con salida cúbica acotada puede servir como referencia para refinar políticas base en tareas de locomoción y manipulación simulada.
- Benchmarking de transferencia: los paneles de validación de 64 y 128 combates permiten medir la transferencia de una política entrenada en cinco arranques a arranques nuevos y comparar con controladores base como Capstan.
- Desarrollo de controladores para robótica simulada: el modelo sirve como punto de partida para experimentar con timing de retirada y postura en el borde de un foso en entornos de simulación física.
- Reproducción de experimentos: el repositorio incluye el script `source/arena4_tug_rebuild.py` para reconstruir y verificar el grafo ONNX con NumPy y ONNX instalados.
- Comparación de exportaciones: el panel de 48 combates descrito en la model card puede replicarse para seleccionar la mejor exportación de una política antes de fijar una versión oficial.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Score oficial (5 arranques estándar) | 164.912 cm, 5/5 victorias por foso |
| Rehearsal independiente Linux (5 arranques) | 164.912 cm, 5/5 victorias por foso |
| Validación separada (64 combates) | 64/64 victorias por foso, media 149.652 cm |
| Rehearsal ARM (5 arranques estándar) | +164.663 cm |
| Rehearsal ARM (64 combates nuevos) | 64/64 victorias, 64 por foso, 0 faltas |
| Ganancia sobre Capstan (arranques estándar) | +1.847 cm |
| Panel adicional (13 combates) | 13/13 victorias |
| Panel Linux (128 combates) | 128/128 victorias, 127 por foso, 0 faltas |
| Media en 128 combates Linux | +148.997 cm (vs +145.938 cm de Capstan) |
| Intervalo bootstrap 95% de la diferencia | -0.077 a +8.887 cm |

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y el modelo es un archivo ONNX de política de control, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; al ser una política de control de pequeña dimensión, puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamaño reducido del grafo ONNX.
- Opciones de despliegue: el runner oficial del MicroDuck Arena (`uv run arena score policy.onnx --event tug-of-war`) con Python 3.12 y runner versión 5; también es posible cargar el ONNX directamente con ONNX Runtime o NumPy para reconstruir el grafo.
- Latencia y throughput: no disponible; el control opera a 50 Hz según la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anchor (este modelo) | Política de control ONNX | 61 entradas, 14 salidas a 50 Hz | 164.912 cm, 5/5 foso (oficial) | no disponible | Hugging Face |
| Capstan | Política de control ONNX | no disponible | +145.938 cm en 128 combates Linux | no disponible | Hugging Face (cagataydev) |
| Hammer | Política de control ONNX | no disponible | no disponible | no disponible | Hugging Face (cagataydev) |
| Snapback | Política de control ONNX | no disponible | no disponible | no disponible | Hugging Face (cagataydev) |
| T20-500 (Pollen Robotics) | Política de control ONNX de referencia | no disponible | oponente congelado de referencia | no disponible | GitHub (pollen-robotics) |

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: no ha sido validado en robots físicos y la model card indica explícitamente que debe mantenerse en simulación.
- Entrenado con los cinco arranques puntuados: el resultado estándar mide rendimiento sobre esos mismos arranques, por lo que la transferencia debe evaluarse con los paneles separados (64 y 128 combates).
- El simulador puede contar una victoria aunque el pato esté tumbado sobre su plataforma; este movimiento incluye inclinaciones extremas y contacto con el suelo.
- El controlador no recibe semilla, lado de la arena, estado del oponente ni información del árbitro, lo que limita su adaptabilidad a condiciones no vistas.
- La salida cúbica acotada suprime correcciones débiles en posturas no familiares, lo que puede reducir la respuesta ante situaciones atípicas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas no disponibles: no aplica al no ser un modelo de lenguaje.
- El intervalo bootstrap del 95% para la diferencia frente a Capstan incluye valores negativos (-0.077 a +8.887 cm), por lo que la mejora no es concluyente en todos los arranques.
- El CLI del Arena busca velocidades de comando en las carreras, por lo que puede seleccionar una configuración distinta a la puntuada.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-arena-anchor
- Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNPS52DEEMCBM012HQ
- Repositorio de retos MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Oponente T20-500 de referencia: https://github.com/pollen-robotics/microduck-challenges/blob/5cee942d8b434aafd395070facb659034aac3b5e/src/microduck_challenges/tug_of_war/reference.onnx
- Hammer: https://huggingface.co/cagataydev/microduck-arena-hammer
- Snapback: https://huggingface.co/cagataydev/microduck-arena-snapback
- Capstan: https://huggingface.co/cagataydev/microduck-arena-capstan
- Revision de competicion: https://huggingface.co/cagataydev/microduck-arena-anchor/tree/aea091ab324a46f86d257f7cb0ef2c3465cb29aa
