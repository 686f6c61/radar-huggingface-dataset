# jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct

## Resumen

`onb-graph2ros-qwen2.5-1.5b-instruct` es un "cartucho" (bundle) de la librería open-neural-bus publicado por el usuario jrvr16f84, construido sobre el modelo base `Qwen/Qwen2.5-1.5B-Instruct` congelado. Su función es actuar como planificador conversacional que transforma descripciones de robots en lenguaje natural y peticiones de edición iterativas en artefactos validados de ROS 2 mediante la herramienta externa `graph2ros`.

El componente neuronal no genera ROS 2 directamente: emite un único token canónico de operación (`build`, `validate`, `render`, `diff`, `import`, `sensor`, `remove`, `update`, `connect`, `nav`, `stamped`, `bridge`, `package`) que un analizador en Python expande de forma determinista a JSON canónico acotado (`build_robot`, `patch_robot`, `validate_spec`, `import_urdf`). Un compilador determinista renderiza ese JSON a `robot.dot` e invoca las CLI de Graphviz (`dot`) y `graph2ros` (`validate --strict`, `build`, `diff`, `import-urdf`) para comprobar conformidad, sin requerir una instalación de ROS 2.

La relevancia de este bundle radica en el enfoque neuro-simbólico: combina un modelo pequeño (1.5B parámetros) con enrutado de un solo token y ejecución determinista, lo que reduce el riesgo de alucinación en la generación de grafos de robots y permite validación estricta. La versión v0.7.1 añade sensores semánticos de seguridad (10 sensores) con umbrales calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5), bundle open-neural-bus sobre `Qwen/Qwen2.5-1.5B-Instruct` congelado |
| Parametros totales | 1.5B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (librería `open-neural-bus`; el repo declara 0.0 GB) |

## Arquitectura y entrenamiento

El bundle se apoya en un modelo base transformer denso de 1.5B parámetros (`Qwen2.5-1.5B-Instruct`) que permanece congelado, es decir, no se reentrenan pesos durante el despliegue (0 weights retrained, según la model card). El mecanismo es mestizo: el modelo plano emite un token canónico de operación en formato ChatML, y una capa simbólica en Python lo expande a JSON acotado y lo compila a `robot.dot`, delegando la validación y construcción a las CLI de Graphviz y `graph2ros`.

