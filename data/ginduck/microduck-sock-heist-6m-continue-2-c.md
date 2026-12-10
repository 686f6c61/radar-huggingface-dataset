# GinDuck/microduck-sock-heist-6m-continue-2-c

## Resumen

microduck-sock-heist-6m-continue-2-c es una politica de control entrenada por refuerzo (reinforcement learning) para el robot cuadrupedo de bajo coste microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo de proposito general: es una politica de locomocion y manipulacion que traduce observaciones de 61 dimensiones en 14 acciones de control a 50 Hz, empaquetada como un grafo ONNX listo para cargar en un slot del daemon robotctl del robot.

El modelo resuelve una tarea concreta y acotada dentro del entorno de simulacion mjlab: un episodio de "robo del calcetin" (sock heist) en el que el cuadrupedo debe esquivar guardias y recoger un calcetin sin ser detectado. Segun la model card, completa cada episodio en aproximadamente 9,5 segundos y se describe como una politica perpetua: se ejecuta de forma continua hasta que se le indique lo contrario, comportandose como una marcha cargada en un slot.

Es relevante ahora por su caracter de ejemplo reproducible de un pipeline completo de RL para robotica de bajo coste: el autor documenta task_id, repositorio, rama, commit, semilla y checkpoint, ademas de los comandos exactos de entrenamiento con uv, lo que permite reproducir el proceso. El checkpoint publicado corresponde a la iteracion 900 de un entrenamiento con 4096 entornos paralelos. El modelo tiene 17 descargas y ningun like en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica neuronal de control entrenada por refuerzo (RL), exportada a ONNX; arquitectura interna no especificada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica de control; observacion de 61 dimensiones por paso, 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye como policy.onnx) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con schema 2 del microduck policy manifest |

## Arquitectura y entrenamiento

La politica se entrena en el entorno mjlab (base mjlab-microduck 0.1.0, commit 1efd853be) sobre la tarea Mjlab-SockHeist6m-MicroDuck del repositorio microduck-challenges de Pollen Robotics, rama sock-continue-2, commit 10ba3a426. El entrenamiento usa 4096 entornos simulados en paralelo, un maximo de 1000 iteraciones y semilla 1; el checkpoint publicado corresponde a la iteracion 900. La observacion tiene 61 dimensiones y la accion 14 dimensiones, con una frecuencia de control de 50 Hz. El normalizador de observaciones esta integrado dentro de policy.onnx, de modo que el robot debe alimentar observaciones en crudo.

El autor advierte de que el entrenamiento no es bit-reproducible entre maquinas: repetir el mismo codigo, uv.lock, comando y semilla produce una politica comparable, pero no los mismos pesos. Se trata de una politica perpetua, es decir, sin condicion de terminacion propia: se ejecuta de forma continua como una marcha cargada en un slot hasta que se le ordene lo contrario. No se documenta en la informacion disponible el numero de tokens (no aplica), la composicion del dataset (es RL en simulacion) ni el uso de RLHF o DPO.

## Capacidades

- Control de locomocion del cuadrupedo microduck a 50 Hz con 14 acciones de salida y 61 dimensiones de observacion.
- Ejecucion de una tarea concreta de evasion y recogida de objeto (sock heist) en el entorno simulado mjlab.
- Comportamiento perpetuo: la politica no termina por si misma y se mantiene activa hasta que el daemon la descarga o la sustituye.
- Normalizacion de observaciones integrada en el grafo ONNX, lo que simplifica la integracion con el daemon.
- Carga directa en el robot mediante el comando robotctl policy load <slot>.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de pensamiento: es una politica de control, no un modelo de lenguaje.

## Casos de uso

- Demostracion de RL en robotica de bajo coste: sirve como ejemplo completo y reproducible de un pipeline de entrenamiento con mjlab, util para docencia o para validar infraestructura de entrenamiento con 4096 entornos paralelos.
- Benchmark interno de politicas de evasion: la tarea sock heist permite comparar variantes de politica (por ejemplo, distintas semillas o checkpoints) midiendo tiempo de episodio, que aqui ronda los 9,5 segundos.
- Prueba de integracion del daemon robotctl: cargar la politica en un slot y verificar el flujo de observaciones en crudo, dado que el normalizador va dentro del ONNX.
- Prototipo de comportamientos de evasion para robots cuadrupedos en entornos con obstaculos dinamicos (guardias simulados), como base para experimentos de navegacion reactiva.
- Validacion de despliegue ONNX en hardware: al ser un grafo ONNX pequeno, permite medir latencia y throughput del runtime en la placa del robot o en un host externo.
- Referencia para reproducibilidad en RL: el autor documenta commit, semilla y comandos exactos, lo que lo convierte en un caso de estudio sobre reproducibilidad parcial (comparable, no identico) en entrenamiento con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada por el autor es el tiempo de finalizacion de cada episodio, de aproximadamente 9,5 segundos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una politica de control exportada a ONNX, la huella es muy reducida y cabe holgadamente en cualquier GPU consumer, aunque no se publican cifras.
- GPU recomendadas: no disponible para inferencia; para el entrenamiento se usaron 4096 entornos paralelos, lo que en la practica requiere GPU de datacenter (A100, H100 o similar), aunque el autor no especifica el hardware empleado.
- Cabe en GPU consumer: si, por el tamano reducido del grafo ONNX, aunque no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime (formato policy.onnx) y el daemon robotctl del microduck mediante robotctl policy load <slot>; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: control a 50 Hz (periodo de 20 ms por paso); no se publican cifras de latencia del runtime.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas comparables del mismo entorno ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Es una politica especifica para una tarea y un robot concretos (microduck, tarea Mjlab-SockHeist6m-MicroDuck); no es un modelo de proposito general ni transferible directamente a otro hardware.
- El comportamiento se ha entrenado en simulacion; no se documenta validacion en el robot fisico ni la brecha sim-a-real (sim-to-real gap).
- No es bit-reproducible: repetir el entrenamiento con la misma semilla produce pesos distintos, segun advierte el autor.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; esos criterios no aplican.
- El modelo tiene muy poca traccion (17 descargas, 0 likes) y no hay publicaciones de benchmarks ni validacion independiente.
- El identificador incluye "6m" y "continue-2-c", que sugieren una variante de continuacion de un entrenamiento previo; no se detalla en la informacion disponible el significado exacto de esos sufijos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-continue-2-c
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentacion del policy manifest (docs/policy-manifest.md en el repositorio del daemon): no disponible como enlace directo en la informacion proporcionada
- QuackPack (Microduck Arena, iMundo): https://www.imundo.ch/quackpack/
