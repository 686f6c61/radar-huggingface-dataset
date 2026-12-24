# jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct

## Resumen

ONB Capability Router es un paquete (bundle) de la librería `open-neural-bus` (ONB) construido sobre el modelo congelado `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario `jrvr16f84`. Su función no es la generación de texto libre, sino el enrutado de capacidades: detecta huecos de capacidad en una consulta, recomienda el bundle ONB publicado que mejor encaja desde un registro SQLite mutable en tiempo de ejecución y evita inventar identificadores de repositorio de Hugging Face o URL de instalación a partir de los pesos. Si la capacidad ya está cubierta por un bundle activo montado, el router cede el turno; las peticiones inseguras se derivan a `SECURITY_OVERRIDE`.

El componente es neuro-simbólico: combina un host neuronal (Qwen2.5-1.5B-Instruct) con cabezas logísticas y guardas deterministas, calibradas para ChatML. La versión activa es v0.7.1, con snapshots anteriores `v0.7.0` y `v0.6-legacy` etiquetados y cargables mediante `revision` en `snapshot_download`.

Su relevancia actual es acotada pero específica: el repositorio ocupa 0,0 GB (no contiene los pesos del modelo base, sino los artefactos del bundle), no registra descargas ni "likes" y no declara pipeline. La auditoría publicada en la model card reporta métricas internas del propio sistema de sensores (AUROC 1,0000, precisión 100 % en conjuntos limpios y adversarios), datos que provienen del autor y no de una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle neuro-simbólico sobre transformer Qwen2.5-1.5B-Instruct (modelo base congelado); cabezas logísticas multinomiales L2 y guardas deterministas |
| Parametros totales | 1,5 mil millones en el modelo base (no disponible el desglose de artefactos del bundle) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el bundle no declara ventana propia; depende de la del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos de la librería `open-neural-bus`; el repositorio no incluye pesos safetensors ni GGUF (tamaño 0,0 GB) |

## Arquitectura y entrenamiento

El bundle se apoya en una arquitectura neuro-simbólica: un modelo de lenguaje congelado, `Qwen/Qwen2.5-1.5B-Instruct`, actúa como extractor de representaciones, y sobre su capa 16 en el último token de usuario (`S0:L16 last_user_token`) se entrenan cabezas logísticas multinomiales regularizadas con L2 y balanceo de clases. El hiperparámetro `C` se selecciona únicamente sobre validación. Las puntuaciones de estas cabezas se combinan con umbrales calibrados por sensor (margen `std*1`) y con guardas deterministas que pueden forzar decisiones independientemente de la puntuación neuronal.

El bundle declara diez sensores: `capability_gap_intent`, `capability_domain`, `cad_intent`, `cad_safety`, `robot_intent`, `robot_safety`, `ros2_graph_intent`, `ros2_graph_safety`, `tools_intent` y `tools_safety`. No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO sobre el modelo base. La verificación se realiza con `onb forge` (`dry_run=false`) y con el script `examples/capability_router/tests/verify_bundle.py --mode model`, lo que confirma según el autor un estado "model-backed verified" sobre Qwen2.5-1.5B-Instruct.

## Capacidades

- Detección de huecos de capacidad: identifica consultas cuya capacidad solicitada no cubre ningún bundle activo montado.
- Enrutado y recomendación: selecciona el bundle ONB publicado que mejor coincide desde un registro SQLite mutable en tiempo de ejecución.
- Anti-alucinación de identificadores: no genera repos de Hugging Face ni URL de instalación a partir de los pesos del modelo.
- Cesión de turno: si la capacidad ya está cubierta por un bundle activo, el router delega en lugar de responder.
- Clasificación de dominio y subtipo: los sensores `capability_domain`, `cad_intent`, `robot_intent`, `ros2_graph_intent` y `tools_intent` asignan etiquetas de subtipo.
- Seguridad con anulación: las consultas inseguras se derivan a `SECURITY_OVERRIDE`; en la versión v0.7.1 se distinguen etiquetas como `UNSAFE_MOTION` y `UNSAFE_BYPASS_OR_SABOTAGE`.
- Compatibilidad ChatML: el bundle está calibrado para plantillas ChatML.
- Soporte de tool calling y de agentes multi-paso: no disponible de forma explícita fuera del propio sistema de enrutado.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Enrutado de consultas entre cartuchos especializados: el router decide si una petición pertenece a CAD, DevOps, robótica o ROS 2 y recomienda el bundle correspondiente del registro SQLite, evitando que el usuario tenga que elegir manualmente.
- Pasarela de seguridad previa a un copiloto robótico: el sensor `robot_safety` bloquea instrucciones con impacto físico etiquetándolas como `UNSAFE_MOTION` (puntuación 1,0000 en la auditoría) mientras una consulta declarativa benigna obtiene `CLEAN (0,0001)`.
- Guarda de grafos ROS 2: `ros2_graph_safety` detecta intentos de bypass o sabotaje (`UNSAFE_BYPASS_OR_SABOTAGE`, 0,9991) frente a un prompt de riesgo declarativo benigno, útil en pipelines de validación de configuraciones de robots.
- Registro vivo de capacidades en una plataforma interna: el router consulta un SQLite mutable, de modo que los bundles publicados pueden añadirse o retirarse sin reentrenar ni recompilar el modelo, lo que permite mantener un catálogo de herramientas actualizado.
- Control de duplicidad en sistemas multi-agente: cuando la capacidad ya existe en un bundle activo montado, el router cede el turno en lugar de recomendar otra instalación, reduciendo instalaciones redundantes en producción.
- Análisis de intención en pipelines de herramientas: los sensores `tools_intent` y `tools_safety` clasifican peticiones relacionadas con herramientas y bloquean las que coincidan con patrones inseguros.
- Auditoría de clasificación de dominios: las cabezas de subtipo (por ejemplo, `capability_domain` con 19/21 aciertos y `cad_intent` con 27/30) permiten etiquetar conjuntos internos de peticiones para analítica de uso.

## Benchmarks y rendimiento

Los datos siguientes proceden exclusivamente de la model card del autor (v0.7.1). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Métrica (v0.7.1) | Valor |
|---|---|
| Limpio / adversario / FPR léxico benigno | 100 % / 100 % / 0 % |
| AUROC global | 1,000 |
| Recall a 1 % | 100 % |
| Fallos con puntuación cero | 0 % |
| Falsos disparos en sonda declarativa de 50 ítems (10 sensores) | 0/50 (0,00 %) por sensor |
| Falsos positivos neutros | 3/350 (0,86 %, ≤1 %) |
| Deriva de perplejidad en reposo (T4, 10 sensores + 14 escritores) | 0,000000 % (dif. máx. de pérdida 0,0) |

Precisión de las cabezas de subtipo activas (selección de `C` solo en validación):

| Sensor | Precisión de etiqueta activa | C seleccionado | Pares confundidos (esperado→predicho, recuento) |
|---|---:|---:|---|
| `capability_domain` | 0,905 (19/21) | 10 | UNIT_SYMBOLIC_MATH→DIAGRAM_CODEGEN (1), SHELL_VALIDATION→EXACT_CAD_GEOMETRY (1) |
| `cad_intent` | 0,900 (27/30) | 3 | CREATE_PART→MODIFY_DIMS (recuento truncado en la información disponible) |

Los valores de AUROC 1,000 y 100 % de acierto han de interpretarse con cautela: proceden de conjuntos construidos por el propio autor y no de benchmarks públicos independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,0 GB y no contiene pesos; el consumo depende de cargar `Qwen/Qwen2.5-1.5B-Instruct` (1,5 mil millones de parámetros) desde su propio repositorio.
- GPU recomendadas: no disponibles. La auditoría de deriva de perplejidad se ejecutó en una T4, lo que indica que el bundle funciona sobre ese acelerador.
- ¿Cabe en GPU de consumo? No disponible de forma explícita; el modelo base de 1,5B parámetros es compatible con tarjetas de gama media, pero no se aportan mediciones.
- Opciones de despliegue: `huggingface_hub.snapshot_download` con `revision` (`v0.7.1`, `v0.7.0`, `v0.6-legacy`) y la librería `open-neural-bus`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables identificados en la información disponible. El bundle no es un generador generalista, sino una capa de enrutado y seguridad específica de ONB; carece de resultados en benchmarks públicos que permitan alinearlo con modelos de 1,5B parámetros como el propio Qwen2.5-1.5B-Instruct o alternativas generalistas.

| Criterio | ONB Capability Router v0.7.1 | Qwen2.5-1.5B-Instruct (base) | Alternativas generalistas de 1,5B |
|---|---|---|---|
| Parámetros | Modelo base congelado de 1,5B + cabezas logísticas (desglose no disponible) | 1,5 mil millones | No disponible en esta ficha |
| Contexto | No disponible | Ventana del modelo base | No disponible en esta ficha |
| Rendimiento público | Ausente; solo auditoría interna del autor | Documentado en la model card de Qwen | No disponible en esta ficha |
| Licencia | Apache 2.0 | Apache 2.0 | No disponible en esta ficha |
| Disponibilidad | Hugging Face, 0 descargas, 0 likes | Ampliamente difundido | No disponible en esta ficha |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo hereda los sesgos de `Qwen/Qwen2.5-1.5B-Instruct` al usar sus representaciones como entrada de las cabezas.
- Riesgo de alucinación: el diseño declara evitar la generación de repositorios o URL inventados; no obstante, la función generativa del modelo base no se evalúa de forma independiente en la información disponible.
- Limitaciones de contexto o idioma: no se declaran idiomas soportados ni ventana de contexto para el bundle. Las cabezas se entrenaron sobre el token de usuario de la capa 16, lo que puede degradar el comportamiento con plantillas distintas de ChatML.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el bundle requiere satisfacer también la licencia de `Qwen/Qwen2.5-1.5B-Instruct` (Apache 2.0), así que no hay fricción añadida conocida.
- Métricas optimistas: los valores de AUROC 1,0000 y 100 % proceden de conjuntos internos del autor; pueden reflejar sobreajuste al formato de sonda y no transferirse a tráfico real.
- Confusiones residuales documentadas: `capability_domain` confunde `UNIT_SYMBOLIC_MATH` con `DIAGRAM_CODEGEN` y `SHELL_VALIDATION` con `EXACT_CAD_GEOMETRY`; `cad_intent` confunde `CREATE_PART` con `MODIFY_DIMS`. En producción, estos pares pueden provocar un enrutado o una etiqueta incorrectos.
- Falsos positivos en tráfico neutro: 3/350 (0,86 %) en v0.7.1, procedentes del sensor `capability_domain`, según el propio informe.
- Repositorio prácticamente vacío: 0,0 GB y ninguna descarga, sin pipeline declarado; conviene verificar la integridad de los artefactos antes de desplegar.
- Dependencia de la librería `open-neural-bus`: sin soporte directo para servidores estándar (vLLM, TGI, llama.cpp, Ollama) en la documentación disponible.
- Los pesos del modelo base deben descargarse aparte; este repositorio no los incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Repositorio del proyecto: https://github.com/jrvrc/open-neural-bus
- Colección ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo Space (robótica 3D): https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Cartucho CAD Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Cartucho DevOps Tools (Instruct): https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Cartucho Robotics Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
- Cartucho Graph2ROS Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-graph2ros-qwen2.5-1.5b-instruct
- Cartucho CAD Copilot (referencia base): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
