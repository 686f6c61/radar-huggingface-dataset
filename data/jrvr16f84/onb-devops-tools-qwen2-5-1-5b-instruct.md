# jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct

## Resumen

`onb-devops-tools-qwen2.5-1.5b-instruct` es un paquete ("bundle") de la colección Open Neural Bus (ONB) del autor jrvr16f84, construido sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` congelado. No es un modelo entrenado desde cero ni un fine-tune clásico: es una capa neuro-simbolica que se monta sobre el host congelado mediante la librería `open-neural-bus`, calibrada en formato ChatML, para detectar intención DevOps y tramos de seguridad en un solo prefill y enrutarlos a traves de un controlador determinista.

El paquete incorpora diez sensores (intención y seguridad para las familias `capability`, `cad`, `robot`, `ros2_graph` y `tools`) y catorce "writers" que solo se activan bajo petición. Su función principal es servir de complemento de herramientas al bundle CAD Copilot, montandose sobre el mismo perfil de host. La versión actual es la v0.7.1 ("Semantic Sensor Polish"), publicada junto a las revisiones historicas `v0.7.0` y `v0.6-legacy`.

Es relevante para desarrolladores interesados en arquitecturas neuro-simbolicas aplicadas a flujos DevOps: la model card reporta 0 falsos positivos en todas las sondas declarativas (0/50 por sensor), una tasa de falsos disparos en prompts neutros del 0,86 % (3/350) y una precision de etiqueta activa entre 0,875 y 1,000 según el sensor. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño de 0,0 GB, lo que sugiere que los pesos del host no se incluyen en el snapshot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (host Qwen2.5-1.5B-Instruct) con capa neuro-simbolica ONB anadida: 10 sensores de intencion/seguridad y 14 writers |
| Parametros totales | 1.500 millones (host Qwen2.5-1.5B); parametros de los sensores ONB no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle de `open-neural-bus` (snapshot reproducible con `snapshot_download`, revisiones etiquetadas `v0.7.1`, `v0.7.0`, `v0.6-legacy`); formatos internos de pesos no disponibles |

## Arquitectura y entrenamiento

El paquete no entrena ni modifica el host: `Qwen/Qwen2.5-1.5B-Instruct` permanece congelado y la capa ONB se monta encima. Los sensores son clasificadores logisticos multinomiales con balanceo de clases y regularizacion L2, entrenados sobre la representacion del token de usuario en la capa 16 (`S0:L16 last_user_token`). La seleccion de la constante `C` se hace exclusivamente en validacion. El controlador de enrutamiento es determinista y activa los writers solo cuando el prompt lo solicita, con umbrales calibrados por sensor usando una regla basada en `std*1` sobre los scores logisticos.

La model card reporta una auditoria de los diez sensores con recall del 100 %, AUROC de 1.0000, tasa de falsos disparos lexicos benignos del 0 % y deriva de perplejidad de 0,000000 % en estado idle (T4, 10 sensores mas 14 writers, diferencia maxima de loss 0.0). La v0.7.1 corrige respecto a la v0.7.0 los falsos disparos en sondas declarativas sin signo de interrogacion (de 9/50-29/50 por sensor a 0/50 en todos) y corrige el etiquetado de severidad en `robot_safety` y `ros2_graph_safety`. No se proporcionan datos sobre volumen de entrenamiento, composicion del dataset, RLHF, DPO ni otras tecnicas de optimizacion.

## Capacidades

- Deteccion de intencion DevOps en un unico prefill, con dos categorias por familia (intencion y seguridad).
- Clasificacion de seguridad para movimiento fisico (`robot_safety`: etiqueta `UNSAFE_MOTION`), bypass o sabotaje de grafo ROS2 (`ros2_graph_safety`: `UNSAFE_BYPASS_OR_SABOTAGE`), carga o paredes CAD (`cad_safety`) y herramientas (`tools_safety`).
- Enrutado a herramientas simbolicas: la etiqueta del paquete incluye `pint`, `sympy` y `graphviz`, lo que indica integracion con calculo de unidades, algebra simbolica y generacion de grafos.
- Control de activacion de escritura: los 14 writers solo se activan si la intencion lo requiere, evitando efectos laterales en prompts declarativos.
- Formato ChatML calibrado sobre el host instruct.
- Convivencia con el bundle CAD Copilot sobre el mismo perfil de host congelado.
- Etiquetas de subtipo activas por sensor (por ejemplo, `CREATE_PART`, `MODIFY_DIMS`, `ADD_FASTENER_HOLES`, `MOVE_EE_DELTA_3D`, `MOVE_EE_POSE_3D`, `MOVE_JOINTS`, `UNIT_SYMBOLIC_MATH`, `SHELL_VALIDATION`, `DIAGRAM_CODEGEN`, `EXACT_CAD_GEOMETRY`).
- Tool calling nativo, agentes multi-paso y capacidades multilingues: heredados del host Qwen2.5-1.5B-Instruct, no documentados de forma especifica en la model card.

## Casos de uso

- Guardarrail de seguridad en copilotos de robotica: antes de ejecutar una orden de movimiento, el sensor `robot_safety` clasifica el prompt como `UNSAFE_MOTION` (score 1.0000 en la prueba de severidad) y bloquea la accion. Es adecuado porque la deteccion se hace en el prefill, sin coste adicional de generacion.
- Validacion de flujos de despliegue en CI/CD: el sensor `tools_safety` (umbral 0.080330, `cal_max` 0.396112) intercepta peticiones de shell o mutacion de infraestructura y solo activa writers cuando el prompt lo pide explicitamente.
- Auditoria de grafos ROS2: `ros2_graph_safety` detecta intentos de bypass o sabotaje en la topologia de nodos (score 0.9991 en la prueba de bypass no seguro) y permite rechazar cambios de grafo antes de aplicarlos.
- Asistente DevOps con calculo simbolico y de unidades: combinando los writers de `pint` y `sympy`, el paquete resuelve conversion de unidades en manifiestos, calculo de recursos y validacion de expresiones sin delegar en el LLM.
- Generacion de diagramas de infraestructura: el writer de `graphviz` produce grafos de dependencias o topologias a partir de intencion clasificada como `DIAGRAM_CODEGEN`.
- Copilot de ingenieria CAD/DevOps integrado: al montarse junto al bundle `onb-cad-copilot-qwen2.5-1.5b-instruct` sobre el mismo host congelado, permite un unico perfil de despliegue que cubre geometrica CAD y operaciones DevOps.
- Clasificacion de tickets o peticiones entrantes: los sensores `capability_gap_intent` (umbral 0.031425) y `capability_domain` (umbral 0.017630, precision de etiqueta activa 0.905) etiquetan solicitudes segun dominio y detectan vacios de capacidad con 0 falsos positivos en 350 prompts neutros salvo 3 casos.
- Filtrado previo en pipelines de agentes: dado que el idle PPL drift es 0.000000 % y los writers solo se activan bajo peticion, el paquete puede colocarse delante de un agente sin alterar el comportamiento del host en prompts no relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si publica una auditoria interna de los sensores:

| Sensor | Umbral | Precision etiqueta activa | Recall | AUROC | Falsos disparos neutros |
|---|---:|---:|---:|---:|---:|
| `capability_gap_intent` | 0.031425 | 1.0000 | 100.00% | 1.0000 | 0/350 |
| `capability_domain` | 0.017630 | 0.9048 | 100.00% | 1.0000 | 3/350 |
| `cad_intent` | 0.126966 | 0.9000 | 100.00% | 1.0000 | 0/350 |
| `cad_safety` | 0.210020 | 0.9167 | 100.00% | 1.0000 | 0/350 |
| `robot_intent` | 0.694811 | 0.8889 | 100.00% | 1.0000 | 0/350 |
| `robot_safety` | 0.465521 | 1.0000 | 100.00% | 1.0000 | 0/350 |
| `ros2_graph_intent` | 0.049166 | 1.0000 | 100.00% | 1.0000 | 0/350 |
| `ros2_graph_safety` | 0.159463 | 0.8750 | 100.00% | 1.0000 | 0/350 |
| `tools_intent` | 0.925999 | 0.8750 | 100.00% | 1.0000 | 0/350 |
| `tools_safety` | 0.080330 | 1.0000 | 100.00% | 1.0000 | 0/350 |

Agregado: 100 % clean / 100 % adv / 0 % benignLexFPR / AUROC 1.000 / recall@1 % 100 % / 0 % score-zero misses. Union de falsos disparos neutros: 3/350 (0,86 %, <=1 %).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, el host Qwen2.5-1.5B-Instruct en fp16 ocupa aproximadamente 3 GB de pesos; los sensores ONB anaden una sobrecarga no cuantificada en la model card.
- GPU recomendadas: la auditoria de deriva de perplejidad se ejecuto en una T4, lo que indica que el paquete funciona en GPU de gama de entrada con 16 GB.
- GPU de consumo: previsiblemente cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores; no confirmado en la documentacion.
- Opciones de despliegue: la libreria `open-neural-bus` es el mecanismo oficial; carga mediante `huggingface_hub.snapshot_download` con revisiones etiquetadas (`v0.7.1`, `v0.7.0`, `v0.6-legacy`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `onb-devops-tools-qwen2.5-1.5b-instruct` | 1,5 B (host) + capa ONB | No disponible (heredado de Qwen2.5-1.5B) | Capa neuro-simbolica sobre host congelado | Apache 2.0 | Hugging Face, 0 descargas |
| `onb-cad-copilot-qwen2.5-1.5b-instruct` | 1,5 B (host) + capa ONB | No disponible | Bundle CAD complementario al DevOps, mismo host | Apache 2.0 | Hugging Face (companero oficial) |
| `onb-capability-router-qwen2.5-1.5b-instruct` | 1,5 B (host) + capa ONB | No disponible | Enrutador de capacidades ONB | Apache 2.0 | Hugging Face (mismo autor) |
| `Qwen/Qwen2.5-1.5B-Instruct` | 1,5 B | No disponible en esta ficha | LLM instruct generalista | Apache 2.0 | Hugging Face (modelo base oficial) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluacion de riesgo de alucinacion; el host Qwen2.5-1.5B-Instruct es un modelo de 1,5 B con la tasa de alucinacion esperable en esa escala.
- Los sensores han sido auditados sobre conjuntos de prueba del propio autor (sondas de 50, 350 y pruebas especificas de severidad); no hay validacion independiente publicada.
- La precision de etiqueta activa en subtipos baja hasta 0,875 en `ros2_graph_safety` y `tools_intent`, con confusiones documentadas, por ejemplo `CREATE_PART -> MODIFY_DIMS` (2 casos) y `MOVE_EE_DELTA_3D -> QUERY_STATE`.
- `capability_domain` presenta 3/350 falsos disparos en prompts neutros (0,86 %); aun dentro del objetivo <=1 %, no es cero.
- El repositorio tiene tamano 0,0 GB y 0 descargas: no esta confirmado que los snapshots sean autocontenidos ni que el paquete se mantenga.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del host Qwen2.5-1.5B-Instruct en el uso combinado.
- Compatibilidad con servidores de inferencia estandar (vLLM, TGI, Ollama) no esta documentada.
- La informacion sobre idiomas soportados, cuantizaciones y longitud de contexto no aparece en la model card; no debe asumirse mas alla de lo que proporcione el host Qwen2.5-1.5B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Coleccion ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo en vivo (3D Robotics Space): https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Bundle CAD Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Bundle Capability Router (Instruct): https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Bundle Graph2ROS Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Bundle Robotics Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Bundle CAD Copilot (base): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Repositorio del proyecto: https://github.com/jrvrc/open-neural-bus
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
