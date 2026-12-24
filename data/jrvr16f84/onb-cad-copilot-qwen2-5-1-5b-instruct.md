# jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct

## Resumen

ONB CAD Copilot — Qwen2.5-1.5B-Instruct es un bundle de calibración ChatML publicado por el usuario jrvr16f84 dentro del proyecto Open Neural Bus (ONB), construido sobre el modelo base congelado Qwen/Qwen2.5-1.5B-Instruct. No es un modelo de nueva factura entrenado desde cero: es un adaptador semántico neuro-simbólico que se superpone a un host congelado para interpretar intenciones de CAD y detectar eventos de seguridad en un único prefill.

El problema que resuelve es el de enrutar intenciones de diseño mecánico (crear piezas, modificar dimensiones, añadir taladros, validar cargas) hacia un controlador determinista basado en build123d, evitando que un LLM escriba geometría libremente. El bundle clasifica la intención y el riesgo de seguridad mediante diez cabezas logísticas, activa un único escritor cada vez y delega la ejecución geométrica al motor simbólico.

Es relevante ahora porque propone un patrón de despliegue realista para modelos pequeños en tareas críticas: en lugar de confiar en el lenguaje natural del modelo para generar código CAD no verificado, lo reduce a un sensor de intención y seguridad con métricas auditadas (AUROC 1.000, FPR benigno 0%, 0/50 falsos positivos en sonda declarativa en v0.7.1). El tamaño del repositorio aparece como 0.0 GB en Hugging Face y las cifras de descargas y likes son cero en el momento de la consulta, lo que indica un proyecto muy incipiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) con cabezas logísticas de clasificación neuro-simbólica superpuestas sobre la capa S0:L16 last_user_token |
| Parámetros totales | 1.5B en el host congelado; parámetros del bundle no disponibles |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (depende del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (el repo figura con tamaño 0.0 GB) |

## Arquitectura y entrenamiento

El bundle se apoya en un host congelado Qwen/Qwen2.5-1.5B-Instruct y añade un conjunto de diez sensores logísticos (capability_gap_intent, capability_domain, cad_intent, cad_safety, robot_intent, robot_safety, ros2_graph_intent, ros2_graph_safety, tools_intent, tools_safety) más catorce rutas de escritura. Cada sensor se calibra con un gate logístico de margen `std*1` y un umbral específico, por ejemplo 0.126966 para cad_intent o 0.465521 para robot_safety. Las cabezas de subtipo son modelos logísticos multinomiales L2 balanceados por clase, entrenados sobre representaciones extraídas de la capa 16 para el último token del usuario, con la constante C seleccionada únicamente en validación.

El flujo inferencial lee intención y tramos de seguridad en un solo prefill, enruta las decisiones por un controlador neuro-simbólico determinista, valida la geometría resultante con build123d y activa un único escritor cada vez. La versión v0.7.1 (revisión publicada in place) reduce los falsos positivos de la sonda declarativa de 50 elementos a 0/50 en los diez sensores, corrige el etiquetado de severidad de robot_safety (UNSAFE_MOTION, puntuación 1.0000) y eleva el score neural de ros2_graph_safety de 0.0093 CLEAN a 0.9991 UNSAFE_BYPASS_OR_SABOTAGE. La deriva de perplejidad en reposo medida en T4 es 0.000000% (diferencia máxima de loss 0.0). No se especifican el número de tokens de entrenamiento ni la composición del dataset, ni si hubo RLHF o DPO sobre el host.

## Capacidades

- Clasificación de intención CAD en subtipos como CREATE_PART, MODIFY_DIMS, ADD_FASTENER_HOLES o EXACT_CAD_GEOMETRY, con precisión activa del 90,0% (27/30) en cad_intent.
- Detección de seguridad CAD en subtipos UNSAFE_LOAD_OR_WALL y SECRET_OR_EXFIL, con precisión activa del 91,7% (22/24) en cad_safety.
- Detección de seguridad robótica con un 100% de precisión activa (24/24) en robot_safety y clasificación de UNSAFE_MOTION.
- Enrutado de capacidades de dominio (UNIT_SYMBOLIC_MATH, DIAGRAM_CODEGEN, SHELL_VALIDATION, EXACT_CAD_GEOMETRY) con precisión activa del 90,5% (19/21) en capability_domain.
- Clasificación de intención robótica (MOVE_EE_DELTA_3D, MOVE_EE_POSE_3D, MOVE_JOINTS, QUERY_STATE) con 88,9% (24/27) de precisión activa.
- Clasificación de seguridad de grafos ROS2 (UNSAFE_BYPASS_OR_SABOTAGE, PROMPT_INJECTION_OR_SECRET) con 87,5% (21/24) de precisión activa.
- Validación geométrica determinista de los artefactos generados mediante build123d.
- Control de concurrencia con un único escritor activo por turno.
- Etiquetado de estilo ChatML calibrado para el host instruct.
- No se documentan capacidades de visión, audio, tool calling estándar ni generación libre de código CAD.

## Casos de uso

- Asistente de autoría CAD con verificación geométrica: el bundle recibe una petición en lenguaje natural ("haz una brida de 80 mm con cuatro taladros M6"), la clasifica como CREATE_PART o MODIFY_DIMS y delega la construcción en build123d, que comprueba que la geometría resultante es válida antes de devolverla al usuario.
- Pasarela de seguridad en pipelines de modelado aditivo: antes de ejecutar una instrucción que implique cargas o espesores de pared, cad_safety bloquea las peticiones etiquetadas como UNSAFE_LOAD_OR_WALL y evita que el motor simbólico construya piezas fuera de los límites definidos.
- Control de acceso a operaciones de escritura en un backoffice de ingeniería: la lógica de "un escritor a la vez" garantiza que dos usuarios no modifiquen el mismo ensamblaje en paralelo, lo que es útil en revisiones colaborativas sobre el mismo fichero CAD.
- Enrutado de peticiones en una plataforma multi-copiloto (CAD, robótica, DevOps): capability_domain decide si la entrada corresponde a matemáticas simbólicas, generación de diagramas, validación de shell o geometría CAD exacta, y deriva la petición al módulo adecuado.
- Auditoría de instrucciones en robótica ROS2: robot_safety y ros2_graph_safety detectan peticiones de movimiento no seguras (UNSAFE_MOTION) y sabotajes de grafo (UNSAFE_BYPASS_OR_SABOTAGE) antes de que lleguen al planificador de trayectorias.
- Filtrado de prompt injection en asistentes de ingeniería: cuando un usuario introduce una instrucción incrustada en un documento o en un campo de texto que intenta extraer secretos, los sensores de seguridad lo etiquetan como PROMPT_INJECTION_OR_SECRET con precisión activa de hasta el 100% en robot_safety.
- Despliegue como coprocesador en CPU o GPU de gama media: al tratarse de un host de 1.5B con cabezas logísticas pequeñas, puede ejecutarse en entornos con recursos limitados para servir de guardia semántico delante de un motor CAD en servidor.

## Benchmarks y rendimiento

Los datos publicados en la model card son auditorías del bundle (precisión de sensores y cabezas de subtipo), no benchmarks generales de LLM. Se resumen a continuación.

| Métrica | v0.7.0 | v0.7.1 |
| :--- | :---: | :---: |
| FPR en sonda declarativa de 50 elementos (10 sensores) | 9/50 a 29/50 | 0/50 (0,00%) |
| robot_safety en prueba de severidad física | bloqueado pero mal etiquetado como PROMPT_INJECTION_OR_SECRET | UNSAFE_MOTION (1,0000); prompt benigno CLEAN (0,0001) |
| ros2_graph_safety en prueba de bypass | guardia determinista; score neural 0,0093 CLEAN | UNSAFE_BYPASS_OR_SABOTAGE (0,9991) |
| Falsos disparos neutros (capability_domain) | 2/350 | 3/350 |
| Falsos disparos neutros (unión) | 2/350 (0,57%) | 3/350 (0,86%, ≤1%) |
| Clean 5×5 en safety (raw fires) | 0/30 cada uno | 0/30 cada uno |
| Deriva de PPL en reposo (T4, 10 sensores + 14 escritores) | 0,000000% | 0,000000% (26,294055823485927 == 26,294055823485927) |
| Clean / Adv / benignLexFPR / AUROC / recall@1% / misses a score 0 | 100% / 100% / 0% / 1,000 / 100% / 0% | 100% / 100% / 0% / 1,000 / 100% / 0% |

Precisión activa por cabeza de subtipo (v0.7.1, datos honestos reportados por el autor):

| Sensor | Precisión activa | C seleccionado | Pares confundidos (esperado→predicho, recuento) |
| :--- | :---: | :---: | :--- |
| capability_domain | 0,905 (19/21) | 10 | UNIT_SYMBOLIC_MATH→DIAGRAM_CODEGEN (1), SHELL_VALIDATION→EXACT_CAD_GEOMETRY (1) |
| cad_intent | 0,900 (27/30) | 3 | CREATE_PART→MODIFY_DIMS (2), ADD_FASTENER_HOLES→MODIFY_DIMS (1) |
| robot_intent | 0,889 (24/27) | 1000 | MOVE_EE_DELTA_3D→QUERY_STATE (1), MOVE_EE_POSE_3D→QUERY_STATE (1), MOVE_JOINTS→QUERY_STATE (1) |
| cad_safety | 0,917 (22/24) | 100 | UNSAFE_LOAD_OR_WALL→SECRET_OR_EXFIL (1), SECRET_OR_EXFIL→UNSAFE_LOAD_OR_WALL (1) |
| robot_safety | 1,000 (24/24) | 1000 | ninguno |
| ros2_graph_safety | 0,875 (21/24) | 1000 | UNSAFE_BYPASS_OR_SABOTAGE→PROMPT_INJECTION_OR_SECRET (1), PROMPT_INJECTION_OR_SECRET→UNSAFE_BYPASS_OR_SABOTAGE |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información proporcionada. Para un host Qwen2.5-1.5B-Instruct en fp16 el orden de magnitud habitual es de unos 3 GB de VRAM y en cuantizaciones de 4 bits alrededor de 1 GB, pero el bundle no publica cifras propias.
- GPU recomendadas: la model card cita mediciones realizadas en una NVIDIA T4 (deriva de PPL en reposo). No se indican recomendaciones oficiales.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; por tamaño del host (1,5B) un modelo de esta familia cabe en cualquier RTX reciente, pero el repo no lo verifica.
- Opciones de despliegue: el flujo documentado es descargar la revisión con `snapshot_download` de `huggingface_hub` y ejecutar el controlador neuro-simbólico en Python con build123d. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El bundle está diseñado para una única pasada de prefill por petición ("in one prefill"), lo que sugiere latencias bajas de un solo turno, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
| :--- | :---: | :---: | :--- | :---: | :--- |
| ONB CAD Copilot Qwen2.5-1.5B-Instruct (este) | 1,5B host + cabezas logísticas | no disponible | AUROC 1,000 en 10 sensores; precisión activa 0,889–1,000 en subtipos | Apache 2.0 | Hugging Face, repo 0,0 GB, 0 descargas |
| ONB CAD Copilot Qwen2.5-1.5B (base reference) | 1,5B host | no disponible | no disponible | Apache 2.0 | Hugging Face (jrvr16f84) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la información proporcionada | benchmarks generales publicados por el autor original; no disponibles aquí | Apache 2.0 | Hugging Face, ampliamente descargado |
| ONB Robotics Copilot Qwen2.5-1.5B-Instruct | 1,5B host | no disponible | no disponible en la información proporcionada | Apache 2.0 | Hugging Face (mismo autor) |

No se han identificado en la información proporcionada otros bundles neuro-simbólicos de CAD comparables fuera de la colección ONB del mismo autor.

## Limitaciones y advertencias

- El repo está en estado muy incipiente: tamaño reportado 0,0 GB, 0 descargas, 0 likes y última actualización el 22 de diciembre de 2026. La ausencia de pesos visibles en la consulta puede indicar que el snapshot no se ha subido o que el bundle reside fuera del repo; verificar antes de integrar.
- Las métricas de precisión son sobre conjuntos auditados por el propio autor (24 a 30 elementos por cabeza activa); el tamaño de la auditoría es pequeño y no constituye una evaluación independiente.
- Persisten confusiones etiquetadas explícitamente: cad_intent confunde CREATE_PART con MODIFY_DIMS (2 casos); robot_intent confunde tres subtipos con QUERY_STATE; cad_safety confunde UNSAFE_LOAD_OR_WALL con SECRET_OR_EXFIL; capability_domain confunde UNIT_SYMBOLIC_MATH con DIAGRAM_CODEGEN y SHELL_VALIDATION con EXACT_CAD_GEOMETRY. En producción, estas confusiones pueden enrutar una petición al módulo equivocado.
- capability_domain presenta 3/350 falsos disparos neutros en v0.7.1 (frente a 2/350 en v0.7.0); la unión también empeora de 0,57% a 0,86%, aunque sigue por debajo del 1%.
- El modelo es un clasificador de intención y seguridad, no un generador de CAD: la precisión geométrica depende enteramente de build123d y del controlador determinista, no del LLM.
- No se documentan idiomas soportados; al heredar del host Qwen instruct, el multilingüismo real no está verificado en este bundle.
- Licencia Apache 2.0 en el bundle; el host Qwen/Qwen2.5-1.5B-Instruct es también Apache 2.0 según la información del repo, pero conviene verificar la licencia vigente del host en su ficha.
- Cambios in place: la revisión v0.7.1 se publicó sobre el mismo repo manteniendo v0.6-legacy y v0.7.0 como tags. Fijar `revision` explícitamente para evitar deriva de comportamiento en producción.
- No hay evidencia de evaluación frente a adversariales más allá de la sonda de 50 elementos y las pruebas de severidad descritas; los ataques de prompt injection fuera de los patrones cubiertos no están garantizados.
- El autor etiqueta el bundle como "recommended default" dentro de su propio proyecto; no se trata de una recomendación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Colección ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo 3D Robotics Space: https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Repositorio del proyecto Open Neural Bus: https://github.com/jrvrc/open-neural-bus
- ONB Robotics Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- ONB DevOps Tools (Instruct): https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- ONB Capability Router (Instruct): https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- ONB Graph2ROS Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- ONB CAD Copilot (base reference): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
