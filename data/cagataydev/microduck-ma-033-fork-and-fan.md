# cagataydev/microduck-ma-033-fork-and-fan

## Resumen

`microduck-ma-033-fork-and-fan` es un controlador de coordinacion multiagente para robots MicroDuck, desarrollado por el usuario `cagataydev` como parte de una coleccion de tareas de enjambre. La tarea concreta, "Fork and Fan", consiste en que cuatro robots parten de una formacion en columna, se separan en dos parejas escalonadas y vuelven a reagruparse en una formacion en abanico hacia delante, superando dos checkpoints en 12,4 segundos.

El modelo se entrena mediante MAPPO (multi-agent proximal policy optimization), una variante de policy gradient para entornos cooperativos multiagente. Un actor con parametros compartidos entre los cuatro robots decide consignas de rumbo y velocidad a 2,5 Hz, mientras que un controlador de marcha congelado (Pollen VelStand) las traduce a consignas articulares a 50 Hz dentro de MuJoCo. Es relevante como ejemplo reproducible de entrenamiento multiagente con critica centralizada y actor descentralizado, con evaluacion pareada sobre 16 semillas.

El repositorio tiene un tamano de 0,0 GB, no declara licencia ni idiomas, y su pipeline es `reinforcement-learning`. No es un modelo de lenguaje: no genera texto ni codigo, sino acciones de control para simulacion robotica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critica MAPPO con actor compartido entre 4 robots; controlador de marcha VelStand congelado a 50 Hz; simulacion MuJoCo a 200 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observacion por paso: estado local del robot, tres companeros y reloj de fase) |
| Tipos de cuantizacion | no disponible (pesos en `actor.npz` y `critic.pt`; no se documenta cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` (`actor.npz`, cargado con `allow_pickle=False`) y PyTorch `.pt` (`critic.pt`); runtime ONNX para la marcha (`velstand.onnx`) |

## Arquitectura y entrenamiento

El sistema sigue un esquema actor-critica centralizado con ejecucion descentralizada. El actor es una politica compartida entre los cuatro robots: cada MicroDuck observa su objetivo en un marco local de ruta, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. El critico central ve las cuatro poses, velocidades y metas durante el entrenamiento, pero no se usa en inferencia. El actor emite consignas de rumbo y paso a 2,5 Hz; un rastreador de rumbo y la marcha congelada Pollen VelStand las convierten en objetivos articulares a 50 Hz, ejecutados por MuJoCo a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte del modelo `microduck-team-crossing` con las nuevas entradas inicialmente a peso cero, y se ejecuta durante 24 actualizaciones de 24, con 12 mundos de cuatro robots por actualizacion. La funcion de recompensa combina progreso del equipo, checkpoints superados, separacion entre robots y equilibrio. Los dominios de aleatorizacion incluyen friccion del suelo entre 0,80 y 1,13, tension de alimentacion entre 7,18 y 7,82 V, y variacion aleatoria de posicion inicial, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinacion de cuatro robots en una tarea de formacion con dos checkpoints y plazos temporales.
- Separacion en dos parejas escalonadas y reagrupacion en formacion en abanico hacia delante.
- Control de rumbo y velocidad a 2,5 Hz con seguimiento de marcha a 50 Hz.
- Observacion de intenciones de companeros (vectores de objetivo anunciados) y reloj de fase compartido.
- Evaluacion robusta a aleatorizacion fisica (friccion, tension, retardo de motor, posicion y rumbo iniciales).
- No soporta generacion de texto, codigo, vision, audio, tool calling ni razonamiento simbolico: es un controlador de simulacion.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con actor compartido y critica centralizada para tareas cooperativas de formacion, con scripts de evaluacion pareada sobre 16 semillas.
- Estudio de transferencia entre tareas de enjambre: al partir de `microduck-team-crossing` con nuevas entradas a peso cero, permite analizar cuanto reutiliza una politica previa al cambiar el objetivo de formacion.
- Benchmark de robustez fisica en simulacion: los dominios de aleatorizacion de friccion, tension y retardo permiten medir sensibilidad del controlador a perturbaciones antes de llevar politicas a hardware.
- Generacion de datos sinteticos de trayectorias: el runtime puede grabar reproducciones (`record=True`) y exportar poses (`episode.json`) para entrenar modelos de imitacion o para analisis de trayectorias.
- Validacion de controladores de marcha: al congelar la marcha VelStand y variar solo la politica de alto nivel, se aisla el efecto del coordinador frente al controlador de bajo nivel.
- Docencia y divulgacion en robotica de enjambre: la coreografia nominal en centimetros y los criterios de exito (8,5 cm de tolerancia, eje vertical del tronco mayor que 0,75, cero contactos) facilitan explicar metricas de evaluacion multiagente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100-83115), con aleatorizacion fisica y plazos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguidos | Error maximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,2 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,1 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,1 cm |

El propio autor advierte que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. El error maximo se define como la mayor distancia de cualquier robot a su marca en el momento del plazo, promediada sobre las ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor se carga como `.npz` de NumPy y el critico `.pt` solo se usa en entrenamiento, por lo que la huella en memoria es pequena y no se documenta.
- GPU recomendadas: no disponible; el runtime combina MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, y no se especifica aceleracion GPU.
- Cabe en GPU de consumo: no disponible; el cuello de botella es la simulacion fisica a 200 Hz, no el tamano del modelo.
- Opciones de despliegue: runtime propio `multi_runtime.play(Path("."), 33, 1, weights, record=True)` con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32; la marcha `velstand.onnx` debe colocarse en el directorio extraido del codigo fuente.
- Latencia y throughput: no disponibles; la reproduccion de la demo se graba a 25 fps y la tarea dura 12,4 s simulados.

## Comparativa con modelos similares

| Modelo | Tipo | Robots | Tarea | Resultado publicado | Licencia |
|---|---|---|---|---|---|
| `microduck-ma-033-fork-and-fan` | MAPPO, actor compartido | 4 | Fork and Fan (2 checkpoints, 12,4 s) | 16/16 equipos, error maximo 5,2 cm | no disponible |
| `microduck-team-crossing` | Controlador base | no disponible | Team Crossing | 16/16 equipos, error maximo 5,1 cm | no disponible |
| Independent steering | Linea base sin coordinacion | 4 | Fork and Fan | 16/16 equipos, error maximo 5,1 cm | no disponible |

No se dispone de comparativas con otros controladores multiagente de MicroDuck fuera de los publicados en la propia model card.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados; no hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe colocarse en una ranura de marcha individual: esta pensado como capa de coordinacion de alto nivel sobre la marcha VelStand congelada.
- Las diferencias de coma flotante entre maquinas pueden cambiar los contactos y, por tanto, el resultado de la evaluacion.
- El autor senala explicitamente que empatar con las lineas base no demuestra mejora por entrenamiento.
- El criterio de fallo es estricto: un solo contacto entre robots o un eje vertical del tronco muestreado igual o inferior a 0,75 invalida toda la ejecucion.
- La licencia no esta declarada, por lo que no puede asumirse uso comercial sin consultar al autor.
- No hay informacion sobre sesgos, alucinacion o cobertura idiomatica porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Reproduccion de la demo: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/replay.mp4
- Poster: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/poster.jpg
- Actor: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/source.tar.gz
- Informe de puntuacion: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/report.json
- Ensayos pareados: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/trials.json
- Poses de reproduccion: https://huggingface.co/cagataydev/microduck-ma-033-fork-and-fan/resolve/main/episode.json
