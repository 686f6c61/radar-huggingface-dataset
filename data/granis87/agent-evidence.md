# Granis87/agent-evidence

## Resumen

`Granis87/agent-evidence` no es un modelo de lenguaje, sino una librería y conjunto de herramientas publicadas en el Hub de Hugging Face para la verificación determinista de evidencias y afirmaciones ("claims") generadas por agentes de IA. La desarrolla el usuario Granis87 (repositorio `RobinALG87/agent-evidence`) y su objetivo es auditar las trazas de ejecución de agentes de programación —Claude Code, Codex, Cursor, OpenCode, Grok Build, GitHub Actions y servidores MCP— antes de permitir que una ejecución se dé por finalizada.

El problema que resuelve es el de los agentes que declaran "todos los tests pasaron" o "he actualizado `auth.py`" sin que exista evidencia real en la traza. La herramienta normaliza trazas JSONL, JUnit y OpenTelemetry GenAI, redacta secretos, aplica reglas de política y anomalías, y comprueba de forma determinista cada afirmación contra los eventos reales de la traza. El resultado es una compuerta de liberación "fail-closed" con tres salidas (`ALLOW`, `REVIEW`, `BLOCK`) más un certificado de atestación `ReleaseAttestation` con hashes SHA-256 y envelopes `in-toto` DSSE verificables sin conexión.

Es relevante porque el núcleo está escrito en Python (≥3.10) sin dependencias externas, es agnóstico de proveedor y se integra con los principales ecosistemas de agentes mediante hooks, importadores y MCP. El repositorio ocupa 0,0 GB, cuenta con 0 descargas y 1 "like" en el momento de la consulta, y la ficha debe interpretarse como la de una herramienta de infraestructura y no como la de un modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: librería de software (núcleo Python stdlib) para verificación y atestación de trazas de agentes |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | Inglés (`en`) en documentación e interfaz |
| Licencia | MIT |
| Formato de pesos | No disponible: el repositorio contiene código y configuración, no pesos; los artefactos que produce son JSON canónico, `ReleaseAttestation` (`agent-evidence-attestation-1.0`) y envelopes `in-toto` v1 / DSSE |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La arquitectura de la herramienta es un pipeline en cuatro etapas: (1) importadores sin dependencias que ingieren trazas de Claude Code (hook nativo `Stop` e importador JSONL), Codex, Cursor, VS Code/Copilot, OpenCode, Grok Build, GitHub Actions (acción compuesta y importador JUnit XML) y orquestadores como LangGraph, CrewAI o AutoGen vía OpenTelemetry GenAI; (2) normalización y redacción de secretos (claves de API, tokens, contraseñas, JWT, credenciales en URL y claves PEM) antes del hash; (3) auditoría de política y anomalías con detección determinista de `UNAUTHORIZED_TOOL`, `MISSING_APPROVAL`, `REPEATED_FAILURE_LOOP` y `EVENT_BUDGET_EXCEEDED`, además de puntuación de anomalías por z-scores positivos frente a una línea base sana de al menos 3 ejecuciones; y (4) compuerta fail-closed con salidas `ALLOW` (código 0), `REVIEW` (código 2) y `BLOCK` (código 1).

La innovación principal es el "grounding" determinista de afirmaciones contra eventos de acción identificados por la tupla `(run_id, event_sequence)`, excluyendo explícitamente eventos `thought`/`plan`. Cada tipo de afirmación tiene reglas estrictas: `test_passed` exige evidencia positiva en la salida registrada (`12 passed`, `Ran 4 tests … OK`, `ok pkg` en Go, `Passed: 42` en dotnet) y nunca se satisface con salida vacía, redactada, con cero tests, con tests deseleccionados o con fallos; `file_changed` solo empareja argumentos de ruta estructurados o cabeceras de parche (`*** Update File:`, `diff --git`); `command_succeeded` exige un campo `command` idéntico al comando registrado; y `tool_succeeded` comprueba el estado registrado de la herramienta. Sobre esa base se generan evidencias a prueba de manipulación con `manifest_hash` en JSON canónico SHA-256 y un `ReleaseAttestation` que vincula `status`, `trace_manifest_hash`, `claims_hash`, `factual_claims_hash`, `safe_response_hash`, la versión de la herramienta productora y el SHA-256 de cada fichero de entrada, con HMAC opcional.

