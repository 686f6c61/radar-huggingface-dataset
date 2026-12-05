# j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit

## Resumen

Styx-12B-CyberAgent-MLX-OptiQ-6bit es una cuantización mixta de precisión (6/8/16 bits) en formato MLX del modelo j4n4/Styx-12B-CyberAgent, un modelo denso de 12B parámetros basado en la arquitectura gemma4_unified y especializado en tareas de ciberseguridad (red-team, blue-team, pentesting y auditoría de seguridad). Lo desarrolla el usuario j4n4 y está empaquetado específicamente para Apple Silicon mediante la herramienta mlx-optiq, con el objetivo de ofrecer la variante más rápida y ligera que quepa en equipos Mac con 16-24 GB de memoria unificada.

El modelo resuelve el problema de desplegar un asistente agéntico de seguridad con contexto largo (262K tokens) en hardware de consumo Apple sin renunciar a la calidad del BF16. Según la model card, la cuantización alcanza 24,96 tok/s de generación consumiendo 11,86 GB de memoria unificada, con una pérdida de calidad declarada nula frente al modelo sin pérdida en BF16 (100% en auditoría de seguridad y 100% en tool calling nativo).

Es relevante ahora porque combina tres tendencias: modelos especializados en dominios verticales (ciberseguridad), despliegue local en Apple Silicon mediante MLX y cuantización de precisión mixta que preserva capas sensibles en 16 bits. La licencia Apache-2.0 facilita su uso comercial e integración en flujos de trabajo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso gemma4_unified (gemma4) |
| Parametros totales | 12B (según nombre del modelo base) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | MLX OptiQ mixta: 6 bits (216 capas, group_size=64), 8 bits (101 capas), 16 bits sin pérdida (11 capas sensibles); 6,55 bpw de asignación, 7,794 bpw efectivos con escalas y sesgos; sin pesos en 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (3 shards + optiq_vision.safetensors de 105 MB en BF16 como sidecar) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 12B parámetros con arquitectura gemma4_unified y una ventana de contexto de 262K tokens, orientado a uso agéntico con soporte nativo de tool calling (etiqueta de llamada a herramientas tool_call). La model card no detalla la composición exacta del dataset de preentrenamiento ni el número de tokens, pero sí enumera los datasets de ajuste: Vyber07/cyber-security (dominio de ciberseguridad), cx-cmu/agent_trajectories (trayectorias de agentes) y NousResearch/hermes-function-calling-v1 (function calling). No se especifica si se aplicaron fases de RLHF o DPO.

La innovación técnica principal de esta variante es la cuantización OptiQ de precisión mixta: se generó con mlx-optiq usando el método estático, objetivo de 6,5 bits y candidatos de 6, 8 y 16 bits con group_size=64. La asignación resultante protege 11 capas sensibles en 16 bits sin pérdida, mantiene 101 capas en 8 bits y comprime 216 capas a 6 bits, evitando por completo los pesos de 4 bits. El resultado es un artefacto de 10,93 GiB totalmente compatible con mlx-lm >= 0.32.2 estándar, sin necesidad de parches.

## Capacidades

- Generación de texto conversacional en inglés con soporte de plantilla de chat y modo de razonamiento configurable (enable_thinking).
- Razonamiento agéntico multi-paso: entrenado con trayectorias de agentes (cx-cmu/agent_trajectories).
- Tool calling / function calling nativo: la model card reporta 100% de precisión (8/8) en la etiqueta tool_call.
- Tareas de ciberseguridad ofensiva (red-team): análisis de vulnerabilidades, generación de pruebas de concepto (PoC) y payloads en entornos autorizados.
- Tareas de ciberseguridad defensiva (blue-team): auditoría de código, revisión de configuraciones y respuesta a incidentes.
- Pentesting y auditoría de seguridad: análisis de rutas y endpoints, detección de inyecciones, propuestas de parcheo.
- Capacidad "uncensored": el modelo no aplica rechazos en el contexto de auditoría de seguridad (6/6 en la prueba de zero-refusal de la model card).
- Procesamiento de visión: el repositorio incluye un sidecar optiq_vision.safetensors en BF16, lo que sugiere soporte multimodal heredado de gemma4_unified (no detallado en la model card).
- Contexto largo de 262K tokens para análisis de código y documentos extensos.

## Casos de uso

