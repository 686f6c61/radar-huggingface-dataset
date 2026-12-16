# limxdynamics/tron2-openpi-models

## Resumen

`limxdynamics/tron2-openpi-models` es una colección de checkpoints de politica Vision-Language-Action (VLA) para el robot humanoide LimX TRON 2, obtenidos mediante ajuste fino de π0.5 de Physical Intelligence con el framework OpenPI. Los pesos están orientados al despliegue real en el robot y cubren seis tareas de manipulación teleoperadas: entrega de caramelos, doblado de ropa, clasificación de frutas, organización de escritorio, vertido de judías y limpieza de suelo con el chasis.

El repositorio integra los checkpoints con el stack de código `tron2_openpi` (ajuste fino y servicio de política) y `tron2_env` (entorno de ejecución en robot real), e incluye los seis datasets de teleoperación en formato LeRobot publicados bajo CC BY 4.0. Es relevante porque ofrece un ejemplo reproducible y abierto de extremo a extremo de despliegue de un modelo VLA en hardware físico, con pesos, datos, URDF/MJCF/USD del robot y scripts de servicio.

El modelo hereda la arquitectura de π0.5, un VLA construido sobre un backbone de visión-lenguaje derivado de PaliGemma con un experto de acción (action expert) de tipo flow matching. El repositorio ocupa 87,1 GB y contiene múltiples carpetas de checkpoints por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π0.5 sobre backbone PaliGemma con action expert de flow matching |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según tags de la model card) |
| Licencia | apache-2.0-and-gemma-terms (código Apache 2.0; pesos sujetos a términos Gemma) |
| Formato de pesos | no disponible (checkpoints de OpenPI/π0.5; el repositorio ocupa 87,1 GB) |

## Arquitectura y entrenamiento

Los checkpoints son ajustes finos de π0.5 (`arXiv:2504.16054`), un modelo Vision-Language-Action que combina un backbone de visión-lenguaje derivado de PaliGemma con un módulo de generación de acciones. La política consume observaciones visuales y de estado del robot y produce comandos de acción para los brazos, pinzas o manos BrainCo, cabeza, chasis y elevador del TRON 2. El despliegue se realiza mediante el pipeline de servicio de políticas de OpenPI (`serve_policy.py`) y el cliente de robot `pi_client_rtc.py`, que emplea control en tiempo real (RTC).

El ajuste fino se realizó con OpenPI sobre seis datasets de teleoperación propios del TRON 2, publicados en formato LeRobot: candy, clothes, desktop-clean, sort-fruits, banana y chassis. Cada tarea tiene su propio checkpoint con un número de pasos distinto (por ejemplo, `candy_h30_rtc_25000`, `cloth_h30_rtc_74999`, `sort_h50_rtc_30000`, `desktop_h30_rtc_20000`, `beans_h30_rtc_15000` y `chassis_h30_rtc_15000/14999`). No se detalla en la información disponible el número de tokens, la composición exacta de los datos ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de acciones de manipulación robótica a partir de observaciones visuales y de estado del robot (política VLA).
- Ejecución de seis tareas específicas: entrega de caramelos, doblado de ropa, clasificación de frutas, organización de escritorio, vertido de judías y limpieza de suelo con el chasis.
- Control de brazos modulares, pinzas o manos BrainCo, cabeza, chasis y elevador del TRON 2.
- Soporte de control en tiempo real (RTC) mediante el cliente `pi_client_rtc.py`.
- Capacidades multilingües limitadas a en y zh según los tags de la model card (no se detalla el alcance real).
- No se documentan capacidades de tool calling, agentes multi-paso, modo de razonamiento explícito, visión generalista ni audio en la información disponible.

## Casos de uso

