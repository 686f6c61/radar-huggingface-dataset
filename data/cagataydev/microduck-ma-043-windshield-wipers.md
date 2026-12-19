# cagataydev/microduck-ma-043-windshield-wipers

## Resumen

Windshield Wipers es un modelo de control multiagente entrenado con MAPPO (Multi-Agent Proximal Policy Optimization) para coordinar cuatro robots MicroDuck en un entorno de simulacion MuJoCo. Lo desarrolla el usuario cagataydev como parte de la coleccion MicroDuck Multi Agent (entrada 43 de 50) y deriva por ajuste fino del modelo base `microduck-team-crossing`. La tarea consiste en que dos robots permanezcan en posiciones ancla mientras los otros dos rotan alrededor de dos bisagras estacionarias, alcanzando dos checkpoints en 10,4 segundos sin colisiones entre robots.

No es un modelo de lenguaje: es un coordinador de politica para robots simulados que combina un actor compartido entre los cuatro robots (que decide rumbo y ritmo a 2,5 Hz) con una marcha congelada (Pollen VelStand) que traduce esas decisiones a consignas articulares a 50 Hz. Su relevancia radica en que demuestra coordinacion multiagente con un planificador de rutas compartido y un critico centralizado durante el entrenamiento, alcanzando 14 de 16 episodios superados en semillas retenidas, frente a 2 de 16 del primer pase de MAPPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critic MAPPO con actor compartido entre 4 robots y critico centralizado; capas ocultas heredadas de Team Crossing y cabeza de salida inicializada a cero |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB y los pesos se distribuyen como `actor.npz` y `critic.pt`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es por paso a 2,5 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | NumPy `.npz` para el actor (`allow_pickle=False`), PyTorch `.pt` para el critico, y un `source.tar.gz` con el codigo; el runtime usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32 con la marcha `velstand.onnx` |

## Arquitectura y entrenamiento

El sistema sigue un esquema de aprendizaje por refuerzo multiagente MAPPO. Un unico actor con parametros compartidos entre los cuatro robots observa, para cada pato, su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un critico centralizado ve las cuatro poses, velocidades y metas. El actor opera a 2,5 Hz y ajusta rumbo y ritmo; un rastreador de rumbo y la marcha congelada Pollen VelStand convierten esas decisiones en consignas articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de Team Crossing con nuevas entradas inicialmente ponderadas a cero. El primer actor se entreno durante 24 actualizaciones; la alternativa seleccionada (Guided MAPPO) se entreno durante 14 actualizaciones con 12 mundos de cuatro robots por actualizacion y un planificador de ruta compartido que asigna un arco y un tiempo de liberacion por pato en cada checkpoint. La recompensa premia el progreso del equipo, los checkpoints superados, la separacion y el equilibrio. La seleccion entre versiones uso ocho semillas de validacion independientes, ordenando primero por episodios superados y despues por contactos, estabilidad, llegadas y error con bonus de espaciado.

## Capacidades

- Coordinacion multiagente de cuatro robots simulados en MuJoCo con un actor compartido.
- Planificacion de rutas con arcos y tiempos de liberacion por robot asignados por un planificador compartido.
- Control de rumbo y ritmo a 2,5 Hz sobre una marcha congelada que genera consignas articulares a 50 Hz.
- Tarea de "windshield wipers": dos robots ancla estaticos y dos robots que rotan alrededor de bisagras estacionarias.
- Cumplimiento de checkpoints con tolerancia de 8,5 cm por robot y restriccion de no contacto entre robots y de eje vertical del tronco superior a 0,75.
- Evaluacion reproducible mediante `multi_guide.guided_play(Path("."), 43, 1, weights, record=True)`.
- No soporta tool calling, agentes conversacionales, vision, audio ni capacidades multilingues, al no ser un modelo de lenguaje.
- No incluye muestras Bluetooth, pruebas en hardware real ni comandos para robots fisicos.

## Casos de uso

