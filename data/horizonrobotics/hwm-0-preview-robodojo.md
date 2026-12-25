# HorizonRobotics/HWM-0-Preview-RoboDojo

## Resumen

HWM-0-Preview-RoboDojo es un modelo de vision-language-action (VLA) con componente de world model desarrollado por Horizon Robotics para manipulacion robotica bimanual. Combina un planificador de subtareas vision-language, memoria visual y semantica, y flow matching conjunto de video y accion, orientado al robot ARX X5 de doble brazo. Se distribuye como bundle de inferencia completo exportado desde un checkpoint EMA de 60.000 pasos.

El paquete incluye un VLM, un encoder T5, un VAE, un Video DiT y un Action DiT, con 3.078 tensores en BF16 que suman 17.162.844.810 elementos almacenados y un fichero `model.pt` de 31,97 GiB. El modelo genera 48 objetivos absolutos de posicion articular, ejecutados en horizontes de 30 pasos de control por replanificacion, con entradas de tres camaras RGB (cabeza y munecas izquierda y derecha) y hasta 20 frames de historial visual.

Su relevancia radica en que es la release previa de la familia HWM para el adaptador `HWM_0_preview` de XPolicyLab, y su layout de checkpoint difiere del de HWM-0-RoboDojo. Es un modelo de investigacion y evaluacion en simulacion RoboDojo, con licencia Apache 2.0 y sin puntuaciones de benchmark publicadas en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM + encoder T5 + VAE + Video DiT + Action DiT con flow matching conjunto de video y accion |
| Parametros totales | 17.162.844.810 elementos de tensor almacenados (3.078 tensores, BF16) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (historial visual de hasta 20 frames, muestreados cada 30 pasos de control) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`), BF16; assets de tokenizador en JSON local |

## Arquitectura y entrenamiento

HWM-0-Preview es un sistema modular de cinco bloques: un VLM que actua como planificador de subtareas y procesador vision-language, un encoder T5 para condicionamiento textual, un VAE para representacion latente visual, un Video DiT para modelado del mundo y un Action DiT para la generacion de acciones. La generacion de acciones y video se realiza mediante flow matching conjunto, con 10 pasos de muestreo y un `flow_shift` de 5.0. El estado y la accion tienen dimension 14 (joint positions del ARX X5), y la accion producida es un horizonte de 48 objetivos absolutos de posicion articular, de los cuales se ejecutan 30 pasos de control antes de replanificar.

El checkpoint corresponde al EMA del paso 60.000. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La normalizacion de estados y acciones usa estadisticas empaquetadas bajo la clave `new_embodiment`. Las entradas de camara son RGB de cabeza, muneca izquierda y muneca derecha, con memoria visual de hasta 20 frames muestreados cada 30 pasos de control. No se incluye estado de entrenamiento ni resultados de benchmark en este repositorio.

## Capacidades

- Planificacion de subtareas vision-language para manipulacion bimanual.
- Generacion de acciones de robot como objetivos absolutos de posicion articular (14 dimensiones, horizonte de 48, ejecucion de 30 pasos por replanificacion).
- World model mediante Video DiT con flow matching conjunto de video y accion.
- Memoria visual y semantica con historial de hasta 20 frames de tres camaras RGB.
- Condicionamiento textual mediante encoder T5.
- Inferencia configurable via adaptador (`num_inference_steps`, `flow_shift`, `replan_steps`, `inference_batch_size`).
- Evaluacion y despliegue en simulacion RoboDojo a traves de XPolicyLab.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking o capacidades de audio: no disponible.

## Casos de uso

- Evaluacion de politicas en simulacion RoboDojo: usar `eval.sh` con el adaptador `HWM_0_preview` para ejecutar tareas como `stack_bowls` sobre el robot ARX X5 y medir el exito de la politica en entornos simulados.
- Investigacion en manipulacion bimanual: servir el modelo mediante el policy server de XPolicyLab para experimentar con horizontes de accion y replanificacion en tareas de doble brazo.
- Desarrollo de world models roboticos: reutilizar el Video DiT y el flow matching conjunto para estudiar prediccion de video condicionada por acciones.
- Integracion en pipelines de evaluacion offline: emplear `EVAL_ENV_TYPE=debug` como comprobacion de interfaz sin medir exito de tarea, util en CI para validar que el bundle y el adaptador cargan correctamente.
- Despliegue en maquina separada: usar `setup_eval_policy_server.sh` en la maquina de politica y `setup_eval_env_client.sh` en la maquina del simulador para separar la carga de inferencia del entorno de simulacion.
- Prototipado de planificacion de subtareas vision-language: aprovechar el VLM y el encoder T5 para generar descomposiciones de tarea condicionadas por imagenes de las tres camaras.
- Estudio de normalizacion por embodiment: usar `dataset_statistics.json` con la clave `new_embodiment` para adaptar estadisticas de estado y accion a configuraciones experimentales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluyen resultados de benchmark y que no se reclama ninguna puntuacion completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GiB solo para los pesos en BF16, mas memoria para activaciones y caches.
- GPU recomendadas: se menciona H20 como hardware usado en la validacion de integracion previa; no se especifican otras GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible; el requisito de ~32 GiB de pesos mas activaciones y caches supera la VRAM tipica de GPU de consumo.
- Opciones de despliegue: policy server de XPolicyLab con el adaptador `HWM_0_preview`; `inference_batch_size` por defecto 4, reducible para disminuir el uso de memoria.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HWM-0-Preview-RoboDojo | 17.162.844.810 elementos de tensor (BF16) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, bundle de inferencia |
| HWM-0-RoboDojo | no disponible | no disponible | no disponible | no disponible | Hugging Face (release posterior) |

No se dispone de datos suficientes para comparar con otros modelos VLA de la misma categoria.

## Limitaciones y advertencias

- No se han publicado benchmarks ni puntuaciones de exito de tarea; el rendimiento real en manipulacion no esta cuantificado.
- El layout del checkpoint y el adaptador (`HWM_0_preview`) difieren de los de HWM-0-RoboDojo; mezclar bundles o adaptadores puede fallar.
- Es una release "Preview" y previa a HWM-0-RoboDojo; no debe tratarse como version final.
- Requiere aproximadamente 32 GiB de VRAM solo para pesos, lo que limita su despliegue en hardware de consumo.
- El modelo esta orientado al robot ARX X5 de doble brazo con estado y accion de dimension 14; su uso con otra morfologia no esta soportado en la informacion disponible.
- Los idiomas soportados no estan documentados.
- El modo `EVAL_ENV_TYPE=debug` no mide exito de tarea; no debe usarse como evaluacion de rendimiento.
- La licencia es Apache 2.0, pero la model card remite a los terminos completos del fichero LICENSE del repositorio para atribucion y condiciones.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/HWM-0-Preview-RoboDojo
- Coleccion HWM: https://huggingface.co/collections/HorizonRobotics/hwm
- HWM-0-RoboDojo: https://huggingface.co/HorizonRobotics/HWM-0-RoboDojo
- XPolicyLab: https://github.com/XPolicyLab/XPolicyLab
- Paper (arXiv:2612.24933): https://arxiv.org/abs/2612.24933
