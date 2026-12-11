# liujingyuan/wrist-video-policy

## Resumen

Wrist Video Policy (WVP) es un sistema de politica robotica que convierte la prediccion de video en acciones de robot a traves del movimiento de una camara de muneca. Lo desarrolla un equipo academico encabezado por Jingyuan Liu (autores: Liu, Chen, Yang, He, Pan y Hou) y se distribuye en Hugging Face bajo el identificador `liujingyuan/wrist-video-policy`. El problema que aborda es la generalizacion de politicas de manipulacion robotica: en lugar de entrenar una politica de acciones directamente sobre datos de teleoperacion, WVP aprovecha modelos de difusion de video preentrenados para predecir el movimiento de la camara de muneca y la apertura del gripper, y luego traduce ese movimiento a objetivos de efector final mediante calibracion mano-ojo.

La innovacion central es el "model stitching": se conectan los latentes de un modelo de generacion de video congelado con un estimador geometrico de pose (un expert VGGT) para predecir trayectorias de camara de muneca. El repositorio incluye cuatro checkpoints: el expert VGGT (supervision), y tres modulos Stitch que operan sobre distintos backbones de video (VERA, VPP2 Stage-1 y Cosmos3 Nano-DROID). El sistema esta pensado para investigacion en robotica y no como modelo de lenguaje general.

