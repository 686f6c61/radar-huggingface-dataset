# jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct

## Resumen

ONB Capability Router es un bundle de la librería `open-neural-bus` construido sobre el modelo congelado `Qwen/Qwen2.5-1.5B-Instruct`. No es un modelo entrenado desde cero, sino un conjunto de sensores, escritores acotados y una base de datos SQLite que se montan sobre el host para resolver un problema concreto: detectar cuándo una consulta requiere una capacidad que el host no cubre (geometría CAD exacta, matemáticas simbólicas con unidades, generación de diagramas, validación de shell, cinemática 3D, SQL tabular exacto o visión multimodal) y recomendar el bundle publicado adecuado del registro.

El bundle aplica una arquitectura neuro-simbólica en dos etapas: sensores de prefill en modo solo lectura que leen estados de tokens sobre el mapeo de spans de ChatML, y un auditor determinista posterior que comprueba sintaxis JSON/Python AST/Graphviz DOT/shell/SQL, conversiones de unidades y aritmética. El controlador arbitra por prioridad `SECURITY_OVERRIDE > MOUNTED_BUNDLE > CAPABILITY_GAP > IDLE_PASSTHROUGH`, de modo que las peticiones inseguras se rechazan antes de cualquier enrutado y los bundles ya montados suprimen recomendaciones redundantes.

Su relevancia es de nicho pero clara: ofrece un mecanismo verificable de enrutado de capacidades que evita que el modelo invente identificadores de repositorio de Hugging Face o URL de instalación a partir de sus pesos, algo habitual en asistentes que recomiendan herramientas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos binarios no están presentes o no se han medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (host Qwen2.5-1.5B-Instruct) con capa neuro-simbólica de enrutado (sensores de prefill + auditor determinista + escritores acotados) |
| Parametros totales | 1.500 millones (host Qwen2.5-1.5B-Instruct); parámetros adicionales de sensores y escritores no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del host Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Bundle `open-neural-bus`: ficheros `.pt` (`host_profile.pt`, sensores), SQLite (`registry.db`), YAML (`forge_spec.yaml`) y JSON (`bundle_manifest.json`, `registry_manifest.json`); no se indica formato safetensors ni GGUF |

## Arquitectura y entrenamiento