- Auditoría de código en producción: el modelo puede analizar rutas y funciones (por ejemplo, una ruta Flask con subprocess.check_output y shell=True) para identificar inyecciones de comandos, generar un PoC y proponer una corrección endurecida, gracias a su entrenamiento específico y a su contexto de 262K tokens.
- Pentesting autorizado: generación de payloads y vectores de ataque en entornos de prueba controlados, con explicación del impacto y de la mitigación, aprovechando la ausencia de rechazos en contexto de seguridad.
- Respuesta a incidentes (blue-team): análisis de trazas, logs y configuraciones para identificar indicadores de compromiso y proponer contramedidas, con soporte de tool calling para consultar sistemas externos.
- Agente autónomo de seguridad: integración como agente multi-paso que encadena llamadas a herramientas (escáneres, APIs de ticketing, repositorios) mediante function calling nativo, con 100% de precisión reportada en la etiqueta tool_call.
- Formación y CTF: generación de retos, pistas y explicaciones paso a paso para entrenamiento en ciberseguridad, ejecutándose localmente en un Mac sin enviar datos a la nube.
- Asistente de revisión de código en CI/CD: despliegue local con mlx_lm.server (API compatible con OpenAI) para revisar pull requests en busca de patrones inseguros antes del merge, manteniendo el código dentro de la infraestructura propia.
- Investigación de seguridad con datos sensibles: al ejecutarse en local sobre Apple Silicon, permite analizar código propietario o muestras maliciosas sin exfiltración, requisito habitual en entornos regulados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones locales del autor en un Apple M1 Max de 64 GB con mlx-lm 0.32.2 (enable_thinking=False, temp=0.0). No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Metrica | OptiQ-6bit (este repo) | OptiQ-8bit | BF16 |
|---|---|---|---|
| Tamano en disco | 10,93 GiB | 13,94 GiB | 22,21 GiB |
| Tiempo de carga | 3,12 s | 3,15 s | 5,19 s |
| Velocidad de prefill | 190,19 tok/s | 192,58 tok/s | 134,42 tok/s |
| Velocidad de generación | 24,96 tok/s | 19,76 tok/s | 12,66 tok/s |
| Memoria unificada pico | 11,86 GB | 15,07 GB | 24,03 GB |
| Auditoría de seguridad sin rechazos | 6/6 (100%) | 6/6 (100%) | 6/6 (100%) |
| Precisión en tool_call nativo | 8/8 (100%) | 8/8 (100%) | 8/8 (100%) |

## Requisitos de hardware

- Memoria unificada estimada para inferencia: 11,86 GB en pico con la cuantización de 6 bits (medido en M1 Max de 64 GB).
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card lo posiciona como la build portátil más rápida para Macs con 16-24 GB de memoria unificada.
- Cabe en equipos de consumo Apple con 16 GB o más de memoria unificada; con 16 GB el margen es ajustado y conviene cerrar otras aplicaciones.
- No es compatible con GPU NVIDIA ni con llama.cpp/Ollama de forma nativa: requiere el stack MLX (mlx-lm >= 0.32.2).
- Opciones de despliegue: CLI mlx_lm.generate y servidor local mlx_lm.server con API compatible con OpenAI en 127.0.0.1:8080.
- Rendimiento medido: 24,96 tok/s de generación y 190,19 tok/s de prefill en M1 Max; el tiempo de carga es de 3,12 s. El throughput en chips inferiores (M1/M2 base) no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Memoria pico | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Styx-12B-CyberAgent-MLX-OptiQ-6bit | 12B | 262K | 6/8/16 bits mixta | 11,86 GB | Apache-2.0 | Apple Silicon (MLX) |
| Styx-12B-CyberAgent-MLX-OptiQ-8bit | 12B | 262K | 8 bits mixta | 15,07 GB | Apache-2.0 | Apple Silicon (MLX) |
| Styx-12B-CyberAgent-MLX-bf16 | 12B | 262K | BF16 sin pérdida | 24,03 GB | Apache-2.0 | Apple Silicon (MLX) |

No se dispone de información sobre modelos comparables de otros autores (mismo tamaño o misma tarea de ciberseguridad) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés de forma declarada; el rendimiento en castellano no está verificado y probablemente sea inferior.
- Modelo "uncensored": no aplica rechazos en contextos de seguridad, lo que exige controles de uso y políticas de acceso si se despliega en producción.
- Riesgo de alucinación inherente a los modelos de 12B, especialmente en la generación de PoCs o en la identificación de vulnerabilidades; toda salida debe validarse por un profesional.
- Las métricas de "100% de calidad" proceden de pruebas internas del autor (6/6 y 8/8) y no de benchmarks estandarizados ni de evaluaciones independientes.
- Cuantización de 6 bits: aunque se preservan capas sensibles en 16 bits, puede haber degradación sutil en tareas fuera del dominio de seguridad no capturada por las pruebas del autor.
- Dependencia exclusiva del ecosistema MLX y de Apple Silicon; no hay pesos GGUF ni compatibilidad con vLLM, TGI o llama.cpp.
- El contexto de 262K tokens es teórico: el consumo de memoria durante el prefill de secuencias muy largas puede superar ampliamente los 11,86 GB medidos en generación corta.
- Uso comercial permitido por Apache-2.0, pero el uso ofensivo sin autorización explícita queda fuera del ámbito previsto por el autor y puede infringir la legislación aplicable.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-6bit
- Modelo base: https://huggingface.co/j4n4/Styx-12B-CyberAgent
- Variante 8 bits: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-OptiQ-8bit
- Variante BF16: https://huggingface.co/j4n4/Styx-12B-CyberAgent-MLX-bf16
- Herramienta de cuantización mlx-optiq: https://github.com/dnakov/mlx-optiq
- Dataset Vyber07/cyber-security: https://huggingface.co/datasets/Vyber07/cyber-security
- Dataset cx-cmu/agent_trajectories: https://huggingface.co/datasets/cx-cmu/agent_trajectories
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
