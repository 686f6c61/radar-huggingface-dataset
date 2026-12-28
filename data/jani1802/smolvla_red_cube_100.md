# Jani1802/smolvla_red_cube_100

## Resumen

`Jani1802/smolvla_red_cube_100` es una politica de imitacion de tipo vision-language-action (VLA) basada en SmolVLA, entrenada con la libreria LeRobot sobre un unico conjunto de datos de demostraciones reales (`Jani1802/red_cube_70`). El modelo resuelve una tarea concreta de manipulacion robotica: coger un cubo rojo y depositarlo sobre un panuelo blanco, a partir de un vector de estado articular de 6 dimensiones y cuatro entradas visuales.

El peso total registrado en los metadatos del Hub es de 450.046.176 parametros, en formato safetensors, y el repositorio ocupa 0,9 GB. La arquitectura de referencia SmolVLA (paper arXiv:2506.01844) esta disenada para ser compacta y ejecutable en hardware de consumo, lo que la hace relevante para laboratorios con robots de bajo coste (perfil `so_follower`) que quieren validar un pipeline completo de grabacion, entrenamiento y despliegue sin infraestructura de servidor.

Se trata de un modelo de autor unico con 0 descargas y 0 me gusta, sin licencia declarada ni resultados de evaluacion publicados, por lo que debe tratarse como un artefacto experimental de demostracion y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer multimodal con flujo de acciones) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (modelo de accion robotica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Biblioteca | lerobot 0.7.2 |
| Tipo de robot | `so_follower` |
| Camaras | `top`, `tripod` |
| Entradas | `observation.state` (6,), 3 imagenes (3, 256, 256), 1 imagen (3, 480, 640) |
| Salidas | `action` (6,) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo vision-language-action compacto que combina un codificador visual, un backbone de lenguaje y un modulo de generacion de acciones (flujo de matching) que produce comandos de control continuos. La politica consume un vector de estado de 6 dimensiones junto con cuatro imagenes (tres a 256x256 y una a 480x640) y genera un vector de accion de 6 dimensiones, adecuado para un brazo `so_follower`.

El entrenamiento se realizo con LeRobot 0.7.2 sobre el dataset `Jani1802/red_cube_70`: 100 episodios, 40.779 fotogramas a 30 FPS, con la unica instruccion de tarea "Pick up the red cube and place it on the white tissue". La configuracion fue de 8.000 pasos, tamano de lote 64, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. No se indica en la informacion disponible si hubo etapas de RLHF, DPO ni preentrenamiento adicional sobre el backbone.

## Capacidades

- Generacion de acciones de manipulacion robotica a partir de observaciones multimodales (estado articular + imagenes).
- Ejecucion de una tarea concreta: coger un cubo rojo y colocarlo sobre un panuelo blanco.
- Consumo de multiples camaras simultaneas (hasta cuatro vistas con resoluciones distintas).
- Control de un brazo de tipo `so_follower` con espacio de accion de 6 dimensiones.
- Integracion con el ecosistema LeRobot mediante los comandos `lerobot-rollout` y `lerobot-train`.
- No se han documentado capacidades de tool calling, razonamiento multi-paso, multilingue, modo de pensamiento, vision general ni audio.

## Casos de uso

- Validacion de pipeline de imitacion extremo a extremo: grabar 100 episodios con LeRobot, entrenar una politica SmolVLA y ejecutarla con `lerobot-rollout` sobre un brazo `so_follower`, para comprobar que la cadena de captura, preprocesado y despliegue funciona antes de escalar a tareas mas complejas.
- Demostracion docente en robotica de manipulacion: sirve como ejemplo reproducible de aprendizaje por imitacion sobre un caso sencillo (pick-and-place de un objeto de un color y destino fijos) con datos abiertos y codigo de entrenamiento documentado.
- Punto de partida para ajuste fino: el checkpoint (8.000 pasos, lote 64) puede usarse como inicializacion para nuevas tareas de recogida y colocacion con el mismo robot, cambiando el dataset y la instruccion.
- Pruebas de generalizacion a variaciones de iluminacion y posicion: con la politica entrenada en un dominio estrecho, se pueden medir tasas de exito frente a distractores, cambios de fondo o reubicaciones del cubo, siempre que se registren nuevas evaluaciones.
- Referencia para comparaciones de arquitecturas VLA compactas: al tener una configuracion de entrenamiento completa y publica (pasos, lote, lr, semilla), permite reproducir el experimento y comparar frente a otras politicas entrenadas sobre los mismos 100 episodios.
- Automatizacion de una celda de baja complejidad: en una mesa de trabajo con dos camaras fijas (por ejemplo `top` y `tripod`), ejecutar repetidamente el pick-and-place del cubo rojo como prueba de ciclo en un laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica ("No evaluation results have been provided for this policy yet"), y el campo de evaluacion aparece vacio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en safetensors (0,9 GB de repositorio), la carga en precision nativa requiere en torno a 1-2 GB de memoria, y con cuantizacion se podria reducir por debajo de 1 GB.
- GPU recomendadas: no disponible; la model card generica de SmolVLA afirma que puede desplegarse en hardware de consumo.
- Compatibilidad con GPU de consumo: presumiblemente si, dado el numero de parametros (450 M), aunque no se especifica un modelo concreto.
- Opciones de despliegue: `lerobot` (comando `lerobot-rollout` con `--policy.path`), y `lerobot-train` para reentrenamiento; no se mentiona soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La configuracion de datos indica 30 FPS de grabacion, pero no se publica latencia de inferencia ni tasa de exito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Jani1802/smolvla_red_cube_100` | 450 M | no disponible | sin evaluacion publicada | no disponible | Hub, 0 descargas |
| SmolVLA (referencia) | no disponible | no disponible | competitivo segun paper arXiv:2506.01844 | segun paper | repositorio LeRobot |
| Otras politicas LeRobot para `so_follower` | variable | no disponible | variable | variable | Hub |

No se dispone de datos comparativos de rendimiento entre esta politica y alternativas de la misma tarea, ya que no hay evaluacion publicada ni conjunto de tareas comun.

## Limitaciones y advertencias

- Dominio muy estrecho: entrenada para una unica tarea ("Pick up the red cube and place it on the white tissue") con objetos, colores y destino fijos; no hay evidencia de generalizacion a otros objetos o tareas.
- Sin resultados de evaluacion: se desconoce la tasa de exito en robot real, incluso en la tarea de entrenamiento.
- Licencia no declarada: la model card indica "License: [More Information Needed]", por lo que no se puede asumir uso comercial sin contactar con el autor.
- Sin datos de sesgo, alucinacion o seguridad: al ser un modelo de accion y no de texto, los riesgos son de ejecucion fisica incorrecta (colisiones, agarre fallido) y no de contenido generado.
- Dependencia de la configuracion de camaras: las claves de observacion (`observation.images.camera1`, `camera2`, `camera3`, `empty_camera_0`) y el vector de estado de 6 dimensiones deben coincidir exactamente con el entrenamiento; cualquier cambio de sensores invalida la politica.
- Dataset pequeno: 100 episodios y 40.779 fotogramas son insuficientes para garantizar robustez ante cambios de iluminacion, fondo o posicion.
- Version de la herramienta: entrenada con LeRobot 0.7.2, por lo que pueden existir incompatibilidades con versiones posteriores.
- Repositorio de autor unico con 0 descargas: sin mantenimiento ni soporte comunitario verificable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jani1802/smolvla_red_cube_100
- Dataset de entrenamiento: https://huggingface.co/datasets/Jani1802/red_cube_70
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Jani1802/red_cube_70
