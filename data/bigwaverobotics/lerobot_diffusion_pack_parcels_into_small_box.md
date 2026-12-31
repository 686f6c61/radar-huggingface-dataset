# Bigwaverobotics/lerobot_diffusion_pack_parcels_into_small_box

## Resumen

`Bigwaverobotics/lerobot_diffusion_pack_parcels_into_small_box` es una política de imitación basada en difusión (diffusion policy) para robótica industrial, publicada por Bigwaverobotics y entrenada con el framework LeRobot de Hugging Face. Resuelve la tarea concreta de empaquetar paquetes en una caja pequeña dentro de un escenario logístico de cajas pequeñas y grandes, actuando como un componente de una serie de modelos hermanos orientados a un flujo pick → place → pack → lift → ship.

Técnicamente es un modelo de robótica de aproximadamente 278,4 millones de parámetros (repo de 1,1 GB con pesos en safetensors), que combina un backbone visual `resnet18` con una cabeza de difusión que genera secuencias de acciones de 32 pasos a partir de 2 observaciones consecutivas (`n_obs_steps: 2`). La política se acompaña de preprocesadores y postprocesadores de normalización publicados junto a los pesos.

Su relevancia radica en que sirve como ejemplo reproducible y con licencia permisiva (Apache-2.0) de una política de difusión entrenada sobre un dataset propio de empaquetado, lo que permite replicar la tubería de entrenamiento e inferencia con LeRobot en un dominio industrial específico sin depender de modelos propietarios. La información disponible no incluye idiomas, benchmarks ni datos de entrenamiento detallados más allá de la configuración publicada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion policy con backbone visual ResNet-18 (LeRobot) |
| Parámetros totales | 278.449.136 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política robótica; `n_obs_steps: 2` y `policy_n_action_steps: 32` como referencias de ventana observacional y horizonte de acción) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1062,2 MiB) + JSON de configuración y procesadores |

## Arquitectura y entrenamiento

La arquitectura es una diffusion policy integrada en LeRobot: un backbone de visión `resnet18` procesa las observaciones visuales y una cabeza de modelo de difusión genera trayectorias de acción denoising durante la inferencia. La configuración publicada indica `policy_type: diffusion`, `policy_vision_backbone: resnet18`, `n_obs_steps: 2` y `policy_n_action_steps: 32`, lo que define una ventana de observación corta y un horizonte de predicción de 32 pasos de acción. Junto a los pesos se incluyen `policy_preprocessor.json` y `policy_postprocessor.json` con sus tensores de normalización/desnormalización (paso 3 y paso 0 respectivamente), necesarios para mapear las observaciones y acciones entre el dominio del robot y el del modelo.

El entrenamiento sigue el paradigma de aprendizaje por imitación (imitation learning) sobre el dataset `Bigwaverobotics/lerobot_pack_parcels_into_small_box_dataset`, con configuración registrada en `train_config.json`. La model card no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; en este tipo de políticas la supervisión proviene demostraciones teleoperadas, pero ese dato concreto no aparece en la información disponible. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal dentro de la política.

## Capacidades

- Generación de acciones robóticas continuas para la tarea de empaquetado de paquetes en una caja pequeña.
- Control basado en observaciones visuales a través del backbone ResNet-18.
- Manejo de ventanas de observación de 2 pasos y horizontes de acción de 32 pasos.
- Inferencia compatible con el ecosistema LeRobot (`DiffusionPolicy.from_pretrained`).
- Uso de procesadores de normalización/desnormalización publicados para integrar el modelo en un pipeline de puesta en producción.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo «thinking».
- No se documentan capacidades multilingües; el artefacto no procesa lenguaje natural.

## Casos de uso

