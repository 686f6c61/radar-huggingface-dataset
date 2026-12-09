# GinDuck/microduck-sprint-2m-sprint-2-e

## Resumen

microduck-sprint-2m-sprint-2-e es un checkpoint de politica de control entrenada mediante aprendizaje por refuerzo para el robot cuadrupedo microduck de Pollen Robotics. Lo publica el usuario GinDuck en Hugging Face como parte de su segunda tanda de experimentos (sprint 2), con un recetario compartido por otro autor de la comunidad (TheSauceman). No es un modelo de lenguaje: es una politica de comportamiento que se ejecuta en el robot y produce acciones motoras a partir de observaciones sensoriales.

La politica opera a 50 Hz con un espacio de observacion de 61 dimensiones y un espacio de accion de 14 dimensiones, y se distribuye empaquetada como `policy.onnx` con el normalizador de observaciones integrado en el propio grafo, de modo que el consumidor puede alimentar observaciones crudas. Se trata de una politica perpetua: una marcha que se ejecuta de forma continua hasta que se le indique lo contrario, cargada en una ranura de politica del daemon del robot.

El checkpoint corresponde a la iteracion 2000 de un entrenamiento con 4096 entornos paralelos y semilla 1, sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio microduck-challenges (rama `race-2`). Su objetivo declarado es maximizar velocidad bruta de desplazamiento, completando cada carrera en aproximadamente 1,2 segundos. El modelo tiene un interes practico limitado fuera del ecosistema microduck: es un artefacto de investigacion en robotica y RL, no un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica de aprendizaje por refuerzo exportada a ONNX (no se especifica la topologia de red en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de politicas microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tamano del repositorio | 0,0 GB (redondeado) |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red neuronal de la politica; solo indica que se exporta a ONNX con el normalizador de observaciones embebido. El entrenamiento se realizo con `mjlab-microduck 0.1.0` (commit `1efd853be`), un entorno de simulacion fisica basado en MuJoCo, sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `race-2`, commit `b44f7ffc9`.

La receta de entrenamiento usa 4096 entornos paralelos, un maximo de 3000 iteraciones y semilla 1, con registro en TensorBoard y nombre de ejecucion `sprint-2`. El checkpoint publicado corresponde a la iteracion 2000. El autor advierte explicitamente que el entrenamiento no es reproducible bit a bit entre maquinas: repetir el proceso con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, pero no los mismos pesos. No se documenta el numero de pasos de entorno, la composicion del dataset (aqui generado por simulacion) ni si hubo fases de RLHF o DPO, que no aplican a este tipo de artefacto.

## Capacidades

- Locomocion cuadrupeda de alta velocidad: marcha perpetua disenada para maximizar la velocidad de desplazamiento.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones motoras.
- Ejecucion continua: la politica corre hasta que se detiene de forma externa; no tiene condicion de terminacion propia.
- Integracion con el daemon del robot mediante `robotctl policy load` y ranuras de politica.
- Normalizacion de observaciones integrada en el modelo: acepta observaciones crudas sin preprocesado externo.
- Exportacion ONNX, lo que permite inferencia portable en el runtime del robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Carreras y competiciones en la Microduck Arena: la politica esta optimizada para completar el recorrido de sprint en aproximadamente 1,2 segundos, por lo que es adecuada para participar en las clasificaciones de velocidad de la comunidad.
- Demostraciones de locomocion rapida: sirve para mostrar el comportamiento dinamico del cuadrupedo en ferias, videos o presentaciones, cargandola en una ranura y dejandola correr de forma continua.
- Banco de pruebas de control a 50 Hz: util para validar la cadena de inferencia ONNX, la latencia del daemon y el pipeline de observacion-accion en el robot real.
- Base de comparacion para experimentos de RL: al estar documentados tarea, commit, semilla e iteracion, permite contrastar recetas propias contra una referencia de velocidad conocida.
- Investigacion en sim-a-real para cuadrupedos de bajo coste: el modelo sirve como punto de partida para estudiar transferencia de politicas entrenadas en MuJoCo a hardware microduck.
- Docencia y divulgacion en robotica con refuerzo: el flujo completo (clonar repositorio, `uv sync`, entrenar y desplegar) es reproducible y sirve para explicar el ciclo de vida de una politica de RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica declarada es cualitativa y de comportamiento: cada carrera se completa en aproximadamente 1,2 segundos. No hay tablas de recompensa, velocidad media, tasa de exito ni comparaciones numericas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio se redondea a 0,0 GB, lo que sugiere un modelo muy pequeno, pero no se publican parametros ni huella de memoria.
- GPU recomendadas: no disponibles. Al ejecutarse en el robot microduck, la inferencia se realiza previsiblemente en la CPU del propio robot o en un equipo embebido; no se documenta.
- Compatibilidad con GPU de consumo: probablemente irrelevante dado el caracter embebido del despliegue, pero no confirmado en la informacion disponible.
- Opciones de despliegue: runtime ONNX a traves del daemon microduck (`robotctl policy load <slot> ...`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El unico dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms por paso) y la duracion de carrera de aproximadamente 1,2 segundos.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas microduck con las que comparar parametros, contexto, rendimiento o licencia. Como referencia contextual, la model card menciona que la receta de entrenamiento es compartida por TheSauceman, pero no se aportan datos de sus checkpoints.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir permiso de uso comercial ni de redistribucion; conviene contactar con el autor antes de integrarlo en productos.
- Modelo altamente especifico: solo funciona con el robot microduck y su daemon; no es reutilizable fuera de ese ecosistema.
- Sin garantias de robustez: es una politica entrenada en simulacion para una tarea de sprint; no se documenta su comportamiento ante perturbaciones, terreno irregular o fallos de sensores.
- Reproducibilidad limitada: el autor advierte que el reentrenamiento no es bit a bit reproducible, lo que dificulta auditar exactamente los pesos publicados.
- Ausencia de evaluacion cuantitativa: no hay benchmarks, tasas de exito ni comparaciones que permitan juzgar el rendimiento mas alla de la duracion declarada de la carrera.
- Riesgo de alucinacion: no aplica, al no ser un modelo generativo de texto.
- Sesgos conocidos: no aplica en el sentido habitual de sesgos linguisticos; el comportamiento esta sesgado por la recompensa de velocidad, lo que puede priorizar rapidez sobre estabilidad.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el estado del repositorio antes de depender de el.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-e
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicacion QuackPack (clasificaciones y repeticiones 3D): https://www.imundo.ch/quackpack/
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (referenciada en la model card, sin URL directa)
