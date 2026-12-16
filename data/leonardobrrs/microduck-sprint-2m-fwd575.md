# leonardobrrs/microduck-sprint-2m-fwd575

## Resumen

`microduck-sprint-2m-fwd575` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador de locomocion que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse de forma perpetua en el robot (la marcha se mantiene hasta recibir una orden en sentido contrario).

El modelo se ha entrenado con el framework `mjlab-microduck` (version 0.1.0) sobre el entorno de simulacion MuJoCo, dentro del repositorio `microduck-challenges` de Pollen Robotics, en la tarea `Mjlab-Sprint2m-MicroDuck`. El resultado es un checkpoint (iteracion 1000, semilla 1) exportado a ONNX con el normalizador de observaciones integrado en `policy.onnx`, de modo que el robot puede alimentarse con observaciones en bruto.

Su relevancia es practica: se distribuye como un slot de politica cargable mediante el comando `robotctl policy load`, con un `manifest.json` conforme al esquema 2 del manifiesto de politicas del daemon de microduck. El repositorio ocupa 0.0 GB (pesos muy ligeros, coherentes con una politica de control de redes pequenas), aunque no se publican el numero exacto de parametros ni la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de RL para control; red neuronal de la que no se detalla la topologia) |
| Parametros totales | no disponible (el identificador incluye "2m", sin confirmacion en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Libreria | microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (capas, activaciones, tipo de politica). Lo que si documenta es el procedimiento de entrenamiento: aprendizaje por refuerzo en simulacion con `mjlab-microduck 0.1.0` (commit `1efd853be`), sobre el repositorio `microduck-challenges` (rama `main`, commit `f4314592a`). El entrenamiento se lanzo el 2026-12-15 a las 22:39:44 UTC con 4096 entornos paralelos, un maximo de 1500 iteraciones, semilla 1, registro en TensorBoard y reanudacion desde el checkpoint `model_1500.pt` de la ejecucion `2026-12-15_14-41-21_run-1215-1440`. El checkpoint final publicado corresponde a la iteracion 1000.

El autor advierte explicitamente de que el entrenamiento no es reproducible bit a bit entre maquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una politica comparable, pero no identica. No se detallan la funcion de recompensa, la composicion del dataset (aqui no hay dataset, sino simulacion) ni el uso de tecnicas como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Locomocion perpetua del robot microduck: la politica mantiene la marcha de forma indefinida hasta que se le indica lo contrario.
- Control en tiempo real a 50 Hz con 14 acciones de salida.
- Normalizacion de observaciones integrada en el grafo ONNX: acepta observaciones en bruto de 61 dimensiones.
- Carga directa como slot de politica en el robot mediante `robotctl policy load <slot> leonardobrrs/microduck-sprint-2m-fwd575`.
- Compatibilidad con el manifiesto de politicas del daemon (esquema 2), lo que facilita el despliegue y la gestion de versiones.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues: es un controlador de robot, no un modelo de lenguaje.

## Casos de uso

- Marcha continua en el robot microduck: cargar la politica en un slot y dejar que el robot camine de forma perpetua, util para demostraciones de locomocion en ferias o laboratorios donde se necesita un comportamiento estable sin intervencion.
- Investigacion en aprendizaje por refuerzo: usar la politica como linea base reproducible (mismo commit, mismo `uv.lock`, misma semilla) para comparar nuevas politicas en la tarea `Mjlab-Sprint2m-MicroDuck`.
- Desarrollo de retos de robotica: el repositorio `microduck-challenges` agrupa tareas; esta politica sirve como referencia de rendimiento para quienes entrenan sus propios controladores.
- Integracion en pipelines de control del daemon: al seguir el esquema 2 del manifiesto, la politica se puede versionar y desplegar con las mismas herramientas que el resto de slots del robot.
- Validacion de simulacion a realidad: al exportarse en ONNX con el normalizador incluido, se simplifica la transferencia del simulador MuJoCo al robot fisico sin recalibrar observaciones.
- Docencia y prototipado rapido: por su ligereza (repositorio de 0.0 GB) y su despliegue en un solo comando, es adecuada para talleres donde se ensena RL aplicado a robotica sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recompensa, velocidad de marcha, tasa de exito ni comparaciones numericas con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0.0 GB) y la naturaleza de una politica de control a 50 Hz, cabe previsiblemente en cualquier GPU consumer e incluso en CPU, pero no hay datos oficiales.
- GPU recomendadas: no disponible. El entrenamiento se realizo con 4096 entornos paralelos, lo que sugiere el uso de una GPU de gama alta (A100/H100 o similar), pero la model card no lo especifica.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del artefacto ONNX, aunque no se confirma en la documentacion.
- Opciones de despliegue: runtime ONNX en el propio robot a traves del daemon de microduck (`robotctl policy load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible; el unico dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No se dispone de informacion sobre otras politicas comparables en la model card ni en los metadatos. El repositorio `microduck-challenges` podria contener otras politicas de la misma familia, pero no se detallan en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-2m-fwd575 | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia no esta declarada, por lo que no se puede asumir uso comercial sin consultar al autor.
- No se documenta la arquitectura ni el numero de parametros; el sufijo "2m" del nombre sugiere 2 millones, pero es una inferencia no confirmada.
- El entrenamiento no es reproducible bit a bit: los pesos obtenidos en otra maquina seran distintos aunque la politica sea comparable.
- La politica esta entrenada para una tarea concreta (`Mjlab-Sprint2m-MicroDuck`) y un robot concreto (microduck); no se garantiza su transferencia a otras morfologias o condiciones.
- No se publican metricas de robustez ante perturbaciones, terrenos irregulares o fallos de sensores.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-16), lo que indica que es un artefacto reciente y sin validacion externa conocida.
- No hay informacion sobre sesgos, alucinacion ni limitaciones de contexto o idioma porque no aplican a un controlador de robot.

## Enlaces

- Hugging Face: https://huggingface.co/leonardobrrs/microduck-sprint-2m-fwd575
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
