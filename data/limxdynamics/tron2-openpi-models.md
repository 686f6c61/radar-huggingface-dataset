# limxdynamics/tron2-openpi-models

## Resumen

`limxdynamics/tron2-openpi-models` es una colección de checkpoints de politica Vision-Language-Action (VLA) orientados al despliegue en el robot manipulador LimX TRON 2. Estan construidos sobre el modelo π0.5 de Physical Intelligence, fine-tuneados con el framework OpenPI e integrados con los modulos de politica del TRON 2. La ficha del repositorio incluye pesos para tareas concretas de manipulacion: entrega de caramelos, doblado de ropa, clasificacion de frutas, organizacion de escritorio, vertido de judias y limpieza de suelo con el chasis.

El repo agrupa seis perfiles de despliegue publicos (`pi05_tron2_candy`, `pi05_tron2_cloth`, `pi05_tron2_sort`, `pi05_tron2_desktop`, `pi05_tron2_beans`, `pi05_tron2_chassis`) y un septimo checkpoint adicional (`pi05_tron2_banana`) sin perfil de despliegue publico. Cada checkpoint se corresponde con un dataset de teleoperacion en formato LeRobot publicado por el propio autor bajo CC BY 4.0.

Su relevancia actual es doble: por un lado, publicar checkpoints VLA listos para robot real con codigo de despliegue asociado reduce la friccion para investigadores de robotica que quieren reproducir o evaluar politicas de accion; por otro, la apertura de los datasets de teleoperacion permite reentrenar y adaptar las politicas a tareas propias. El tamano del repositorio (87,1 GB) indica pesos sin cuantizar empaquetados en multiples checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en π0.5 (derivada de PaliGemma) con modulo de politica para TRON 2; openpi |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh (segun tags del repositorio) |
| Licencia | other: Apache 2.0 (codigo) y Gemma terms (pesos derivados de PaliGemma) |
| Formato de pesos | no disponible (repositorio de 87,1 GB; pesos de checkpoints por tarea) |

## Arquitectura y entrenamiento

Los checkpoints parten de π0.5, el modelo Vision-Language-Action de Physical Intelligence descrito en el paper arXiv:2504.16054 (*π0.5: a Vision-Language-Action Model with Open-World Generalization*). La arquitectura base es un modelo VLA derivado de PaliGemma que fusiona entrada visual y textual y produce acciones motoras, integrandose en el pipeline de servido Pi0 / Pi0.5 a traves de OpenPI. Sobre esa base, LimX Dynamics ha realizado fine-tuning con OpenPI para integrarlo en los modulos de politica del TRON 2.

El entrenamiento especifico se apoya en siete datasets de teleoperacion en formato LeRobot recogidos sobre TRON 2 (candy, clothes, desktop-clean, sort-fruits, banana, chassis, beans). Cada checkpoint cubre una tarea y sigue una convencion de nombres concreta (por ejemplo `candy_h30_rtc_25000`, `cloth_h30_rtc_74999`, `sort_h50_rtc_30000`, `desktop_h30_rtc_20000`, `beans_h30_rtc_15000`, `chassis_h30_rtc_15000/14999`). El sufijo `rtc` sugiere inferencia en tiempo real durante el despliegue, aunque la documentacion disponible no detalla los hiperparametros de entrenamiento, la composicion exacta del dataset ni si hubo tecnicas de RLHF o DPO.

## Capacidades

- Generacion de acciones motrices en tiempo real para el robot manipulador LimX TRON 2 (brazos modulares, pinzas o manos BrainCo, cabeza, chasis y elevador).
- Politicas especificas por tarea: entrega de caramelos, doblado de ropa, clasificacion de frutas, organizacion de escritorio, vertido de judias y limpieza de suelo con chasis.
- Integracion con el pipeline de servido Pi0 / Pi0.5 y con los clientes de robot real de `tron2_openpi`.
- Uso de estadisticas de normalizacion por tarea (`repo_id` = `input` o `chassis270`) para el despliegue.
- Soporte de fine-tuning sobre tareas nuevas con el framework `tron2_openpi`.
- Modelos de robot complementarios (URDF / MJCF / USD) en `tron2-robot-description` para simulacion y planificacion.
- Capacidades multilingues en las etiquetas del repo (en, zh), aunque no se detalla si aplica a la salida textual del modelo o solo a la documentacion.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, tool calling ni agentes multi-paso.

## Casos de uso

