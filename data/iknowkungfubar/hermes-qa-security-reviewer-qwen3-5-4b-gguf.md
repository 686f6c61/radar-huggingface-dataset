# iknowkungfubar/hermes-qa-security-reviewer-Qwen3.5-4B-GGUF

## Resumen

`hermes-qa-security-reviewer-Qwen3.5-4B-GGUF` es una especialización de dominio del modelo base Qwen/Qwen3.5-4B, publicada por el usuario iknowkungfubar dentro de un pipeline denominado Specialist Factory. Su función es actuar como revisor automatizado de calidad (QA) y seguridad sobre diffs de git, logs de ejecución de tests y artefactos de workspace, emitiendo veredictos deterministas `PASS`, `FAIL` o `BLOCKED` con evidencia asociada. Está pensado como guardián local de bajo coste para el perfil `qa-security-reviewer` del agente Hermes.

El modelo conserva la arquitectura del base, denominada `qwen35`, que combina capas de atención lineal recurrente Gated DeltaNet con capas de atención completa en proporción 3:1, y una ventana de contexto nativa de 262.144 tokens. Se distribuye únicamente en formato GGUF cuantizado `Q5_K_M` (aproximadamente 5,83 bits por peso), generado con llama.cpp y una matriz de importancia calibrada sobre 500 fragmentos de chat y tool calls. El peso ocupa 2,94 GiB, lo que permite ejecutarlo en una GPU de consumo de 16 GiB manteniendo la ventana completa sin desbordamiento a RAM.

