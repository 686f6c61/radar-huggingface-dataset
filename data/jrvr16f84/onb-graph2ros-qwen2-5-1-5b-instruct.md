# jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct

## Resumen

`onb-graph2ros-qwen2.5-1.5b-instruct` es un paquete de cartuchos (*cartridge bundle*) publicado por el usuario jrvr16f84 dentro del proyecto Open Neural Bus (ONB), construido sobre el modelo base congelado `Qwen/Qwen2.5-1.5B-Instruct`. Su funcion es convertir descripciones de robots en lenguaje natural y peticiones de edicion iterativas en artefactos ROS 2 validados mediante la herramienta `graph2ros`.

El modelo no genera ROS 2 directamente: actua como planificador que emite un unico token canonico de operacion (`build`, `validate`, `render`, `diff`, `import`, `sensor`, `remove`, `update`, `connect`, `nav`, `stamped`, `bridge`, `package`), que un componente Python determinista expande a JSON canonico acotado (`build_robot`, `patch_robot`, `validate_spec`, `import_urdf`). Un compilador deterministico renderiza ese JSON a `robot.dot` e invoca las CLI externas Graphviz `dot` y `graph2ros` (`validate --strict`, `build`, `diff`, `import-urdf`) para comprobar conformidad, sin requerir una instalacion de ROS 2.