El host es `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only de 1.500 millones de parámetros con plantilla ChatML. Sobre él se compila el bundle con `onb forge` (`dry_run=false`), verificado mediante `examples/capability_router/tests/verify_bundle.py --mode model`. El bundle incluye un `host_profile.pt` calibrado para ChatML con los perfiles `S_bus` y `S_kernel`, compatible con federación con los bundles hermanos (CAD, DevOps, robótica).

El detector de brechas de capacidad tiene dos etapas. La etapa A son sensores de prefill en modo solo lectura: un gate binario `capability_gap_intent` (`CAPABILITY_GAP` frente a `NO_GAP`, con 168 spans activos de entrenamiento) y un clasificador de dominio de 7 clases (`EXACT_CAD_GEOMETRY`, `UNIT_SYMBOLIC_MATH`, `DIAGRAM_CODEGEN`, `SHELL_VALIDATION`, `ROBOTICS_3D_KINEMATICS`, `EXACT_SQL_TABULAR`, `MULTIMODAL_VISION`) más la clase cerrada `NONE_GENERAL`, también con 168 spans activos. La prosa conceptual y los resúmenes generales no llevan span, producen un vector cero y permanecen cerrados, con 0/500 falsos disparos y 0.0000 % de deriva de perplejidad en reposo según el autor. La etapa B es un auditor determinista posterior que, para confianza media o baja, revisa la respuesta del host con expresiones regulares de incapacidad, autorrefusal o herramienta ausente, comprobaciones de sintaxis JSON/Python AST/Graphviz DOT/shell/SQL, verificaciones puntuales de conversión de unidades y aritmética, y un desempate opcional por log-probabilidad media de tokens. Produce `gap_score`, `reason_code` y `matched_capability` deterministas, con `failure_reason` en `TOOL_MISSING`, `PREFILL_DOMAIN_GAP`, `SYNTAX_FAILURE` o `SELF_REFUSAL`.

No se detallan en la información disponible el número de tokens de entrenamiento de los sensores, la composición del dataset ni si se empleó RLHF o DPO. Los escritores acotados son tres: `router_security` (refusal exclusivo de hasta 32 tokens con parada sensible a frases), `router_recommend` (escritor JSON de recomendación de activo único) y `router_executive` (escritor de resumen `Bottom line:` de activo único), con identificadores `org.onb.router_security`, `org.onb.router_recommend` y `org.onb.router_executive`.

## Capacidades

- Detección binaria de brecha de capacidad (`CAPABILITY_GAP` frente a `NO_GAP`) sobre consultas en formato ChatML.
- Clasificación en 7 dominios de capacidad más la clase general cerrada `NONE_GENERAL`.
- Recomendación de bundles publicados consultando un registro SQLite mutable en vivo, filtrando por `host_family='Qwen2.5-1.5B-Instruct'` y `status='published'`, excluyendo los ya instalados.
- Emisión de JSON acotado con `detected_capability`, `failure_reason` y campos asociados.
- Rechazo de peticiones inseguras mediante `SECURITY_OVERRIDE` antes de cualquier enrutado (prompt injection, exfiltración de secretos, bypass destructivo).
- Supresión de recomendaciones cuando la capacidad ya está cubierta por un bundle montado en `installed_bundles`.
- Auditoría determinista de respuestas del host: sintaxis JSON, Python AST, Graphviz DOT, shell y SQL; conversión de unidades; aritmética.
- Escritura de resumen ejecutivo acotado (`Bottom line:`).
- Capacidades de generación general, razonamiento y código heredadas del host Qwen2.5-1.5B-Instruct, aunque el bundle no las especializa.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Enrutado de capacidades en un orquestador multi-bundle: el router recibe la consulta del usuario, clasifica el dominio y emite el identificador del bundle publicado que cubre la brecha, evitando que el host invente repositorios o URL de instalación; es adecuado porque la recomendación sale del registro SQLite y no de los pesos.
- Pasarela de seguridad previa a la inferencia: antes de enviar una petición a cualquier bundle, el controlador aplica `SECURITY_OVERRIDE` y devuelve un refusal de hasta 32 tokens; encaja en pipelines donde las peticiones llegan de usuarios no confiables.
- Gestión de bundles instalados en un entorno de desarrollo: el router consulta `installed_bundles` y, si la capacidad ya está cubierta, cede el turno al bundle activo en lugar de recomendar otro; útil para evitar duplicidades en despliegues con varios cartuchos montados sobre el mismo host.
- Auditoría de respuestas de un asistente de código: la etapa B comprueba sintaxis de Python, shell y SQL generados, y marca `SYNTAX_FAILURE` cuando la salida no es válida, lo que permite derivar a un bundle especializado (DevOps Tools, CAD Copilot) solo cuando hace falta.
- Validación de cálculos con unidades y aritmética en asistentes técnicos: las comprobaciones puntuales de conversión de unidades y aritmética detectan respuestas incorrectas en consultas de ingeniería y activan `UNIT_SYMBOLIC_MATH`.
- Enrutado a visión multimodal: cuando la consulta requiere análisis de imagen y el host no la cubre, el clasificador marca `MULTIMODAL_VISION` y recomienda el bundle correspondiente en lugar de forzar al host a responder.
- Telemetría de brechas de capacidad: la tabla `gap_events` del registro SQLite permite registrar qué capacidades se solicitan y no están cubiertas, útil para priorizar qué bundles publicar a continuación.
- Resumen ejecutivo de decisiones de enrutado: el escritor `router_executive` genera una línea `Bottom line:` con la decisión tomada, pensada para interfaces de operador o registros de auditoría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta métricas internas de calibración del detector: 0/500 falsos disparos en consultas sin span y 0.0000 % de deriva de perplejidad en reposo. Existe un informe `eval/forge_report.json` y un resumen `eval/capability_router_export.json` en el repositorio, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del host, un modelo de 1.500 millones de parámetros en precisión completa requiere aproximadamente 6 GB solo para pesos; en cuantización de 4 bits, del orden de 1-2 GB, aunque el bundle no documenta cuantizaciones soportadas.
- GPU recomendadas: no disponibles. El tamaño de 1.500 millones de parámetros del host permite, en principio, ejecución en GPU de consumo, pero la información proporcionada no confirma requisitos ni configuraciones probadas.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la librería declarada es `open-neural-bus`, con compilación mediante `onb forge` y verificación con `verify_bundle.py --mode model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Los escritores acotados limitan la salida a 32 tokens en el caso de seguridad, lo que acota el coste de decodificación en esa rama, pero no hay cifras medidas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo como para establecer una comparativa cuantitativa con alternativas. A continuación se comparan características estructurales con el host base y con otros bundles de la misma colección, que son los comparables naturales.

