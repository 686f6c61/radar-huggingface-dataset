# Fork123/smolvla_complex_set1_220eps_ce5Setting

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y de estado, y de una instruccion en lenguaje natural. Este repositorio concreto, `Fork123/smolvla_complex_set1_220eps_ce5Setting`, es un ajuste fino del checkpoint base `lerobot/smolvla_base` sobre un conjunto de datos propio del autor, orientado a una tarea especifica de manipulacion.

El modelo resuelve el problema de la politica robotica de imitacion: dado un estado de articulaciones de 6 dimensiones y tres camaras de 256x256, produce un vector de accion de 6 dimensiones. La tarea entrenada consiste en coger un perfil de aluminio, usarlo para pulsar un boton rojo luminoso y devolver el perfil a una zona marcada con cinta amarilla. El entrenamiento se realizo con LeRobot 0.6.2 sobre 220 episodios y 96.271 fotogramas a 30 FPS.

Es relevante porque demuestra el flujo completo de ajuste fino de un VLA pequeno sobre hardware de consumo, con licencia Apache 2.0 y pesos en safetensors, lo que permite reproducir y desplegar la politica en un robot `so_follower` sin infraestructura especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, segun SmolVLA (paper arXiv:2506.01844) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan en texto; el modelo card no declara cobertura linguistica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |
| Modelo base | `lerobot/smolvla_base` (ajuste fino) |
| Tipo de robot | `so_follower` |
| Camaras | `wrist`, `front`, `top` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | 3 x `(3, 256, 256)` |
| Salida | `action`, forma `(6,)` |
| Dataset de entrenamiento | `Fork123/Test5-220eps-complex-set1` (220 episodios, 96.271 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 30.000 |
| Batch size | 64 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |
| Descargas | 31 |
| Likes | 0 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un componente de lenguaje y un cabezal de acciones, segun se describe en el paper arXiv:2506.01844. El modelo card no detalla la composicion interna de capas ni el numero de parametros, por lo que esos datos figuran como no disponibles. La politica consume tres flujos de imagen de 256x256 y un vector de estado de 6 dimensiones, y emite directamente un vector de accion de 6 dimensiones.

El ajuste fino se realizo por imitacion supervisada sobre el dataset `Fork123/Test5-220eps-complex-set1`, con 220 episodios y 96.271 fotogramas a 30 FPS, durante 30.000 pasos con batch de 64, AdamW y learning rate 0,0001. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de refuerzo; el pipeline es el estandar de LeRobot para politicas de imitacion. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal para este checkpoint concreto.

## Capacidades

- Control robotico de manipulacion: genera acciones de 6 grados de libertad a partir de observaciones multimodales.
- Fusion vision-lenguaje-accion: integra tres camaras y una instruccion textual de tarea para condicionar la politica.
- Ejecucion de tareas compuestas de varios pasos: el dataset de entrenamiento cubre una secuencia de coger, pulsar y devolver un objeto.
- Inferencia en hardware de consumo: segun el paper, SmolVLA esta pensado para desplegarse en equipos de gama consumer.
- Integracion con LeRobot: comandos `lerobot-rollout` y `lerobot-train` para ejecucion y reentrenamiento.
- Ajuste fino reproducible: hiperparametros y semilla documentados en el model card.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento explicito; el modelo es una politica robotica, no un LLM de proposito general.

## Casos de uso

- Automatizacion de una celda de montaje: la politica ejecuta la secuencia de coger el perfil de aluminio, pulsarlo contra el boton rojo y devolverlo a la zona de cinta amarilla, replicando la tarea exacta del dataset.
- Prototipado de politicas de imitacion: sirve como punto de partida reproducible (semilla 1000, 30.000 pasos) para equipos que quieran validar el flujo de LeRobot antes de escalar a tareas propias.
- Investigacion en VLA compactos: permite estudiar el comportamiento de SmolVLA en una tarea de contacto con objeto y boton, con tres vistas sincronizadas.
- Benchmark interno de manipulacion: al estar entrenado sobre 220 episodios, puede usarse como referencia base para comparar nuevas politicas sobre el mismo conjunto de datos.
- Despliegue en robot de bajo coste: el tipo `so_follower` y la orientacion a hardware consumer facilitan pruebas en laboratorios sin GPUs de datacenter.
- Reentrenamiento y transferencia: el checkpoint sirve para ajustar variantes de la tarea (posiciones, iluminacion, distractores) usando `lerobot-train` sobre el modelo base o sobre este mismo.
- Demostraciones educativas: util para talleres sobre LeRobot que necesiten una politica ya entrenada y con comandos de rollout documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card indica explicitamente que aun no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el model card no publica el numero de parametros ni el consumo de memoria.
- GPU recomendadas: no disponible; el paper de SmolVLA indica despliegue en hardware de consumo, pero no se concretan modelos.
- Cabe en GPU consumer: probablemente si, segun la orientacion del paper a hardware de gama consumer, aunque no se confirma con cifras para este checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Fork123/smolvla_complex_set1_220eps_ce5Setting`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica.
- Latencia y throughput: no disponibles; la captura de datos se realizo a 30 FPS, pero no se publica la tasa de inferencia de la politica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Fork123/smolvla_complex_set1_220eps_ce5Setting` | no disponible | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face, 31 descargas |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible en la informacion | Apache 2.0 (segun repositorio base) | Hugging Face |
| Otros VLA compactos (p. ej. variantes de OpenVLA) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sin evaluacion publicada: el model card declara que no hay resultados de exito en robot real, por lo que el rendimiento real es desconocido.
- Especificidad de tarea: la politica esta entrenada para una unica instruccion (coger el perfil, pulsar el boton rojo y devolverlo a la cinta amarilla); fuera de ese contexto su comportamiento no esta garantizado.
- Dependencia de la configuracion de camaras: requiere exactamente las vistas `wrist`, `front` y `top` con las claves de observacion del entrenamiento; un montaje distinto invalida la politica.
- Dependencia del robot: disenada para `so_follower` con estado de 6 dimensiones; no es portable directamente a otras morfologias.
- Riesgo de sobreajuste al dataset: 220 episodios y 30.000 pasos con un unico conjunto pueden producir poca generalizacion ante cambios de iluminacion, posicion de objetos o distractores.
- Sesgos: no documentados; al ser una politica de imitacion, hereda los sesgos y la distribucion del dataset de demostraciones.
- Alucinacion: no aplica en el sentido de generacion de texto, pero la politica puede producir acciones fuera de distribucion ante observaciones no vistas.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene verificar la licencia del modelo base y del dataset.
- Idiomas: no se declara cobertura linguistica; las instrucciones de tarea se pasan como texto y no hay evaluacion multilingue.
- Repositorio de 0,0 GB reportado: el tamano indicado en la metadata no refleja necesariamente el peso real de los safetensors; conviene comprobar los archivos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fork123/smolvla_complex_set1_220eps_ce5Setting
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Fork123/Test5-220eps-complex-set1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Fork123/Test5-220eps-complex-set1
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