## Capacidades

- Verificación determinista de afirmaciones de agentes: `test_passed`, `file_changed`, `command_succeeded` y `tool_succeeded` contra eventos de acción reales de la traza.
- Normalización y ordenación de trazas JSONL, con redacción de secretos (API keys, tokens, contraseñas, JWT, credenciales en URL, claves PEM) antes del hashing.
- Comprobaciones de política: `UNAUTHORIZED_TOOL`, `MISSING_APPROVAL`, `REPEATED_FAILURE_LOOP`, `EVENT_BUDGET_EXCEEDED`.
- Puntuación estadística de anomalías frente a una línea base de al menos 3 ejecuciones sanas, mediante z-scores positivos deterministas.
- Compuerta de liberación fail-closed con códigos de salida diferenciados: `ALLOW` (0), `REVIEW` (2), `BLOCK` (1).
- Generación de evidencias a prueba de manipulación: manifiesto JSON canónico con SHA-256 y `ReleaseAttestation` con HMAC opcional.
- Envelopes `in-toto` v1 / DSSE y verificación offline mediante `verify-attestation`.
- Integración por MCP (Model Context Protocol) en stdio con configuraciones listas para Cursor, VS Code, OpenCode y Grok Build.
- Hook nativo `Stop` para Claude Code, plugin y skill para Codex, y acción compuesta reutilizable para GitHub Actions y cualquier CI.
- Importadores de trazas: JSONL nativo, `--format claude-code`, `--format junit` y `--format otel` (OpenTelemetry GenAI).
- API de Python sin dependencias externas para integraciones propias.
- Núcleo compatible con Python ≥3.10 y con dependencias cero (solo biblioteca estándar).

## Casos de uso