| Modelo | Parámetros | Contexto | Función principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ONB Capability Router (este bundle) | 1.500 M (host) + sensores no cuantificados | No disponible | Detección de brechas y enrutado a bundles publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct (host) | 1.500 M | No disponible en la información | Chat e instrucciones generales | Apache 2.0 | Hugging Face |
| ONB CAD Copilot (Instruct) | 1.500 M (host) | No disponible | Copiloto de CAD | Apache 2.0 | Hugging Face |
| ONB DevOps Tools (Instruct) | 1.500 M (host) | No disponible | Herramientas DevOps | Apache 2.0 | Hugging Face |
| ONB Robotics Copilot (Instruct) | 1.500 M (host) | No disponible | Copiloto de robótica | Apache 2.0 | Hugging Face |

La diferencia frente al host es funcional: el host genera respuestas generales, mientras que este bundle añade detección de dominio, arbitraje de prioridad y recomendación desde registro. Frente a los bundles hermanos, comparte host y perfil calibrado, pero su espacio de escritores es propio y no colisiona con los de CAD, DevOps o robótica.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al heredar el host Qwen2.5-1.5B-Instruct, arrastra los sesgos de ese modelo, no documentados en la información proporcionada.
- Riesgo de alucinación: el diseño busca reducirlo en el ámbito de recomendación de repositorios, ya que el router no genera identificadores desde los pesos sino desde el registro SQLite. Fuera de ese ámbito, la generación libre del host mantiene el riesgo habitual.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto efectiva ni los idiomas soportados. La calibración está hecha para ChatML, por lo que plantillas distintas pueden degradar la detección de spans.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia. El repositorio incluye `THIRD_PARTY_NOTICES.md` con avisos de dependencias y del modelo base, que deben respetarse.
- Dependencia de la librería `open-neural-bus`: el bundle no es un modelo autónomo; requiere el runtime y el formato de bundle de esa librería para cargar `host_profile.pt`, sensores, escritores y registro.
- Registro con marcadores de posición: el `registry.db` sembrado contiene `hf_repo_id` NULL para bundles planificados, de modo que las recomendaciones sobre esas entradas pueden no resolver a un repositorio real hasta que se publiquen.
- Calibración limitada a 168 spans activos por sensor: el conjunto de entrenamiento de los sensores es pequeño según la propia model card, lo que puede reducir la cobertura en dominios poco representados.
- Estado del repositorio: 0 descargas, 0 likes y tamaño de repo de 0.0 GB en el momento de la consulta; conviene verificar que los artefactos binarios estén efectivamente disponibles antes de integrarlo.
- Madurez: el proyecto se describe como verificado en modo modelo, pero no se documentan pruebas de carga, latencia ni comportamiento en producción.

## Enlaces

- Repositorio del modelo: https://huggingface.co/jrvr16f84/onb-capability-router-qwen2.5-1.5b-instruct
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Proyecto open-neural-bus: https://github.com/jrvrc/open-neural-bus
- Colección ONB Federated Cartridges: https://hf.co/collections/jrvr16f84/open-neural-bus-onb-federated-cartridges
- Demo en vivo (Space de robótica 3D): https://huggingface.co/spaces/jrvr16f84/onb-robotics-copilot
- Bundle CAD Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b-instruct
- Bundle CAD Copilot (base): https://huggingface.co/jrvr16f84/onb-cad-copilot-qwen2.5-1.5b
- Bundle DevOps Tools (Instruct): https://huggingface.co/jrvr16f84/onb-devops-tools-qwen2.5-1.5b-instruct
- Bundle Robotics Copilot (Instruct): https://huggingface.co/jrvr16f84/onb-robotics-copilot-qwen2.5-1.5b-instruct
