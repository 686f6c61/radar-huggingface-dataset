# HorizonRobotics/HWM-0-RoboLab

## Resumen

HWM-0-RoboLab es un checkpoint de politica robota publicado por Horizon Robotics (equipo HWM) bajo el paraguas de HWM-0, un modelo de mundo unificado orientado a vision-language-action (VLA). El modelo ejecuta manipulacion de un solo brazo en el entorno NVIDIA RoboLab: recibe vistas de hombro izquierdo y derecho, una vista de muñeca y el estado del robot, y predice siete incrementos articulares mas una apertura de pinza, cada incremento relativo a las posiciones articulares al inicio de la ventana de prediccion.

El checkpoint combina un codificador vision-lenguaje que interpreta la instruccion y las camaras con un modelo de prediccion de video del que el modulo de accion extrae caracteristicas para generar secuencias de acciones. Segun la model card, el aprendizaje procede de videos humanos, demostraciones de robot e interacciones simuladas. El checkpoint tiene 5.034.874.395 parametros (repo de 17,3 GB) y se distribuye bajo Apache 2.0. Su relevancia actual radica en que es un ejemplo de world model aplicado directamente a control, con predicciones a 30 Hz convertidas a comandos de simulador a 15 Hz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo con codificador vision-lenguaje y modelo de prediccion de video que alimenta un modulo de acciones; familia HWM (world model unificado para VLA) |
| Parametros totales | 5.034.874.395 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors raiz, mas directorios text_encoder/ y vae/); tamano del repo 17,3 GB |

Datos adicionales de metadatos: pipeline `robotics`, libreria `hwm`, tags `robolab`, `world-model`, `vision-language-action`, `diffusers` y `arxiv:2612.24933`. Fecha de creacion 2026-12-15, ultima actualizacion 2026-12-25.

## Arquitectura y entrenamiento

HWM-0 se presenta como un modelo de mundo unificado para aprendizaje robota: un codificador vision-lenguaje procesa la instruccion de texto y las vistas de camara, mientras que el modulo de accion utiliza caracteristicas producidas por el modelo de prediccion de video para emitir una secuencia de acciones. En este checkpoint esas acciones son siete deltas articulares (relativos a las posiciones al inicio de la ventana) mas una apertura de pinza, predicciones a 30 Hz. El adapter de RoboLab se encarga de las convenciones de observacion y accion y convierte las predicciones a 30 Hz en comandos de simulador a 15 Hz.

Segun la model card, el entrenamiento combina videos humanos, demostraciones de robot e interacciones simuladas. No se detalla en la informacion disponible el numero de tokens, la composicion exacta del dataset, ni si se emplearon RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) mas alla de la integracion world-model/VLA descrita.

## Capacidades

