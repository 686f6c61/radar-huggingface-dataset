# lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_affine_swap20

## Resumen

`pi05_plug_insertion_bs_low_01_no_tactile_no_affine_swap20` es un policy de robotica (Vision-Language-Action) derivado de π₀.₅ de Physical Intelligence, fine-tuneado por el usuario `lucazanett` sobre la implementacion de LeRobot del repositorio OpenPI. El modelo resuelve una tarea concreta de manipulacion: coger un cargador e insertarlo en la toma central, usando un brazo `hrii_panda` con dos camaras RGB.

Es un fine-tune de imitacion supervisada sobre `lerobot/pi05_base` (4.143.404.816 parametros), entrenado con 100 episodios y 78.286 fotogramas a 50 FPS del dataset `lucazanett/plug_insertion_bs_low_01_clean`. Su relevancia es acotada: sirve como ejemplo reproducible de pipeline completo de LeRobot (grabacion, entrenamiento, rollout) y como policy especializada para una tarea de insercion de precision, no como modelo generalista.

El nombre del repositorio sugiere variantes de ablacion (sin tacto, sin transformacion afin, con intercambio de 20 muestras), aunque la model card no documenta esas variantes ni sus resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅, implementacion LeRobot de OpenPI |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 9,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tipo de robot | `hrii_panda` |
| Camaras | `behind_rgb`, `wrist_rgb` (entradas visuales de 3x224x224) |
| Entrada de estado | `observation.state`, vector de 32 dimensiones |
| Salida | `action`, vector de 10 dimensiones |
| Libreria | lerobot |
| Modelo base | `lerobot/pi05_base` |
| Tamano del repo | 9,4 GB |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-23 |

## Arquitectura y entrenamiento

El modelo es un policy VLA π₀.₅, la evolucion de π₀ de Physical Intelligence orientada a generalizacion en entornos abiertos. La implementacion empleada es la de LeRobot, adaptada del repositorio open source OpenPI. La model card no detalla la arquitectura interna (backbone visual, capas de fusion vision-lenguaje-accion, mecanismo de difusion o flujo para la generacion de acciones); esos detalles deben consultarse en la documentacion de π₀.₅ y de `lerobot/pi05_base`.

El entrenamiento es un fine-tune de imitacion sobre el dataset `lucazanett/plug_insertion_bs_low_01_clean`: 100 episodios, 78.286 fotogramas a 50 FPS, con la tarea "Pick up the charger and insert it in the middle socket". La configuracion registrada es de 30.000 pasos, batch size 8, optimizador AdamW, learning rate 2,5e-05, semilla 1000 y LeRobot 0.7.0. No se documenta el uso de RLHF, DPO ni refuerzo; se trata de aprendizaje por imitacion puro. Tampoco se especifica el numero de tokens de entrenamiento ni la composicion del dataset mas alla del recuento de episodios y fotogramas.

## Capacidades

- Generacion de acciones de manipulacion (vector de 10 dimensiones) condicionada por observaciones visuales y de estado del robot.
- Control de un brazo `hrii_panda` con dos camaras RGB (vista trasera y vista de muneca) a 224x224.
- Ejecucion de una unica tarea especializada: coger un cargador e insertarlo en la toma central.
- Integracion con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No dispone de tool calling, function calling, modo de razonamiento explicito, capacidades de agente multi-paso, vision general de imagenes ni procesamiento de audio.
- Capacidades multilingues: no disponibles (no es un modelo de lenguaje conversacional).

## Casos de uso

- Insercion de conectores en linea de montaje: el policy ejecuta la tarea de insertar un cargador en la toma central con el brazo `hrii_panda`; es adecuado porque fue entrenado especificamente sobre 100 episodios de esa tarea a 50 FPS.
- Banco de pruebas de aprendizaje por imitacion: sirve para validar el flujo completo de LeRobot (grabacion con `lerobot-rollout`, entrenamiento con `lerobot-train` y evaluacion en robot real) antes de escalar a tareas mas complejas.
- Estudio de ablaciones de sensores: el nombre del repositorio indica una variante sin tacto y sin transformacion afin, util para comparar el impacto de eliminar modalidades sensoriales frente a la version base.
- Demostracion de fine-tuning eficiente: con 30.000 pasos y batch 8 sobre 100 episodios, es un ejemplo de coste de entrenamiento reducido para una tarea de precision.
- Prototipado de politicas de insercion en investigacion academica: permite reproducir un experimento de insercion de clavija con datos propios y comparar tasas de exito.
- Generacion de datos sinteticos de rollout: ejecutando el policy en simulacion o en robot real se pueden recoger trayectorias adicionales para aumentar el dataset y reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No evaluation results have been provided for this policy yet." No hay tasas de exito en robot real, ni comparaciones con otros policies.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 4.143.404.816 parametros y pesos safetensors (repo de 9,4 GB), la inferencia en precision completa requiere del orden de 16 GB de VRAM; en fp16/bf16, alrededor de 8-9 GB. Estas cifras son estimaciones por tamano de pesos, no datos publicados.
- GPU recomendadas: no disponibles. Por tamano, cabria en GPU de consumo de gama alta (RTX 4090 de 24 GB) en fp16, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: previsiblemente si en RTX 4090 y modelos con 16 GB o mas en fp16; no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un policy de robotica de este tipo.
- Latencia y throughput: no disponibles. La frecuencia de control del robot y los tiempos de inferencia no se especifican; el dataset se grabo a 50 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_affine_swap20` | 4.143.404.816 | no disponible | sin evaluacion publicada | gemma | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible | no disponible | no disponible | gemma | Hugging Face (modelo base oficial de LeRobot) |
| π₀.₅ de Physical Intelligence | no disponible | no disponible | no disponible en esta ficha | no disponible | blog y repositorio OpenPI |

La unica comparacion documentada es con su modelo base `lerobot/pi05_base`, del que deriva mediante fine-tune. No hay datos de rendimiento de ninguno de los tres en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Policy especializado en una unica tarea ("Pick up the charger and insert it in the middle socket"); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion en robot real: se desconoce la tasa de exito y la robustez ante cambios de posicion, iluminacion o distractores.
- Entrenado con solo 100 episodios, lo que limita la cobertura de condiciones y aumenta el riesgo de sobreajuste al entorno de grabacion.
- Depende de la configuracion exacta de camaras y del robot `hrii_panda`; los nombres de camara deben coincidir con las claves de observacion del entrenamiento.
- Licencia `gemma`: existen restricciones de uso comercial y obligaciones de atribucion segun los terminos de la licencia Gemma; conviene revisarlos antes de uso en produccion.
- La model card no documenta sesgos, idiomas ni comportamiento fuera de distribucion.
- El nombre del repositorio sugiere ablaciones (sin tacto, sin transformacion afin, intercambio de 20) sin documentar, lo que dificulta interpretar que cambia respecto a la version completa.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_plug_insertion_bs_low_01_no_tactile_no_affine_swap20
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/plug_insertion_bs_low_01_clean
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/plug_insertion_bs_low_01_clean
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Aprendizaje por imitacion: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
