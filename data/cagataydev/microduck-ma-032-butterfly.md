# cagataydev/microduck-ma-032-butterfly

## Resumen

Butterfly es un checkpoint de control multiagente para el robot cuadrúpedo MicroDuck, desarrollado por el usuario cagataydev dentro de la colección MicroDuck Multi Agent. Se trata de una política de aprendizaje por refuerzo (MAPPO) que coordina a cuatro robots para ejecutar una coreografía de "alas de mariposa": los cuatro individuos se separan en parejas, recorren dos checkpoints y vuelven a formar la formación asignada en 12,4 segundos. No es un modelo de lenguaje ni un transformer: es un actor de control entrenado en simulación MuJoCo.

El modelo se presenta como el checkpoint 32 de 50 de una serie de tareas multiagente y parte del modelo base cagataydev/microduck-team-crossing. Su relevancia es acotada pero ilustrativa: demuestra cómo una política compartida entre cuatro robots, con observaciones locales y un crítico centralizado durante el entrenamiento, puede resolver tareas de formación y navegación con restricciones estrictas (sin contactos entre robots, con plazos por checkpoint y con aleatorización física). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política actor-crítico MAPPO (multi-agent PPO) con actor compartido entre 4 robots; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos del actor en formato NPZ y crítico en PyTorch (.pt) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | actor.npz (NumPy, cargado con allow_pickle=False) y critic.pt (PyTorch) |
| Modelo base | cagataydev/microduck-team-crossing |
| Frecuencia del actor | 2,5 Hz (ajusta rumbo y velocidad); tracker de rumbo y gait VelStand a 50 Hz; MuJoCo a 200 Hz |
| Entorno de simulación | MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 |
| Checkpoint | update 18 de 24, 12 mundos de cuatro robots por update |

## Arquitectura y entrenamiento

La política sigue un esquema MAPPO con actor compartido: un único actor con los mismos parámetros se aplica a los cuatro robots, cada uno con observaciones locales (su objetivo en un marco de ruta local, su movimiento, posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por los compañeros y el reloj de fase). Durante el entrenamiento, un crítico centralizado observa las cuatro poses, velocidades y objetivos. El actor opera a 2,5 Hz y ajusta rumbo y velocidad; un tracker de rumbo y el gait congelado Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz, con MuJoCo corriendo a 200 Hz con latencia de servo y holgura mecánica.

El entrenamiento parte de Team Crossing con las nuevas entradas inicialmente con peso cero. La recompensa combina progreso del equipo, checkpoints superados, separación entre robots y equilibrio. La aleatorización física incluye fricción del suelo entre 0,80 y 1,13, tensión de alimentación entre 7,18 y 7,82 V, y posiciones, marcas, orientación y retardo de motor aleatorizados. Se ejecutaron 24 updates con 12 mundos de cuatro robots por update; este checkpoint corresponde al update 18.

## Capacidades

- Coordinación multiagente de cuatro robots en una coreografía de formación con separación en parejas y recuperación de formación.
- Navegación por checkpoints con plazos estrictos: cada robot debe estar a menos de 8,5 cm de su marca en cada instante de control.
- Restricción de seguridad: un solo contacto entre robots o un eje vertical del tronco muestreado a 0,75 o menos hace fallar toda la ejecución.
- Control de rumbo y velocidad a 2,5 Hz con seguimiento de trayectoria mediante gait congelado.
- Generalización a condiciones físicas aleatorizadas (fricción, tensión, retardos, posiciones iniciales).
- No soporta tool calling, agentes de lenguaje, razonamiento simbólico ni capacidades multilingües: es una política de control numérico.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con actor compartido y crítico centralizado para tareas de formación y navegación con restricciones de seguridad.
- Benchmark de coordinación multirobot en simulación: permite comparar políticas (MAPPO, Team Crossing original, dirección independiente) bajo las mismas 16 semillas y condiciones de aleatorización física.
- Estudio de transferencia sim-a-real en robótica de bajo coste: el uso del gait VelStand de Pollen Robotics y de MuJoCo con latencia de servo y holgura lo hace relevante para analizar la brecha entre simulación y hardware MicroDuck.
- Evaluación de robustez ante incertidumbre física: la aleatorización de fricción, tensión y retardos permite medir la sensibilidad de la política a perturbaciones de modelo.
- Generación de datos sintéticos de trayectorias multirobot: la reproducción con `multi_runtime.play` y grabación de poses permite obtener episodios etiquetados para entrenar o validar otros controladores.
- Docencia y divulgación en robótica: la coreografía de mariposa con cuatro robots y checkpoints claros es un caso didáctico para explicar coordinación descentralizada con observaciones locales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100–83115) con aleatorización física y plazos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,0 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5,2 cm |
| Dirección independiente | 16/16 | 0 | 16/16 | 5,1 cm |