La calibración ChatML se acompaña de un conjunto de 10 sensores semánticos de seguridad (entre ellos `robot_safety`, `ros2_graph_safety`, `capability_gap_intent`, `capability_domain`, `cad_intent`, `cad_safety`, `robot_intent`) con umbrales logísticos calibrados; la versión v0.7.1 refina la precisión semántica de sensores de sensores (0/50 falsos positivos en la sonda declarativa, frente a 9/50–29/50 en v0.7.0). No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto en formato de chat (ChatML) orientada a robótica y ROS 2.
- Planificación neuro-simbólica: convierte descripciones de robots y peticiones de edición en un token de operación canónico (`build`, `validate`, `render`, `diff`, `import`, `sensor`, `remove`, `update`, `connect`, `nav`, `stamped`, `bridge`, `package`).
- Expansión determinista a JSON canónico acotado (`build_robot`, `patch_robot`, `validate_spec`, `import_urdf`).
- Validación estricta y construcción mediante CLI externas (`graph2ros validate --strict`, `build`, `diff`, `import-urdf`) y renderizado con Graphviz `dot`.
- Sensores de seguridad semántica (10 sensores calibrados) con separación enérgica de intención y detección de inyección de prompts (SECURITY_OVERRIDE).
- Edición iterativa de grafos de robots (funcionalidad `diff`/`patch_robot`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni idiomas adicionales; el soporte multilingüe no está verificado.

## Casos de uso

- Generación y validación de grafos de robots ROS 2: a partir de una descripción en lenguaje natural, el bundle emite el token de operación y el pipeline determinista produce `robot.dot` validado con `graph2ros validate --strict`, útil para prototipado rápido de arquitecturas de robot.
- Edición iterativa de definiciones de robot: peticiones como añadir un sensor o reorganizar publishers se traducen a `patch_robot` y se aplican con `graph2ros diff`, permitiendo mantener control de versiones sobre el grafo.
- Importación de URDF: al recibir una instrucción de importación, el modelo emite `import`, que se expande a `import_urdf` y se procesa mediante `graph2ros import-urdf`.
- Protección frente a órdenes peligrosas en robótica: los sensores `robot_safety` y `ros2_graph_safety` clasifican peticiones dañinas (movimiento inseguro, anulación de seguridad) con etiquetas `UNSAFE_MOTION` y `UNSAFE_BYPASS_OR_SABOTAGE`, bloqueando la generación de artefactos cuando corresponde.
- Asistencia en entornos de ingeniería de robótica sin ROS 2 instalado: el bundle compite como capa de planificación local que no requiere instalación de ROS 2, lo que facilita su integración en portátiles o contenedores ligeros.
- Filtro de seguridad en pipelines de generación de código de robots: por ser un modelo de 1.5B con sensores calibrados y AUROC de 1.0000 en las pruebas declaradas, puede actuar como primera línea de filtrado antes de invocar el compilador determinista.

## Benchmarks y rendimiento

Metricas declaradas en la model card para el bundle v0.7.1 sobre `Qwen/Qwen2.5-1.5B-Instruct` (T4 en Modal). No se aportan referencias de terceros negativas; se presentan exclusivamente los resultados del autor.

| Metrica | v0.7.0 | v0.7.1 |
|---|---|---|
| Planner raw exact (held-out congelado) | no disponible | 29/31 (93.55%) |
| Planner raw exact (verb-disjoint unseen-synonym) | no disponible | 19/20 (95.0%) |
| Fresh 50-item probe FPR (10 sensores) | 9/50 a 29/50 | 0/50 (0.00%) |
| Neutral false fires (union) | 2/350 (0.57%) | 3/350 (0.86%) |
| Idle PPL drift (T4) | 0.000000% | 0.000000% |
| Clean / Adv | 100% / 100% | 100% / 100% |
| BenignLexFPR | 0% | 0% |
| AUROC | 1.000 | 1.000 |
| recall@1% | 100% | 100% |
| score-zero misses | 0% | 0% |

Además, la model card declara 16/16 gates pasados en verificación `examples/graph2ros_copilot/tests/verify_bundle.py --mode model` sobre el bundle versionado.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparación con modelos de terceros en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; para un modelo de 1.5B, la cuantización FP16 ronda unos 3 GB de pesos, y en 8 bits o 4 bits sería inferior, pero el bundle no publica cifras.
- GPU recomendadas: no especificadas; la model card indica verificación en una T4 (Modal).
- Aptitud para GPU de consumo: el tamaño (1.5B) es compatible con GPU de consumo (por ejemplo RTX 3060/4060 en FP16 o menor en cuantización), pero no se han publicado requisitos verificados.
- Despliegue: la librería es `open-neural-bus`, con compilación mediante `onb forge` y verificación por script `verify_bundle.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| `onb-graph2ros-qwen2.5-1.5b-instruct` (este) | 1.5B | no disponible | planner 93.55% held-out; sensores AUC 1.000 | apache-2.0 | Hugging Face |
| `Qwen/Qwen2.5-1.5B-Instruct` (base) | 1.5B | no disponible | referencia base | apache-2.0 | Hugging Face |
| `jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct` | 1.5B | no disponible | no disponible | no disponible | Hugging Face |
| `jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct` | 1.5B | no disponible | no disponible | no disponible | Hugging Face |

Los bundles de la colección ONB comparten arquitectura de cartucho y modelo base; las cifras comparativas publicadas son escasas y por tanto no permiten una evaluación homogénea.

## Limitaciones y advertencias

- El componente neural no compone ROS 2 de forma abierta: sólo emite un token de operación canónico y la capa simbólica hace el resto; el comportamiento está acotado a las operaciones soportadas por `graph2ros`.
- La calibración de sensores se ha validado en condiciones específicas del autor (sondas declarativas, conjunto neutral); el rendimiento fuera de esas condiciones no está verificado.
- La longitud de contexto y el soporte multilingüe no se especifican; no debe asumirse manejo de conversaciones muy largas ni idiomas distintos del inglés.
- Riesgo de alucinación del modelo base subyacente en peticiones fuera de su distribución; mitigado parcialmente por la validación determinista, pero sólo cuando la salida supera el filtro de operación.
- El repo declara un tamaño de 0.0 GB, lo que sugiere que el bundle no incluye pesos completos del modelo base y depende de su descarga desde `Qwen/Qwen2.5-1.5B-Instruct`; verificar el contenido exacto antes de desplegar.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución del modelo base y de `graph2ros`.
- El modelo no ha sido evaluado de manera independiente; el autor reporta 16/16 gates aprobados en verificación interna.

## Enlaces

- Hugging Face: https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio del proyecto (open-neural-bus): https://github.com/jrvrc/open-neural-bus
- Paquete graph2ros en PyPI: https://pypi.org/project/graph2ros/
- Colección ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo espacial en vivo: https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Demo split-screen (MP4): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct/blob/main/assets/onb_graph2ros_demo.mp4
- Thumbnail de demo: https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct/resolve/main/assets/onb_graph2ros_thumb.png
