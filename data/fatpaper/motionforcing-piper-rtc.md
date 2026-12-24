# Fatpaper/motionforcing-piper-rtc

## Resumen
Repositorio de pesos de inferencia para robots manipuladores de doble brazo "Piper", orientado a despliegue en hardware real en tres tareas concretas: ordenar un escritorio (`tidy_desk`), apilar vasos de papel (`stack_cups`) y doblar una toalla (`fold_towel`). Desarrollado por el usuario Fatpaper sobre componentes existentes (π₀.₅ de Physical Intelligence, MotionForcing, OpenWAM y Cosmos-Predict2.5 de NVIDIA), empaqueta varios modelos y sus servidores de política en un unico repositorio de 206,5 GB.

El valor principal es que reune, bajo el mismo protocolo WebSocket/msgpack de openpi, cuatro enfoques comparables sobre los mismos datos de demostracion LeRobot: π₀.₅ (3,35B, entrenado 30k pasos con RTC en entrenamiento), MotionForcing (2,52B, con RTC de prefijo duro d <= 15), una inicializacion alternativa MotionForcing con preentrenamiento JEPA y el paquete OpenWAM + SYNC (basado en Cosmos-Predict2.5-2B) que permite comparar Dense frente a SYNC con los mismos pesos congelados sin reentrenamiento.

Es relevante para investigacion en politicas vision-lenguaje-accion (VLA) para robotica porque documenta de forma reproducible pesos, datos, hashes de commits, parches y comandos de arranque, incluyendo una comparativa de aceleracion de inferencia "training-free" pensada para despliegue real en GPU GB300, con puertos intercambiables para que el cliente del robot no cambie.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas VLA para robotica: π₀.₅ (3,35B), MotionForcing (2,52B, derivado de RynnBrain-2B) y OpenWAM sobre Cosmos-Predict2.5-2B |
| Parametros totales | 3,35B (π₀.₅); 2,52B (MotionForcing); 2B (OpenWAM/Cosmos-Predict2.5) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la salida de accion es de 32 x 14; horizonte de ejecucion configurable a 16) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en safetensors) |
| Idiomas soportados | no disponible; las instrucciones de tarea estan en ingles |
| Licencia | other (pi₀.₅ derivado de pi05_base; MotionForcing derivado de RynnBrain-2B bajo Apache-2.0; OpenWAM-SYNC bajo NVIDIA Open Model License Agreement) |
| Formato de pesos | safetensors, con manifiesto `checksums.sha256` |

## Arquitectura y entrenamiento
El repositorio agrupa tres familias de arquitectura independientes. Por un lado, π₀.₅ en su variante de 3,35B, entrenada 30.000 pasos sobre datos de demostracion de doble brazo y servida mediante reactive time chunking (RTC) durante el entrenamiento, a traves de SANE con el parche `pi05_sane/piper_training_rtc_3tasks.patch` sobre el commit `c9d724a`. Por otro lado, MotionForcing, de 2,52B y derivado de `Alibaba-DAMO-Academy/RynnBrain-2B` (Apache-2.0), entrenado 30.000 pasos con RTC de prefijo duro (d <= 15) y servido con `Hong-yu-Zhang/motionforcing-piper-deploy` (`ac1ad1e`); se incluye una segunda copia (`jepa_pretrain`) con la misma arquitectura pero inicializacion distinta por preentrenamiento JEPA.

