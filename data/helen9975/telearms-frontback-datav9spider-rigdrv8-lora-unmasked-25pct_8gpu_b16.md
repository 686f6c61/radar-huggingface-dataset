# helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16

## Resumen

`helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16` es un ajuste fino con LoRA del modelo de robotica `lerobot/pi05_base` (familia pi0.5, politica visuomotora de tipo vision-language-action) para la manipulacion bimanual de brazos YAM en el dataset TeleArms. Lo publica el usuario helen9975 en Hugging Face bajo la libreria `lerobot`, con un unico commit de pesos en formato safetensors (5,5 GB de repositorio) y sin descargas ni valoraciones en el momento de la consulta.

El entrenamiento se realizo sobre el dataset `albagon/telearms-front-to-back-datav9-spider-rigdrv8` (revision `bdd8fce9cabbeae73cef78835c3d4bdb072ee4db`), empleando el 25 % de los datos (7.831.446 fotogramas de entrenamiento), 8 GPU, batch por GPU de 16 (batch global de 128) y 15.296 pasos de optimizacion. El objetivo es adaptar una politica generalista pi0.5 a una tarea concreta de alcance frontal-trasero con una configuracion de rig especifica ("spider-rigdrv8").

Es relevante porque muestra el patron habitual de adaptacion eficiente (LoRA) de politicas VLA de robotica en entornos con recursos limitados, y porque documenta de forma exhaustiva todos los hiperparametros de lanzamiento en la model card, algo poco frecuente en este tipo de publicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visuomotora pi0.5 (lerobot/pi05_base); arquitectura interna del modelo base no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (politica de accion con chunk_size = 50 y n_action_steps = 50) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16 durante el entrenamiento) |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA y checkpoints de `pretrained_model`; los pesos fusionados `merged/<step>` estaban planificados pero no presentes) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `lerobot/pi05_base`, una politica de tipo vision-language-action de la familia pi0.5 orientada a control robotico. El adaptador usa rango `lora_r = 128` y `lora_alpha = 128`, con tasa de aprendizaje de LoRA de 2,828e-4 y tasa del resto de modulos de 7,071e-5 (escala de 2,82843). La vision permanece congelada (`train_vision = False`). El entrenamiento emplea `bfloat16`, atencion `sdpa`, sin gradient checkpointing, programacion coseno con `decay_frac = 0.2`, `decay_floor = 0.1`, 1.000 pasos de calentamiento y semilla 1000.

Se ejecutaron 15.296 pasos con batch por GPU de 16 en 8 GPU (batch global de 128), guardando cada 765 pasos y evaluando cada 500. El dataset es `albagon/telearms-front-to-back-datav9-spider-rigdrv8`, del que se uso una fraccion del 25 % (7.831.446 fotogramas) y un 9,54 % reservado para evaluacion (`eval_split = 0.09537287`). Se desactivo la mascara de perdida (`use_loss_mask = False`, `loss_mask = False`), de ahi el sufijo "unmasked". Los pasos de fusion previstos eran 3825, 7650, 11475 y 15296, aunque la seccion de contenidos indica que aun no habia pesos fusionados disponibles.

## Capacidades

- Generacion de acciones de control para manipulacion robotica bimanual (brazos YAM) a partir de observaciones visuales, con prediccion en bloques de 50 acciones (`chunk_size = 50`, `n_action_steps = 50`).
- Adaptacion especifica a una tarea de alcance frontal-trasero ("front-to-back") y a un rig concreto ("spider-rigdrv8").
- Ajuste eficiente mediante LoRA, lo que permite reentrenar sobre el modelo base sin actualizar los pesos de vision.
- No se documentan capacidades de generacion de texto, razonamiento simbolico, codigo, tool calling, agentes, dialogo multilingue ni vision general fuera del bucle de control robotico.

## Casos de uso

- Control de brazos bimanuales YAM en tareas de alcance frontal-trasero: el adaptador se carga sobre `lerobot/pi05_base` y se ejecuta en bucle cerrado emitiendo bloques de 50 acciones por inferencia, adecuado para recoger y recolocar objetos en un espacio de trabajo delimitado por el rig spider-rigdrv8.
- Investigacion en aprendizaje por imitacion con presupuestos reducidos: al usar LoRA (r = 128) con vision congelada, sirve como referencia reproducible para comparar estrategias de ajuste sobre pi0.5 con el 25 % de los datos.
- Reproduccion de experimentos: la model card registra todos los hiperparametros (lr, schedule, batch, semilla, revision del dataset y commit de git), lo que facilita replicar el entrenamiento en un cluster de 8 GPU.
- Evaluacion de politicas VLA en robotica de laboratorio: el split de evaluacion del 9,54 % permite medir el error de accion del adaptador frente al modelo base antes de desplegarlo en hardware.
- Base para ajustes posteriores: al ser un adaptador LoRA sobre pi0.5, puede servir de punto de partida para otras tareas del mismo rig sin reentrenar desde cero.
- Prototipado de pipelines de robotica con LeRobot: se integra en el ecosistema `lerobot` (formato safetensors, checkpoints por paso) para pruebas de inferencia y comparacion con otros adaptadores del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 5,5 GB en safetensors (adaptador LoRA mas checkpoints), por lo que la huella de inferencia depende del modelo base `lerobot/pi05_base` y de la precision elegida.
- GPU recomendadas: no disponible; el entrenamiento se realizo en 8 GPU con batch por GPU de 16 y `bfloat16`, lo que sugiere GPUs de centro de datos (A100/H100) aunque no se especifica el modelo exacto.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `lerobot` (formato safetensors); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una politica robotica.
- Latencia y throughput: no disponibles; la politica emite 50 acciones por inferencia (`n_action_steps = 50`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| helen9975/telearms-...-lora-unmasked-25pct_8gpu_b16 | no disponible (LoRA r=128 sobre pi05_base) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Otros adaptadores LoRA de pi0.5 en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no especificada: no hay informacion sobre permisos de uso comercial ni sobre la licencia heredada de `lerobot/pi05_base`; conviene verificarla antes de cualquier despliegue.
- Especializacion estrecha: el adaptador esta entrenado para una tarea concreta (front-to-back) y un rig concreto (spider-rigdrv8); no se espera generalizacion fuera de ese dominio.
- Entrenado con solo el 25 % de los datos del dataset, lo que puede limitar la cobertura de situaciones y aumentar el riesgo de sobreajuste a las trayectorias vistas.
- Sin mascara de perdida (`use_loss_mask = False`): el entrenamiento incluye todos los tokens de la secuencia, lo que puede afectar a la calidad de la politica en comparacion con variantes enmascaradas.
- No hay pesos fusionados publicados (`merged/<step>` vacio): el uso requiere cargar el adaptador LoRA junto con el modelo base.
- No se proporcionan metricas de evaluacion ni tasas de exito en robot real, por lo que no es posible validar el rendimiento sin reproducir la evaluacion.
- Publicacion sin descargas ni valoraciones y con `git_tree_modified = True`, lo que indica que el arbol de codigo no estaba limpio en el momento del entrenamiento; la reproducibilidad exacta no esta garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/helen9975/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_8gpu_b16
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/albagon/telearms-front-to-back-datav9-spider-rigdrv8
- Libreria LeRobot: https://github.com/huggingface/lerobot
