# ethanCSL/openarm_zipper_lerobot_real_smolvla_v00

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales y de estado, y producir comandos de accion de bajo nivel. Esta ficha concreta, `ethanCSL/openarm_zipper_lerobot_real_smolvla_v00`, es un ajuste fino de `lerobot/smolvla_base` sobre un unico conjunto de datos de demostraciones reales para una tarea especifica: sostener una bolsa con cremallera con la mano izquierda y cerrarla con la derecha, sobre el robot `openarm_umeow`.

El modelo resuelve el problema de la imitacion visomotora de precisión en hardware de consumo: recibe tres flujos de camara de 256x256 y un vector de estado de 6 dimensiones, y emite un vector de accion de 16 dimensiones. Con aproximadamente 450 millones de parametros y un repo de 0,9 GB, es desplegable en GPUs de gama media, lo que lo hace relevante para prototipado rapido de politicas roboticas sin infraestructura de centro de datos.

La relevancia actual radica en que SmolVLA demuestra que un VLA pequeno, entrenado con pocos datos (10 episodios, 6015 frames a 30 FPS) y ajustado con LeRobot 0.6.2, puede abordar tareas de manipulacion fina. La licencia Apache 2.0 facilita su reutilizacion comercial, aunque el alcance de la politica esta acotado a la tarea y morfologia concretas del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, ajuste fino de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica de imitacion, no modelo de lenguaje general) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (la instruccion de tarea se aporta como texto; no se especifican idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | openarm_umeow |
| Camaras | body_cam, wrist_cam, right_wrist_cam |
| Entrada de estado | observation.state, shape (6,) |
| Entradas visuales | 3 x (3, 256, 256) |
| Salida de accion | action, shape (16,) |
| Tamano del repo | 0,9 GB |
| Dataset de entrenamiento | ethanCSL/openarm_zipper_lerobot_real_v00 |
| Episodios / frames / FPS | 10 / 6015 / 30 |
| Pasos de entrenamiento | 20000 |
| Batch size | 8 |
| Optimizador / LR | adamw / 0.0001 |
| Seed | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un componente de lenguaje para condicionar la tarea y un cabezal de politica que genera acciones continuas. La variante base se ha disenado para ser compacta y eficiente, con el objetivo de ejecutarse en hardware de consumo. En este ajuste fino, el modelo consume tres imagenes de 256x256 (camara corporal, de muneca y de muneca derecha) junto con un vector de estado de 6 dimensiones, y produce un vector de accion de 16 dimensiones.

El entrenamiento se realizo mediante imitacion supervisada con LeRobot 0.6.2 sobre el dataset `ethanCSL/openarm_zipper_lerobot_real_v00`, compuesto por 10 episodios y 6015 frames a 30 FPS de la tarea "Hold the zipper bag with the left hand and zip it closed with the right hand." Se ejecutaron 20000 pasos con batch size 8, optimizador AdamW y learning rate 0.0001, con semilla 1000. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; el modelo se presenta como una politica de imitacion ajustada desde el checkpoint base.

## Capacidades

- Generacion de acciones de control roboticas continuas (vector de 16 dimensiones) a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa tres flujos simultaneos de 256x256 (cuerpo y dos munecas).
- Condicionamiento por instruccion de tarea en lenguaje natural (la tarea se pasa como texto en el comando de rollout).
- Manipulacion fina bimanual: la tarea entrenada implica sujetar con la mano izquierda y accionar una cremallera con la derecha.
- Ejecucion en hardware de consumo, segun la descripcion de SmolVLA.
- Integracion con el ecosistema LeRobot para rollout y reentrenamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje general).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision general, audio): no disponibles; la vision esta acotada a la percepcion para control.

## Casos de uso

- Automatizacion de cierre de bolsas con cremallera en linea de envasado: la politica ejecuta la secuencia de sujecion y cierre sobre el robot `openarm_umeow` con las tres camaras configuradas, adecuada para tareas repetitivas de manipulacion fina.
- Prototipado rapido de politicas de imitacion: con 10 episodios y 20000 pasos de entrenamiento, sirve como plantilla para validar el flujo completo de LeRobot (grabacion, entrenamiento, rollout) antes de escalar a datasets mayores.
- Investigacion en manipulacion bimanual: el modelo permite estudiar como un VLA compacto coordina dos brazos con percepcion de cuerpo y munecas, y comparar con variantes de mayor tamano.
- Demostraciones en hardware de consumo: al ocupar 0,9 GB en safetensors y ~450M parametros, puede desplegarse en estaciones con GPU de gama media para exhibiciones o laboratorios docentes.
- Base para ajuste fino en tareas similares de cremalleras o textiles: al derivar de `lerobot/smolvla_base` y usar Apache 2.0, se puede reentrenar con nuevos datasets manteniendo la receta de hiperparametros documentada.
- Evaluacion de robustez ante variaciones de iluminacion y posicion: al no haber resultados de evaluacion publicados, el modelo es util como caso de estudio para medir tasa de exito con el protocolo de trials que sugiere la model card.
- Integracion en pipelines de investigacion reproducible: la configuracion completa (seed, LR, batch, version de LeRobot) permite replicar el entrenamiento y auditar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica y sugiere una tabla de trials/success rate que no esta cumplimentada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450M parametros y pesos safetensors de 0,9 GB, la inferencia en precision completa requiere del orden de 2-4 GB incluyendo activaciones y buffers de vision, aunque no se documenta una cifra oficial.
- GPU recomendadas: no especificadas en la informacion disponible; SmolVLA se describe como desplegable en hardware de consumo.
- Compatibilidad con GPU de consumo: probable segun la descripcion de SmolVLA, pero sin lista oficial de modelos verificados.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI para esta politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openarm_zipper_lerobot_real_smolvla_v00 | 450.046.176 | no disponible | sin evaluacion publicada | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas VLA de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La politica esta entrenada para una unica tarea y morfologia (`openarm_umeow`); no se espera generalizacion a otras tareas, objetos o robots sin reentrenamiento.
- El dataset es muy reducido (10 episodios, 6015 frames), lo que incrementa el riesgo de sobreajuste y de baja robustez ante cambios de posicion, iluminacion o distractores.
- No hay resultados de evaluacion publicados; se desconoce la tasa de exito real en produccion.
- Las camaras deben coincidir con los nombres y claves de observacion del entrenamiento (`body_cam`, `wrist_cam`, `right_wrist_cam`); una configuracion distinta invalida la politica.
- No se documentan sesgos especificos ni comportamiento multilingue; la instruccion de tarea es un condicionamiento, no una capacidad conversacional.
- Riesgo de alucinacion en el sentido de acciones no validas fisicamente: al ser una politica de imitacion, puede generar trayectorias fuera de distribucion ante estados no vistos.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad fisica en el robot recae en el integrador.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que limita opciones de despliegue en entornos sin PyTorch/LeRobot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_zipper_lerobot_real_smolvla_v00
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_zipper_lerobot_real_v00
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_zipper_lerobot_real_v00