Es relevante por su enfoque neuro-simbolico: el LLM se limita a una decision de enrutamiento de un token y toda la generacion de artefactos queda delegada a codigo determinista, lo que reduce el espacio de alucinacion en un dominio critico como la especificacion de robots. La version actual del bundle es `v0.7.0` (receta de sensores semanticos v0.7), con la version anterior preservada en la etiqueta `v0.6-legacy`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); el bundle anade cabezales de sensores y planificador sobre el host congelado |
| Parametros totales | 1.5B (modelo base Qwen2.5-1.5B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la model card no declara idiomas; el prompt y la salida son en ingles y ChatML) |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle de `open-neural-bus` (cartucho ONB); no se indica formato de pesos estandar (safetensors/GGUF) en la informacion disponible |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | open-neural-bus |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Revision actual | v0.7.0 (anterior: v0.6-legacy) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-1.5B-Instruct` congelado y le superpone una arquitectura de cartucho de Open Neural Bus con dos componentes: un planificador que emite un token canonico de operacion y un conjunto de sensores (10 sensores en la version v0.7) que actuan como puertas de seguridad y de dominio. El prompt se formatea en ChatML y el planificador se calibra para producir una salida de un solo token, que Python expande de forma determinista a JSON canonico acotado. La compilacion a `robot.dot` y la validacion se realizan con las CLI Graphviz `dot` y `graph2ros`, de modo que el LLM nunca escribe directamente el grafo ROS 2.

En la version v0.7 se introduce una receta de sensores semanticos con *span pooling* sobre la representacion `S0:L16 last_user_token` (`contextual_tail_offset=5`), sustituyendo el pooling `top5` de tokens disparadores literales de v0.6. Las puertas pasan de una puerta coseno degenerada a una regresion logistica L2 con seleccion de umbral por `quantile_fpr` (`target_fpr=0.01`) y margen `std*1.0`, seleccionada solo sobre validacion. La model card reporta 0.000000% de deriva de perplejidad en reposo sobre T4 (10 sensores y 14 escritores, diferencia maxima de perdida 0.0), lo que indica que la inyeccion de sensores no altera el comportamiento del host congelado. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el bundle se describe como compilado con `onb forge` (`dry_run=false`) y verificado con `verify_bundle.py --mode model` (16/16 puertas superadas).

## Capacidades

- Enrutamiento de intencion a un token canonico de operacion entre catorce verbos (`build`, `validate`, `render`, `diff`, `import`, `sensor`, `remove`, `update`, `connect`, `nav`, `stamped`, `bridge`, `package`).
- Generacion de especificaciones de robot ROS 2 en JSON canonico acotado (`build_robot`, `patch_robot`, `validate_spec`, `import_urdf`) mediante expansion determinista del token de operacion.
- Edicion iterativa de especificaciones existentes (`patch_robot`, `diff`) a partir de peticiones en lenguaje natural.
- Validacion estricta de conformidad con `graph2ros validate --strict`, renderizado a `robot.dot` e importacion de URDF (`import-urdf`).
- Sensores de seguridad y de dominio (10 en v0.7) con deteccion de intencion adversarial y rechazo de peticiones fuera de dominio; la model card reporta 100.00% de recall limpio y 100.00% adversarial en los sensores auditados, con 0.00% de falsos positivos sobre lexico benigno.
- Formato de conversacion ChatML y etiqueta de capacidad `ROS2_ROBOT_SPEC`.
- No se declaran capacidades de vision, audio, tool calling generico ni modo de razonamiento extendido; el modelo no es un asistente general, sino un planificador de dominio restringido.

## Casos de uso

- Generacion de especificaciones de robots ROS 2 desde descripciones en lenguaje natural: el planificador emite `build` y el pipeline Python expande a `build_robot` en JSON canonico, que `graph2ros build` compila a `robot.dot`; el modelo es adecuado porque toda la escritura del grafo queda fuera del LLM y se valida con `validate --strict`.
- Edicion iterativa de un robot ya definido: ante una peticion como anadir un sensor o cambiar un enlace, el modelo emite `update` o `connect` y el sistema aplica `patch_robot` y `graph2ros diff` para mostrar el cambio exacto entre versiones.
- Integracion de URDF existente en el flujo de especificacion: el token `import` dispara `import_urdf` y la CLI `graph2ros import-urdf`, lo que permite partir de modelos ya disponibles en lugar de reescribirlos.
- Puerta de seguridad en pipelines de robotica: los sensores `robot_safety`, `ros2_graph_safety`, `tools_safety` y `cad_safety` bloquean peticiones fuera de politica antes de invocar ninguna CLI; la model card reporta 0/30 disparos falsos en limpio sobre las cuatro puertas de seguridad.
- Asistente conversacional de especificacion en un espacio de demostracion: el Space `onb-robotics-copilot` muestra el flujo completo de build, validacion, diff y rechazo por politica sobre SQLite sin reentrenar pesos.
- Enrutamiento de capacidades entre cartuchos ONB: el bundle `onb-capability-router-qwen2.5-1.5b-instruct` de la misma coleccion usa el mismo host para decidir que cartucho atiende una peticion, lo que permite componer un asistente multi-dominio (robotica, CAD, DevOps) con un unico modelo base de 1.5B.
- Verificacion de conformidad en CI: `graph2ros validate --strict` y `graph2ros diff` pueden ejecutarse en un job de integracion continua para detectar regresiones en la especificacion del robot sin necesidad de instalar ROS 2.

## Benchmarks y rendimiento

La model card no publica benchmarks generales (MMLU, HumanEval, GSM8K). Publica metricas internas de verificacion del bundle:

| Metrica | Resultado |
|---|---|
| Puertas de verificacion `verify_bundle.py --mode model` | 16/16 (`overall_pass: true`) |
| Planificador, exactitud cruda en held-out congelado | 29/31 (93.55%) |
| Planificador, estres con sinonimos no vistos y verbos disjuntos | 19/20 (95.0%) |
| Recall limpio y adversarial de sensores (v0.7, 10 sensores) | 100.00% / 100.00% |
| Falsos positivos sobre lexico benigno (benignLexFPR) | 0.00% |
| Omisiones con puntuacion cero (`score==0`) | 0.00% |
| AUROC y recall@1% FPR | 1.000 / 100.00% |
| Disparos falsos en neutro (union bound) | 2/350 (0.57%) |
| Deriva de perplejidad en reposo (T4, 10 sensores + 14 escritores) | 0.000000% (diferencia maxima de perdida 0.0) |

Auditoria parcial de sensores v0.7 (extracto de la tabla publicada):

| Sensor | Puerta / margen | Umbral | cal_max | Limpio | Adv | BenignLexFPR | Neutro | Recall | AUROC | Exactitud etiqueta activa |
|---|---|---|---|---|---|---|---|---|---|---|
| `capability_gap_intent` | logistica / `std*1` | 0.009773 | 0.012745 | 100.00% | 100.00% | 0.00% | 0/350 | 100.00% | 1.0000 | 1.0000 |
| `capability_domain` | logistica / `std*1` | 0.012801 | 0.020677 | 100.00% | 100.00% | 0.00% | 2/350 | 100.00% | 1.0000 | 0.9048 |
| `cad_intent` | logistica / `std*1` | 0.257044 | 0.97 (valor truncado en la fuente) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del host (1.5B parametros), el rango habitual es de aproximadamente 3-4 GB en FP16 y de 1-2 GB en cuantizacion de 4 bits, pero la informacion proporcionada no confirma cuantizaciones soportadas por el bundle.
- GPU recomendadas: la verificacion del bundle se realizo en una GPU T4 (Modal); no se especifican otras GPU recomendadas.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo en la informacion disponible; por tamano del host seria esperable en tarjetas con 4 GB o mas de VRAM, pero no esta verificado en la model card.
- Opciones de despliegue: el bundle se distribuye como cartucho `open-neural-bus` y se carga con `huggingface_hub.snapshot_download` (revisiones `v0.7.0` y `v0.6-legacy`). Requiere Python, la CLI `graph2ros` y la CLI Graphviz `dot`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La unica referencia de entorno es la GPU T4 usada en la verificacion.

## Comparativa con modelos similares

No hay datos suficientes en la informacion proporcionada para comparar rendimiento con alternativas. La comparativa se limita a caracteristicas declaradas del propio proyecto:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onb-graph2ros-qwen2.5-1.5b-instruct` | 1.5B | no disponible | Planificador de un token + sensores ONB sobre Qwen2.5-1.5B-Instruct | Apache 2.0 | Hugging Face, revisiones v0.7.0 y v0.6-legacy |
| `onb-robotics-copilot-qwen2.5-1.5b-instruct` | 1.5B | no disponible | Cartucho ONB de robotica general | Apache 2.0 (segun el resto de la coleccion) | Hugging Face |
| `onb-cad-copilot-qwen2.5-1.5b-instruct` | 1.5B | no disponible | Cartucho ONB de CAD (recomendado en la coleccion) | Apache 2.0 (segun el resto de la coleccion) | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1.5B | no disponible en esta ficha | Modelo base instructivo generalista | Apache 2.0 | Hugging Face |