- Prediccion de acciones robotas: siete incrementos articulares y apertura de pinza para manipulacion de un solo brazo en RoboLab.
- Uso multimodal de observaciones: dos vistas de hombro (izquierda y derecha), una vista de muñeca y el estado del robot.
- Interpretacion de instrucciones en lenguaje natural mediante el codificador vision-lenguaje.
- Razonamiento anticipatorio mediante el modelo de prediccion de video, cuyas caracteristicas guian el modulo de acciones.
- Generacion de secuencias de acciones a 30 Hz, reescaladas a 15 Hz para el simulador por el adapter de RoboLab.
- Integracion con el ecosistema diffusers/hwm (README, pipeline HWM0Pipeline en versiones posteriores).
- No se declaran capacidades de tool calling, agentes multi-paso, vision generalista, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion de politicas en NVIDIA RoboLab: ejecutar el checkpoint como politica de referencia en tareas de manipulacion con una sola pinza, aprovechando las convenciones de observacion y accion que aporta el adapter.
- Generacion de datos de entrenamiento en simulacion: usar el modelo de mundo para predecir rollouts condicionados por instruccion y estado del robot, ampliando datasets de imitacion.
- Investigacion en world models para robotica: comparar la senal de prediccion de video (30 Hz) frente a la accion generada, evaluando coherencia temporal y consistencia fisica.
- Transferencia de videos humanos a control: el entrenamiento declarado con videos humanos, demostraciones e interacciones simuladas permite estudiar su rendimiento en escenarios no vistos y el grado de transferencia.
- Control en tiempo real de simulación: la conversion de 30 Hz a 15 Hz encaja con bucles de control de simulador, lo que permite integrar el checkpoint en pipelines existentes de RoboLab e Isaac Sim.
- Linea base para experimentos de manipulacion multi-vista: comparar estrategias de fusion de dos vistas de hombro y vista de muñeca usando el mismo backbone y adapter.
- Estudio de escalado en aprendizaje robota: el informe tecnico (arXiv:2612.24933) documenta el enfoque de escalado mediante world modeling unificado, y este checkpoint sirve como material reproducible para analisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; a partir de 5,03 mil millones de parametros y 17,3 GB de repo, una inferencia en fp16 rondaria ~10 GB mas overhead de text_encoder, VAE y buffers, y ~5-6 GB en cuantizacion de 8 bits, si bien no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado; por tamano seria viable en GPUs de 24 GB como la RTX 4090 en fp16 si las dependencias de Isaac Sim no lo impiden (no disponible).
- Despliegue: el README indica usar un loader compatible con el layout antiguo (sin `model_index.json`) o re-exportar el modelo para el evaluador unificado de HWM con `--model /path/to/export`. No se detalla soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput: no disponible; se conoce unicamente la frecuencia de prediccion de 30 Hz y la de comandos de simulador a 15 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-RoboLab | 5,03 mil millones | no disponible | no disponible | Apache 2.0 | Hugging Face (HorizonRobotics/HWM-0-RoboLab) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos sobre modelos comparables de la misma categoria (politicas VLA o world models para manipulacion) en la informacion disponible.

## Limitaciones y advertencias

- El checkpoint esta especializado en manipulacion de un solo brazo en RoboLab; no se declara su generalizacion a otros entornos, robots o tareas.
- La model card advierte de que esta instantanea es anterior al formato `model_index.json` requerido por `HWM0Pipeline.from_pretrained`, por lo que se necesita un loader compatible o una re-exportacion.
- Debe mantenerse la estructura completa (model.safetensors raiz junto con text_encoder/ y vae/); descargar solo el archivo de pesos no es suficiente.
- Licencia Apache 2.0 en los pesos, pero algunos assets de RoboLab tienen terminos no comerciales y la licencia de Isaac Sim se aplica por separado. Verificar antes de uso comercial o redistribucion.
- Al redistribuir pesos o derivados hay que incluir la licencia, marcar archivos modificados y conservar avisos de copyright y atribucion (NOTICE.md).
- No se documentan sesgos conocidos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto. Tampoco datos de cuantizacion o benchmarks.
- El numero de descargas (32) y likes (0) indica un uso incipiente; no hay evidencia publica de estabilidad en produccion mas alla de la evaluacion en simulador.
- La fecha de creacion del repositorio es reciente (2026-12-15); el ecosistema de loaders y documentacion puede estar incompleto.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-RoboLab
- Informe tecnico: https://arxiv.org/abs/2612.24933
- Proyecto: https://horizonrobotics.github.io/HWM/
- Codigo: https://github.com/HorizonRobotics/HWM
- Coleccion de modelos: https://huggingface.co/collections/HorizonRobotics/hwm
- NVIDIA RoboLab: https://github.com/NVlabs/RoboLab
- Avisos de terceros de RoboLab: https://github.com/NVlabs/RoboLab/blob/ad45d4f974725d020f82c2b0d77d78533aeba2b3/THIRD_PARTY_NOTICES.md#bundled-assets
- Licencia Isaac Sim: https://docs.isaacsim.omniverse.nvidia.com/5.1.0/installation/install_python.html
