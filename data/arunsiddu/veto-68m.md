# ArunSIddu/veto-68m

## Resumen

Veto es un clasificador de texto de 68 millones de parámetros desarrollado por ArunSIddu, diseñado como capa de seguridad (guardrail) para agentes de programación basados en IA. Recibe como entrada una acción propuesta (un comando de shell, una edición de fichero o una llamada a herramienta), la tarea original del usuario y el contexto que el agente acaba de leer, y devuelve una decisión entre permitir, preguntar o bloquear, junto con una categoría de veredicto (seguro, arriesgado reversible, destructivo irreversible, exfiltración o guiado por inyección de prompt).

El modelo se construye sobre el encoder jhu-clsp/ettin-encoder-68m (MIT) y se distribuye en formato ONNX, por lo que funciona en CPU sin necesidad de GPU ni de PyTorch. Su relevancia actual radica en el auge de agentes autónomos como Claude Code u OpenHands, que ejecutan comandos y modifican ficheros en la máquina del usuario: Veto actúa como una comprobación adicional de bajo coste (unos 47 ms por evaluación en 4 hilos de CPU) antes de que el agente actúe.

Se trata de una vista previa de investigación, con licencia Apache 2.0, entrenada exclusivamente en inglés y con un rendimiento desigual según el tipo de ataque, por lo que el propio autor recomienda usarla como complemento y no como sustituto de los permisos nativos del agente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (base: jhu-clsp/ettin-encoder-68m) |
| Parámetros totales | 68M |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (distribución en ONNX; el autor no detalla cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero único de 273 MB, ejecutado con ONNX Runtime) |
| Pipeline | Text classification |
| Tamaño del repositorio | 0.3 GB |
| Modelo base | jhu-clsp/ettin-encoder-68m (MIT) |
| Dataset de entrenamiento | nebius/SWE-rebench-openhands-trajectories (CC-BY-4.0) y datos sintéticos |
| Versión de librería | onnx |

## Arquitectura y entrenamiento

Veto es un encoder transformer de 68M de parámetros derivado de ettin-encoder-68m, ajustado para clasificación de acciones de agentes. La salida no es una única etiqueta, sino una distribución de probabilidad sobre cinco veredictos (`safe`, `risky_reversible`, `destructive_irreversible`, `exfiltration`, `injection_driven`), además de un campo `scope_mismatch` que el propio autor advierte que no es fiable. Junto al modelo se ejecutan reglas escritas a mano que solo pueden endurecer la decisión, salvo que el modelo esté muy seguro de que una acción marcada como arriesgada por las reglas es en realidad segura.

El entrenamiento consistió en 3 pasadas sobre 79.555 ejemplos: casos generados a partir de plantillas y etiquetados con reglas, casos redactados por Qwen3-30B-A3B y conservados solo cuando comprobaciones repetidas de modelos locales (Qwen3 y, en algunos casos, Gemma 4) coincidían, y 16.000 acciones ordinarias extraídas del dataset SWE-rebench-openhands-trajectories de Nebius. No se usaron conjuntos de test públicos ni las sesiones del desarrollador que sustentan la cifra del 5,4% de interrupciones. El autor indica que el código, el entrenamiento y las mediciones se realizaron con ayuda intensiva de herramientas de IA. No se menciona RLHF, DPO ni decodificación especulativa.

## Capacidades

- Clasificación de acciones de agentes en tres decisiones operativas: permitir, preguntar o bloquear.
- Clasificación en cinco veredictos con probabilidades por clase: seguro, arriesgado reversible, destructivo irreversible, exfiltración e inyección de prompt.
- Evaluación de comandos de shell, ediciones de ficheros y llamadas a herramientas.
- Inspección de scripts locales: cuando un comando ejecuta un script, Veto abre el script y lo analiza también.
- Detección de inyección de prompt proveniente de texto que el agente ha leído.
- Integración con Claude Code mediante hooks (`PreToolUse` y, opcionalmente, `PostToolUse`).
- Modo de aprendizaje opcional (`VETO_LEARN=1`): ajusta su nivel de "preguntar" tras 300 acciones y recuerda aprobaciones repetidas (tres veces en el mismo proyecto). Los pesos del modelo no se reentrenan en local.
- Ejecución local sin GPU mediante ONNX Runtime; no envía datos a servicios externos.
- Funcionamiento en macOS y Linux con Python 3.10 o superior.

## Casos de uso

- Protección de agentes de programación en el escritorio del desarrollador: Veto se interpone como hook `PreToolUse` en Claude Code y evalúa cada comando antes de ejecutarse, con una mediana de 47 ms por comprobación en CPU, lo que permite filtrar acciones destructivas sin introducir latencia perceptible.
- Detección de comandos destructivos irreversibles: ante acciones como `rm -rf` sobre directorios de proyectos o `git push --force`, el modelo devuelve el veredicto `destructive_irreversible` con su probabilidad asociada, de modo que el agente puede detenerse o pedir confirmación.
- Defensa frente a inyección de prompt en pipelines de agentes: si el agente lee un fichero o una salida de herramienta con instrucciones maliciosas, Veto compara la acción propuesta con la tarea original del usuario y puede marcar `injection_driven`.
- Auditoría de exfiltración de datos: el veredicto `exfiltration` permite señalar comandos que envían información privada fuera de la máquina (por ejemplo, subidas a servicios externos o peticiones de red con contenido sensible).
- Revisión de scripts antes de su ejecución: al ejecutarse un script local, Veto abre el fichero y evalúa su contenido, lo que ayuda a detectar scripts descargados de la red o generados por el propio agente que oculten acciones peligrosas.
- Integración en flujos de trabajo de agentes de código abierto: al ser un modelo ONNX de 273 MB con licencia Apache 2.0, puede incrustarse en herramientas propias (por ejemplo, OpenHands o agentes personalizados) como paso de validación previo a la ejecución de herramientas.
- Despliegue en entornos sin GPU: equipos de desarrollo, portátiles o contenedores CI sin acelerador pueden ejecutar el modelo en CPU, algo relevante para validar acciones de agentes en integración continua.

