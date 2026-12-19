# cagataydev/microduck-ma-015-corner-courier

## Resumen

Corner Courier es un controlador multiagente entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) para coordinar a cuatro robots MicroDuck en una tarea de relevo por esquinas dentro del simulador MuJoCo. El modelo forma parte de la coleccion MicroDuck Multi Agent del autor cagataydev (posicion 15 de 50) y se presenta como un fine-tune del modelo base `cagataydev/microduck-team-crossing`.

La tarea consiste en enviar dos parejas de patos a esquinas opuestas antes de que la segunda pareja se mueva, manteniendo a los patos en espera en sus marcas mientras sus companeros avanzan. El modelo no es un LLM: es una politica de control (actor-critic) que genera consignas de rumbo y velocidad a 2,5 Hz, delegadas en una marcha congelada (Pollen VelStand) que las convierte en objetivos articulares a 50 Hz sobre un simulador MuJoCo a 200 Hz.

Su relevancia es acotada pero ilustrativa: demuestra un pipeline completo de entrenamiento multiagente con observaciones parciales, critico centralizado, aleatorizacion fisica y evaluacion con semillas fijas. No obstante, el propio autor advierte que en las 16 semillas de evaluacion el rendimiento empata con el modelo base y con un controlador independiente, por lo que no hay evidencia de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critic para control multiagente (MAPPO); actor compartido entre 4 robots, critico centralizado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control, no de lenguaje); ventana de observacion definida por el estado local y de equipo |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `source.tar.gz` |

## Arquitectura y entrenamiento

El modelo emplea MAPPO con un actor por tarea cuyos parametros se comparten entre los cuatro robots y un critico centralizado que, durante el entrenamiento, observa las poses, velocidades y objetivos de los cuatro agentes. Cada pato observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y un reloj de fase. El actor emite consignas de rumbo y velocidad a 2,5 Hz; un rastreador de rumbo y la marcha congelada Pollen VelStand las traducen a objetivos articulares a 50 Hz, y MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de `microduck-team-crossing` con las nuevas entradas inicializadas a peso cero, y consta de 24 actualizaciones de 24, con 12 mundos de cuatro robots por actualizacion. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. Se aplica aleatorizacion fisica: friccion del suelo entre 0,80 y 1,13, tension de alimentacion entre 7,18 y 7,82 V, y aleatorizacion de posicion inicial, marcas, rumbo y retardo de motor. El runtime requiere MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32 y la marcha `velstand.onnx` colocada en el directorio del codigo fuente.

## Capacidades

- Coordinacion multiagente de cuatro robots en una tarea de relevo con dos checkpoints y una duracion nominal de 10,8 s.
- Generacion de consignas de rumbo y velocidad a 2,5 Hz a partir de observaciones locales y de equipo.
- Mantenimiento de posicion en marcas mientras los companeros se desplazan (fase de espera coordinada).
- Observacion de intenciones de companeros mediante vectores de objetivo anunciados.
- Sincronizacion temporal mediante reloj de fase compartido.
- Ejecucion bajo condiciones fisicas aleatorizadas (friccion, tension, retardos).
- Reproduccion determinista de episodios con semillas fijas y grabacion de replay.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision ni tool calling.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: sirve como referencia reproducible de MAPPO con actor compartido y critico centralizado, con codigo fuente, pesos y semillas de evaluacion publicados.
- Estudio de coordinacion con observaciones parciales: el modelo anuncia objetivos entre agentes y permite analizar como la comunicacion explicita de intenciones afecta al exito de la tarea.
- Validacion de pipelines de simulacion robotica: el entorno MuJoCo con retardo de servo, holgura y aleatorizacion fisica es util para probar integracion de controladores antes de pasar a hardware.
- Benchmark de controladores de marcha: al depender de la marcha congelada Pollen VelStand, permite comparar distintas politicas de alto nivel manteniendo fija la capa de locomocion.
- Docencia y divulgacion: el replay en video, la coreografia tabulada y los informes de evaluacion facilitan explicar conceptos de MAPPO, recompensas por hitos y evaluacion pareada.
- Base para fine-tuning en tareas de relevo: el modelo parte de `microduck-team-crossing` y puede servir de inicializacion para variantes con mas patos, checkpoints adicionales o nuevas coreografias.
- Analisis de robustez fisica: las pruebas con friccion y tension aleatorizadas permiten medir sensibilidad del controlador a variaciones de parametros del simulador.

