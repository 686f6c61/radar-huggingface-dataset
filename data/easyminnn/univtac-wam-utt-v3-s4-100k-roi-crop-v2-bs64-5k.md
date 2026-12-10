# easyminnn/univtac-wam-utt-v3-s4-100k-roi-crop-v2-bs64-5k

## Resumen

UniVTAC WAM (ROI crop v2) es un conjunto de políticas de robotica manipulativa con percepcion tactil, publicado por el usuario easyminnn en Hugging Face. Se trata de un fine-tuning del modelo base nvidia/Cosmos3-Nano, un modelo generativo de NVIDIA orientado a mundos y acciones, adaptado aqui a tareas concretas de manipulacion mediante el framework UniVTAC y el runtime Cosmos Tactile WAM. El repositorio contiene cuatro políticas independientes, una por tarea: `lift_can`, `insert_HDMI`, `insert_tube` y `pull_out_key`.

La aportacion tecnica de esta version respecto al release previo (`univtac-wam-utt-v3-s4-100k-bs64-5k`) es un cambio en la funcion de perdida de vision: se pondera la region de interaccion de cada vista (ROI crop v2) con `interaction_weight_enabled=true` e `interaction_weight_strength=1.0`. Esta ponderacion solo afecta al entrenamiento, por lo que la inferencia es identica a la del release anterior.

Cada política usa los pesos exponential moving average (EMA) del paso de optimizador 5.000, con batch global de 64, exportados en formato PyTorch Distributed Checkpoint (DCP). El modelo consume imagenes de cabeza y muneca junto con observaciones tactiles izquierda y derecha, y se apoya en un encoder congelado Preserve v3 s4, el tokenizador de Qwen3-VL-8B-Instruct y el VAE de Wan2.2. Es relevante para investigadores en robotica tactil que necesiten reproducir o extender políticas de manipulacion precisa con feedback tactil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fine-tuning del modelo base nvidia/Cosmos3-Nano (world-action model) con encoder tactil congelado Preserve v3 s4; runtime Cosmos Tactile WAM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos exportados en DCP, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo orientado a robotica, no a texto general) |
| Licencia | no disponible |
| Formato de pesos | PyTorch Distributed Checkpoint (DCP), dos ficheros por tarea en `iter_000005000/model/` |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Cosmos3-Nano (revision fijada en `411f42a8fdfb8c5b2583cb8786e0938f49796eaa`) y se entrena como política de accion mediante el experimento `action_policy_univtac_nano_preserve_s4_ee` del checkout Tactile WAM en el commit `cfa0026fb2247ae889dc7cd7e36e3c7ed8e3a3fd`. La entrada combina imagenes de camara de cabeza y muneca con observaciones tactiles izquierda y derecha. El encoder visual-tactil Preserve v3 s4 esta congelado y fijado en `shared/utt.json`, y el runtime emplea el tokenizador de Qwen3-VL-8B-Instruct (revision `0c351dd01ed87e9c1b53cbc748cba10e6187ff3b`) y el VAE de Wan2.2-TI2V-5B (revision `921dbaf3f1674a56f47e83fb80a34bac8a8f203e`).

El entrenamiento se realizo sobre el dataset `easyminnn/UniVTAC_single_task_lerobot` con batch global de 64 durante 5.000 pasos de optimizador, publicando los pesos EMA. La innovacion de esta version es la ponderacion de la perdida de vision hacia la region de interaccion de cada vista (ROI crop v2), que no altera el grafo de inferencia. El release verifica inventario de tensores, precision numerica e integridad de ficheros mediante `SHA256SUMS`, pero no se han evaluado tasas de exito en rollout real.

## Capacidades

- Generacion de acciones de manipulacion robotica para cuatro tareas concretas: `lift_can`, `insert_HDMI`, `insert_tube` y `pull_out_key`.
- Percepcion multimodal: imagenes de cabeza y muneca combinadas con senales tactiles izquierda y derecha.
- Control de efector final con convencion de accion definida por el `inference_config.json` de cada tarea.
- Politicas independientes por tarea, sin capacidad de generalizacion zero-shot entre tareas documentada.
- Integracion con el runtime Cosmos Tactile WAM y el cargador DCP (`load_ema_to_reg=True`).
- No se documenta soporte de tool calling, agentes multi-paso, thinking mode ni capacidades de texto general.

