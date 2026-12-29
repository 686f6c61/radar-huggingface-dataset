# HorizonRobotics/Ego4WAM

## Resumen

Ego4WAM es un modelo de accion-mundo (world-action model) para manipulacion robotica desarrollado por HorizonRobotics. Se construye a partir del modelo de difusion video Wan2.2-TI2V-5B y del codificador de texto google/umt5-xxl, y se publica bajo libreria starvla y licencia Apache 2.0. El modelo estudia como los videos humanos en primera persona pueden mejorar los modelos de accion-mundo para robots, analizando el impacto de la escala de datos, la diversidad de tareas, el tipo de supervision y el alineamiento entre demostraciones humanas y roboticas.

El repositorio incluye un checkpoint de preentrenamiento en video y checkpoints de benchmark para RoboDojo (variante Joint). No se dispone de informacion detallada sobre el numero de parametros totales, la longitud de contexto ni los idiomas en la informacion proporcionada, aunque el modelo base Wan2.2-TI2V-5B tiene 5B parametros de difusion. Es relevante porque combina generacion de video futuro con prediccion de acciones, un enfoque hibrido que permite transferir el conocimiento de demos humanas al control robotico. El repositorio ocupa 53,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | difusion video + world-action model (base Wan2.2-TI2V-5B) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ego4WAM es un world-action model basado en el modelo de difusion de texto/imagen a video Wan2.2-TI2V-5B (5B parametros) con el codificador de texto google/umt5-xxl. La libreria empleada es starvla, orientada a modelos vision-language-action en robotica. El modelo se preentrena en video y se especializa en tareas de manipulacion robotica, generando futuros visuales junto con las acciones necesarias.

El entrenamiento estudia el efecto del uso de videos humanos egocentricos frente a demostraciones roboticas, examinando la escala de datos, la diversidad de tareas y el alineamiento entre dominios. No se proporciona en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas como RLHF o DPO.

## Capacidades

- Generacion de video futuro condicionado a texto e imagen (heredado de Wan2.2-TI2V-5B).
- Prediccion de acciones para manipulacion robotica (world-action model).
- Transferencia desde videos humanos en primera persona a demostraciones roboticas.
- Variante de evaluacion conjunta RoboDojo (Joint).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion robotica en simulacion RoboDojo: el checkpoint RoboDojoJoint permite evaluar y ejecutar tareas de manipulacion en el benchmark, sirviendo de referencia para comparar politicas de control.
- Planificacion con modelo de mundo: el modelo genera el video del futuro esperado antes de ejecutar una accion, lo que permite verificar visualmente el resultado antes de enviar la trayectoria al robot.
- Aprendizaje a partir de videos humanos: al estar disenado para transferir conocimiento desde videos egocentricos, permite aprovechar datasets humanos mas economicos que datos teleoperados.
- Investigacion en alineamiento humano-robot: sirve para estudiar como afecta la similitud entre demos humanas y roboticas al rendimiento de la politica final.
- Preentrenamiento de politicas VLA: el checkpoint de preentrenamiento en video puede usarse como base congelada o inicializacion para fine-tuning en nuevas tareas de manipulacion.
- Generacion de datos sinteticos de manipulacion: los futuros visuales generados pueden alimentar entrenamiento de politicas adicionales en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la informacion proporcionada; el modelo base Wan2.2-TI2V-5B implicaria requisitos propios de un modelo de difusion de 5B.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la model card no detalla servidores de inferencia; la libreria declarada es starvla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre modelos comparables de world-action de manipulacion robotica.

## Limitaciones y advertencias

- No se dispone de datos sobre sesgos, idiomas o contexto, por lo que no pueden evaluarse limitaciones en esas dimensiones.
- Al ser un modelo de difusion generativa, existe riesgo de alucinacion visual en los futuros video generados.
- El recuento de parametros no esta verificado; no debe inferirse VRAM o tamano de pesos a partir de el.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el modelo deriva de Wan2.2-TI2V-5B y google/umt5-xxl, por lo que las condiciones de los modelos base deben verificarse.
- Uso orientado a investigacion en robotica y manipulacion; no se especifican garantias de robustez en produccion.
- El repositorio (53,8 GB) requiere una infraestructura de almacenamiento considerable para clonar los checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/HorizonRobotics/Ego4WAM
- Proyecto: https://sunzhihao18.github.io/Ego4WAM/
- Paper: https://arxiv.org/abs/2609.40341
- Checkpoint preentrenamiento video: https://huggingface.co/HorizonRobotics/Ego4WAM/blob/main/Ego4WAM_VideoPretrained/README.md
- Checkpoint RoboDojo Joint: https://huggingface.co/HorizonRobotics/Ego4WAM/blob/main/Ego4WAM_VideoPretrained_RoboDojoJoint/README.md
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Codificador de texto base: https://huggingface.co/google/umt5-xxl