- **Compuerta CI/CD para agentes de programación**: ejecutar `agent-evidence` al final de un job de GitHub Actions para bloquear la fusión si el agente afirma `test_passed` sin evidencia positiva en la salida registrada; la acción compuesta y el importador JUnit permiten reutilizar los resultados de pytest o JUnit ya existentes en el pipeline.
- **Auditoría de sesiones de Claude Code**: instalar el hook `Stop` en `integrations/claude-code/stop-hook.py` para que cada sesión termine con una comprobación de afirmaciones y una atestación firmada; si el agente dice que ha modificado un fichero, se exige un argumento de ruta estructurado o una cabecera `diff --git`.
- **Cumplimiento y trazabilidad de releases**: generar `ReleaseAttestation` con `manifest_hash` SHA-256 y el hash de cada fichero de entrada para archivar una prueba verificable de qué se ejecutó y qué se afirmó, y verificarla posteriormente sin conexión con `verify-attestation`.
- **Integración de guardarraíles en servidores MCP**: exponer las comprobaciones como herramientas MCP en stdio para que Cursor, VS Code/Copilot, OpenCode o Grok Build consulten la validez de las afirmaciones del agente durante la propia sesión.
- **Detección de bucles y abusos de herramientas**: usar las reglas `REPEATED_FAILURE_LOOP`, `UNAUTHORIZED_TOOL` y `EVENT_BUDGET_EXCEEDED` para cortar ejecuciones que repiten fallos o invocan herramientas no autorizadas, con salida `REVIEW` o `BLOCK` según política.
- **Análisis de deriva entre ejecuciones**: comparar cada ejecución con una línea base de al menos 3 ejecuciones sanas mediante z-scores positivos deterministas para detectar cambios de comportamiento antes de que se conviertan en fallos de producción.
- **Interoperabilidad con orquestadores multi-agente**: ingerir trazas de LangGraph, CrewAI o AutoGen por el importador OpenTelemetry GenAI y aplicar la misma política y compuerta fail-closed independientemente del framework.
- **Saneado de trazas antes de almacenarlas**: usar la normalización con redacción de secretos para eliminar claves de API, JWT y claves PEM de las trazas antes de hashearlas o archivarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el núcleo es Python puro con biblioteca estándar (Python ≥3.10) y dependencias cero.
- Consumo de memoria y CPU no disponible en la documentación; por la naturaleza de la carga (parseo de JSONL, hashing SHA-256/HMAC) es una tarea ligada a CPU y E/S de disco.
- Despliegue: ejecución directa como CLI, paquete de PyPI `agent-evidence-core`, acción compuesta de GitHub Actions, servidor MCP en stdio, hook de Claude Code, plugin de Codex y configuraciones de Cursor, VS Code, OpenCode y Grok Build.
- No aplican opciones de inferencia como vLLM, llama.cpp, Ollama o TGI, al no existir pesos de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Herramienta | Enfoque | Dependencias | Integraciones | Licencia |
|---|---|---|---|---|
| `Granis87/agent-evidence` | Verificación determinista de afirmaciones y atestación de trazas de agentes (SHA-256/HMAC, in-toto DSSE) | Cero (stdlib de Python ≥3.10) | Claude Code, Codex, Cursor, VS Code, OpenCode, Grok Build, GitHub Actions, MCP, OTel GenAI | MIT |
| Evaluadores de guardarraíles basados en LLM (p. ej. clasificadores de contenido o "LLM as a judge") | Evaluación probabilística de salidas mediante otro modelo | Modelo de lenguaje y runtime de inferencia | Genéricas vía API | Variable según modelo |
| Herramientas de firma de artefactos y supply chain (p. ej. `cosign`, `in-toto` con `sigstore`) | Firmado y verificación de artefactos de build | Binarios y servicios de confianza externos | Pipelines de CI | Apache-2.0 / MIT según componente |

No hay datos de benchmarks ni de rendimiento publicados para establecer comparaciones cuantitativas con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no debe evaluarse con métricas tipo MMLU, HumanEval o GSM8K.
- Solo documentado en inglés (`en`); no se declara soporte multilingüe para la interfaz ni los mensajes.
- Las comprobaciones son estrictas por diseño: afirmaciones legítimas expresadas en texto libre, sin campos estructurados o sin cabeceras de parche reconocibles, no se consideran evidenciables y pueden producir un `REVIEW` o `BLOCK` no deseado.
- El grounding de `test_passed` depende de patrones concretos de salida (`12 passed`, `Ran 4 tests … OK`, `ok pkg`, `Passed: 42`); formatos de test personalizados pueden no reconocerse.
- La puntuación de anomalías requiere una línea base de al menos 3 ejecuciones sanas; con menos datos no hay referencia válida.
- El HMAC de `ReleaseAttestation` es opcional; sin clave configurada, la integridad queda limitada al SHA-256 y no a autenticación criptográfica con secreto compartido.
- La redacción de secretos se aplica antes del hash, por lo que las trazas redactadas no permiten reconstruir los valores originales.
- Popularidad mínima en el momento de la consulta (0 descargas, 1 "like", repositorio de 0,0 GB), lo que implica poca validación comunitaria y ausencia de resultados de benchmarks publicados.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no hay cláusulas de uso aceptable adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/agent-evidence
- Repositorio en GitHub: https://github.com/RobinALG87/agent-evidence
- Integración continua (GitHub Actions): https://github.com/RobinALG87/agent-evidence/actions/workflows/ci.yml
- Paquete en PyPI: https://pypi.org/project/agent-evidence-core/
- Licencia: https://github.com/RobinALG87/agent-evidence/blob/main/LICENSE (referenciada como `LICENSE` en la model card)
- Identificador MCP declarado: `io.github.RobinALG87/agent-evidence-mcp`
