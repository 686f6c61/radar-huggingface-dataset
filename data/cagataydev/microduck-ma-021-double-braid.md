# cagataydev/microduck-ma-021-double-braid

## Resumen

`microduck-ma-021-double-braid` es un checkpoint de control multiagente para robots simulados MicroDuck, desarrollado por el usuario cagataydev dentro de la coleccion MicroDuck Multi Agent (entrada 21 de 50, tarea "Weave"). Resuelve un problema concreto de coordinacion: cuatro robots deben intercambiar carriles adyacentes en dos trenzas paralelas, esquivandose sin colisionar, y llegar simultaneamente a sus marcas en 7,6 segundos. El modelo se entrena con MAPPO (Multi-Agent PPO) sobre MuJoCo, partiendo del checkpoint `microduck-team-crossing`, y se evalua con 16 semillas retenidas.

No es un modelo de lenguaje: es un actor de politica (red neuronal pequena) que emite consignas de rumbo y ritmo a 2,5 Hz, delegadas a un gait congelado (Pollen VelStand) que genera objetivos articulares a 50 Hz. Su relevancia es metodologica: muestra como un planificador de rutas compartido mas un actor con ajustes locales supera a MAPPO puro en una tarea de coordinacion con restricciones de contacto, y publica todos los artefactos (actor, critico, codigo, informe y repeticiones) para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-critico MAPPO (politica compartida entre 4 robots; capas ocultas heredadas de Team Crossing con cabeza de salida inicializada a cero) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: observaciones por paso, sin ventana de texto) |
| Tipos de cuantizacion | no disponible (actor en `actor.npz` en coma flotante NumPy; sin cuantizacion documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `actor.npz` (NumPy, cargado con `allow_pickle=False`), `critic.pt` (PyTorch), `source.tar.gz` (codigo fuente) |

## Arquitectura y entrenamiento

El controlador es un actor-critico MAPPO. Un unico actor con parametros compartidos controla a los cuatro robots; cada robot observa su objetivo en un marco de ruta local, su propio movimiento, las posiciones y velocidades relativas de tres companeros, los vectores de objetivo anunciados por estos y el reloj de fase. Durante el entrenamiento, un critico central ve las cuatro poses, velocidades y metas. El actor emite consignas de rumbo y ritmo a 2,5 Hz; un rastreador de rumbo y el gait congelado Pollen VelStand las convierten en objetivos articulares a 50 Hz, mientras MuJoCo simula a 200 Hz con retardo de servo y holgura mecanica.

El entrenamiento parte de `microduck-team-crossing` con las nuevas entradas inicialmente a peso cero. La version seleccionada ("Guided MAPPO") entrena 14 actualizaciones con 12 mundos de cuatro robots por actualizacion, usando un planificador de rutas compartido que asigna un arco y un instante de liberacion por robot en cada checkpoint; el actor aprende ajustes locales de rumbo y ritmo sobre esos arcos. La primera pasada (MAPPO sin planificador) entreno 24 actualizaciones. La recompensa combina progreso del equipo, checkpoints superados, separacion y equilibrio. La seleccion se hizo con 8 semillas de validacion independientes, priorizando pases de equipo, contactos, estabilidad, llegadas y error. La aleatorizacion fisica cubre friccion del suelo 0,80-1,13, tension 7,18-7,82 V, y posicion inicial, marcas, rumbo y retardo de motor aleatorizados.

## Capacidades

- Coordinacion multiagente de 4 robots en una tarea de intercambio de carriles en dos trenzas paralelas.
- Generacion de consignas de rumbo y ritmo a 2,5 Hz para un gait externo congelado.
- Observacion de companeros: posiciones y velocidades relativas y vectores de objetivo anunciados.
- Planificacion de rutas compartida (arcos y tiempos de liberacion) integrada en el bucle de control.
- Cumplimiento de plazos: cada robot debe estar a menos de 8,5 cm de su marca en cada checkpoint.
- Restriccion de seguridad: un solo contacto entre robots o un eje vertical muestreado igual o inferior a 0,75 invalida la ejecucion completa.
- Ejecucion sin reinicio entre checkpoints (la simulacion continua de principio a fin).
- Reproduccion de la demo mediante `multi_guide.guided_play(Path("."), 21, 1, weights, record=True)`.
- No soporta tool calling, agentes de texto, razonamiento simbolico, vision, audio ni capacidades multilingues.

## Casos de uso

- Validacion de algoritmos MAPPO en simulacion: el checkpoint sirve como referencia reproducible para comparar variantes de coordinacion multiagente (planificador mas actor frente a MAPPO puro) con las mismas 16 semillas y criterios de exito.
- Investigacion en planificacion de trayectorias con restricciones de contacto: la tarea "double braid" exige intercambiar carriles sin acercarse a los vecinos, un banco de pruebas util para estudiar descomposicion entre planificador global y ajuste local.
- Desarrollo de controladores jerarquicos para robots cuadrupedos: el esquema actor a 2,5 Hz mas gait a 50 Hz mas simulacion a 200 Hz es un ejemplo de arquitectura de control en capas que se puede trasladar a otros robots simulados.
- Benchmarking de robustez a aleatorizacion fisica: las variaciones de friccion, tension, rumbo inicial y retardo de motor permiten medir sensibilidad del controlador antes de pasar a hardware.
- Generacion de datos de demostracion para aprendizaje por imitacion: las repeticiones grabadas (`replay.mp4`, `episode.json`) y las poses de reproduccion pueden usarse como trayectorias de referencia para entrenar politicas mas simples.
- Docencia y divulgacion de sistemas multiagente: el informe (`report.json`) y los ensayos emparejados (`trials.json`) permiten explicar con datos concretos por que un planificador compartido mejora la tasa de exito (16/16 frente a 0/16).
- Pruebas de regresion en pipelines de simulacion: el SHA-256 del actor (`98845768f15fc11b5b594f6646eae20e18c94417a865c6554cac3d48c98af338`) y las versiones fijadas (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) permiten comprobar que una actualizacion del entorno no altera el comportamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 16 semillas retenidas (83100-83115) con aleatorizacion fisica y plazos identicos:

| Controlador | Pases de equipo | Ejecuciones con contacto | Erguidos | Error maximo medio |
|---|---:|---:|---:|---:|
| Guided MAPPO (seleccionado) | 16/16 | 0 | 16/16 | 3,9 cm |
| Primer pase MAPPO | 0/16 | 16 | 16/16 | 5,2 cm |
| Solo planificador | 16/16 | 0 | 16/16 | 3,8 cm |
| Team Crossing original | 0/16 | 16 | 16/16 | 5,0 cm |
| Direccionamiento independiente | 0/16 | 16 | 16/16 | 5,1 cm |

El error maximo es la mayor distancia de cualquier robot a su marca en el instante del plazo, promediada entre ejecuciones. La propia model card advierte de que un empate no demuestra mejora por entrenamiento: "Solo planificador" obtiene 16/16 y 3,8 cm, ligeramente mejor que Guided MAPPO (3,9 cm), por lo que la contribucion del actor aprendido en esta tarea es marginal frente al planificador.

## Requisitos de hardware

- VRAM estimada: no disponible; el actor es un archivo `actor.npz` de tamano reducido (el repositorio completo ocupa 0,0 GB), por lo que la inferencia cabe en CPU.
- GPU recomendadas: no se requiere GPU para la inferencia del actor; el cuello de botella es la simulacion MuJoCo a 200 Hz con 4 robots.
- Cabe en GPU consumer: si, cualquier GPU consumer es suficiente; tambien funciona solo con CPU.
- Opciones de despliegue: script de Python con NumPy 2.5.5, MuJoCo 4.2 y ONNX Runtime 1.32 para el gait VelStand (`velstand.onnx` debe colocarse en el directorio extraido del codigo fuente). No hay integracion con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: la demo se reproduce a 25 fps con episodios de 7,6 s; el actor decide a 2,5 Hz y el gait a 50 Hz. No se publican cifras de latencia por paso ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-ma-021-double-braid (Guided MAPPO) | Actor MAPPO con planificador | no disponible | no aplica | 16/16 pases, 0 contactos, 3,9 cm | no disponible | Hugging Face (0 descargas, 0 likes) |
| microduck-team-crossing | Checkpoint base MAPPO | no disponible | no aplica | 0/16 pases, 16 con contacto, 5,0 cm | no disponible | Hugging Face |
| Solo planificador (control interno) | Planificador de rutas sin actor | no aplica | no aplica | 16/16 pases, 0 contactos, 3,8 cm | no disponible | incluido en el codigo fuente |
| Pollen VelStand | Gait congelado | no disponible | no aplica | no evaluado en esta tarea | no disponible | Hugging Face (pollen-robotics/microduck-policies) |

No se dispone de datos de parametros ni de licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un coordinador exclusivamente de simulacion: depende de posiciones del simulador, intenciones de los companeros y objetivos sincronizados. No hay muestras de Bluetooth, ensayos en mundo real ni comandos de hardware.
- El actor no debe usarse en un slot de marcha individual: esta pensado para la tarea conjunta de cuatro robots.
- Las diferencias de coma flotante entre maquinas pueden alterar los contactos y, por tanto, el resultado de una ejecucion.
- La seleccion del checkpoint se hizo con solo 8 semillas de validacion y la evaluacion con 16 semillas; el margen frente al control "solo planificador" es minimo (3,9 cm frente a 3,8 cm), por lo que la mejora atribuible al aprendizaje no esta demostrada de forma concluyente.
- La licencia no esta disponible, lo que impide confirmar si se permite uso comercial.
- No hay informacion sobre sesgos, alucinacion o limitaciones de idioma porque no es un modelo de lenguaje; esas categorias no aplican.
- Requiere versiones fijadas de dependencias (MuJoCo 4.2, NumPy 2.5.5, ONNX Runtime 1.32) y el gait `velstand.onnx` colocado en el directorio correcto; sin ellos la reproduccion falla.
- El repositorio no tiene descargas ni likes y fue creado en diciembre de 2026, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-ma-021-double-braid
- Coleccion MicroDuck Multi Agent: https://huggingface.co/collections/cagataydev/microduck-multi-agent-6b25cc1be83a616826756ef8
- Checkpoint base Team Crossing: https://huggingface.co/cagataydev/microduck-team-crossing
- Politicas MicroDuck de Pollen Robotics (gait VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Repeticion de la demo: https://huggingface.co/cagataydev/microduck-ma-021-double-braid/resolve/main/replay.mp4
- Run original (rama de archivos): https://huggingface.co/cagataydev/microduck-ma-021-double-braid/tree/5488eaafe44a9d492168c88a06a7f3d7613e3991