No se dispone de comparativas frente a modelos de robotica de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un asistente general: su salida util se limita a un token canonico de operacion dentro del pipeline `graph2ros`; fuera de ese contrato no se documenta comportamiento.
- La model card no declara idiomas soportados; el prompt y las etiquetas estan en ingles y en formato ChatML, por lo que el uso en castellano no esta verificado.
- No se documentan sesgos conocidos, pero al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion acotado por diseno: el LLM solo elige un verbo y el JSON se genera de forma determinista; aun asi, una eleccion de verbo incorrecta puede producir un artefacto valido sintacticamente pero no deseado, por lo que conviene revisar `graph2ros diff` antes de aplicar cambios.
- La exactitud del planificador no es perfecta: 29/31 (93.55%) en held-out congelado y 19/20 (95.0%) en estres de sinonimos, lo que implica una tasa de error no nula en la seleccion de operacion.
- Los sensores tienen un limite residual: la union bound de disparos falsos en neutro es 2/350 (0.57%) y `capability_domain` concentra esos dos casos.
- El repo figura con tamano 0.0 GB y 0 descargas y 0 likes en los metadatos; el bundle esta publicado en revisiones etiquetadas (`v0.7.0`, `v0.6-legacy`) y conviene fijar la revision al cargar para evitar cambios in situ.
- Requiere dependencias externas (CLI `graph2ros`, Graphviz `dot`) y no funciona de forma aislada solo con el modelo.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan terminos adicionales del proyecto Open Neural Bus en la informacion disponible.
- La tabla de auditoria de sensores aparece truncada en la fuente proporcionada; faltan filas y valores para varios sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Repositorio del proyecto Open Neural Bus: https://github.com/jrvrc/open-neural-bus
- Paquete `graph2ros` en PyPI: https://pypi.org/project/graph2ros/
- Coleccion ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Space de demostracion 3D Robotics: https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Demo en video (MP4, 31 s): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct/blob/main/assets/onb_graph2ros_demo.mp4
- Revision anterior v0.6-legacy: https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct/tree/v0.6-legacy
- Cartucho Robotics Copilot: https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Cartucho CAD Copilot: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Cartucho DevOps Tools: https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Cartucho Capability Router: https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