- **Automatización de entrega de objetos en entornos de servicio**: el checkpoint `pi05_tron2_candy` permite al TRON 2 recibir y entregar caramelos u objetos pequeños, útil en demostraciones de atención al público y logística de sala.
- **Doblado de ropa en lavandería o textil**: `pi05_tron2_cloth` ejecuta la manipulación de prendas, aplicable a prototipos de lavandería automatizada o investigación en manipulación deformable.
- **Clasificación de frutas en línea de producción**: `pi05_tron2_sort` permite separar frutas por tipo, adecuado para pruebas de pick-and-place en entornos agrícolas o de envasado.
- **Organización de escritorios y puestos de trabajo**: `pi05_tron2_desktop` limpia y ordena superficies, útil en oficinas, laboratorios o demostraciones de robótica de servicio.
- **Vertido de materiales granulares**: `pi05_tron2_beans` ejecuta el vertido controlado de judías, relevante para tareas de dosificación en cocina o laboratorio.
- **Limpieza de suelo con chasis móvil**: `pi05_tron2_chassis` combina locomoción de chasis y manipulación para barrer o limpiar superficies, aplicable a robots de limpieza autónomos.
- **Investigación en VLA y reproducibilidad**: los datasets en formato LeRobot y el código de ajuste fino permiten reproducir y extender el entrenamiento de políticas VLA sobre hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio completo ocupa 87,1 GB, pero cada checkpoint individual es una fracción de ese tamaño.
- GPU recomendadas: no disponible. El despliegue se realiza mediante el servidor de políticas de OpenPI, que requiere una GPU con capacidad suficiente para el backbone PaliGemma y el action expert; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas de OpenPI (`scripts/serve_policy.py`) con perfiles `configs/deploy/*_server.yaml` y cliente de robot `examples/tron2/pi_client_rtc.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| limxdynamics/tron2-openpi-models | VLA (π0.5 ajustado) | no disponible | no disponible | apache-2.0-and-gemma-terms | Hugging Face y ModelScope |
| π0.5 (Physical Intelligence) | VLA base | no disponible | no disponible | no disponible | paper arXiv:2504.16054 |
| OpenPI (Physical Intelligence) | Framework y checkpoints VLA | no disponible | no disponible | no disponible | GitHub Physical-Intelligence/openpi |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Los checkpoints están especializados en seis tareas concretas del TRON 2; no se documenta generalización a tareas fuera de las entrenadas.
- El modelo controla un robot físico: la model card advierte de iniciar desde el estado inicial del robot, mantener el espacio de trabajo despejado (ambos brazos se mueven) y operar solo con personal entrenado y parada de emergencia accesible.
- Los pesos derivan de modelos OpenPI basados en PaliGemma, por lo que su uso está sujeto a los términos de Gemma además de la licencia Apache 2.0 del código; es necesario revisar los ficheros de licencia en `tron2_openpi` antes de uso comercial.
- El checkpoint `pi05_tron2_banana` no tiene perfil de despliegue público.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto o idioma más allá de los tags en/zh.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron2-openpi-models
- ModelScope: https://www.modelscope.cn/models/LimXDynamics/tron2-openpi-models
- Código de ajuste fino y despliegue: https://github.com/limxdynamics/tron2_openpi
- Entorno de robot real: https://github.com/limxdynamics/tron2_env
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Paper π0.5: https://arxiv.org/abs/2504.16054
- Colección de datasets TRON 2: https://huggingface.co/collections/limxdynamics/tron-2-6aec3c3c438b8efca8e1fb83
- Dataset candy: https://huggingface.co/datasets/limxdynamics/tron2-candy
- Dataset clothes: https://huggingface.co/datasets/limxdynamics/tron2-clothes
- Dataset desktop-clean: https://huggingface.co/datasets/limxdynamics/tron2-desktop-clean
- Dataset sort-fruits: https://huggingface.co/datasets/limxdynamics/tron2-sort-fruits
- Dataset banana: https://huggingface.co/datasets/limxdynamics/tron2-banana
- Dataset chassis: https://huggingface.co/datasets/limxdynamics/tron2-chassis
- Modelos del robot (URDF/MJCF/USD): https://huggingface.co/limxdynamics/tron2-robot-description
- Demo candy handover: https://github.com/limxdynamics/tron2_openpi/blob/main/docs/media/candy_handover.mp4
- Demo cloth folding: https://github.com/limxdynamics/tron2_openpi/blob/main/docs/media/cloth_fold.mp4
- Contacto: opensource@limxdynamics.com
