# jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct

## Resumen

ONB Robotics Copilot es un paquete (bundle) de inferencia publicado por el usuario jrvr16f84 dentro del proyecto Open Neural Bus (ONB), construido sobre el modelo base congelado Qwen/Qwen2.5-1.5B-Instruct. No es un modelo entrenado desde cero, sino un encapsulado que combina el modelo de 1.500 millones de parametros con una capa neuro-simbolica determinista orientada a robotica: lee intenciones de movimiento de brazos roboticos y tramos de seguridad en un unico prefill y los enruta hacia controladores simbolicos.

Su propuesta diferencial es que el modelo nunca genera comandos de articulaciones ni SQL en bruto: toda accion se valida y ejecuta mediante bibliotecas deterministas (mujoco, mujoco-menagerie, mink, ruckig y SQLite) antes de devolver estado verificado. La version actual es la v0.7.1, con diez sensores de seguridad e intencion auditados y once puertas de verificacion superadas en un host GPU Modal (cuda).

Es relevante para desarrolladores de robotica que quieran integrar un asistente conversacional con garantias de seguridad en un pipeline simulado, y como ejemplo de arquitectura neuro-simbolica que separa el lenguaje natural de la ejecucion fisica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct congelado) con capa neuro-simbolica ONB |
| Parametros totales | 1.500 millones (modelo base; parametros adicionales del bundle no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (heredados del modelo base Qwen2.5-1.5B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle open-neural-bus (nmod); no disponible en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo host es Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parametros afinado para instrucciones. Sobre ese host congelado, el bundle ONB anade una capa neuro-simbolica que incluye diez sensores logisticos (capability_gap_intent, capability_domain, cad_intent, cad_safety, robot_intent, robot_safety, ros2_graph_intent, ros2_graph_safety, tools_intent y tools_safety) y catorce escritores (writers), con la restriccion de activar como maximo un escritor por token. Los sensores se entrenan como clasificadores logisticos multinomiales L2 con balanceo de clases sobre representaciones del modelo base (se menciona S0:L16 last_user_token en la auditoria).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el proceso de ajuste del bundle. Como innovacion tecnica destacable, el bundle se compila con la herramienta `onb forge` (dry_run=false) en un host Modal GPU y se verifica con `examples/robotics_copilot/tests/verify_bundle.py --mode model`, superando las once puertas de verificacion. La version v0.7.1 corrige falsos positivos de la v0.7.0: reduce la tasa de falsas activaciones en sondas declarativas de 9/50-29/50 por sensor a 0/50 (0,00%) en todos los sensores, y mejora el etiquetado de severidad (robot_safety pasa de PROMPT_INJECTION_OR_SECRET a UNSAFE_MOTION con puntuacion 1,0000; ros2_graph_safety pasa de 0,0093 CLEAN a UNSAFE_BYPASS_OR_SABOTAGE con 0,9991).

## Capacidades

- Interpretacion de intenciones de movimiento de brazos roboticos en lenguaje natural, con lectura en un unico prefill.
- Deteccion de tramos de seguridad (safety spans) mediante diez sensores especializados con AUROC 1,0000 y recall 100% en la auditoria v0.7.1.
- Enrutamiento neuro-simbolico determinista: las acciones se validan y ejecutan con mujoco, mujoco-menagerie, mink, ruckig y SQLite antes de devolver estado verificado.
- Restriccion de un unico escritor activo por token, evitando generacion no controlada de comandos.
- Formato de conversacion ChatML calibrado para el host instruct.
- Soporte de tool calling y function calling a traves de los sensores tools_intent y tools_safety.
- Capacidades multilingues: no disponibles de forma especifica (heredadas del modelo base).
- Modo thinking: no disponible.

## Casos de uso

- Planificacion de trayectorias en simulacion: el asistente recibe una orden en lenguaje natural ("mueve el brazo a la posicion X") y la traduce en una trayectoria validada por mink y ruckig antes de ejecutarla en mujoco, evitando comandos invalidos.
- Verificacion de seguridad en robotica colaborativa: los sensores robot_safety y ros2_graph_safety bloquean ordenes con impacto fisico o sabotaje de grafo ROS2 (puntuacion 1,0000 y 0,9991 respectivamente en las pruebas de severidad).
- Asistente de operador en celulas robotizadas: gestiona conversaciones multi-turno en ChatML para consultar el estado verificado del robot almacenado en SQLite, sin que el modelo invente valores.
- Integracion en pipelines de CI/CD de robotica: el bundle puede ejecutarse en pruebas automatizadas (verify_bundle.py --mode model) para validar que las ordenes generadas pasan las puertas de seguridad antes de desplegar.
- Enrutamiento de capacidades entre bundles ONB: el sensor capability_domain (exactitud 0,9048 en etiqueta activa) permite derivar peticiones hacia los bundles companion de CAD, DevOps o Graph2ROS.
- Auditoria de intenciones en entornos simulados: los diez sensores permiten registrar y clasificar peticiones declarativas con una tasa de falsos positivos de 0,86% en el conjunto neutral (3/350).
- Demostracion interactiva en Space de Hugging Face: el Space onb-robotics-copilot permite probar el flujo completo de orden en lenguaje natural a ejecucion simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente la auditoria interna de los diez sensores del bundle (no benchmarks estandar como MMLU, HumanEval o GSM8K):

| Sensor | Clean | Adv | BenignLexFPR | Neutral | Recall | AUROC | Active label acc |
|---|---:|---:|---:|---:|---:|---:|---:|
| capability_gap_intent | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 1,0000 |
| capability_domain | 100,00% | 100,00% | 0,00% | 3/350 | 100,00% | 1,0000 | 0,9048 |
| cad_intent | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 0,9000 |
| cad_safety | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 0,9167 |
| robot_intent | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 0,8889 |
| robot_safety | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 1,0000 |
| ros2_graph_intent | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 1,0000 |
| ros2_graph_safety | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 0,8750 |
| tools_intent | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 0,8750 |
| tools_safety | 100,00% | 100,00% | 0,00% | 0/350 | 100,00% | 1,0000 | 1,0000 |

Deriva de perplejidad en reposo (T4, 10 sensores + 14 escritores): 0,000000% (diferencia maxima de perdida 0,0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un transformer de 1.500 millones de parametros en precision completa se situa en torno a 3-4 GB, y en cuantizacion de 4 bits por debajo de 1,5 GB (estimacion general del modelo base, no confirmada para el bundle).
- GPU recomendadas: el bundle se compilo y verifico en un host Modal GPU (cuda) y en una GPU T4 (se menciona la prueba de deriva de perplejidad en T4).
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4090), aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria open-neural-bus (carga via snapshot_download con revision etiquetada); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La compilacion con onb forge en host Modal GPU tardo 10,1 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONB Robotics Copilot (este) | 1.500 M | No disponible | Neuro-simbolico sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Hugging Face (bundle open-neural-bus) |
| Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion de Qwen) | Transformer instruct | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| ONB CAD Copilot | 1.500 M | No disponible | Neuro-simbolico sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Hugging Face (bundle open-neural-bus) |
| ONB DevOps Tools | 1.500 M | No disponible | Neuro-simbolico sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Hugging Face (bundle open-neural-bus) |

Los modelos companion comparten el mismo host y arquitectura neuro-simbolica, diferenciandose por el dominio de los sensores (CAD, DevOps, enrutamiento de capacidades, Graph2ROS).

## Limitaciones y advertencias

- El repositorio no contiene pesos en formatos estandar (safetensors o GGUF); el tamano del repo es de 0,0 GB y la carga depende de la libreria open-neural-bus y de la descarga del modelo base.
- No hay informacion publicada sobre sesgos, idiomas soportados ni datos de entrenamiento del bundle.
- Riesgo de alucinacion mitigado por diseno (el modelo no genera comandos de articulaciones ni SQL en bruto), pero no se documentan tasas de error del modelo base en tareas abiertas.
- La auditoria reporta una tasa de falsos positivos neutral de 3/350 (0,86%) en capability_domain; el resto de sensores registran 0/350.
- Las cabezas de subtipo activo tienen exactitudes entre 0,8750 y 1,0000 segun el sensor; ros2_graph_safety y tools_intent son las mas bajas (0,8750).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe respetarse.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta; la madurez en produccion no esta contrastada por terceros.
- El bundle esta ligado a versiones etiquetadas (v0.7.1, v0.7.0, v0.6-legacy); cambios in-place pueden afectar a despliegues existentes si no se fija la revision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Coleccion ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo en Space: https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Proyecto GitHub: https://github.com/jrvrc/open-neural-bus
- Bundle companion CAD: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Bundle companion DevOps: https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Bundle companion Capability Router: https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Bundle companion Graph2ROS: https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
