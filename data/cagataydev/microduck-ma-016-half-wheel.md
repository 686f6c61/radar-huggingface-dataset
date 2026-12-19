# cagataydev/microduck-ma-016-half-wheel

## Resumen

Half Wheel es una política de coordinación multiagente entrenada con MAPPO para un equipo de cuatro robots MicroDuck en el simulador MuJoCo. Forma parte de la colección MicroDuck Multi Agent del autor cagataydev (posición 16 de 50) y se presenta como un ejercicio de orquestación de equipo: los cuatro robots deben recorrer media vuelta alrededor de un cuadrado en dos giros de 90 grados, manteniendo la formación en cada giro.

El modelo es un fine-tuning de `cagataydev/microduck-team-crossing` que añade nuevas entradas al actor (inicialmente con peso cero) para manejar la nueva tarea. El actor es compartido por los cuatro robots y opera a 2,5 Hz ajustando rumbo y velocidad, mientras que un rastreador de rumbo y la marcha congelada Pollen VelStand traducen esas decisiones a objetivos articulares a 50 Hz. MuJoCo corre a 200 Hz con retardo de servo y holgura mecánica.

Su relevancia es acotada pero clara: demuestra un pipeline completo de aprendizaje por refuerzo multiagente (MAPPO con crítico centralizado, actor compartido, aleatorización física y evaluación con semillas fijas) publicado con pesos, código fuente, informe de puntuación y reproducción en vídeo. No es un modelo de lenguaje ni un modelo de propósito general: es un coordinador de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multiagente (actor compartido + crítico central) entrenada con MAPPO sobre MuJoCo; no es un transformer |
| Parametros totales | No disponible (el repositorio ocupa 0,0 GB; pesos en `actor.npz` y `critic.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el actor observa el estado actual a 2,5 Hz (objetivo local, movimiento propio, posiciones y velocidades relativas de tres compañeros, vectores objetivo anunciados y reloj de fase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | `actor.npz` (NumPy, cargar con `allow_pickle=False`), `critic.pt` (PyTorch) y `velstand.onnx` (ONNX Runtime) para la marcha |

## Arquitectura y entrenamiento

El sistema se compone de tres capas. En la capa superior, un actor con parámetros compartidos entre los cuatro robots decide rumbo y velocidad a 2,5 Hz. Cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores objetivo que estos anuncian y un reloj de fase. Durante el entrenamiento, un crítico central ve las cuatro poses, velocidades y metas. En la capa intermedia, un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz. En la capa inferior, MuJoCo simula a 200 Hz con retardo de servo y holgura.

El entrenamiento usa MAPPO con 24 actualizaciones de 24 y 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La aleatorización física incluye fricción del suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y variación aleatoria de posición inicial, marcas, rumbo y retardo de motor. El punto de partida es `microduck-team-crossing`, con las nuevas entradas inicialmente a peso cero.

## Capacidades

- Coordinación de cuatro robots para recorrer media vuelta alrededor de un cuadrado en dos giros de 90 grados (13,6 s nominales).
- Mantenimiento de formación: cada robot debe estar a menos de 8,5 cm de su marca en cada plazo.
- Gestión de contacto: un solo contacto entre robots o un eje vertical del tronco muestreado a 0,75 o menos invalida toda la ejecución.
- Control de rumbo y velocidad a 2,5 Hz con seguimiento articular a 50 Hz mediante la marcha Pollen VelStand.
- Observación de intenciones de compañeros (vectores objetivo anunciados) y sincronización por reloj de fase.
- Reproducción determinista con semillas fijas (83100–83115) y aleatorización física.
- No soporta tool calling, agentes de lenguaje, visión, audio ni capacidades multilingües: es un controlador de simulación.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con actor compartido y crítico centralizado, con código fuente, informe de puntuación y semillas de evaluación publicadas.
- Estudio de formación y espaciado en robótica de enjambre: la tarea exige mantener separación durante giros, lo que permite analizar cómo emergen políticas de coordinación sin comunicación explícita más allá de los vectores objetivo anunciados.
- Validación de pipelines de simulación a realidad: el modelo incluye aleatorización de fricción, tensión y retardo de motor, lo que lo hace útil para estudiar robustez antes de trasladar políticas a hardware.
- Benchmark de controladores: la tabla de evaluación compara MAPPO, Team Crossing original y dirección independiente sobre las mismas 16 semillas, lo que permite usar el montaje como banco de pruebas para nuevos controladores.
- Docencia y divulgación: el vídeo de reproducción, las poses por episodio y la coreografía nominal con marcas en centímetros facilitan explicar conceptos de RL multiagente y control jerárquico.
- Integración en entornos de simulación personalizados: el runtime (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) permite cargar `actor.npz` y ejecutar `multi_runtime.play` para reproducir o modificar la tarea.

## Benchmarks y rendimiento

Resultados de evaluación sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguidos | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,3 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5,3 cm |
| Dirección independiente | 16/16 | 0 | 16/16 | 5,2 cm |

El error máximo es la mayor distancia de cualquier robot a su marca en el momento del plazo, promediada sobre las ejecuciones. El propio autor advierte que un empate no demuestra que el entrenamiento haya mejorado el rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y los pesos son un `actor.npz` de NumPy y un `critic.pt` de PyTorch, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el cuello de botella es la simulación MuJoCo a 200 Hz con cuatro robots, no la inferencia de la política.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay datos publicados de consumo.
- Opciones de despliegue: runtime propio con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; la marcha se carga como `velstand.onnx` en el directorio extraído del código fuente.
- Latencia y throughput: el actor decide a 2,5 Hz, el seguimiento articular corre a 50 Hz y la simulación a 200 Hz; no se publican cifras de latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Half Wheel (este) | MAPPO, actor compartido + crítico central | Media vuelta en cuadrado con 4 robots | 16/16, error 5,3 cm | No disponible | Hugging Face, pesos y código |
| Team Crossing (`microduck-team-crossing`) | MAPPO, modelo base | Cruce de equipo | 16/16, error 5,3 cm | No disponible | Hugging Face |
| Dirección independiente | Controlador sin coordinación | Misma tarea | 16/16, error 5,2 cm | No disponible | Referencia en el informe |
| Pollen VelStand (`pollen-robotics/microduck-policies`) | Marcha congelada | Locomoción individual | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de compañeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en una ranura individual de marcha: está entrenado para la tarea de equipo, no para locomoción aislada.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, con ello, el resultado de una ejecución.
- La licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- El autor advierte explícitamente que el empate con el modelo base y con dirección independiente no demuestra mejora por el entrenamiento.
- El alcance es una tarea concreta (media vuelta en cuadrado, 13,6 s, cuatro robots); no hay evidencia de generalización a otras geometrías, números de robots o condiciones físicas fuera del rango aleatorizado.
- No se publican datos de sesgo, alucinación ni idioma porque no aplican a un controlador de simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Políticas Pollen MicroDuck (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Reproducción en vídeo: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/resolve/main/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/resolve/main/poster.jpg
- Actor: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/trials.json
- Poses por episodio: https://huggingface.co/cagataydev/microduck-ma-016-half-wheel/blob/main/episode.json
