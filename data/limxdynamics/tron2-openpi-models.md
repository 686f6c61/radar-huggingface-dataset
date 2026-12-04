# limxdynamics/tron2-openpi-models

## Resumen

Los TRON 2 OpenPI Models son un conjunto de checkpoints de política (policy) para el robot humanoide modular LimX TRON 2, desarrollados por LimX Dynamics. No se trata de un modelo de lenguaje generalista, sino de un modelo visión-lenguaje-acción (VLA) orientado a manipulación robótica, obtenido mediante fine-tuning de π0.5 de Physical Intelligence sobre el stack OpenPI. El modelo traduce observaciones visuales e instrucciones en lenguaje natural a comandos de acción de bajo nivel para los brazos, pinzas o manos BrainCo, cabeza, chasis y elevador del TRON 2.

El repositorio agrupa seis checkpoints específicos de tarea (entrega de caramelos, doblado de ropa, clasificación de frutas, organización de escritorio, vertido de judías y limpieza de suelo con chasis), además de un checkpoint adicional de banana sin perfil de despliegue público. Cada checkpoint se acompaña de estadísticas de normalización y de perfiles de servidor/cliente listos para ejecutar sobre robot real. El tamaño del repositorio (87,1 GB) refleja la acumulación de pesos de múltiples tareas, no un único modelo de ese tamaño.

La relevancia actual reside en que LimX Dynamics publica tanto los pesos como los seis datasets de teleoperación en formato LeRobot bajo CC BY 4.0, lo que permite reproducir el pipeline completo de fine-tuning y despliegue. La base metodológica es π0.5, presentada en arXiv:2504.16054, un VLA con generalización en entornos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π0.5 de Physical Intelligence, derivada de PaliGemma; integrada en el stack OpenPI |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (según tags de la model card) |
| Licencia | other: apache-2.0-and-gemma-terms (código Apache 2.0; pesos sujetos además a Gemma terms) |
| Formato de pesos | no disponible (checkpoints del pipeline OpenPI; carpetas por tarea y paso) |

## Arquitectura y entrenamiento

La arquitectura subyacente es π0.5, un modelo visión-lenguaje-acción que combina un backbone de visión-lenguaje derivado de PaliGemma con una cabeza de política que genera secuencias de acciones motoras. LimX Dynamics no entrena desde cero: parte de los pesos de π0.5 liberados por Physical Intelligence a través de OpenPI y aplica fine-tuning supervisado por tarea sobre datos de teleoperación recogidos con el propio TRON 2. Los checkpoints se identifican por tarea, horizonte de acción (h30 o h50) y número de pasos de entrenamiento (por ejemplo, `candy_h30_rtc_25000`, `cloth_h30_rtc_74999`, `sort_h50_rtc_30000`).

Los datos de entrenamiento son seis datasets propios en formato LeRobot, publicados por separado y bajo CC BY 4.0: candy, clothes, desktop-clean, sort-fruits, banana y chassis. No se especifican en la información disponible el número total de episodios, tokens o composición exacta de cada dataset, ni si se aplicaron etapas de RLHF o DPO. La innovación destacable es la integración con el pipeline de serving de OpenPI (servidor de política y cliente RTC en robot real) y la normalización por tarea mediante estadísticas de normalización referenciadas como `repo_id` (`input` o `chassis270`).

## Capacidades

- Control robótico de manipulación: genera acciones de brazo, pinza o mano para tareas concretas de pick-and-place, doblado, vertido y limpieza.
- Seguimiento de instrucciones en lenguaje natural (inglés y chino) para condicionar la política.
- Percepción visual integrada: el modelo consume observaciones de cámara junto con el estado del robot.
- Control de chasis: el checkpoint de limpieza de suelo integra movimiento de base móvil (`chassis270`).
- Ejecución en tiempo real sobre robot físico mediante el cliente RTC (`pi_client_rtc.py`).
- Despliegue como servidor de política independiente del cliente, lo que permite separar cómputo y robot.
- Fine-tuning sobre tareas propias: el repositorio incluye instrucciones de entrenamiento para adaptar los pesos a nuevos datasets.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modo thinking en la información disponible.

## Casos de uso

