# Granis87/agent-evidence

## Resumen

`Granis87/agent-evidence` no es un modelo de lenguaje, sino un paquete de software publicado en el Hub de Hugging Face bajo la librería `agent-evidence`. Se trata de una herramienta en Python (núcleo sin dependencias, Python ≥3.10) para verificar de forma determinista las afirmaciones que emiten los agentes de IA sobre sus propias ejecuciones: por ejemplo, si un agente declara que "todas las pruebas pasaron" o que "se modificó `auth.py`", esta librería contrasta esa afirmación contra la traza real de ejecución antes de permitir que el flujo termine.

El problema que resuelve es el de las afirmaciones no fundamentadas (claim grounding) en agentes autónomos de programación y orquestadores. Importa trazas de Claude Code, Codex, Cursor, VS Code, OpenCode, Grok Build, JUnit XML, OpenTelemetry GenAI o JSONL nativo, las normaliza y redacta secretos, aplica comprobaciones de política y anomalías estadísticas, y emite una puerta de liberación fail-closed con tres estados (`ALLOW`, `REVIEW`, `BLOCK`). Además, compila atestaciones criptográficas (`ReleaseAttestation` con SHA-256/HMAC y sobres `in-toto` DSSE) verificables sin conexión.

Su relevancia actual radica en que ofrece una capa de guardarraíles y atestación neutral respecto al proveedor, integrable tanto en entornos locales de agentes de código como en pipelines de CI/CD, sin acoplamiento a ningún framework concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: librería de software en Python (núcleo sin dependencias, Python ≥3.10) para verificación de trazas de agentes |
| Parametros totales | No disponible (no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | No aplica (paquete Python; distribución vía PyPI como `agent-evidence-core`) |

## Arquitectura y entrenamiento

El componente es un pipeline determinista de cuatro etapas. Primero, importadores sin dependencias (`--format claude-code`, `--format junit`, `--format otel`, JSONL nativo) normalizan y ordenan las trazas, redactando claves de API, tokens, contraseñas, JWT, credenciales en URL y claves PEM antes de calcular hashes. Segundo, el núcleo aplica comprobaciones de política deterministas (`UNAUTHORIZED_TOOL`, `MISSING_APPROVAL`, `REPEATED_FAILURE_LOOP`, `EVENT_BUDGET_EXCEEDED`) y una puntuación de anomalías estadística basada en z-scores positivos deterministas contra una línea base sana de al menos tres ejecuciones.

Tercero, la fundamentación de afirmaciones (action-claim grounding) verifica cada afirmación contra eventos de acción indexados por `(run_id, event_sequence)`, excluyendo eventos de pensamiento o plan. Las reglas son estrictas: `test_passed` exige evidencia positiva en la salida registrada (por ejemplo `12 passed`, `Ran 4 tests … OK`, `ok pkg` de Go o `Passed: 42` de dotnet) y nunca se fundamenta con salidas vacías, redactadas, con cero pruebas, todas deseleccionadas o con fallos; `file_changed` solo casa con argumentos de ruta estructurados o cabeceras de parche (`*** Update File:`, `diff --git`), nunca con texto libre ni salida de herramienta; `command_succeeded` requiere un campo `command` idéntico al comando registrado; `tool_succeeded` comprueba el estado registrado de la herramienta.

Cuarto, se emiten evidencias a prueba de manipulación: un `manifest_hash` canónico en JSON con SHA-256 y sobres `ReleaseAttestation` (`agent-evidence-attestation-1.0`) que vinculan `status`, `trace_manifest_hash`, `claims_hash`, `factual_claims_hash`, `safe_response_hash`, la versión de la herramienta productora y el SHA-256 de cada fichero de entrada exacto, con firma opcional HMAC-SHA256 o Ed25519 y una pista `key_id`. La verificación de atestaciones se realiza sin conexión (`verify-attestation`). No hay entrenamiento ni ajuste de pesos: el comportamiento es puramente determinista y auditable.

## Capacidades

- Normalización y ordenación de trazas JSONL con redacción de secretos (claves de API, tokens, contraseñas, JWT, credenciales en URL, claves PEM) antes del hashing.
- Comprobaciones de política deterministas: `UNAUTHORIZED_TOOL`, `MISSING_APPROVAL`, `REPEATED_FAILURE_LOOP`, `EVENT_BUDGET_EXCEEDED`.
- Puntuación de anomalías estadística mediante z-scores positivos deterministas frente a una línea base de al menos tres ejecuciones.
- Fundamentación de afirmaciones (`test_passed`, `file_changed`, `command_succeeded`, `tool_succeeded`) contra eventos de acción exactos por `(run_id, event_sequence)`.
- Puerta de liberación fail-closed con tres estados y códigos de salida: `ALLOW` (0), `REVIEW` (2), `BLOCK` (1).
- Atestaciones criptográficas: `ReleaseAttestation` (`agent-evidence-attestation-1.0`) con SHA-256 y HMAC-SHA256 o Ed25519 opcionales, sobres `in-toto` v1 / DSSE y verificación sin conexión.
- Importadores sin dependencias para transcripciones JSONL de Claude Code, informes JUnit XML y spans OpenTelemetry GenAI.
- Integración con MCP (Model Context Protocol) sobre stdio: configuraciones listas para Cursor, VS Code/GitHub Copilot, OpenCode y Grok Build; hook nativo `Stop` para Claude Code; plugin y skill para Codex; GitHub Composite Action reutilizable para CI.
- API Python sin dependencias y soporte de trazas de orquestadores como LangGraph, CrewAI, AutoGen o personalizados.
- Renderizador de respuesta segura (`safe_response_hash`).

## Casos de uso

- Auditoría de agentes de programación: interceptar el hook `Stop` de Claude Code o integrar el plugin de Codex para verificar que las afirmaciones de "pruebas superadas" o "fichero modificado" se corresponden con eventos reales de la traza antes de dar por terminada la tarea.
- Puerta de calidad en CI/CD: usar la GitHub Composite Action o el importador JUnit XML para bloquear (exit 1) un pipeline cuando las pruebas declaradas no se ejecutaron, fallaron o se deseleccionaron, o cuando la salida está vacía o redactada.
- Cumplimiento y atestación de releases: generar un sobre `ReleaseAttestation` firmado con HMAC-SHA256 o Ed25519 que vincule el estado de la puerta, el hash del manifiesto de la traza y el SHA-256 de cada fichero de entrada, y verificarlo sin conexión en auditorías posteriores.
- Detección de bucles y abuso de herramientas: aplicar las comprobaciones `REPEATED_FAILURE_LOOP`, `UNAUTHORIZED_TOOL`, `MISSING_APPROVAL` y `EVENT_BUDGET_EXCEEDED` para cortar ejecuciones anómalas o con coste descontrolado.
- Detección de anomalías en producción: comparar cada ejecución contra una línea base sana (≥3 ejecuciones) con z-scores deterministas para marcar derivas de comportamiento sin modelos probabilísticos ni dependencias externas.
- Integración en asistentes dentro del IDE: exponer la verificación como servidor MCP en Cursor, VS Code/Copilot, OpenCode o Grok Build para que el asistente consulte el estado de evidencias mientras trabaja.
- Orquestación multiagente: importar spans OpenTelemetry GenAI de LangGraph, CrewAI o AutoGen y normalizarlos a trazas verificables con manifiestos de afirmaciones sugeridos.
- Redacción segura de trazas antes de almacenarlas o compartirlas: eliminar claves, tokens, JWT, credenciales en URL y PEM antes de calcular hashes y persistir las evidencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No es un modelo de lenguaje: no requiere VRAM ni GPU. El núcleo es Python puro con biblioteca estándar, sin dependencias externas, sobre Python ≥3.10.
- Funciona en CPU en portátiles, contenedores y runners de CI; el coste dominante es la E/S de lectura de trazas JSONL, JUnit XML u OTel.
- Despliegue: paquete PyPI `agent-evidence-core`, servidor MCP sobre stdio, hook de Claude Code, plugin/skill de Codex, GitHub Composite Action (`action.yml`) y API Python.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. El artefacto es una librería de verificación y atestación de trazas de agentes, no un modelo de lenguaje, por lo que no existen alternativas comparables dentro de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni razonamiento; únicamente verifica trazas y afirmaciones.
- La fundamentación de `test_passed` depende de patrones de salida reconocidos (por ejemplo `12 passed`, `Ran 4 tests … OK`, `ok pkg`, `Passed: 42`); formatos de salida no contemplados pueden no fundamentar una afirmación legítima.
- `file_changed` solo reconoce argumentos de ruta estructurados o cabeceras de parche (`*** Update File:`, `diff --git`); cambios descritos en texto libre no se consideran evidencia.
- La puntuación de anomalías requiere una línea base de al menos tres ejecuciones sanas; con menos datos no hay evaluación estadística.
- La redacción de secretos puede eliminar contenido necesario para fundamentar una afirmación; la documentación indica explícitamente que salidas redactadas no fundamentan `test_passed`.
- La firma HMAC-SHA256 o Ed25519 es opcional; sin firma, la atestación es a prueba de manipulación por hash pero no de suplantación de origen.
- El repositorio figura con 0 descargas y 0 likes, y con fecha de creación posterior a la fecha actual indicada en el entorno; conviene verificar la vigencia y el mantenimiento del proyecto antes de adoptarlo en producción.
- Idioma de la documentación: inglés únicamente.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía.

## Enlaces

- Hugging Face: https://huggingface.co/Granis87/agent-evidence
- PyPI (`agent-evidence-core`): https://pypi.org/project/agent-evidence-core/
- Identificador MCP declarado en la model card: `io.github.RobinALG87/agent-evidence-mcp`
- Repositorio y demás enlaces (paper, blog, demo): no disponibles en la información proporcionada.