- Investigacion en coordinacion multiagente: el modelo sirve como referencia reproducible para comparar MAPPO guiado con planificador frente a MAPPO sin planificador y frente a control por planificador solo, usando las mismas 16 semillas (83100-83115) y la misma aleatorizacion fisica.
- Estudio de planificacion jerarquica en robotica: permite analizar como un planificador de rutas compartido reduce contactos (de 14/16 con contactos en el primer pase a 2/16 en Guided MAPPO) cuando el actor solo aprende ajustes locales de rumbo y ritmo.
- Simulacion de tareas de vigilancia perimetral: la tarea de mantener dos anclas fijas mientras otros dos robots rotan es un analogo de patrullas con posiciones protegidas, util para validar algoritmos de asignacion de roles.
- Benchmark de robustez ante aleatorizacion fisica: el modelo se evalua con friccion de suelo entre 0,80 y 1,13, suministro entre 7,18 y 7,82 V y aleatorizacion de inicio, marcas, rumbo y retardo de motor, lo que permite estudiar sensibilidad a incertidumbre.
- Generacion de datos de demostracion para aprendizaje por imitacion: los archivos `episode.json` (poses de reproduccion) y `replay.mp4` permiten extraer trayectorias de referencia para entrenar politicas mas simples.
- Validacion de infraestructura de simulacion: el runtime fijado (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32, marcha VelStand) sirve como caso de prueba de reproducibilidad de pipelines de RL en simulacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100-83115) con aleatorizacion fisica y plazos:

| Controlador | Episodios superados | Ejecuciones con contacto | Erguidos | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 14/16 | 2 | 16/16 | 4,3 cm |
| Primer pase de MAPPO | 2/16 | 14 | 16/16 | 5,2 cm |
| Solo planificador | 15/16 | 1 | 16/16 | 4,4 cm |
| Team Crossing original | 4/16 | 12 | 16/16 | 5,3 cm |
| Direccion independiente | 5/16 | 11 | 16/16 | 5,3 cm |

El error maximo se define como la mayor distancia de cualquier robot a su marca cuando vence el plazo, promediada sobre las ejecuciones. La model card advierte que un empate no demuestra mejora de rendimiento y que la comparacion incluye la alternativa aunque las puntuaciones empaten. Se observaron 2 fallos de 16 episodios de equipo; el replay ilustra un inicio adicional no incluido en las 16 semillas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y los pesos son un `actor.npz` y un `critic.pt` de red pequena, por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se especifican; el runtime usa MuJoCo 4.2 y ONNX Runtime 1.32, que pueden ejecutarse en CPU o en GPU.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer o incluso sin GPU, dado el tamano del repositorio.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el codigo de `source.tar.gz` y la funcion `multi_guide.guided_play`, colocando `velstand.onnx` en el directorio extraido.
- Latencia y throughput: no disponible; la simulacion corre a 200 Hz y el actor decide a 2,5 Hz, con 25 fps en la reproduccion del video.
- Nota: diferencias de punto flotante entre maquinas pueden alterar los contactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (16 semillas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Windshield Wipers (Guided MAPPO) | no disponible | no aplica | 14/16 superados, 2 con contacto, 4,3 cm | no disponible | Hugging Face, repo 0.0 GB |
| Primer pase MAPPO | no disponible | no aplica | 2/16 superados, 14 con contacto, 5,2 cm | no disponible | Version original en el historial del repo |
| Solo planificador | no disponible | no aplica | 15/16 superados, 1 con contacto, 4,4 cm | no disponible | Control incluido en la evaluacion |
| Team Crossing original | no disponible | no aplica | 4/16 superados, 12 con contacto, 5,3 cm | no disponible | Modelo base en Hugging Face |
| Direccion independiente | no disponible | no aplica | 5/16 superados, 11 con contacto, 5,3 cm | no disponible | Control incluido en la evaluacion |

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, intenciones de companeros y objetivos sincronizados; no hay muestras Bluetooth, pruebas en mundo real ni comandos de hardware.
- El actor no debe usarse en una ranura individual de marcha; esta disenado para la tarea coordinada de cuatro robots.
- La licencia no esta disponible, por lo que el uso comercial queda sin definir y requiere consulta al autor.
- Riesgo de fallo por contacto: un solo contacto entre patos o un eje vertical del tronco muestreado en o por debajo de 0,75 invalida toda la ejecucion.
- La simulacion no se reinicia entre checkpoints, de modo que errores acumulados afectan al checkpoint siguiente.
- Diferencias de punto flotante entre maquinas pueden cambiar los contactos y, por tanto, la reproducibilidad exacta de los resultados.
- El modelo no es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo, matematicas, vision ni multilingues.
- La model card advierte que un empate en la comparativa no demuestra mejora de rendimiento y que los resultados se limitan a 16 semillas retenidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-043-windshield-wipers
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Politicas Pollen VelStand: https://huggingface.co/pollen-robotics/microduck-policies
- Replay de la tarea: https://huggingface.co/cagataydev/microduck-ma-043-windshield-wipers/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-043-windshield-wipers/resolve/main/poster.jpg
- Version original (run inicial): https://huggingface.co/cagataydev/microduck-ma-043-windshield-wipers/tree/4bfa0403a02b845f5f05bfce887111fe6b65211c