## Casos de uso

- Insercion de conectores HDMI en entornos de ensamblaje: la politica `insert_HDMI` usa vision de muneca y feedback tactil bilateral para alinear y empujar el conector, apropiada por su dependencia de senales de contacto.
- Manipulacion de objetos con agarre preciso (`lift_can`): el modelo combina imagen de cabeza para localizacion y tactil para confirmar el agarre antes de elevar.
- Insercion de tubos en tareas de montaje (`insert_tube`): la ponderacion ROI crop v2 concentra el aprendizaje en la zona de interaccion, util para alineaciones finas.
- Extraccion de llaves o piezas encajadas (`pull_out_key`): el feedback tactil permite detectar resistencia y ajustar la fuerza de traccion.
- Investigacion en aprendizaje por imitacion con tacto: el repositorio sirve como referencia reproducible de fine-tuning de Cosmos3-Nano sobre datos LeRobot.
- Evaluacion comparativa de tecnicas de ponderacion de perdida visual: al compartir receta con el release previo, permite aislar el efecto de ROI crop v2 en experimentos controlados.
- Base para extension a nuevas tareas UniVTAC: la estructura `tasks/` y los ficheros compartidos en `shared/` facilitan reentrenar políticas adicionales con la misma receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las tasas de exito en rollout real no han sido evaluadas para este release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 128,1 GB, pero ese tamano incluye las cuatro tareas y ficheros compartidos, no la huella de inferencia de una sola política.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base Cosmos3-Nano y el uso de Qwen3-VL-8B-Instruct como tokenizador sugieren GPUs de datacenter (A100/H100), pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime Cosmos Tactile WAM con cargador DCP; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| univtac-wam-utt-v3-s4-100k-roi-crop-v2-bs64-5k | no disponible | no disponible | Politica robotica tactil (fine-tuning Cosmos3-Nano) | no disponible | Hugging Face, 0 descargas |
| easyminnn/univtac-wam-utt-v3-s4-100k-bs64-5k | no disponible | no disponible | Misma receta sin ponderacion ROI crop v2 | no disponible | Hugging Face |
| nvidia/Cosmos3-Nano | no disponible | no disponible | Modelo base world-action | no disponible | Hugging Face (NVIDIA) |

La comparativa cuantitativa de rendimiento no esta disponible, ya que ninguno de los releases publica tasas de exito en rollout.

## Limitaciones y advertencias

- No se han evaluado tasas de exito en robot real; el autor solo verifica integridad de tensores y precision numerica.
- Cada política esta especializada en una unica tarea; no hay evidencia de generalizacion a objetos o escenarios no vistos.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial.
- El modelo depende de un runtime y commits concretos (`cfa0026...`), tokenizador Qwen3-VL-8B-Instruct y VAE Wan2.2, lo que limita la portabilidad.
- El repositorio de 128,1 GB incluye cuatro tareas; descargar solo la carpeta necesaria y `shared/` es obligatorio para un uso practico.
- No hay informacion sobre sesgos, idiomas ni comportamiento fuera de las tareas entrenadas.
- Al ser un fine-tuning sobre Cosmos3-Nano, hereda las limitaciones del modelo base, no documentadas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/easyminnn/univtac-wam-utt-v3-s4-100k-roi-crop-v2-bs64-5k
- Release previo (receta base): https://huggingface.co/easyminnn/univtac-wam-utt-v3-s4-100k-bs64-5k
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Tokenizador: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- VAE: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Dataset: https://huggingface.co/datasets/easyminnn/UniVTAC_single_task_lerobot
- Checkout Tactile WAM (commit `cfa0026fb2247ae889dc7cd7e36e3c7ed8e3a3fd`): no disponible como URL en la informacion proporcionada
