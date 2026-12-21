# cagataydev/microduck-arena-camber

## Resumen

Camber es una política de control para robótica ("microduck-policy") publicada por el usuario cagataydev en Hugging Face, especializada en la modalidad "Roller Sprint 2 m" del entorno de simulación MicroDuck Arena de Pollen Robotics. No es un modelo de lenguaje: es un grafo ONNX que mapea 61 valores de observación (gravedad proyectada, posiciones articulares y acción previa) a 14 objetivos articulares a 50 Hz, entrenado para completar las cinco salidas estándar del circuito en el menor tiempo posible.

Deriva por fusión ("merge") del modelo base jrubiosainz/microduck-game-roller (Apache 2.0) y combina una política entrenada con PPO (denominada Snap PPO) para estados alejados de las observaciones de entrenamiento con un controlador de retroalimentación para estados cercanos. El resultado oficial registrado en la Arena es de 1,007 s de media con 5/5 llegadas a meta.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política de locomoción sobre patines pasivos en simulación, con artefactos de reconstrucción y evaluación incluidos. El propio autor advierte que la política vuelca ("tip") tras cruzar la línea y que el export no debe usarse en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en grafo ONNX (sin arquitectura de red neuronal detallada en la información disponible); combina política entrenada con PPO y controlador de retroalimentación |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 61 valores de observación; salida de 14 objetivos articulares a 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (policy.onnx) |

## Arquitectura y entrenamiento

El modelo es una política de control para el robot MicroDuck en el entorno de simulación de Pollen Robotics. La entrada son 61 valores que incluyen gravedad proyectada, posición articular y acción previa; la salida son 14 objetivos articulares a 50 Hz. El grafo ONNX sigue estados próximos a las observaciones de entrenamiento y recurre a un controlador de retroalimentación Snap PPO en el resto de estados. El entrenamiento se realizó sobre las cinco salidas estándar del circuito, partiendo de trayectorias derivadas del modelo roller de jrubiosainz, y la selección se hizo por tiempo total de carrera.

Según la model card, se compararon dobles empujes con brazadas coordinadas en tijera a varias cadencias sobre patines pasivos, optimizando la retroalimentación de contacto de cuerpo completo y el momento de saturación de los motores, usando Keel (entrada previa del autor) y ramas de búsqueda anteriores como condiciones iniciales. El repositorio incluye los ficheros de reconstrucción (`source/rebuild.py`, con NumPy 2.4.1 y ONNX 1.23.0) que regeneran el grafo y verifican su SHA-256 frente a la evaluación. El marco de entrenamiento es microduck_rl de Pollen Robotics.

## Capacidades

- Control de locomoción sobre patines pasivos en simulación para la modalidad Roller Sprint 2 m.
- Ejecución de las cinco salidas estándar del circuito con 5/5 llegadas a meta y 1,007 s de media en la evaluación oficial de la Arena.
- Generalización limitada: 256/256 llegadas en una validación independiente con media de 1,457 s, y 64/64 en ejecuciones adicionales sobre Apple silicon.
- Controlador de retroalimentación Snap PPO para estados fuera de la distribución de entrenamiento.
- Comando de avance seleccionado de 0,30 m/s como entrada de control (independiente de la velocidad real).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión: es un artefacto de control numérico.

## Casos de uso