- Automatización de estaciones de empaquetado logístico: la política se integra en un brazo robótico industrial que debe depositar paquetes en cajas pequeñas, usando `policy_n_action_steps: 32` para ejecutar trayectorias de colocación sin replanificación constante.
- Integración en un pipeline LeRobot completo: el modelo se carga con `DiffusionPolicy.from_pretrained` y se acompaña de los procesadores de pre y postprocesado para encadenar observación, inferencia y ejecución en un lazo de control cerrado.
- Pipeline multi-modelo de manipulación: al ser un eslabón de una serie pick → place → pack → lift → ship, se usa junto a repos hermanos para orquestar tareas encadenadas de clasificación, colocación y envío, seleccionando la política adecuada según la fase.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar políticas de difusión frente a baselines ACT (existe un ACT baseline hermano en el mismo dominio) sobre el mismo dataset.
- Generación de datos de demostración y evaluación offline: el dataset asociado y la configuración de entrenamiento permiten reproducir el pipeline de entrenamiento y validar métricas de éxito de empaquetado antes de desplegar hardware.
- Prototipado con muy pocas observaciones: la ventana de 2 pasos de observación y el horizonte de 32 acciones lo hacen adecuado para tareas de manipulación corta donde la condición inicial determina gran parte de la trayectoria.
- Evaluación de la sensibilidad al preprocesado: los procesadores publicados permiten aislar el efecto de la normalización de acciones y observaciones sobre el éxito de la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; como referencia, un checkpoint safetensors de 1062,2 MiB (~1,04 GiB) implica, con pesos en fp16, aproximadamente 1 GiB solo de pesos, más el estado de activaciones y del backbone ResNet-18 en inferencia.
- GPU recomendadas: no especificadas por el autor; por el tamaño del checkpoint, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargarlo en inferencia en precisión reducida, aunque no hay datos oficiales.
- Cabe en GPU de consumo: no confirmado por el autor; el tamaño de pesos (≈1 GB) es compatible con GPUs de consumo de gama media/alta, pero no hay mediciones publicadas.
- Opciones de despliegue: LeRobot (ruta oficial con `DiffusionPolicy.from_pretrained`), con preprocesadores y postprocesadores incluidos. No se documentan soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a esta política robótica.
- Latencia y throughput: no disponible; la difusión suele requerir varios pasos de denoising por inferencia, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Bigwaverobotics/lerobot_diffusion_pack_parcels_into_small_box` | Diffusion policy (ResNet-18) | 278,4 M | `n_obs_steps` 2, `n_action_steps` 32 | Apache-2.0 | Hugging Face |
| `Bigwaverobotics/lerobot_pack_parcels_into_small_box` (ACT baseline) | Política ACT | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas fuera de la serie | no disponible | no disponible | no disponible | no disponible | no disponible |

Comparativamente, el único par conocido es el baseline ACT de la misma serie, sobre la misma tarea y dataset; no hay datos comparativos de parámetros, contexto ni rendimiento en la información disponible para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política de imitación, es esperable que herede los sesgos de las demostraciones del dataset, pero el autor no los documenta.
- Riesgo de alucinación: no aplica en el sentido lingüístico; el riesgo análogo es que la política genere trayectorias inválidas fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: el modelo no procesa lenguaje natural y los idiomas figuran como no disponibles; la ventana de observación es muy corta (`n_obs_steps: 2`), por lo que depende fuertemente del estado visual inmediato.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución; el dataset asociado `Bigwaverobotics/lerobot_pack_parcels_into_small_box_dataset` debería revisarse por separado antes de su reutilización.
- Caveats para producción: la model card menciona una ruta local del autor (`Artifact path (local)`) en lugar de una caracterización de despliegue, y no incluye métricas de éxito, robustez ante variaciones de iluminación, calibración de cámara ni protocolos de seguridad robótica; la configuración incluye `repo_id: None` y `train_dataset_repo_id: bwr/dataset_22141`, lo que sugiere metadatos de entrenamiento inconsistentes con el repo publicado.
- Es un artefacto derivado de un framework de entrenamiento: la licencia Apache-2.0 se ha elegido para alinearse con LeRobot, no necesariamente tras una revisión legal propia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bigwaverobotics/lerobot_diffusion_pack_parcels_into_small_box
- Dataset de entrenamiento: https://huggingface.co/datasets/Bigwaverobotics/lerobot_pack_parcels_into_small_box_dataset
- Baseline ACT relacionado: https://huggingface.co/Bigwaverobotics/lerobot_pack_parcels_into_small_box
- Framework LeRobot: https://github.com/huggingface/lerobot