- Despliegue de politicas VLA en robot real: los checkpoints de `pi05_tron2_candy`, `pi05_tron2_cloth`, etc. se sirven mediante `scripts/serve_policy.py --profile configs/deploy/<task>_server.yaml` y se ejecutan con `examples/tron2/pi_client_rtc.py`, lo que permite poner en marcha una tarea concreta sin entrenar desde cero.
- Entrega de caramelos en entorno controlado: `pi05_tron2_candy/candy_h30_rtc_25000` sirve para evaluar la politica de handover de objetos con una mano o con BrainCo hands en laboratorio.
- Doblado de ropa: `pi05_tron2_cloth/cloth_h30_rtc_74999` proporciona una politica lista para doblado, util en evaluaciones de manipulacion deformable.
- Clasificacion y ordenado de piezas: `pi05_tron2_sort/sort_h50_rtc_30000` y `pi05_tron2_desktop/desktop_h30_rtc_20000` permiten evaluar politicas de pick-and-place y organizacion de escritorio sobre el espacio de trabajo del robot.
- Limpieza de suelo con chasis: `pi05_tron2_chassis/chassis_h30_rtc_15000/14999` combina manipulacion y movilidad para tareas de limpieza, util para estudiar politicas con base movil.
- Vertido de judias: `pi05_tron2_beans/beans_h30_rtc_15000` cubre manipulacion con vertido controlado, escenario tipico de evaluacion de politicas granulares.
- Reentrenamiento para tareas propias: usando los datasets de teleoperacion CC BY 4.0 del autor y el codigo `tron2_openpi`, se pueden fine-tunear politicas nuevas siguiendo la seccion de entrenamiento del repositorio.
- Simulacion y planificacion: los modelos URDF / MJCF / USD de `tron2-robot-description` permiten integrar TRON 2 en simuladores (MuJoCo, Isaac Sim) antes de desplegar los checkpoints en robot real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los tags incluyen `arxiv:2504.16054`, que apunta al paper de π0.5, pero la ficha del repositorio no reproduce tablas comparativas de MMLU, HumanEval, GSM8K ni metricas de exito en manipulacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion proporcionada; el repositorio ocupa 87,1 GB, lo que corresponde al conjunto completo de checkpoints por tarea, no a un unico checkpoint.
- GPU recomendadas: no disponibles en la informacion; no se especifica GPU objetivo del despliegue.
- Compatibilidad con GPU de consumo: no disponible. No se indica si las politicas caben en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: servidor de politicas de OpenPI (`scripts/serve_policy.py`) junto a `tron2_env` para ejecucion en robot real. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el sufijo `rtc` sugiere inferencia en tiempo real pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `limxdynamics/tron2-openpi-models` | VLA por tarea sobre π0.5 (robot TRON 2) | no disponible | no disponible | Apache 2.0 + Gemma terms | Hugging Face y ModelScope |
| π0.5 (Physical Intelligence) | VLA base | no disponible en esta busqueda | no disponible | no disponible en esta busqueda | Paper arXiv:2504.16054 |
| OpenPI (framework) | Infraestructura de fine-tuning y servido | no aplica | no aplica | Apache 2.0 (segun la model card de tron2_openpi) | GitHub `Physical-Intelligence/openpi` |

No se han identificado en la informacion proporcionada otros modelos VLA orientados especificamente al TRON 2 para comparar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Pesos especializados por tarea: cada checkpoint cubre una unica tarea; no hay un modelo unico multitarea descrito.
- Sin datos de benchmarks: no hay metricas de exito ni comparativas publicadas en la ficha, por lo que la evaluacion depende del despliegue real.
- Licencia: los pesos derivan de OpenPI / PaliGemma, por lo que su uso esta sujeto a los Gemma terms ademas a la licencia Apache 2.0 del codigo de `tron2_openpi`.
- Riesgo de seguridad fisica: los checkpoints accionan un robot real; la model card exige partir del estado inicial, mantener el espacio de trabajo despejado (ambos brazos se mueven), operador entrenado presente y pulsador de emergencia al alcance.
- Idiomas: las etiquetas indican `en` y `zh`, pero no se documenta el comportamiento multilingue de las politicas ni el alcance real de esas capacidades.
- `pi05_tron2_banana` aparece sin perfil de despliegue publico, por lo que no se garantiza reproducibilidad directa.
- No se documentan tipos de cuantizacion, tamanos de parametros ni longitud de contexto; la integracion en entornos con restricciones de memoria requiere medir en el propio hardware.
- Alucinacion: al ser un modelo VLA, el riesgo se manifiesta como trayectorias de accion incorrectas mas que como texto erroneo; no hay datos cuantitativos sobre tasa de fallo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/limxdynamics/tron2-openpi-models
- Mirror en ModelScope: https://www.modelscope.cn/models/LimXDynamics/tron2-openpi-models
- Codigo de fine-tuning y despliegue: https://github.com/limxdynamics/tron2_openpi
- Entorno de ejecucion en robot real: https://github.com/limxdynamics/tron2_env
- Dataset candy: https://huggingface.co/datasets/limxdynamics/tron2-candy
- Dataset clothes: https://huggingface.co/datasets/limxdynamics/tron2-clothes
- Dataset desktop-clean: https://huggingface.co/datasets/limxdynamics/tron2-desktop-clean
- Dataset sort-fruits: https://huggingface.co/datasets/limxdynamics/tron2-sort-fruits
- Dataset banana: https://huggingface.co/datasets/limxdynamics/tron2-banana
- Dataset chassis: https://huggingface.co/datasets/limxdynamics/tron2-chassis
- Dataset beans: https://huggingface.co/datasets/limxdynamics/tron2-beans
- Coleccion TRON 2: https://huggingface.co/collections/limxdynamics/tron-2-6aec3c3c438b8efca8e1fb83
- Modelos de robot (URDF / MJCF / USD): https://huggingface.co/limxdynamics/tron2-robot-description
- Paper π0.5 (arXiv:2504.16054): https://arxiv.org/abs/2504.16054
- OpenPI (framework base): https://github.com/Physical-Intelligence/openpi
- Contacto comercial y de codigo abierto: opensource@limxdynamics.com
- Demo candy_handover.gif: https://raw.githubusercontent.com/limxdynamics/tron2_openpi/main/docs/media/candy_handover.gif
- Demo cloth_fold.gif: https://raw.githubusercontent.com/limxdynamics/tron2_openpi/main/docs/media/cloth_fold.gif
