# azarath-faisal/reality-check-ur12e-goalflow

## Resumen

Reality Check UR12e — GoalFlowVLA es una política robótica de tipo visión-lenguaje-acción (VLA) desarrollada por azarath-faisal para el entorno de manipulación UR12e dentro del marco de evaluación Reality Check. El modelo resuelve el problema de generar acciones de control de un brazo robótico a partir de observaciones visuales multi-cámara y un objetivo de tarea, combinando un codificador visual DINOv2 con un cabezal de acciones basado en flow matching.

La arquitectura es compacta: 35,7 millones de parámetros en total, compuestos por un `vit_small_patch14_dinov2` como extractor de características visuales, un resampler tipo Perceiver para comprimir las representaciones de 6 imágenes y un cabezal de acciones DiT 1D de 6 capas que genera trayectorias mediante flow matching. Se entrenó durante 12.000 pasos en una NVIDIA H100 sobre 182 episodios (92 de simulación multi-profesor auditados y 90 reales del dataset `w3joe/reality-check-dataset`).

Su relevancia actual reside en que es un ejemplo de política VLA de pequeño tamaño y licencia Apache 2.0, diseñada para ejecutarse en modo offline con pesos en formato safetensors y una latencia de caliente de 27,0 ms en una RTX PRO 1000. Está pensada para integrarse en los tracks 3 (Standalone) y 4 (Championship Hybrid) del ecosistema Reality Check.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA: DINOv2 ViT-S/14 + resampler Perceiver + cabezal de acciones DiT 1D de 6 capas con flow matching |
| Parametros totales | 35.741.582 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Entrada visual | 6 imagenes por paso (DINOv2 ViT-S/14) |
| Pasos de integracion de accion | 8 pasos (`joint_delta` chunk) |
| Perdida final de flow matching | 0,0258 (total 0,0802) |
| Pasos de entrenamiento | 12.000 en NVIDIA H100 |
| Episodios de entrenamiento | 182 (92 simulacion + 90 reales) |

## Arquitectura y entrenamiento

GoalFlowVLA combina tres componentes: un codificador visual `vit_small_patch14_dinov2` que procesa 6 imágenes por paso, un resampler tipo Perceiver que agrega y comprime las representaciones visuales en un conjunto reducido de tokens latentes, y un cabezal de acciones DiT 1D de 6 capas que genera deltas articulares mediante flow matching. La salida es un chunk de `joint_delta` resuelto en 8 pasos de integración, protegido por una `SafetyBox` descrita en `SAFETY.md`.

El entrenamiento se realizó durante 12.000 pasos en una NVIDIA H100 sobre 182 episodios. De ellos, 92 son episodios de simulación multi-profesor estrictamente auditados, cubriendo las 8 familias de tareas públicas y sintéticas ocultas de Reality Check, con una puntuación media de 94,18 y cero fallos o violaciones de orden. Los otros 90 son episodios reales del UR12e procedentes del dataset `w3joe/reality-check-dataset`. La pérdida final de flow matching fue de 0,0258 (total 0,0802). No se especifica en la información disponible si se aplicaron RLHF, DPO u otras fases de ajuste posteriores.

## Capacidades

- Generación de acciones robóticas de manipulación a partir de 6 imágenes y un objetivo de tarea, mediante flow matching sobre deltas articulares.
- Control de brazo UR12e con chunks de acción de 8 pasos de integración (`joint_delta`).
- Percepción visual multi-cámara agregada mediante DINOv2 ViT-S/14 y resampler Perceiver.
- Ejecución en modo offline con `HF_HUB_OFFLINE=1`, montando los pesos en `/weights` o `/weights/goal_flow/`.
- Integración con los envoltorios `policy.championship_rc:ChampionshipRealityCheckPolicy` (Track 4) y `policy.goal_flow_rc:GoalFlowRealityCheckPolicy` (Track 3).
- Protección de seguridad mediante `SafetyBox` descrita en `SAFETY.md`.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Manipulación robótica en el entorno UR12e: el modelo genera deltas articulares a partir de 6 imágenes y un objetivo, adecuado para tareas de pick-and-place y ensamblaje dentro de Reality Check.
- Evaluación en el Track 3 Standalone: se usa a través de `GoalFlowRealityCheckPolicy` para medir el rendimiento de la política de forma aislada en las 8 familias de tareas.
- Evaluación en el Track 4 Championship Hybrid: se integra mediante `ChampionshipRealityCheckPolicy` para combinarse con otros componentes en el marco de competición.
- Despliegue en hardware de borde: con 35,7 M de parámetros y 27,0 ms de latencia en caliente en una RTX PRO 1000, es viable en estaciones de trabajo compactas junto al brazo.
- Investigación en políticas VLA pequeñas: sirve como referencia reproducible de flow matching con DINOv2 para comparar arquitecturas de acción.
- Prototipado de control visual para robótica de laboratorio: permite validar pipelines de percepción-acción con pesos abiertos y licencia Apache 2.0 antes de escalar a modelos mayores.
- Generación de trayectorias con restricciones de seguridad: el `SafetyBox` permite filtrar acciones en entornos donde los límites articulares son críticos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Puntuacion media en simulacion (92 episodios auditados) | 94,18 |
| Fallos o violaciones de orden en simulacion | 0 |
| Perdida final de flow matching | 0,0258 |
| Perdida total | 0,0802 |
| Latencia en caliente `/act` (RTX PRO 1000, 8 pasos) | 27,0 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un modelo de robótica y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 35,7 M de parámetros en safetensors, el peso de los pesos ronda los 0,1 GB, por lo que la VRAM necesaria es muy reducida (del orden de pocos cientos de MB incluyendo activaciones).
- GPU recomendadas: RTX PRO 1000 es la referencia medida (27,0 ms en caliente); cualquier GPU consumer con suficiente VRAM para el codificador DINOv2 y el cabezal DiT debería ser viable.
- Cabe en GPU consumer: sí, por el tamaño del modelo (35,7 M de parámetros) y el tamaño del repo (0,1 GB).
- Opciones de despliegue: carga offline con `HF_HUB_OFFLINE=1` y montaje en `/weights` o `/weights/goal_flow/`; integración mediante los envoltorios `policy.championship_rc` y `policy.goal_flow_rc`. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: 27,0 ms por llamada `/act` en caliente en RTX PRO 1000 con chunk de 8 pasos `joint_delta` y `SafetyBox` activo. No se proporciona throughput agregado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No disponible.

## Limitaciones y advertencias

- El modelo está especializado en el entorno UR12e y en las tareas de Reality Check; no es un modelo de propósito general ni de lenguaje.
- Solo se ha entrenado con 182 episodios (92 de simulación y 90 reales), lo que limita la generalización fuera de las 8 familias de tareas cubiertas.
- No se documentan sesgos conocidos, pero al ser una política visual entrenada con datos limitados puede presentar comportamientos frágiles ante cambios de iluminación, fondo o configuración de cámara no vistos.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento; el `SafetyBox` mitiga parcialmente este riesgo.
- No se especifican limitaciones de contexto ni de idioma porque el modelo no procesa texto libre de forma generativa.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se recomienda revisar `SAFETY.md` y las condiciones del entorno UR12e antes de desplegar en un robot real.
- La fecha de creación indicada (2026-11-28) y el bajo número de descargas (32) sugieren que se trata de un modelo reciente y poco validado por la comunidad.
- No se han publicado datos de cuantización, por lo que no se puede confirmar el comportamiento en precisión reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/azarath-faisal/reality-check-ur12e-goalflow
- Dataset de episodios reales: https://huggingface.co/datasets/w3joe/reality-check-dataset