El paquete `training_free_model_acc/` se construye sobre OpenWAM (commit `090c4d41`) y NVIDIA Cosmos-Predict2.5-2B (commit `441b8974`), con 10.000 pasos base mas 5.000 pasos de RTC de prefijo duro (`32 x 14`, d <= 10 y compatible con d = 0). Su innovacion es que los mismos pesos congelados soportan una comparacion emparejada entre ejecucion Dense y SYNC (real-time chunking sin reentrenamiento), aplicada mediante `openwam_rtc.patch`, `serve_piper_sync.py` y `sync_realrobot_pkg/` (portado de `sync-real-robot`, commit `20ccc4b`). El horizonte de ejecucion se fija por parametro (`--execution-horizon 16` en los ejemplos). No se detalla la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades
- Prediccion de acciones de doble brazo controladas por instruccion en lenguaje natural (vision-lenguaje-accion), por ejemplo "Tidy up the crumpled papers and pens on the desk.".
- Ejecucion en robot fisico mediante protocolo WebSocket/msgpack compatible con openpi, con servicio independiente por modelo y puerto configurable.
- Reactive time chunking (RTC) durante la ejecucion para mantener coherencia entre trozos de accion solapados.
- Mecanismo SYNC en el paquete OpenWAM que permite acelerar la inferencia sin reentrenar (comparacion Dense frente a SYNC con los mismos pesos congelados).
- Condicionamiento por JEPA en la inicializacion `jepa_pretrain` de MotionForcing, frente a la inicializacion base en `ours`.
- Variantes entrenadas para tres tareas especificas de manipulacion bifuncional: `tidy_desk` (50 episodios), `stack_cups` (100 episodios) y `fold_towel` (100 episodios).
- No se documentan capacidades de tool calling, razonamiento multietapa ni otras modalidades adicionales.

## Casos de uso
- Ordenacion autonoma de escritorios: la variante `tidy_desk`, entrenada con 50 episodios, recoge papeles arrugados y boligrafos mediante un brazo dual usando la instruccion "Tidy up the crumpled papers and pens on the desk.".
- Apilado de vasos de papel en entorno de laboratorio: la variante `stack_cups` (100 episodios) reproduce la tarea "Stack_the_paper_cups_together." en el robot Piper, util como caso reproducible de benchmark entre las cuatro politicas.
- Doblar toallas o ropa plana: la variante `fold_towel` (100 episodios) ejecuta la instruccion "Fold_the_towel.", tarea de manipulacion deformable que ejerce de contrapunto frente a las tareas rigidas.
- Comparativa de algoritmos RTC con datos emparejados: usar `pi05/29999`, `ours`, `jepa_pretrain` y OpenWAM por separado (puertos 8000/8001/8002 y similares) sobre la misma estacion para medir tiempo de ciclo, tasa de exito y estabilidad sin tocar el cliente del robot.
- Estudio de aceleracion training-free: con `serve_piper_sync.py --method DENSE` frente a `--method SYNC --execution-horizon 16` sobre los mismos pesos congelados, evaluar la ganancia de throughput real en GB300 y validarla con los criterios offline descritos en `training_free_model_acc/README.md`.
- Despliegue experimental de VLA en robotica con hardware de gama alta: aprovechar el paquete OpenWAM-SYNC (Cosmos-Predict2.5-2B) como politica de proposito general a 2B parametros para despliegues en entornos con GPU de datacenter y no de consumo.
- Integracion en pipelines de investigacion: descargar por sufijos concretos con `huggingface-cli download` y verificar la integridad con `checksums.sha256`, lo que permite aislar un modelo (p. ej. `training_free_model_acc/*`, unos 67 GB) del resto del repositorio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona "metricas de aceptacion offline de RTC+SYNC para las tres tareas" que remite al archivo `training_free_model_acc/README.md`, pero no incluye sus cifras.