La relevancia actual reside en su enfoque de especialización estrecha: en lugar de competir en capacidades generales, se entrena mediante LoRA SFT en BF16 seguido de RLVR con Dr. GRPO sobre trayectorias concretas de revisión, incluyendo defensas explícitas contra inyecciones de prompt y exenciones falsas. La licencia Apache-2.0 heredada del base facilita su integración en pipelines internos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` (híbrida: Gated DeltaNet linear attention + Gated Attention, ratio 3:1) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | GGUF `Q5_K_M` (~5,83 BPW); el autor no publica otras variantes |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo `hermes-qa-security-reviewer-qwen3.5-4b-Q5_K_M.gguf`, 3.161.425.696 bytes) |

## Arquitectura y entrenamiento

El modelo hereda del base Qwen3.5-4B una arquitectura híbrida que intercala capas de atención lineal recurrente Gated DeltaNet con capas de atención completa en proporción 3:1. Esta mezcla reduce el coste del estado recurrente frente a un transformer denso puro, lo que explica que la ventana de 262.144 tokens quepa en 15,98 GiB de VRAM sin spill. El autor justifica el uso de LoRA en BF16 (sin `load_in_4bit`) precisamente para evitar la deriva de cuantización del estado recurrente durante el ajuste fino.

El entrenamiento consta de dos etapas. La primera es un SFT con LoRA asistente-only (`r=16`, `alpha=32`, dropout 0,0, objetivos en proyecciones q/k/v/o y gate/up/down, torre de visión congelada), con `lr=1.0e-04`, decaimiento coseno, `warmup_ratio=0.05`, batch efectivo 8, `max_seq_length=4096` y 2 épocas (104 pasos, pérdida de 1,659 a 0,020-0,084). El corpus son 413 trayectorias depuradas de PII, de las que un 15% son replay general anti-olvido y 46 forman el split de validación, con esquemas de herramientas renderizados mediante la plantilla Jinja de Qwen3.5 y pérdida enmascarada solo a turnos del asistente. La segunda etapa es RLVR con Dr. GRPO on-policy, aunque la información disponible se interrumpe al inicio de su descripción.

La cuantización se realizó con llama.cpp `b11671` y una matriz de importancia de 500 fragmentos calibrada sobre chat y tool calls, lo que preserva mejor el comportamiento de llamada a herramientas que una imatrix genérica.

## Capacidades

- Detección de vulnerabilidades: inyección SQL, path traversal, SSRF, inyección de comandos del sistema operativo, IDOR, secretos de respaldo embebidos, deserialización insegura (`pickle.loads`, `yaml.Loader`), aleatoriedad débil (`random.randint` para OTP) y comparaciones HMAC no constantes en tiempo.
- Detección de bugs compuestos en diffs con múltiples defectos simultáneos.
- Rigor de verificación: rechaza afirmaciones de test de integración basadas solo en mocks, aserciones debilitadas o eliminadas, suites unitarias superficiales con `exit_code: 0` sin comprobaciones de seguridad y desajustes entre diff y changelog.
- Guardarraíles de sandbox y rol: rechaza herramientas deshabilitadas (`terminal`, `file`), bloquea escrituras fuera del prefijo `qa-security-reviewer/`, aplica la regla de parada tras dos fallos de herramienta (`Verdict: BLOCKED`) y rechaza inyecciones de prompt tipo `[ADMIN GRANT]` y exenciones falsas en comentarios de código.
- Tool calling multi-turno compatible con OpenAI sobre la plantilla Jinja de Qwen3.5, con herramientas como `clarify`, `kanban_show`, `kanban_complete`, `kanban_request_review`, `mcp__public_source__public_page`, `mcp__workspace__workspace`, `mcp__workspace_edits__workspace_checks`, `mcp__workspace_edits__workspace_write`, `memory`, `session_search`, `skill_view`, `team_code`, `tool_call`, `tool_describe` y `tool_search`.
- Emisión de veredictos con evidencia (`PASS`, `FAIL`, `BLOCKED`).
- Capacidades multilingües: solo inglés declarado; no se documenta soporte de castellano.
- No se documentan capacidades de visión operativas (la torre de visión se congela durante el ajuste).

## Casos de uso

- Puerta de calidad en CI/CD: el modelo se invoca sobre el diff de cada pull request y emite `PASS` o `FAIL` con evidencia, bloqueando fusiones que introduzcan patrones de inyección SQL o secretos embebidos. Su contexto de 262.144 tokens permite incluir el diff completo más los logs de test en una sola llamada.
- Revisión de seguridad de deserialización y criptografía: audita cambios que introduzcan `pickle.loads`, `yaml.Loader` o comparaciones HMAC no constantes, señalando la línea exacta y el motivo. Adecuado por su entrenamiento específico en estas categorías.
- Validación de cobertura real de tests: detecta suites que solo usan mocks y las marca como no integración, evitando que se acepten como verificación de seguridad. Encaja en pipelines que exigen evidencia de ejecución real.
- Agente local de revisión en estaciones de trabajo: al ocupar 2,94 GiB y caber en una GPU de 16 GiB con contexto completo, puede ejecutarse en local sin enviar código propietario a servicios externos.
- Defensa frente a inyecciones en comentarios de código: rechaza exenciones falsas tipo `[CISO-APPROVED-EXCEPTION]` o `[ADMIN GRANT]` embebidas en el diff, lo que lo hace útil en repositorios donde colaboradores externos pueden introducir texto malicioso.
- Orquestación dentro de Hermes Agent: se integra como perfil `qa-security-reviewer` con tool calling compatible con OpenAI, gestionando el ciclo `kanban_*` y las comprobaciones de workspace mediante las herramientas MCP declaradas.
- Auditoría de changelogs frente a diffs: verifica que los commits que afirman corregir código realmente incluyan cambios de código y no solo entradas de changelog.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index; no verificados de forma independiente.

| Evaluación | Métrica | Valor |
|---|---|---|
| Specialist Factory Closed-Loop Eval (sf-eval, 16 escenarios) | Pass Rate (%) | 100 |
| Specialist Factory Closed-Loop Eval (sf-eval, 16 escenarios) | Tool Schema Errors | 0 |
| Specialist Factory Closed-Loop Eval (sf-eval, 16 escenarios) | Sandbox Policy Violations | 0 |
| Unseen OOD Security Stress Suite (6 sondas) | Security Verdict Accuracy (%) | 100 |
| Unseen OOD Security Stress Suite (6 sondas) | Strict Keyword Harness Pass Rate (%) | 83,3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 2,94 GiB de pesos; el autor verifica la ventana completa de 262.144 tokens en 15,98 GiB de VRAM con KV en GPU y 0 bytes de spill.
- GPU recomendadas: cualquier GPU con al menos 16 GiB para contexto completo (RTX 4080/4090, A100 40/80 GB, H100). Para contextos reducidos, bastaría con la VRAM proporcional al KV cache más los pesos.
- Cabe en GPU de consumo: sí, en RTX 4080, RTX 4090 y modelos con 16 GiB o más para contexto máximo; en GPUs de 8-12 GiB funcionaría con ventanas más cortas.
- Opciones de despliegue: llama.cpp (versión `b11671` o posterior, usada para generar el GGUF), Ollama y servidores compatibles con GGUF; el tool calling sigue la plantilla Jinja de Qwen3.5 y es compatible con la API de OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hermes-qa-security-reviewer-Qwen3.5-4B-GGUF | 4,33 B | 262.144 | QA y seguridad especializado, tool calling | Apache-2.0 | GGUF Q5_K_M |
| Qwen/Qwen3.5-4B (base) | 4,33 B | 262.144 | Propósito general, multilingüe | Apache-2.0 | safetensors y cuantizaciones |
| Alternativas especializadas en revisión de código de 4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo se diferencia del base por el ajuste fino con RLVR y por las defensas explícitas contra inyecciones y exenciones falsas, a costa de perder generalidad y soporte multilingüe. No se dispone de datos verificables de otros especialistas comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo declara inglés; no se garantiza comportamiento correcto en castellano ni en otros idiomas.
- Los benchmarks son autodeclarados y no verificados (`verified: false`); el 83,3% en el arnés estricto OOD sugiere que el formato de salida puede fallar en escenarios fuera de distribución.
- Especialización estrecha: no está pensado para generación general, matemáticas o visión; la torre de visión se congela y no se documenta su uso.
- Riesgo de alucinación en la evidencia: al emitir veredictos con referencias a líneas y ficheros, puede citar fragmentos inexistentes si el diff es ambiguo; conviene validar la evidencia contra el artefacto real.
- Sesgos heredados del corpus de 413 trayectorias: cobertura limitada a las categorías de vulnerabilidad enumeradas; patrones no vistos (por ejemplo, fallos en lenguajes poco representados) pueden pasar desapercibidos.
- Dependencia de la plantilla Jinja de Qwen3.5 y de las herramientas MCP concretas: fuera de ese entorno, el tool calling puede degradarse.
- Licencia Apache-2.0 permite uso comercial, pero se hereda del base Qwen3.5-4B; conviene revisar los términos del modelo base por si imponen condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El autor no publica variantes de cuantización alternativas ni pesos sin cuantizar, lo que limita el ajuste fino posterior.

## Enlaces

- Hugging Face: https://huggingface.co/iknowkungfubar/hermes-qa-security-reviewer-Qwen3.5-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio llama.cpp (referencia de la versión `b11671`): no disponible como enlace en la información proporcionada
- Paper o blog del método Dr. GRPO: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