## Benchmarks y rendimiento

Resultados de evaluacion sobre 16 semillas fijas (83100–83115) con aleatorizacion fisica y plazos:

| Controlador | Equipos que pasan | Ejecuciones con contacto | Erguidos | Error peor medio |
|---|---:|---:|---:|---:|
| MAPPO | 16/16 | 0 | 16/16 | 5,0 cm |
| Original Team Crossing | 16/16 | 0 | 16/16 | 5,2 cm |
| Independent steering | 16/16 | 0 | 16/16 | 5,2 cm |

El error peor se define como la mayor distancia de cualquier pato a su marca en el momento del plazo, promediada sobre las ejecuciones. El autor senala explicitamente que un empate no demuestra que el entrenamiento haya mejorado el rendimiento. Criterios de exito: cada pato debe estar a menos de 8,5 cm de su marca en cada plazo; un solo contacto entre patos o un eje vertical muestreado del tronco igual o inferior a 0,75 invalida la ejecucion completa; la simulacion no se reinicia entre checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,0 GB, lo que sugiere pesos muy pequenos, pero no se publica el numero de parametros.
- GPU recomendadas: no disponible; el modelo es una politica de control de baja dimension y no requiere GPU de gran capacidad.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un actor pequeno en NumPy/ONNX, aunque no se especifican requisitos minimos.
- Opciones de despliegue: runtime propio `multi_runtime.play(...)` sobre MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, con la marcha `velstand.onnx` en el directorio del codigo fuente. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. Se conocen las frecuencias del pipeline (actor a 2,5 Hz, marcha a 50 Hz, simulacion a 200 Hz) y la duracion nominal del episodio (10,8 s), pero no cifras de latencia en hardware concreto.
- Nota: diferencias de coma flotante entre maquinas pueden alterar los contactos en la simulacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (16 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| cagataydev/microduck-ma-015-corner-courier (MAPPO) | Actor-critic multiagente | no disponible | no aplica | 16/16, error peor 5,0 cm | no disponible | Hugging Face |
| cagataydev/microduck-team-crossing (modelo base) | Actor-critic multiagente | no disponible | no aplica | 16/16, error peor 5,2 cm | no disponible | Hugging Face |
| Independent steering | Controlador de referencia | no aplica | no aplica | 16/16, error peor 5,2 cm | no disponible | Incluido en la evaluacion del autor |
| pollen-robotics/microduck-policies (VelStand) | Marcha de bajo nivel | no disponible | no aplica | No comparable (capa distinta) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados. No hay muestras de Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual; su funcion es coordinar, no generar locomocion.
- No se ha demostrado mejora frente al modelo base ni frente a un controlador independiente: los tres empatan en 16/16 con errores peores de 5,0–5,2 cm.
- La licencia no esta disponible, por lo que no puede asumirse permiso para uso comercial.
- El rendimiento depende de la marcha congelada Pollen VelStand y de versiones concretas de MuJoCo (4.2), NumPy (2.5.5) y ONNX Runtime (1.32); cambios de version o de plataforma pueden alterar los contactos.
- La evaluacion se limita a 16 semillas y a una unica tarea (relevo por esquinas); no hay datos de generalizacion a otras coreografias o numeros de agentes.
- No se publican numero de parametros, requisitos de hardware ni latencias, lo que dificulta estimar coste de despliegue.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopcion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier
- Modelo base: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Marcha Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/poster.jpg
- Pesos del actor: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/actor.npz
- Critico central: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/critic.pt
- Codigo fuente: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/source.tar.gz
- Informe de evaluacion: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/report.json
- Ensayos pareados: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/trials.json
- Poses del episodio: https://huggingface.co/cagataydev/microduck-ma-015-corner-courier/resolve/main/episode.json