## Requisitos de hardware
- Tamanos de pesos: 2,52B (MotionForcing) y 1,25B/2B adicionales para π₀.₅ (3,35B) y Cosmos-Predict2.5-2B; el repositorio completo ocupa 206,5 GB y el paquete `training_free_model_acc/` unos 67 GB.
- VRAM estimada: no disponible de forma explicita en la documentacion; en FP16 un modelo de 3,35B requiere del orden de 7-8 GB de parametros mas estado de vision y buffers de accion, y los de 2-2,5B del orden de 4-5 GB, cifras no confirmadas por el autor.
- GPU recomendadas: el material menciona explicitamente NVIDIA GB300 para entornos de ejecucion de OpenWAM-SYNC; no se listan alternativas como H100, A100 o RTX 4090.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo.
- Opciones de despliegue: `scripts/serve_policy.py` de SANE (π₀.₅), `serve_policy.py` de `motionforcing-piper-deploy` (MotionForcing) y `training_free_model_acc/deploy/serve_piper_sync.py` (OpenWAM, metodos DENSE y SYNC). Todos hablan WebSocket/msgpack al estilo openpi.
- Entorno: instalacion con `training_free_model_acc/deploy/install_env.sh` sobre un entorno conda con Python 3.10.
- Latencia y throughput: no disponibles; la aceleracion Dense frente a SYNC se presenta como objeto de comparacion, sin cifras publicadas en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| π₀.₅ (`pi05/29999`) | 3,35B | no disponible | VLA de proposito general con RTC en entrenamiento | other, derivado de Physical Intelligence `pi05_base` | en este repo, por tarea |
| MotionForcing (`ours`, `jepa_pretrain`) | 2,52B | no disponible | VLA con RTC de prefijo duro d <= 15, inicializado desde RynnBrain-2B | Apache-2.0 en la base; empaquetado "other" | en este repo, por tarea |
| OpenWAM-SYNC (`training_free_model_acc`) | 2B (Cosmos-Predict2.5-2B) | no disponible | Politica con aceleracion training-free Dense/SYNC, `32 x 14`, d <= 10 | NVIDIA Open Model License Agreement | en este repo, por tarea |
| RynnBrain-2B (base de MotionForcing) | 2B | no disponible | Backbone de modelos de robotica | Apache-2.0 | upstream, no es politica Piper |
| Cosmos-Predict2.5-2B (base de OpenWAM) | 2B | no disponible | Modelo base de prediccion/vision de NVIDIA | NVIDIA Open Model License Agreement | upstream |

## Limitaciones y advertencias
- Licencia "other" agregada: las tres ramas tienen condiciones heredadas (Physical Intelligence pi05_base, Apache-2.0 de RynnBrain-2B y NVIDIA Open Model License Agreement) que deben revisarse antes de uso comercial; no se explican en detalle en la informacion disponible.
- Modelos especializados por tarea: cada checkpoint solo cubre una tarea Piper (tidy_desk, stack_cups o fold_towel); no hay evidencia en la informacion disponible de generalizacion fuera de esos entornos.
- Idiomas: no disponibles; las instrucciones de tarea estan en ingles y se desconoce la cobertura multilingue.
- Longitud de contexto: no documentada; el reprocesamiento visual y el horizonte de ejecucion deben fijarse por parametro (`--execution-horizon`), lo que afecta a la planificacion a largo plazo.
- Dependencias fuertes de hardware y software: instrucciones basadas en conda, commits fijos, parches concretos y GPU GB300; no se documenta soporte para GPUs de consumo.
- Datos de entrenamiento reducidos en una tarea (50 episodios en `tidy_desk`), por lo que cabe esperar menor robustez frente a variaciones de escena.
- El repositorio ocupa 206,5 GB y el paquete `training_free_model_acc/` unos 67 GB; descargar sin filtros puede incurrir en costes de disco y ancho de banda elevados. Se recomienda usar `checksums.sha256`.
- Riesgo de desactualizacion de los parches (hashes `394df7a1…` y `f9dce277…` truncados en la model card): cualquier modificacion manual invalida la reproducibilidad.
- No se publican metricas de exito ni de latencia en el material proporcionado; no hay evidencia cuantitativa de rendimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Fatpaper/motionforcing-piper-rtc
- README del paquete de aceleracion: `training_free_model_acc/README.md` dentro del repositorio
- Codigo de despliegue de MotionForcing: GitHub `Hong-yu-Zhang/motionforcing-piper-deploy` (commit `ac1ad1e2ba45e4e9a68832dd074eac1cae234de7`)
- Dataset tidy_desk: https://huggingface.co/datasets/HITdongdong/piper_dual_tidy_desk_ros2_shifted
- Dataset stack_cups: https://huggingface.co/datasets/HITdongdong/piper_dual_stack_cups_ros2_shifted_master_gripper_100ep
- Dataset fold_towel: https://huggingface.co/datasets/HITdongdong/piper_dual_fold_towel_ros2_shifted_master_gripper_100ep
- Base RynnBrain-2B: https://huggingface.co/Alibaba-DAMO-Academy/RynnBrain-2B
- Base pi05_base: https://huggingface.co/Physical-Intelligence/pi05_base (referencia de nombre citada en la model card)
- Base Cosmos-Predict2.5-2B: referencia NVIDIA en la model card (no se proporciona URL concreta)