- Evaluación comparativa en MicroDuck Arena: la política se puntúa con `uv run arena score policy.onnx --event roller-sprint-2m` dentro del checkout de la Arena, lo que permite contrastar tiempos y tasas de finalización frente a otras entradas de la competición.
- Reproducción de experimentos de locomoción: el repositorio incluye `source/rebuild.py` y los ficheros de evaluación para regenerar el grafo ONNX y verificar su integridad mediante SHA-256, útil en estudios de reproducibilidad.
- Línea base para entrenamiento por RL: al partir de jrubiosainz/microduck-game-roller y documentar los cambios respecto a Keel, sirve como punto de partida para nuevas políticas en el mismo entorno.
- Investigación sobre control híbrido: ejemplifica la combinación de una política PPO con un controlador de retroalimentación para estados fuera de distribución, un patrón aplicable a otros entornos de simulación.
- Pruebas de robustez en simulación: los datos de validación (256 salidas, 64 ejecuciones en Apple silicon) permiten analizar la varianza de tiempos y la tasa de caídas del controlador.
- Análisis de estabilidad post-meta: la model card documenta que la inclinación supera 60° de forma sostenida en 5/5 ejecuciones tras cruzar la línea, lo que convierte al modelo en un caso de estudio sobre políticas que optimizan velocidad a costa de la estabilidad.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tiempo medio oficial (5 salidas estándar, Arena) | 1,007 s |
| Llegadas a meta (evaluación oficial) | 5/5 |
| Validación independiente en Linux (256 salidas) | 256/256 llegadas, media 1,457 s |
| Ejecuciones adicionales en Apple silicon | 64/64 llegadas |
| Salida 1 (política inicial / reentrenada) | 1,055 s / 1,015 s |
| Salida 2 (política inicial / reentrenada) | 1,055 s / 1,020 s |
| Salida 3 (política inicial / reentrenada) | 1,020 s / 0,995 s |
| Salida 4 (política inicial / reentrenada) | 1,035 s / 0,995 s |
| Salida 5 (política inicial / reentrenada) | 1,035 s / 1,010 s |
| Estabilidad tras la línea (inclinación > 60° sostenida) | 5/5 con comando mantenido y 5/5 tras liberar |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un grafo ONNX de política de control con entrada de 61 valores y salida de 14 objetivos, por lo que la huella de memoria es mínima.
- GPU recomendadas: no se especifican; la evaluación oficial se ejecutó en Linux y el autor menciona ensayos en Apple silicon.
- Cabe en cualquier GPU consumer: sí, previsiblemente, dado el tamaño reducido del grafo, aunque no se publican requisitos formales.
- Opciones de despliegue: ejecución mediante el evaluador de MicroDuck Arena (`uv run arena score policy.onnx --event roller-sprint-2m`) con Python 3.12 y runner versión 5; reconstrucción del grafo con NumPy 2.4.1 y ONNX 1.23.0.
- Latencia y throughput: el controlador opera a 50 Hz (14 objetivos por paso); no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Licencia | Resultado publicado |
|---|---|---|---|---|
| cagataydev/microduck-arena-camber | Política ONNX (PPO + feedback) | jrubiosainz/microduck-game-roller | Apache 2.0 | 1,007 s, 5/5 en la Arena |
| cagataydev/microduck-arena-keel | Política ONNX (entrada previa del autor) | No disponible | No disponible | No disponible en la información proporcionada |
| jrubiosainz/microduck-game-roller | Política roller (modelo base) | No disponible | Apache 2.0 | No disponible en la información proporcionada |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con otras alternativas fuera de este linaje.

## Limitaciones y advertencias

- El modelo está destinado exclusivamente a simulación: la model card indica explícitamente que no ha sido validado para robots físicos y pide mantener este export fuera de hardware.
- Inestabilidad tras la línea de meta: en 5/5 ejecuciones la inclinación supera 60° de forma sostenida, tanto manteniendo el comando como tras liberarlo; la política puede volcar inmediatamente después de cruzar.
- Generalización limitada: aunque se registran 256/256 y 64/64 llegadas en validaciones, el autor no afirma que los tiempos de carrera se transfieran a otras condiciones.
- Dependencia de la versión del entorno: el resultado oficial solo lo fija la Arena, con Python 3.12 y runner versión 5; otras versiones pueden alterar la puntuación.
- El comando de avance de 0,30 m/s es una entrada de control y no refleja la velocidad real; la CLI de carreras busca velocidades de comando y puede seleccionar otro valor.
- Sin datos de sesgos, alucinación o multilingüismo por no ser un modelo de lenguaje.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero el vídeo local del repositorio está bajo CC BY-NC-SA 4.0, lo que impide su uso comercial.
- El repositorio figura con tamaño 0.0 GB y sin descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-camber
- Modelo base: https://huggingface.co/jrubiosainz/microduck-game-roller
- Entrada previa del autor (Keel): https://huggingface.co/cagataydev/microduck-arena-keel
- Arena de evaluación: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABSR713RNF25MAAW5ZW
- Marco de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Vídeo de vista previa: https://huggingface.co/cagataydev/microduck-arena-camber/resolve/main/media/preview.mp4
- Ficheros de política y evaluación: https://huggingface.co/cagataydev/microduck-arena-camber/tree/main
