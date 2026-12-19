# cagataydev/microduck-ma-040-pulse-turn

## Resumen

Pulse Turn es un modelo de control multiagente para el simulador MuJoCo, entrenado con MAPPO (Multi-Agent PPO) por el autor cagataydev dentro de la colección MicroDuck Multi Agent. Su tarea consiste en coordinar a cuatro robots "duck" para que colapsen hacia el interior, giren un octavo de vuelta y se expandan en la nueva orientación, pasando por tres checkpoints sincronizados en un reloj compartido a lo largo de 15,2 segundos. El modelo deriva por ajuste fino (fine-tuning) del modelo base `cagataydev/microduck-team-crossing`.

El artefacto incluye un actor seleccionado (`actor.npz`), un crítico central (`critic.pt`) y un archivo de código fuente (`source.tar.gz`), junto con informes de evaluación (`report.json`, `trials.json`) y poses de reproducción (`episode.json`). La arquitectura no es un transformer de lenguaje, sino una política de control con un actor compartido entre los cuatro robots y un crítico central que observa todas las poses, velocidades y objetivos durante el entrenamiento.

Es relevante como ejemplo de coordinación multiagente con contacto físico restringido en simulación: el modelo debe mantener separación entre robots (un solo contacto entre ducks invalida la ejecución) y mantener el eje vertical del tronco por encima de 0,75. No está pensado para despliegue en hardware real ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control multiagente (actor compartido + crítico central, MAPPO); no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; observaciones por paso de control) |
| Tipos de cuantizacion | no disponible (pesos en `actor.npz` y `critic.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy) y `critic.pt` (PyTorch); runtime con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32 |

## Arquitectura y entrenamiento

El sistema emplea MAPPO con un actor por tarea cuyos parámetros se comparten entre los cuatro robots. Cada duck observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres compañeros, los vectores de objetivo anunciados por estos y el reloj de fase. Un crítico central ve las cuatro poses, velocidades y metas durante el entrenamiento. El actor opera a 2,5 Hz para ajustar rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en objetivos articulares a 50 Hz. MuJoCo se ejecuta a 200 Hz con retardo de servo y holgura mecánica.

El entrenamiento parte de Team Crossing con las nuevas entradas inicialmente a peso cero, y se realizó durante 24 actualizaciones de 24, con 12 mundos de cuatro robots por actualización. La recompensa combina progreso del equipo, checkpoints superados, separación y equilibrio. La aleatorización física cubre fricción del suelo entre 0,80 y 1,13, suministro entre 7,18 y 7,82 V, y valores aleatorizados de inicio, marcas, rumbo y retardo de motor.

## Capacidades

- Coordinación multiagente de cuatro robots en una coreografía de colapso, giro de un octavo de vuelta y expansión.
- Navegación hacia marcas objetivo con tolerancia de 8,5 cm en cada plazo.
- Mantenimiento de separación entre robots (cero contactos entre ducks en las ejecuciones evaluadas).
- Control de equilibrio: el eje vertical del tronco debe mantenerse por encima de 0,75.
- Sincronización temporal mediante un reloj de fase compartido entre los cuatro agentes.
- Control de rumbo y ritmo a 2,5 Hz sobre una marcha congelada a 50 Hz.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión ni de audio.

## Casos de uso

- Investigación en coordinación multiagente con restricciones de contacto: el modelo sirve como referencia para estudiar cómo políticas con actor compartido y crítico central gestionan tareas colectivas donde un solo contacto invalida la ejecución.
- Evaluación de algoritmos MAPPO: al publicarse informes de puntuación (`report.json`) y ensayos emparejados (`trials.json`) con 16 semillas fijas (83100–83115), permite comparar variantes de entrenamiento bajo condiciones idénticas.
- Reproducción de coreografías en simulación: el archivo `episode.json` y la llamada `multi_runtime.play(Path("."), 40, 1, weights, record=True)` permiten regenerar la demostración de 15,2 segundos.
- Estudio de robustez ante aleatorización física: la variación de fricción, voltaje y retardo de motor permite analizar la sensibilidad de la política a perturbaciones del entorno.
- Benchmark de políticas de locomoción: la comparación con Team Crossing original y con dirección independiente (16/16 en todos los casos, error medio de 5,3–5,4 cm) sirve como línea base para nuevas políticas de marcha.
- Docencia en robótica y aprendizaje por refuerzo: el pipeline completo (MuJoCo, ONNX Runtime, marcha VelStand) es un ejemplo reproducible de integración de una política entrenada con un controlador de bajo nivel.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 ejecuciones de validación (semillas 83100–83115) con aleatorización física y plazos:

| Controlador | Equipos superados | Ejecuciones con contacto | Erguido | Error máximo medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,3 cm |
| Team Crossing original | 16/16 | 0 | 16/16 | 5,4 cm |
| Dirección independiente | 16/16 | 0 | 16/16 | 5,4 cm |

El autor advierte explícitamente de que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y los artefactos son un actor en NumPy y un crítico en PyTorch de tamaño no especificado.
- GPU recomendadas: no disponible; la inferencia descrita se ejecuta con MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, sin requisitos de GPU indicados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio `multi_runtime.play(...)` sobre MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible; la simulación corre a 200 Hz y la política a 2,5 Hz, con la marcha a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pulse Turn (este modelo) | Política multiagente MAPPO | 15,2 s, 3 checkpoints | 16/16 equipos, 5,3 cm de error máximo medio | no disponible | Hugging Face (`cagataydev/microduck-ma-040-pulse-turn`) |
| Team Crossing | Política multiagente (modelo base) | no disponible | 16/16 equipos, 5,4 cm | no disponible | Hugging Face (`cagataydev/microduck-team-crossing`) |
| Dirección independiente | Controlador de referencia | no disponible | 16/16 equipos, 5,4 cm | no disponible | no disponible como artefacto |

## Limitaciones y advertencias

- Es un coordinador de simulación: depende de posiciones del simulador, intenciones de los compañeros y objetivos sincronizados.
- No se han realizado pruebas con Bluetooth, ensayos en el mundo real ni comandos de hardware.
- El actor no debe colocarse en una ranura de marcha individual.
- Un solo contacto entre ducks o un eje vertical del tronco igual o inferior a 0,75 invalida toda la ejecución.
- Las diferencias de coma flotante entre máquinas pueden alterar los contactos y, por tanto, el resultado.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El propio autor indica que el empate en rendimiento frente a los controladores de referencia no demuestra mejora.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas ni multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-040-pulse-turn
- Modelo base (Team Crossing): https://huggingface.co/cagataydev/microduck-team-crossing
- Colección MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Reproducción en vídeo: https://huggingface.co/cagataydev/microduck-ma-040-pulse-turn/resolve/main/replay.mp4
