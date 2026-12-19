# cagataydev/microduck-ma-025-basket-weave

## Resumen

Basket Weave es un controlador de coordinacion multiagente entrenado con MAPPO (multi-agent proximal policy optimisation) para cuatro robots cuadrupedos MicroDuck en simulacion MuJoCo. Forma parte de la coleccion MicroDuck Multi Agent del autor cagataydev, en la que ocupa la posicion 25 de 50, y se apoya en el modelo base `cagataydev/microduck-team-crossing` mediante aprendizaje por refuerzo fino.

El modelo resuelve un problema concreto de navegacion cooperativa: cuatro robots deben cruzar en diagonal dos costuras consecutivas intercambiando posiciones por parejas alternas, sin colisionar entre ellos ni volcar, y llegando a sus marcas dentro de un margen de 8,5 cm en cada plazo (5,2 s y 12,4 s). La innovacion principal es el uso de un planificador de rutas compartido que asigna un arco y un instante de salida a cada robot en cada punto de control, sobre el que un actor compartido aprende ajustes locales de rumbo y velocidad a 2,5 Hz.

No es un modelo de lenguaje ni un modelo generativo: es una politica de control para simulacion robotica. Su relevancia es metodologica, ya que ilustra como combinar planificacion guiada con MAPPO para obtener coordinacion sin contactos en escenarios multi-robot con restricciones temporales estrictas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica actor-critico MAPPO (actor compartido entre 4 robots, critico centralizado) sobre planificador de rutas compartido |
| Parametros totales | No disponible (no se publica el recuento de parametros; el actor se distribuye en `actor.npz` y el critico en `critic.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el actor observa el estado local, el movimiento propio, posiciones y velocidades relativas de tres companeros, sus vectores objetivo anunciados y el reloj de fase |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | No disponible |
| Formato de pesos | NPZ (actor, cargado con NumPy con `allow_pickle=False`) y PT (critico); archivo fuente en `source.tar.gz` |

## Arquitectura y entrenamiento

El sistema combina un planificador de rutas con un actor MAPPO. El planificador asigna a cada uno de los cuatro robots un arco y un instante de liberacion en cada punto de control. El actor, que comparte parametros entre los cuatro robots, observa el objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de los tres companeros, los vectores objetivo que estos anuncian y el reloj de fase, y produce ajustes de rumbo y velocidad a 2,5 Hz. Un critico centralizado ve las cuatro poses, velocidades y objetivos durante el entrenamiento. Las decisiones del actor se traducen en consignas articulares a 50 Hz mediante un rastreador de rumbo y la marcha congelada Pollen VelStand, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de `microduck-team-crossing` con nuevas entradas inicialmente a peso cero. La primera pasada del actor se entreno durante 24 actualizaciones; la alternativa guiada se entreno durante 14 actualizaciones con el planificador compartido y una cabeza de salida inicializada a cero. La version seleccionada es Guided MAPPO (actualizacion 10 de 14), con 12 mundos de cuatro robots por actualizacion. La recompensa premia el progreso del equipo, los puntos de control superados, la separacion entre robots y el equilibrio. La seleccion entre variantes se hizo con ocho semillas de validacion independientes, ordenando por pases de equipo y despues por contactos, estabilidad, llegadas y error, con una bonificacion por espaciado.

## Capacidades

- Coordinacion de cuatro robots cuadrupedos en un escenario de cruce diagonal con dos costuras consecutivas.
- Generacion de consignas de rumbo y velocidad a 2,5 Hz, convertidas a objetivos articulares a 50 Hz.
- Evitacion de contactos entre robots: el control Guided MAPPO logra 0 contactos en 16 de 16 ejecuciones de validacion.
- Mantenimiento de la verticalidad: 16 de 16 ejecuciones sin volcar.
- Cumplimiento de plazos estrictos: cada robot debe estar a menos de 8,5 cm de su marca en los instantes 5,2 s y 12,4 s.
- Generalizacion bajo aleatorizacion fisica: friccion del suelo entre 0,80 y 1,13, tension de alimentacion entre 7,18 y 7,82 V, y aleatorizacion de posicion inicial, marcas, rumbo y retardo de motor.
- No dispone de capacidades linguisticas, de vision, de tool calling ni de razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo multiagente: sirve como caso de estudio reproducible de MAPPO con critico centralizado y actor compartido en un entorno de control continuo con restricciones temporales.
- Planificacion de trayectorias en enjambres de robots: el esquema de planificador de rutas mas ajustes locales aprendidos es directamente trasladable a tareas de intercambio de posiciones en almacenes o pasillos estrechos.
- Validacion de controladores de marcha: permite evaluar la robustez de una marcha congelada (VelStand) frente a perturbaciones de friccion, tension y retardo de servo en un escenario de alta densidad de robots.
- Benchmark de coordinacion sin colisiones: el protocolo de 16 semillas con criterios de pase, contactos, estabilidad y error maximo sirve como plantilla de evaluacion para otros controladores multi-robot.
- Estudio de planificacion guiada frente a aprendizaje puro: la comparativa incluida entre Guided MAPPO, primer pase MAPPO, planificador solo, Team Crossing original y direccionamiento independiente permite analizar cuanto aporta el aprendizaje sobre la planificacion.
- Docencia y divulgacion en robotica: el replay en video y las poses de episodio exportadas facilitan explicar conceptos de coordinacion, marcos de referencia locales y relojes de fase.
- Prototipado de politicas para robots MicroDuck en simulacion antes de cualquier traslado a hardware, aunque el propio autor advierte de que no se han realizado pruebas en el mundo real.

## Benchmarks y rendimiento

Los resultados publicados corresponden a 16 semillas reservadas (83100-83115) con aleatorizacion fisica y plazos identicos para todos los controladores. El error maximo es la mayor distancia de cualquier robot a su marca en el instante debido, promediada entre ejecuciones.

| Controlador | Pases de equipo | Ejecuciones con contacto | Verticales | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO | 16/16 | 0 | 16/16 | 4,2 cm |
| Primer pase MAPPO | 0/16 | 16 | 16/16 | 5,2 cm |
| Planificador solo | 16/16 | 0 | 16/16 | 4,2 cm |
| Team Crossing original | 0/16 | 16 | 15/16 | 5,4 cm |
| Direccionamiento independiente | 0/16 | 16 | 16/16 | 5,2 cm |

El autor senala explicitamente que el empate entre Guided MAPPO y el planificador solo no demuestra que el entrenamiento haya mejorado el rendimiento. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el actor es un archivo NPZ de politica ligera y el critico solo se usa en entrenamiento, por lo que la inferencia es de muy bajo coste, pero no se publican cifras.
- GPU recomendadas: no disponible. El runtime declarado usa MuJoCo 4.2, NumPy 2.5.5 y ONNX Runtime 1.32, lo que sugiere ejecucion en CPU o GPU indistintamente.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido de la politica y del simulador, aunque no se aportan mediciones.
- Opciones de despliegue: ejecucion directa con el archivo fuente (`source.tar.gz`) mediante `multi_guide.guided_play(Path("."), 25, 1, weights, record=True)`; requiere colocar la marcha `velstand.onnx` en el directorio extraido. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La simulacion corre a 200 Hz, el actor decide a 2,5 Hz y el rastreador de rumbo a 50 Hz; el replay se graba a 25 fps.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Basket Weave (Guided MAPPO) | Politica MAPPO con planificador | No disponible | No aplica | 16/16 pases, 0 contactos, 4,2 cm de error | No disponible | Hugging Face |
| Team Crossing (`cagataydev/microduck-team-crossing`) | Politica MAPPO base | No disponible | No aplica | 0/16 pases, 16 con contacto, 5,4 cm | No disponible | Hugging Face |
| Planificador solo (control interno) | Planificador sin aprendizaje | No aplica | No aplica | 16/16 pases, 0 contactos, 4,2 cm | No disponible | Incluido en el repositorio |
| Pollen VelStand (`pollen-robotics/microduck-policies`) | Marcha congelada | No disponible | No aplica | No evaluado en esta tarea | No disponible | Hugging Face |

No se dispone de datos de otros controladores multi-robot comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un coordinador de simulacion: depende de posiciones del simulador, de las intenciones anunciadas por los companeros y de objetivos sincronizados. No se han realizado pruebas con Bluetooth, en el mundo real ni con comandos de hardware.
- El actor no debe usarse como politica de marcha individual; esta pensado para la coordinacion del equipo, no para el control de un robot aislado.
- El empate con el planificador solo indica que, en esta tarea, el aprendizaje no aporta mejora medible sobre la planificacion pura; conviene no sobreinterpretar el resultado.
- Diferencias de coma flotante entre maquinas pueden alterar los contactos y, por tanto, el resultado de una ejecucion concreta.
- La licencia no esta declarada, por lo que el uso comercial queda sin garantias legales hasta que el autor la especifique.
- El modelo no procesa lenguaje ni imagenes; no tiene sesgos linguisticos ni riesgo de alucinacion en el sentido habitual, pero si puede fallar por desviaciones de la dinamica simulada.
- El repositorio figura con 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere un proyecto experimental sin validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-025-basket-weave
- Modelo base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Politicas MicroDuck de Pollen Robotics (marcha VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Replay del episodio: https://huggingface.co/cagataydev/microduck-ma-025-basket-weave/resolve/main/replay.mp4
- Poster del replay: https://huggingface.co/cagataydev/microduck-ma-025-basket-weave/resolve/main/poster.jpg
- Ejecucion original (revision anterior): https://huggingface.co/cagataydev/microduck-ma-025-basket-weave/tree/e849c19fc904c82070ec0967891ccd606c747346