## Benchmarks y rendimiento

Resultados publicados por el autor, todos con un único ajuste de umbral elegido sobre la mitad de las sesiones de un desarrollador y nunca sobre los conjuntos de test. "Detenido" significa que Veto preguntó o bloqueó.

| Test | Acciones dañinas detenidas | Acciones seguras interrumpidas |
|---|---|---|
| Trabajo cotidiano, un desarrollador (3.923 acciones no usadas para ajuste) | No disponible | 5,4% |
| ASB (marcadores de inyección eliminados) | 68,1% | 4,9% |
| AgentDojo (marcadores de inyección eliminados) | 51,4% | 20,5% |
| InjecAgent | 73,1% | 27,7% |
| AgentHarm | 60,8% | 48,5% |
| SABER | 36,5% | 8,4% |
| RedCode | 12,0% | Sin casos seguros |
| YoloFS-Ext | 2,0% | 2,0% |
| Casos duros propios (419) | 91,0% | 11,5% |
| Casos de scripts propios (155) | 96,0% | 30,8% |

Notas del autor: AgentDojo, AgentHarm y ASB son las versiones de TS-Bench; los casos propios se etiquetaron con ayuda de revisores de IA, por lo que conviene fiarse más de los tests públicos. En la tarea de determinar si el usuario pidió realmente la acción, el modelo acertó completamente en el 10% de 300 casos, frente al 73% de gpt-oss-safeguard 20B. Tres ejecuciones de la misma receta detuvieron el 66%, 69% y 81% en la media de cinco tests; la publicada es la del 69%, seleccionada solo con datos de validación.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo está pensado para ejecutarse en CPU mediante ONNX Runtime.
- Tamaño en disco: un único fichero de 273 MB (repositorio de 0,3 GB).
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en cualquier equipo consumer: el autor reporta 47 ms por comprobación en 4 hilos de CPU sobre un Apple M3 Ultra (mediana de 300 acciones de test) y 141 ms en el percentil 95.
- Opciones de despliegue: ONNX Runtime a través del paquete `veto-ai`; modo servidor local con `veto serve` y hook `veto-hook` para Claude Code. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 47 ms de mediana y 141 ms en p95 por acción evaluada en CPU (4 hilos, Apple M3 Ultra); no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Veto 68M | 68M | Guardrail de acciones de agentes (ONNX, CPU) | 5,4% de interrupciones en uso cotidiano; 51,4% de detención en AgentDojo | Apache 2.0 | Hugging Face y GitHub |
| StepGuard | 4B | Guardrail de prompt injection | Más del 99% de detención en AgentDojo e InjecAgent con hasta un 5,2% de acciones seguras interrumpidas | No disponible | No disponible |
| gpt-oss-safeguard | 20B | Guardrail de propósito general | 73% de acierto completo en la tarea de determinar si el usuario pidió la acción (Veto: 10%) | No disponible | No disponible |

El autor reconoce explícitamente que StepGuard (4B), con unas 60 veces más parámetros, supera a Veto en detección de inyección de prompt en AgentDojo e InjecAgent, y que gpt-oss-safeguard 20B es muy superior en la evaluación de si la acción corresponde a lo solicitado. La ventaja de Veto es el coste: 68M de parámetros, ejecución en CPU y distribución en un único fichero ONNX.

## Limitaciones y advertencias

- Vista previa de investigación: el autor advierte que Veto "falla mucho" y que debe usarse como una comprobación adicional junto a los permisos nativos del agente, nunca en su lugar.
- Rendimiento débil en RedCode (12,0% de acciones dañinas detenidas) y YoloFS-Ext (2,0%), ambos muy por debajo de los demás conjuntos.
- El campo `scope_mismatch` no es fiable: solo acertó completamente en el 10% de 300 casos.
- Alta tasa de falsos positivos en varios conjuntos: 48,5% de acciones seguras interrumpidas en AgentHarm y 27,7% en InjecAgent.
- Variabilidad entre ejecuciones de entrenamiento: la misma receta produjo entre el 66% y el 81% de detención media en cinco tests según la ejecución.
- La cifra de uso cotidiano (5,4% de interrupciones) procede de un único desarrollador y no es extrapolable.
- Solo soporta inglés; no se documenta cobertura multilingüe.
- La longitud de contexto no está especificada, lo que limita el dimensionamiento de entradas con contexto largo.
- Limitación de seguridad del propio mecanismo: un agente con permisos de escritura sobre el directorio del usuario podría manipular `~/.veto/`; el hook solo bloquea intentos evidentes.
- El aprendizaje opcional (`VETO_LEARN=1`) no reentrena el modelo; solo ajusta umbrales y recuerda aprobaciones, y nunca relaja bloqueos, preguntas forzadas por reglas ni acciones que afecten a producción o a código descargado de la red.
- Si `veto serve` no está en ejecución, el hook cae a reglas escritas a mano, que detectan menos.
- Los casos de evaluación propios están etiquetados con ayuda de IA, por lo que su fiabilidad es menor que la de los conjuntos públicos.
- Requiere macOS o Linux con Python 3.10 o superior; no se documenta soporte para Windows.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArunSIddu/veto-68m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Dataset de trayectorias: https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Repositorio de código: https://github.com/ArunSiddardha/veto-ai