- Entrega de objetos en entornos controlados: el checkpoint `pi05_tron2_candy` permite al TRON 2 recoger y entregar caramelos a un operador, útil para prototipos de asistencia en laboratorio o demostraciones de interacción humano-robot.
- Doblado de ropa automatizado: `pi05_tron2_cloth` está entrenado específicamente para manipulación deformable, un caso históricamente difícil; sirve como base para investigación en manipulación de textiles.
- Clasificación de frutas en línea de selección: `pi05_tron2_sort` con horizonte h50 permite agrupar y ordenar piezas por tipo, aplicable a prototipos de logística ligera o inspección.
- Organización de escritorio: `pi05_tron2_desktop` puede recoger y recolocar objetos sobre una superficie de trabajo, útil para tareas de ordenación en laboratorios o estaciones de montaje.
- Vertido de materiales granulares: `pi05_tron2_beans` cubre el vertido controlado de judías, relevante para experimentos de manipulación de materiales no rígidos y dosificación.
- Limpieza de suelo con chasis: `pi05_tron2_chassis` combina base móvil y manipulación, aplicable a robots de servicio que barren o recogen residuos en superficies planas.
- Investigación en VLA: los seis datasets públicos en LeRobot permiten reproducir el fine-tuning de π0.5 y comparar estrategias de normalización y horizontes de acción.
- Formación y teleoperación: el stack `tron2_env` permite validar políticas en simulación o con operador antes de desplegar en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño efectivo de los pesos π0.5/PaliGemma, que no se especifica.
- GPU recomendadas: no disponible; el pipeline OpenPI suele requerir GPU de datacenter para serving, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de política de OpenPI mediante `scripts/serve_policy.py` con perfiles YAML (`configs/deploy/candy_server.yaml`, etc.) y cliente de robot `examples/tron2/pi_client_rtc.py`; instalación con `uv`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 87,1 GB; conviene descargar solo la carpeta de la tarea con `--include`.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TRON 2 OpenPI Models | LimX Dynamics | VLA para robot TRON 2 (fine-tune de π0.5) | no disponible | Apache 2.0 + Gemma terms | Pesos en Hugging Face y ModelScope |
| π0.5 (OpenPI) | Physical Intelligence | VLA generalista | no disponible | según OpenPI | Pesos y código en OpenPI |
| π0 | Physical Intelligence | VLA generalista | no disponible | según OpenPI | Pesos y código en OpenPI |
| OpenVLA | Comunidad académica | VLA open source | no disponible | no disponible en esta ficha | Pesos públicos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Los checkpoints están especializados por tarea: no son un modelo generalista; cada uno cubre un escenario concreto y un robot concreto (TRON 2).
- Riesgo de alucinación motora: al ser una política que genera acciones, errores pueden provocar movimientos no deseados del robot físico; la model card exige operador formado y parada de emergencia accesible.
- Dependencia de hardware: los pesos asumen la cinemática y sensórica del TRON 2 (brazos modulares, pinzas o manos BrainCo, cabeza, chasis, elevador); no son transferibles directamente a otros robots sin reentrenamiento.
- Licencia restrictiva para uso comercial: aunque el código es Apache 2.0, los pesos derivan de PaliGemma y están sujetos a los Gemma terms, que imponen condiciones adicionales.
- Idiomas: la model card declara en y zh; no se documenta soporte multilingüe adicional.
- Sesgos: no se documentan análisis de sesgo demográfico, de iluminación o de composición de escenas; los datasets de teleoperación pueden estar limitados a entornos y objetos concretos.
- Contexto: no se especifica la longitud de contexto del modelo base ni cómo afecta a instrucciones largas o composiciones de tareas.
- El checkpoint `pi05_tron2_banana` no tiene perfil de despliegue público, por lo que no está listo para uso en robot sin trabajo adicional.
- El repositorio completo pesa 87,1 GB; descargarlo entero sin filtrar por tarea consume almacenamiento innecesario.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/tron2-openpi-models
- ModelScope: https://www.modelscope.cn/models/LimXDynamics/tron2-openpi-models
- Código de fine-tuning y despliegue: https://github.com/limxdynamics/tron2_openpi
- Entorno de robot real: https://github.com/limxdynamics/tron2_env
- Paper π0.5: https://arxiv.org/abs/2504.16054
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Colección de datasets TRON 2: https://huggingface.co/collections/limxdynamics/tron-2-6aec3c3c438b8efca8e1fb83
- Dataset candy: https://huggingface.co/datasets/limxdynamics/tron2-candy
- Dataset clothes: https://huggingface.co/datasets/limxdynamics/tron2-clothes
- Dataset desktop-clean: https://huggingface.co/datasets/limxdynamics/tron2-desktop-clean
- Dataset sort-fruits: https://huggingface.co/datasets/limxdynamics/tron2-sort-fruits
- Dataset banana: https://huggingface.co/datasets/limxdynamics/tron2-banana
- Dataset chassis: https://huggingface.co/datasets/limxdynamics/tron2-chassis
- Descripción del robot (URDF/MJCF/USD): https://huggingface.co/limxdynamics/tron2-robot-description
- Demo candy handover: https://github.com/limxdynamics/tron2_openpi/blob/main/docs/media/candy_handover.mp4
- Demo cloth fold: https://github.com/limxdynamics/tron2_openpi/blob/main/docs/media/cloth_fold.mp4
- Contacto: opensource@limxdynamics.com
