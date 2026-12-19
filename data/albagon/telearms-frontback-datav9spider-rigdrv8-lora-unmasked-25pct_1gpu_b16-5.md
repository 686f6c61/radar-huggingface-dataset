# albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5

## Resumen

`albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5` es un adaptador LoRA de ajuste fino del modelo de robotica `lerobot/pi05_base` (conocido como pi0.5), desarrollado por el usuario albagon y publicado en Hugging Face dentro de la libreria LeRobot. El modelo esta orientado al control de brazos roboticos bimanuales de tipo YAM en el entorno TeleArms, y se ha entrenado sobre el conjunto de datos `albagon/telearms-front-to-back-datav9-spider-rigdrv8`, un dataset propio del autor con maniobras de manipulacion de ida y vuelta.

El ajuste se realizo con LoRA de rango 128 (alpha 128), sobre una sola GPU, con un tamano de lote global de 16 y un total de 122.367 pasos de entrenamiento, consumiendo aproximadamente el 25 % de los 7.831.446 fotogramas disponibles del dataset. Se trata de un experimento de investigacion en fase temprana: el repositorio no tiene descargas ni likes, la model card no documenta resultados de evaluacion y los pesos fusionados (merged) aun no se han generado, por lo que el artefacto disponible son unicamente los adaptadores LoRA por checkpoint.

Su relevancia es acotada pero clara para la comunidad de robotica open source: ejemplifica un flujo reproducible de fine-tuning de politicas vision-language-action (VLA) con LeRobot sobre hardware asequible (una GPU), y sirve como referencia de hiperparametros y configuracion de entrenamiento para quien quiera replicar o extender el ajuste de pi0.5 a tareas bimanuales especificas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica vision-language-action (VLA) pi0.5 de LeRobot, ajustada mediante adaptadores LoRA (r=128, alpha=128) |
| Parametros totales | No disponible (depende del modelo base `lerobot/pi05_base`; el adaptador LoRA tiene rango 128) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento en `bfloat16`; no se documentan cuantizaciones para inferencia) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Adaptadores LoRA en `checkpoints/<step>/pretrained_model`; pesos fusionados planificados en `merged/<step>` (aun no generados) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `lerobot/pi05_base`, la politica pi0.5 de LeRobot, disenada para mapear observaciones visuales y de estado del robot a acciones de control continuo. El entrenamiento se realizo con la libreria LeRobot, con `policy.chunk_size` y `policy.n_action_steps` ambos iguales a 50, dtype `bfloat16`, atencion `sdpa` y sin gradient checkpointing. La vision permanecio congelada (`train_vision: False`), de modo que solo se actualizaron los modulos LoRA y el resto de la politica con una tasa de aprendizaje de 2,5e-05 para el modulo completo y 1e-04 para LoRA, con schedule coseno, decaimiento del 20 % y suelo de decaimiento de 0,1, tras 1.000 pasos de calentamiento.

El entrenamiento duro 122.367 pasos con lote global de 16 en una sola GPU y 15 workers por GPU, con guardado cada 6.119 pasos y evaluacion cada 500 pasos. El dataset `albagon/telearms-front-to-back-datav9-spider-rigdrv8` (revision `bdd8fce9cabbeae73cef78835c3d4bdb072ee4db`) contiene 7.831.446 fotogramas, de los que se consumio el 25 % (`fraction: 0.25`), con una particion de evaluacion del 9,54 %. No se aplico mascara de perdida (`use_loss_mask: False`, `loss_mask: False`). Los checkpoints fusionados estan planificados para los pasos 30.595, 61.190, 91.785 y 122.367, pero aun no se han publicado.

## Capacidades

- Generacion de acciones de control para manipulacion robotica bimanual en el entorno TeleArms con brazos YAM.
- Procesamiento de observaciones visuales y de estado del robot como entrada de la politica VLA.
- Ejecucion de politicas de horizonte corto con chunking de acciones (chunk_size de 50 pasos de accion).
- Ajuste fino parametrizado con LoRA, lo que permite reentrenar sobre nuevos datasets sin modificar los pesos base.
- Capacidades de lenguaje natural, tool calling, agentes o razonamiento multi-paso: no disponibles en la informacion proporcionada (se trata de una politica robotica, no de un modelo conversacional).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Manipulacion bimanual de ida y vuelta: el modelo se ha ajustado especificamente sobre el dataset `front-to-back` del autor, por lo que su uso natural es ejecutar las trayectorias de pick-and-place bimanual grabadas en TeleArms con los brazos YAM.
- Reentrenamiento sobre nuevos datasets de robotica: el adaptador LoRA permite partir de `lerobot/pi05_base` y ajustar sobre datos propios con una sola GPU y lote de 16, como demuestra esta ejecucion.
- Investigacion en eficiencia de fine-tuning: la configuracion (LoRA r=128, learning rate 1e-04, coseno con decaimiento del 20 %) sirve como receta reproducible para comparar variantes de ajuste de pi0.5.
- Evaluacion de politicas VLA en entornos simulados o reales: los checkpoints intermedios cada 6.119 pasos permiten analizar la evolucion del rendimiento a lo largo del entrenamiento y seleccionar el mejor paso.
- Integracion en pipelines de LeRobot: al estar en formato LeRobot, el adaptador puede cargarse con la libreria para experimentos de inferencia sobre el robot o en simulacion.
- Base para destilacion o fusion de pesos: cuando se generen los pesos fusionados en `merged/<step>`, podran desplegarse como un modelo unico sin la sobrecarga de los adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito de tarea, recompensa media ni comparaciones con otras politicas.

## Requisitos de hardware

- Entrenamiento: el autor indica explicitamente una sola GPU (`gpus: 1`) con lote por GPU de 16, 15 workers por GPU y `bfloat16`; no se especifica el modelo de GPU.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `lerobot/pi05_base` y del formato de pesos (adaptador LoRA o pesos fusionados).
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica GPU sin identificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: la libreria indicada es LeRobot (`library_name: lerobot`); no se documentan otros servidores de inferencia (vLLM, Ollama, TGI, llama.cpp).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5` | Adaptador LoRA r=128 sobre pi0.5 | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| `lerobot/pi05_base` | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otras politicas VLA de LeRobot (p. ej. pi0) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas; la informacion proporcionada solo identifica el modelo base.

## Limitaciones y advertencias

- No hay resultados de evaluacion publicados: se desconoce la tasa de exito de la politica en tareas reales.
- El adaptador se ha entrenado con solo el 25 % de los fotogramas del dataset, lo que puede limitar la cobertura de estados y trayectorias.
- Los pesos fusionados (`merged/<step>`) aun no existen; solo estan disponibles los adaptadores LoRA por checkpoint, lo que anade complejidad de despliegue.
- La vision esta congelada (`train_vision: False`), por lo que el modelo no adapta su representacion visual a la camara o iluminacion del entorno TeleArms.
- La licencia no esta declarada, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue productivo.
- El modelo esta especializado en un entorno y robot concretos (TeleArms, brazos YAM) y no se ha validado su generalizacion a otras plataformas.
- No se documentan sesgos, idiomas ni riesgos de alucinacion, al no ser un modelo de lenguaje conversacional.
- El repositorio no tiene descargas ni likes y el commit de git del entrenamiento figura como `unknown`, lo que reduce la trazabilidad de la ejecucion.

## Enlaces

- Hugging Face: https://huggingface.co/albagon/telearms-frontback-datav9spider-rigdrv8-lora-unmasked-25pct_1gpu_b16-5
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/albagon/telearms-front-to-back-datav9-spider-rigdrv8
- Libreria LeRobot: https://github.com/huggingface/lerobot
