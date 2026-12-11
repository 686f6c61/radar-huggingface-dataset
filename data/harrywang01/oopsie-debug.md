# harrywang01/oopsie-debug

## Resumen

oopsie-debug es un repositorio de checkpoints de Diffusion Policy para control robótico de manipulacion, publicado por el usuario harrywang01 en Hugging Face. No se trata de un modelo de lenguaje, sino de una coleccion de politicas de difusion entrenadas para el robot Franka con datos de teleoperacion. El repositorio agrupa dos familias de checkpoints: por un lado, un entrenamiento con la receta `dp-teleop-block` del proyecto oopsie sobre el dataset `teleop_dataset_20260922_211038`; por otro, tres modelos entrenados con la receta vanilla de `diffusion_policy` sobre cortes de 40 episodios de tres tareas reales (put-back-v2, swap-block-v2 y swap-utensils).

La relevancia de esta publicacion es practica: expone checkpoints completos de entrenamiento (modelo, EMA y optimizador) junto con las configuraciones Hydra resueltas y el contrato exacto de observacion y accion, lo que permite reproducir la inferencia en un Franka con camara RealSense. El repositorio ocupa 825,4 GB, un tamano coherente con el almacenamiento de multiples checkpoints completos de entrenamiento en lugar de pesos finales unicamente.

