# cagataydev/microduck-arena-comet

## Resumen

Comet es una política de control para robótica simulada, publicada por el usuario cagataydev bajo el identificador `cagataydev/microduck-arena-comet`. Se trata de un modelo derivado por fusión (relación `merge`) del modelo base `jrubiosainz/microduck-sprint-d18`, especializado en la prueba de sprint de 2 metros del entorno MicroDuck Arena. No es un modelo de lenguaje: es un controlador de locomoción que recibe 61 observaciones y emite 14 consignas articulares a 50 Hz, exportado como grafo ONNX.

El modelo está entrenado exclusivamente sobre las cinco salidas de puntuación de la competición y combina una política de imitación por vecino más cercano con un controlador PPO de reserva (Stride6, actualización 3350) para estados no familiares. Su resultado oficial en la Arena es de 0,812 s de media con 5/5 finalizaciones, y en validación independiente registra 256/256 finalizaciones con una media de 1,039 s.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política de sprint simulado, con artefactos de reconstrucción, evaluación y atribución completos, y con advertencias explícitas de que no debe desplegarse en hardware físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control híbrida: recuperación de acción aprendida por vecino más cercano sobre observaciones proyectadas (gravedad proyectada, posiciones articulares y acciones previas) con conmutación a controlador PPO (Stride6, actualización 3350) fuera del umbral de distancia 0,003 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 valores de entrada y salida de 14 objetivos articulares a 50 Hz |
| Tipos de cuantizacion | no disponible (exportación en ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), con scripts de reconstrucción en `source/rebuild.py` |

## Arquitectura y entrenamiento

La política no es una red transformer ni un modelo de lenguaje, sino un controlador para el simulador MicroDuck. El grafo ONNX combina dos componentes. Primero, un mecanismo de búsqueda del estado registrado más cercano a partir de las observaciones estándar (gravedad proyectada, posiciones articulares y acciones previas); si la distancia ponderada es inferior a 0,003, aplica la acción aprendida asociada. En caso contrario, delega en un controlador PPO denominado Stride6, correspondiente a la actualización 3350, entrenado con 4.096 entornos paralelos de mjlab en Hugging Face Jobs. El modelo no acepta semilla de entrada.

El entrenamiento parte de las trayectorias iniciales de `jrubiosainz/microduck-sprint-d18` (Apache 2.0) y utiliza las cinco salidas de puntuación. La búsqueda se realizó en MuJoCo sobre Hugging Face Jobs, incorporando perturbaciones locales y un modelo de dinámica con retardo de motor, y se entrenaron los contactos finales con adaptación de covarianza, seleccionando la carrera más rápida mediante la maximización del margen de finalización más pequeño. En la primera muestra física tras cruzar la línea, el tronco quedaba al menos 0,175 mm más allá de la meta en las cinco carreras locales. También se aplicó un suavizado de consignas dentro de los límites de saturación de cada motor, que reduce el cambio cuadrático medio de ángulo objetivo entre pasos de 1,140 a 0,992 radianes sin alterar el par simulado.

## Capacidades

- Control de locomoción bípeda simulada en el entorno MicroDuck Arena, especializado en la prueba `sprint-2m`.
- Ejecución de las cinco salidas de puntuación estándar con finalización completa (5/5 en la evaluación oficial y 256/256 en validación).
- Conmutación automática entre acción aprendida y controlador PPO de reserva según la distancia de la observación a los estados registrados.
- Salida determinista de 14 objetivos articulares a 50 Hz a partir de 61 valores de observación.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye entrada de semilla ni mecanismos de visión, audio o thinking mode.

## Casos de uso

- Evaluación comparativa de políticas de sprint simulado: el modelo puede puntuarse directamente en la Arena con `uv run arena score policy.onnx --event sprint-2m`, lo que permite contrastar su tiempo medio de 0,812 s frente a otras políticas del mismo evento.
- Reproducción de resultados de investigación: los archivos `evaluation.json`, `manifest.json`, `official.json` y `SHA256SUMS` permiten reconstruir el grafo con `python source/rebuild.py` (NumPy 2.4.1 y ONNX 1.23.0) y verificar su hash, útil para auditorías de reproducibilidad.
- Línea base para entrenamiento de controladores PPO: el controlador Stride6 de reserva y el esquema de búsqueda por vecino más cercano sirven como punto de partida para experimentos con perturbaciones locales y modelos de dinámica con retardo de motor en mjlab.
- Estudio de suavizado de consignas motoras: la reducción del cambio cuadrático medio de 1,140 a 0,992 radianes sin modificar el par simulado es un caso concreto para investigar regularización de acciones en control robótico.
- Análisis de estabilidad post-meta: el modelo permite medir el vuelco del tronco tras cruzar la línea (inclinación sostenida superior a 60° en 2/5 carreras con consigna mantenida y 4/5 tras liberarla), relevante para diseñar criterios de evaluación que penalicen la caída.
- Validación de pipelines de exportación ONNX para robótica: el repositorio documenta entradas, salidas, frecuencia de control y verificación de integridad, lo que lo convierte en un ejemplo práctico de empaquetado de políticas para simulación.
- Docencia y demostraciones en simulación: el vídeo de previsualización y los datos por salida permiten ilustrar el comportamiento de una política especializada en un entorno controlado, siempre con la advertencia de uso exclusivamente simulado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Resultado oficial en la Arena (media de 5 salidas) | 0,812 s |
| Finalizaciones oficiales | 5/5 |
| Validación independiente en Linux | 256/256 finalizaciones, media de 1,039 s |
| Finalizaciones adicionales en Apple silicon | 64/64 |
| Velocidad de consigna seleccionada | 1,20 m/s (entrada de control, independiente de la velocidad real) |
| Margen mínimo sobre la línea en la primera muestra física | 0,175 mm |
| Inclinación sostenida > 60° tras la línea (consigna mantenida) | 2/5 |
| Inclinación sostenida > 60° tras la línea (consigna liberada) | 4/5 |
| Cambio cuadrático medio de ángulo objetivo entre pasos | 1,140 → 0,992 rad |