El modelo se publica con pipeline `robotics`, etiquetas de generacion de video y model-stitching, y un repositorio de 61,5 GB. No se especifican parametros, contexto ni licencia en la informacion disponible, por lo que muchos de los campos tecnicos habituales quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion de video (backbones VERA, VPP2, Cosmos3 Nano-DROID) + stitching a estimador geometrico VGGT |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen checkpoints en `.pt`) |
| Idiomas soportados | en (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (PyTorch), checkpoints: `vggt_expert.pt`, `vera_stitch.pt`, `vpp2_stitch.pt`, `cosmos3_nano_stitch.pt` |

## Arquitectura y entrenamiento

WVP no es un transformer de lenguaje, sino un sistema compuesto por un backbone de difusion de video congelado y un modulo "Stitch" entrenado para mapear latentes de video a movimiento de camara de muneca y apertura de gripper. El modulo Stitch se entrena con supervision de un expert VGGT congelado, que estima movimiento a partir de RGB de la camara de muneca. El entrenamiento del Stitch solo requiere entradas RGB, lo que simplifica la recoleccion de datos frente a pipelines que necesitan acciones etiquetadas. La model card menciona una mezcla de datos de cinco fuentes, aunque no detalla el numero de tokens, la composicion exacta ni si hubo RLHF/DPO (no aplicable en este dominio).

La innovacion tecnica destacable es el model stitching entre un modelo de video generativo y un estimador geometrico de pose: los latentes del video se conectan a VGGT para predecir trayectorias de camara, y un cliente de robot convierte ese movimiento en objetivos de efector final mediante calibracion mano-ojo. Se ofrecen tres variantes de Stitch para tres backbones de video distintos, lo que permite intercambiar el generador de video sin reentrenar todo el sistema.

## Capacidades

- Prediccion de trayectorias de camara de muneca a partir de latentes de video.
- Prediccion de apertura de gripper.
- Conversion de movimiento de camara en objetivos de efector final via calibracion mano-ojo.
- Integracion con tres backbones de video: VERA, VPP2 Stage-1 y Cosmos3 Nano-DROID.
- Entrenamiento del modulo Stitch con solo RGB (supervision por expert VGGT congelado).
- Despliegue como servidor de politica (`world_to_pose.envs.server`) con configuracion por backbone.
- Soporte de cliente de robot y calibracion mano-ojo documentados.
- Capacidades multilingues: no aplica; el sistema no es un modelo de lenguaje.
- Tool calling / function calling: no disponible.
- Modo thinking, vision o audio: no disponible como tales; la entrada es video/RGB de camara de muneca.

## Casos de uso

- Manipulacion robotica con camara de muneca: el sistema predice el movimiento de la camara a partir de video y lo convierte en objetivos de efector final, adecuado para tareas de agarre y colocacion donde la vista de muneca es la senal principal.
- Generalizacion a nuevas tareas sin teleoperacion densa: al entrenar el Stitch solo con RGB y supervision de VGGT, se pueden anadir datos de nuevas escenas sin etiquetar acciones manualmente.
- Investigacion en politicas basadas en video: permite comparar backbones de difusion de video (VERA, VPP2, Cosmos3) sobre la misma tarea robotica intercambiando el checkpoint de Stitch.
- Prototipado en laboratorio con Franka: la configuracion de ejemplo (`configs/envs/franka/vera_stitch.yaml`) permite levantar un servidor de politica y conectar un cliente de robot para experimentos.
- Evaluacion de calibracion mano-ojo: el cliente documentado convierte movimiento de camara en acciones, lo que sirve para validar pipelines de calibracion en entornos reales.
- Benchmark de model stitching: el expert VGGT permite supervisar y comparar la calidad de los latentes de distintos generadores de video en la prediccion de movimiento.
- Extension a nuevos embodiments: la model card invita a contribuir con mas modelos de video y robots, por lo que sirve como base para lineas de investigacion en politicas generalizables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 61,5 GB e incluye cuatro checkpoints, pero no se detalla el consumo por checkpoint.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor propio del proyecto (`python -m world_to_pose.envs.server`) con configuraciones YAML por backbone; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrist Video Policy | no disponible | no disponible | no disponible | no disponible | Hugging Face (`liujingyuan/wrist-video-policy`) |
| VERA | no disponible | no disponible | no disponible | no disponible | usado como backbone de video |
| VPP2 | no disponible | no disponible | no disponible | no disponible | usado como backbone de video |
| Cosmos3 Nano-DROID | no disponible | no disponible | no disponible | no disponible | usado como backbone de video |

No se dispone de datos comparativos de rendimiento entre WVP y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar el repositorio de codigo y la model card antes de usarlo en produccion.
- Modelo de investigacion: el proyecto se describe como "actively being updated", por lo que la API y los checkpoints pueden cambiar.
- Dependencia de calibracion mano-ojo: la conversion de movimiento de camara a efector final requiere calibracion correcta; errores de calibracion degradan el control.
- Dependencia de backbones externos: el sistema necesita descargar el backbone de video correspondiente (VERA, VPP2 o Cosmos3) ademas de los checkpoints de Stitch.
- Idiomas: la model card declara solo `en`; no es un modelo multilingue.
- Sesgos y alucinacion: no hay informacion sobre sesgos; al ser un sistema de prediccion de movimiento, el riesgo principal es la prediccion erronea de trayectorias, no la alucinacion textual.
- Sin datos de benchmarks ni de hardware: no se puede estimar el rendimiento ni los requisitos de despliegue a partir de la informacion disponible.
- Tamano del repositorio elevado (61,5 GB): requiere espacio en disco y ancho de banda considerables para descargar todos los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/liujingyuan/wrist-video-policy
- Paper: https://arxiv.org/abs/2611.31079
- Project page: https://wrist-video-policy.github.io/
- Codigo: https://github.com/jerryliujy/wrist-video-policy
- Guia de setup: https://github.com/jerryliujy/wrist-video-policy/blob/main/docs/setup.md
- Guia de entrenamiento Stitch: https://github.com/jerryliujy/wrist-video-policy/blob/main/docs/stitch.md
- Guia de cliente y calibracion: https://github.com/jerryliujy/wrist-video-policy/blob/main/clients/README.md
- VGGT: https://github.com/facebookresearch/vggt
- VERA: https://github.com/sizhe-li/VERA
- VPP2: https://github.com/roboterax/video-prediction-policy-2
- Wan: https://github.com/Wan-Video/Wan2.1
- Cosmos-Framework: https://github.com/NVIDIA/cosmos-framework
- Diffusers: https://github.com/huggingface/diffusers
