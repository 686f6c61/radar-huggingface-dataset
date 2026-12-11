# Ishaan-codes11/smolvla_combo11_pol

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot. Combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para traducir observaciones multimodales (imagenes y estado del robot) en comandos motores de bajo nivel. El modelo base `lerobot/smolvla_base` se publica bajo licencia Apache 2.0 y esta pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y desarrolladores sin clústeres dedicados.

La ficha que nos ocupa, `Ishaan-codes11/smolvla_combo11_pol`, es un ajuste fino del modelo base sobre un dataset propio de 50 episodios (14 235 frames a 30 FPS) para la tarea concreta de coger una taza de cristal y colocarla en una zona roja. El robot objetivo es un `so_follower` con tres camaras (frontal, de muneca y de polarizacion) y un vector de estado de 6 dimensiones. El modelo tiene 450 046 176 parametros y un repo de 1,2 GB en safetensors.

Es relevante ahora porque demuestra el flujo completo de LeRobot: grabar datos, ajustar una politica VLA compacta y desplegarla via CLI (`lerobot-rollout`) en un robot real. Sirve como referencia practica de como adaptar un modelo generalista de robotica a una tarea industrial o de laboratorio concreta sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta sobre transformer, segun SmolVLA |
| Parametros totales | 450 046 176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot 0.6.2 |
| Tipo de robot | so_follower |
| Camaras de entrada | front, wrist, polarization (3, 480, 640) |
| Estado de entrada | observation.state (6,) |
| Salida | action (6,) |
| Tamano del repo | 1,2 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que fusiona percepcion visual, instrucciones en lenguaje natural y estado propioceptivo del robot para producir acciones continuas de 6 dimensiones. El modelo base se describe en el paper arXiv:2506.01844 como un VLA eficiente con rendimiento competitivo a coste computacional reducido, disenado para desplegarse en hardware de consumo. La ficha concreta es un ajuste fino supervisado (imitation learning) sobre `lerobot/smolvla_base`, no un entrenamiento desde cero.

El ajuste se realizo con LeRobot 0.6.2 durante 30 000 pasos, batch size 8, optimizador AdamW, learning rate 1e-4 y semilla 1000. El dataset de entrenamiento contiene 50 episodios y 14 235 frames a 30 FPS de la tarea "Pick up the glass cup and place it in the red area". No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa en la informacion disponible. La innovacion principal es la propia receta SmolVLA: un modelo VLA pequeno que puede ajustarse y ejecutarse en GPU de consumo.

## Capacidades

- Generacion de acciones motoras de 6 dimensiones a partir de observaciones visuales y de estado.
- Percepcion multimodal con tres camaras simultaneas (frontal, muneca, polarizacion).
- Ejecucion de tareas de pick-and-place guiadas por instruccion en lenguaje natural.
- Control de robot `so_follower` en tiempo real a 30 FPS.
- Ajuste fino sobre datasets propios de imitacion con LeRobot.
- Despliegue via CLI `lerobot-rollout` con estrategia base (sin grabacion) o con grabacion de episodios.
- No se documentan capacidades de tool calling, agentes multi-paso, vision general, audio ni thinking mode.

## Casos de uso

- Pick-and-place de laboratorio: el modelo coge una taza de cristal y la deposita en una zona roja designada, usando las tres camaras para localizar el objeto y verificar la posicion final. Es el caso de uso directo para el que fue entrenado.
- Prototipado rapido de politicas roboticas: un equipo puede grabar 50 episodios con LeRobot, ajustar `smolvla_base` en 30 000 pasos y tener una politica funcional en un dia, sin infraestructura de entrenamiento a gran escala.
- Manipulacion de objetos fragiles: la camara de polarizacion anade informacion sobre reflejos y transparencias, util para objetos de cristal donde la vision RGB convencional falla.
- Automatizacion de tareas repetitivas en linea de montaje: el modelo ejecuta una secuencia fija de pick-and-place con un robot `so_follower` de bajo coste, adecuado para celdas de produccion pequenas.
- Investigacion en imitation learning: sirve como baseline reproducible para comparar tecnicas de aumento de datos, cambios de camara o variaciones de iluminacion sobre una tarea estandar.
- Educacion y formacion en robotica: el stack LeRobot + SmolVLA permite a estudiantes entrenar y desplegar una politica VLA real en hardware asequible, entendiendo el pipeline completo.
- Validacion de sensores de polarizacion: el modelo permite evaluar si la camara de polarizacion aporta ventaja frente a RGB en tareas de manipulacion con materiales reflectantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica. No se dispone de tasas de exito en robot real, ni de metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 M de parametros en fp32 serian aproximadamente 1,8 GB solo de pesos, mas activaciones y buffers de imagen (tres camaras a 480x640). En fp16 o bf16 se reduciria a la mitad.
- GPU recomendadas: el paper de SmolVLA indica despliegue en hardware de consumo; se espera que funcione en RTX 3060, RTX 4060, RTX 4090 y superiores.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base ("consumer-grade hardware").
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de backend CUDA via `--policy.device=cuda`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponibles. El control opera a 30 FPS en el dataset, pero no se confirma que la inferencia alcance ese ritmo en todas las GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_combo11_pol (esta ficha) | 450 M | no disponible | Pick-and-place taza de cristal | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista | Apache 2.0 | Hugging Face |
| OpenVLA | 7 B | no disponible | VLA generalista | no disponible en la informacion | Hugging Face |
| pi0 (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible en la informacion | no disponible |

La comparativa se limita a modelos VLA de proposito general; esta ficha es un ajuste fino especifico de tarea y no es directamente comparable en rendimiento general. No se dispone de datos de benchmarks para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea ("Pick up the glass cup and place it in the red area") y un robot concreto (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Requiere exactamente las tres camaras (front, wrist, polarization) y el vector de estado de 6 dimensiones con los que fue entrenado; cambios en la configuracion rompen la politica.
- Solo 50 episodios de entrenamiento: riesgo alto de sobreajuste y baja robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Sin resultados de evaluacion publicados: no se conoce la tasa de exito real en robot.
- Riesgo de alucinacion motora: el modelo puede generar acciones plausibles pero incorrectas ante observaciones fuera de distribucion.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documentan sesgos de genero, raza o idioma porque el modelo no procesa lenguaje libre de forma generativa; el sesgo relevante es el del dataset de demostracion.
- El repo tiene 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validacion externa.
- La fecha de creacion (2026-12-11) es futura respecto al momento habitual de consulta; conviene verificar la integridad del repo antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/smolvla_combo11_pol
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_combo11_20261207_20261208_224323