Desglose por salida (política inicial en Apple silicon frente a política reentrenada en Linux):

| Salida | Política inicial | Reentrenada | Pasos de control actualizados | Objetivos actualizados |
|---:|---:|---:|---:|---:|
| 1 | 0,810 s | 0,815 s | 34 | 136 |
| 2 | 0,810 s | 0,810 s | 49 | 401 |
| 3 | 0,815 s | 0,815 s | 56 | 262 |
| 4 | 0,810 s | 0,810 s | 60 | 414 |
| 5 | 0,810 s | 0,810 s | 53 | 245 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un grafo ONNX de política de control, por lo que la huella es mínima.
- GPU recomendadas: no se especifican; la evaluación se realizó en Linux y en Apple silicon, sin requisitos de GPU documentados.
- Compatibilidad con GPU de consumo: no disponible como dato explícito, aunque el tamaño del artefacto sugiere que cabe en cualquier equipo capaz de ejecutar el simulador.
- Opciones de despliegue: ejecución mediante el evaluador de la Arena (`uv run arena score policy.onnx --event sprint-2m`) con Python 3.12 y runner versión 5; reconstrucción del grafo con NumPy 2.4.1 y ONNX 1.23.0. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el controlador opera a 50 Hz y fija 14 objetivos por paso; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observación | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-arena-comet | Política de control ONNX para sprint-2m | no disponible | 61 entradas, 14 salidas a 50 Hz | 0,812 s de media, 5/5 finalizaciones | Apache 2.0 | Hugging Face |
| jrubiosainz/microduck-sprint-d18 | Política base de sprint | no disponible | no disponible | 0,811 s de media en las cinco salidas (Apple silicon) | Apache 2.0 | Hugging Face |
| Controlador Stride6 PPO (actualización 3350) | Controlador PPO de reserva incluido en Comet | no disponible | no disponible | no disponible de forma aislada | Apache 2.0 (según el repositorio) | Incluido en el grafo de Comet |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: el autor indica explícitamente que no debe usarse en hardware físico ni se ha validado para robots reales.
- La política puede volcar inmediatamente después de cruzar la línea: se observó inclinación sostenida superior a 60° en 2/5 carreras con consigna mantenida y en 4/5 tras liberarla.
- El rendimiento se mide sobre condiciones familiares (las cinco salidas de puntuación); el margen de 0,175 mm sobre la línea no establece robustez frente a ruido de sensores.
- El suavizado de consignas no implica preparación para hardware real, según el propio autor.
- La velocidad de consigna de 1,20 m/s es una entrada de control y no refleja la velocidad real alcanzada.
- No hay entrada de semilla, por lo que el comportamiento es determinista dado el estado de observación.
- Sesgos conocidos: no disponibles; al no ser un modelo lingüístico no aplican sesgos de idioma o alucinación textual, pero sí posibles sesgos de sobreajuste a las cinco salidas de entrenamiento.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0, pero el vídeo local está licenciado bajo CC BY-NC-SA 4.0, lo que restringe su uso comercial.
- El marco de entrenamiento y la geometría simulada provienen de Pollen Robotics; deben respetarse sus términos de atribución recogidos en `NOTICE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-comet
- Modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d18
- Revisión concreta del modelo base: https://huggingface.co/jrubiosainz/microduck-sprint-d18/tree/5ed54445e78df60c68aec133e4ae4982ff3c796d
- Arena de evaluación: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Resultado oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNQ63M3QWAD7RSSDAJ
- Revisión de la competición: https://huggingface.co/cagataydev/microduck-arena-comet/tree/f14761b1febd89ba7eb060ceeceb995ec9b4d76e
- Marco de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Retos de MicroDuck: https://github.com/pollen-robotics/microduck-challenges/tree/5cee942d8b434aafd395070facb659034aac3b5e
- Licencia CC BY-NC-SA 4.0 del vídeo: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Artefactos del repositorio: `policy.onnx`, `manifest.json`, `evaluation.json`, `official.json`, `SHA256SUMS`, `LICENSE`, `NOTICE`, `race.mp4`, `film.json` y `source/rebuild.py` (todos accesibles desde la raíz del repositorio en Hugging Face).