El error máximo es la mayor distancia de cualquier robot a su marca en el instante debido, promediada sobre las ejecuciones. El autor advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se publican otros benchmarks (no aplica MMLU, HumanEval ni GSM8K por tratarse de una política de control).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es un archivo NPZ pequeño y el crítico un .pt, pero no se especifica el tamaño en parámetros.
- GPU recomendadas: no disponible; el runtime usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, y puede ejecutarse en CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado que la inferencia del actor es a 2,5 Hz y el gait a 50 Hz, pero el autor no publica requisitos mínimos.
- Opciones de despliegue: runtime propio `multi_runtime.play(Path("."), 32, 1, weights, record=True)` con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; requiere colocar `velstand.onnx` en el directorio extraído del código fuente.
- Latencia y throughput: no disponibles; se indica que diferencias de coma flotante entre máquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / tarea | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Butterfly (cagataydev/microduck-ma-032-butterfly) | Política MAPPO multiagente, 4 robots | Coreografía de mariposa, 12,4 s, 2 checkpoints | 16/16 equipos, 0 contactos, error máximo medio 5,0 cm | no disponible | Hugging Face, 0 descargas |
| Team Crossing (cagataydev/microduck-team-crossing) | Política multiagente base | Tarea de cruce de equipo | 16/16 equipos, 0 contactos, error máximo medio 5,2 cm | no disponible | Hugging Face |
| Dirección independiente (baseline del autor) | Controlador sin coordinación aprendida | Misma tarea de mariposa | 16/16 equipos, 0 contactos, error máximo medio 5,1 cm | no disponible | Baseline interno del informe |

No se dispone de comparación con políticas de otros autores para el mismo robot MicroDuck en la información proporcionada.

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados; no incluye muestras de Bluetooth, ensayos en mundo real ni comandos de hardware.
- El actor no debe colocarse en un slot de marcha individual: está entrenado para la tarea multiagente concreta.
- Las diferencias de coma flotante entre máquinas pueden cambiar los contactos y, por tanto, el resultado de una ejecución.
- El autor advierte de que empatar con el modelo base o con el baseline de dirección independiente no demuestra mejora por entrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sesgos y alucinaciones no aplican como en un modelo de lenguaje, pero la política puede fallar ante condiciones físicas fuera del rango de aleatorización (fricción 0,80–1,13, tensión 7,18–7,82 V, retardos de motor muestreados).
- Restricciones duras de la tarea: un solo contacto entre robots o un eje vertical del tronco a 0,75 o menos invalida la ejecución completa.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-032-butterfly
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Gait Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la coreografía: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/poster.jpg
- Actor seleccionado: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/actor.npz
- Crítico central: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/critic.pt
- Código fuente: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/source.tar.gz
- Informe de puntuación: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/report.json
- Ensayos emparejados: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/trials.json
- Poses de reproducción: https://huggingface.co/cagataydev/microduck-ma-032-butterfly/resolve/main/episode.json