Conviene subrayar que no hay resultados de validacion fuera de muestra: todos los episodios disponibles se usaron en entrenamiento y las perdidas reportadas son perdidas de entrenamiento en muestra. El modelo es, por tanto, una pieza de depuracion e investigacion, no un artefacto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy: codificadores de imagen (UNet en la variante oopsie; ResNet18 + UNet 1-D en la variante vanilla) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de accion de 16 pasos (8 ejecutados) y `n_obs_steps` de 1 o 2 segun la variante |
| Tipos de cuantizacion | no disponible (checkpoints en punto flotante para entrenamiento e inferencia) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch `.ckpt` (carga con `torch.load` y `pickle_module=dill`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

La familia principal del repositorio son tres politicas de Diffusion Policy vanilla: codificadores de imagen ResNet18, UNet 1-D para la prediccion de acciones y DDPM con 100 pasos de difusion. Se entrenaron con la receta de robot real del proyecto reactive-memory, un modelo por dataset, con los 40 episodios completos en entrenamiento y sin validacion, durante 1001 epochs (indices 0 a 1000), batch 256, AdamW con tasa 1e-4 y decaimiento coseno, con EMA. El checkpoint publicado es el ultimo epoch. Cada dataset es un corte de un dataset mas largo que termina tras el primer subtarea, de modo que la accion correcta depende solo del frame presente (propiedad markoviana).

La segunda familia corresponde al entrenamiento con la receta `dp-teleop-block` del repositorio oopsie (rama `dp-teleop-block`) sobre el dataset `teleop_dataset_20260922_211038`: 40 episodios, 15.840 pasos a 10 Hz, batch 64, aproximadamente 244 pasos por epoch y una ejecucion de 3000 epochs que solo conserva `latest.ckpt`. De esta familia solo se conserva el snapshot del epoch 1600, con perdida media de entrenamiento de 0,0005; los snapshots de los epochs 500, 1000 y 1500 se sobrescribieron antes de poder copiarlos. El checkpoint usa `quat_order` `wxyz`, la correccion del manejo de cuaterniones descrita en el README del repositorio.

Los contratos de observacion y accion difieren entre familias. En la variante oopsie, las observaciones son `img_third` e `img_wrist` (RGB 3x120x160, remuestreadas con INTER_AREA desde 480x640 BGR), `robot_eef_pose` de 9 dimensiones (xyz mas rotacion 6D derivada del cuaternion almacenado) y `gripper_state` en metros, con `n_obs_steps` 2; la accion es de 10 dimensiones (xyz, rot6d y anchura de pinza) con horizonte 16 y 8 pasos ejecutados. En la variante vanilla, las imagenes son de 96x96 (redimensionado 180x180 INTER_LINEAR y luego 96x96 INTER_AREA, orden BGR, recorte aleatorio de 84x84 en entrenamiento y recorte central en inferencia), la pose es de 7 dimensiones (xyz mas cuaternion w, x, y, z), la pinza es binaria (+1 abierta, -1 cerrada con umbral de 0,04 m) y `n_obs_steps` es 1; la accion es de 8 dimensiones absolutas con horizonte 16 y `n_latency_steps` 1, ejecutando los 8 primeros pasos a 10 Hz. En robot, el runtime de reactive-memory muestrea con DDIM de 16 pasos.

## Capacidades

- Manipulacion robotica mediante imitacion: genera trayectorias de pose y pinza a partir de imagenes de camara externa y de muneca.
- Tareas concretas entrenadas: colocar un bloque y pulsar un boton (put-back-v2), intercambiar bloques entre mantas (swap-block-v2) y manipular cubiertos y un pollo de juguete en un cuenco (swap-utensils).
- Control a 10 Hz con horizonte de accion de 16 pasos y ejecucion de los 8 primeros, adecuado para control reactivo.
- Inferencia multimodal de observacion: dos flujos de imagen mas estado propioceptivo de efector final y pinza.
- Soporte de muestreo DDPM (100 pasos) en entrenamiento y DDIM (16 pasos) en el runtime de robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-step simbolico ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Reproduccion de experimentos de Diffusion Policy: cargar `state_dicts['ema_model']` con `torch.load(path, pickle_module=dill, map_location='cpu', weights_only=False)` y evaluar la politica en el simulador o en el robot para contrastar con los resultados publicados.
- Depuracion de pipelines de robot real: el script `eval_real_robot_panda_realsense_teleop_block.py -i <ckpt>` permite ejecutar el checkpoint del epoch 1600 directamente en un Franka con RealSense, util para aislar fallos de percepcion o de cinematica.
- Estudio del efecto de la formulacion markoviana: los tres modelos de 40 episodios permiten comparar tareas cuyo estado presente determina la accion frente a tareas con dependencia temporal, usando el mismo recetario y presupuesto de entrenamiento.
- Base para fine-tuning en laboratorio: al incluir optimizador y estado RNG en los checkpoints, se puede reanudar el entrenamiento o adaptar la politica a un nuevo montaje con pocos episodios adicionales.
- Docencia e investigacion en aprendizaje por imitacion: el contrato de observacion y accion completamente especificado y las configuraciones Hydra resueltas facilitan la replicacion en cursos y proyectos academicos.
- Evaluacion de robustez ante variaciones de camara y recorte: la diferencia entre recorte aleatorio de 84x84 en entrenamiento y recorte central en inferencia permite analizar la sensibilidad a la aumentacion de datos.
- Referencia para ingenieria de despliegue: el uso de DDIM de 16 pasos en el runtime frente a DDPM de 100 en entrenamiento sirve como caso practico de optimizacion de latencia en politicas de difusion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la perdida media de entrenamiento en muestra del checkpoint del epoch 1600 de la variante oopsie, con valor 0,0005. No hay tasas de exito, no hay validacion fuera de muestra y no hay comparaciones con otras politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano de los codificadores de imagen y de la UNet, que no se especifican.
- GPU recomendadas: no disponible en la informacion proporcionada. El entrenamiento se realizo con batch 64 (variante oopsie) y batch 256 (variante vanilla), lo que sugiere GPUs de gama alta, pero no se indica el modelo concreto.
- Ajuste en GPU de consumo: no confirmado; la inferencia de una Diffusion Policy con dos codificadores de imagen suele ser viable en GPUs de consumo, pero no hay datos que lo verifiquen para estos checkpoints.
- Opciones de despliegue: carga directa con PyTorch y `dill`; el runtime de robot de reactive-memory con muestreo DDIM de 16 pasos; el script de evaluacion `eval_real_robot_panda_realsense_teleop_block.py` para la variante oopsie. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Se conoce la frecuencia de control de 10 Hz y que en robot se usan 16 pasos DDIM, pero no se reportan tiempos por paso ni latencia extremo a extremo.
- Almacenamiento: el repositorio ocupa 825,4 GB, por lo que la descarga completa requiere espacio en disco considerable; conviene descargar solo las carpetas necesarias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oopsie-debug (este repositorio) | no disponible | horizonte de accion 16, 8 ejecutados; `n_obs_steps` 1 o 2 | solo perdida de entrenamiento en muestra (0,0005 en epoch 1600) | MIT | Hugging Face, 825,4 GB |
| Diffusion Policy original (Chi et al.) | no disponible | horizonte configurable | resultados publicados en simulacion y robot real | MIT | codigo y pesos en repositorios publicos |
| reactive-memory DP | no disponible | horizonte 16, `n_latency_steps` 1 | no disponible | no disponible | receta de entrenamiento referenciada, no comparada |
| oopsie `dp-teleop-block` | no disponible | horizonte 16, 8 ejecutados | no disponible | no disponible | rama del repositorio oopsie |

No se dispone de datos cuantitativos comparables entre estas alternativas en la informacion proporcionada; la comparacion se limita a aspectos de contrato, licencia y disponibilidad.

## Limitaciones y advertencias

- Ausencia total de validacion fuera de muestra: todos los episodios se usaron en entrenamiento, por lo que las perdidas reportadas no indican capacidad de generalizacion.
- Perdida de entrenamiento extremadamente baja (0,0005) en el checkpoint del epoch 1600, compatible con sobreajuste severo a 40 episodios.
- Los snapshots de los epochs 500, 1000 y 1500 de la variante oopsie se perdieron por sobrescritura; solo existe el del epoch 1600.
- Los checkpoints de la variante vanilla son el ultimo epoch de una ejecucion de 1001 epochs sin criterio de seleccion por validacion.
- Los datasets son cortes que terminan tras la primera subtarea; las politicas no aprenden las subtareas posteriores de las tareas originales.
- Contratos de observacion y accion distintos entre familias (9-D frente a 7-D de pose, 10-D frente a 8-D de accion, `n_obs_steps` 2 frente a 1), lo que impide intercambiar checkpoints sin adaptar el entorno.
- Dependencia de un montaje fisico concreto: camaras RealSense, disposicion de mantas, boton y utensilios; el rendimiento fuera de ese montaje no esta caracterizado.
- Riesgo de fallo silencioso en robot real: no se reportan tasas de exito ni analisis de modos de fallo.
- Licencia MIT, que permite uso comercial, pero sin garantias y sin que el autor haya validado el comportamiento en produccion.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.
- El gran tamano del repositorio (825,4 GB) puede provocar descargas incompletas o consumo excesivo de almacenamiento si no se seleccionan subcarpetas.

## Enlaces

- Hugging Face: https://huggingface.co/harrywang01/oopsie-debug
- Repositorio oopsie (rama `dp-teleop-block`): https://github.com/KuanchengWang/oopsie
- Diffusion Policy (receta vanilla referenciada): no se proporciona URL en la informacion disponible
- Proyecto reactive-memory (receta de robot real referenciada): no se proporciona URL en la informacion disponible
- Script de evaluacion en robot: `eval_real_robot_panda_realsense_teleop_block.py` dentro del repositorio oopsie
