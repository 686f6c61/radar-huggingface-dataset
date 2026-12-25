# aevionai/aevion-server

## Resumen

Aevion Server es un proyecto publicado en Hugging Face bajo el identificador `aevionai/aevion-server` que, pese a estar etiquetado con el pipeline `text-generation`, **no es un modelo de lenguaje**: es un gateway local compatible con la API de OpenAI que se sitúa delante de un modelo "proposer" local (por defecto en `127.0.0.1:8080/v1`) y aplica controles de seguridad en tiempo de ejecución sobre llamadas a herramientas, rutas, shell y peticiones SSRF, con validación estricta de JSON y un registro append-only en SQLite con cadenas de hashes SHA-256.

El repositorio incluye además dos verificadores con generación de certificados en Lean 4.34.1: uno para copybooks COBOL con campos `COMP-3` y otro para el esquema post-cuántico FIPS 203 ML-KEM (`q=3329`, `n=256`) con verificación de anillo/NTT. Se complementa con un auditor anti-trampas para Lean (`aevion_lean_auditor.py`) que comprueba no vacuidad, bloqueo transitivo de hashes de enunciados, listas blancas de axiomas/valores basura y un kill-check de mutaciones 3/3.

Es relevante ahora porque propone un patrón de "runtime verificado local" para agentes: en lugar de confiar en el modelo, intercepta y valida sus acciones antes de ejecutarlas, con evidencia reproducible. El propio autor acota explícitamente el alcance: el techo de afirmación es `LOCAL_VERIFIED_RUNTIME_IMPLEMENTATION`, los veredictos son `EVIDENCE_READY` o `FAIL` (nunca `CERTIFIED`), y no se reclama certificación de terceros ni verificación formal completa. El tamaño del repositorio es de 0.0 GB y no se declara ningún modelo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal: gateway HTTP compatible con OpenAI + verificadores (COBOL/COMP-3, ML-KEM) con generación de certificados Lean 4.34.1 |
| Parametros totales | no disponible (no aplica; no se publican pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo "proposer" que se coloque detrás) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio contiene código Python: `aevion_server.py`, `aevion_cobol_cert/`, `aevion_pqc_cert/`, `aevion_lean_auditor.py`, `examples/`, `tests/`) |

## Arquitectura y entrenamiento

No hay entrenamiento ni red neuronal. La arquitectura del proyecto es la de un proxy/gateway local en un único fichero Python (`aevion_server.py`) sin dependencias de terceros, que escucha en `127.0.0.1:8090` y reenvía a un "proposer" local en `127.0.0.1:8080/v1`. Sobre ese flujo aplica: `presence_penalty` adaptativo, un gate fail-closed para herramientas, rutas, shell y SSRF, validación estricta de JSON, admisión de cartuchos TinyVerdicts, un ledger SQLite append-only con encadenado de hashes SHA-256 y despacho de plugins verificadores en modo solo lectura.

Los componentes de verificación son dos módulos independientes: `aevion_cobol_cert/` (layout de copybook COBOL y verificador `COMP-3`, con generador de certificados Lean 4.34.1 y CLI de veredicto `aevion-cobol-cert`) y `aevion_pqc_cert/` (verificador de anillo/NTT para FIPS 203 ML-KEM con `q=3329`, `n=256`, también con generador de certificados Lean y CLI `aevion-pqc-cert`). El auditor `aevion_lean_auditor.py` añade comprobaciones anti-trampas sobre pruebas Lean: testigo de no vacuidad, bloqueo transitivo del hash del enunciado, lista blanca de axiomas y valores basura, y kill-check de mutaciones 3/3. La emisión y comprobación por kernel de los certificados Lean requiere una toolchain local de Lean 4.

## Capacidades

- Proxy compatible con OpenAI: cualquier cliente que hable el protocolo OpenAI puede apuntarse a `http://127.0.0.1:8090/v1`.
- Gate fail-closed de llamadas a herramientas: bloquea por defecto llamadas unsafe, rutas no confiables, comandos de shell y peticiones SSRF.
- Validación estricta de JSON en las respuestas del modelo.
- Admisión de cartuchos TinyVerdicts y control de deriva de cartuchos no confiables.
- Registro append-only en SQLite con cadena de hashes SHA-256 para trazabilidad de decisiones.
- Despacho de plugins verificadores en modo solo lectura, con veredictos limitados a `EVIDENCE_READY` o `FAIL`.
- Verificación de copybooks COBOL con campos `COMP-3` y generación de certificados Lean 4.34.1.
- Verificación de parámetros ML-KEM (FIPS 203) con comprobaciones de anillo/NTT y generación de certificados Lean.
- Auditoría anti-trampas de pruebas Lean (no vacuidad, axiomas, mutaciones).
- Autodiagnóstico mediante `python aevion_server.py --selftest`.
- No se declaran capacidades de generación de texto, visión, audio, tool calling del propio proyecto ni multilingüismo: esas capacidades dependen del modelo que se conecte como upstream.

## Casos de uso

- Sandbox de agentes locales: colocar el gateway entre un agente y un modelo local para que toda llamada a herramienta pase por el gate fail-closed antes de ejecutarse; útil cuando el agente puede invocar shell o acceder a rutas del sistema.
- Auditoría de acciones de agentes: el ledger SQLite con cadena de hashes SHA-256 permite reconstruir y demostrar qué llamadas se permitieron o bloquearon, lo que sirve para post-mortem y cumplimiento interno.
- Validación de salidas estructuradas: la validación estricta de JSON evita que respuestas malformadas del modelo rompan pipelines downstream que esperan esquemas fijos.
- Verificación de registros COBOL heredados: `aevion_cobol_cert` permite validar copybooks con campos `COMP-3` y emitir certificados Lean para documentar el layout de registros binarios sintéticos, como el fixture de VA incluido en `examples/`.
- Comprobación de implementaciones post-cuánticas: `aevion_pqc_cert` verifica parámetros ML-KEM-768 (FIPS 203) y genera certificados Lean, útil para revisar implementaciones propias antes de integrarlas.
- Auditoría de pruebas formales: `aevion_lean_auditor.py` detecta pruebas vacuas, axiomas no permitidos y valores basura en desarrollos Lean, con kill-check de mutaciones 3/3 para comprobar que el auditor realmente detecta fallos.
- Entorno de desarrollo sin dependencias: al ser un único fichero Python sin dependencias de terceros, se puede desplegar en máquinas aisladas o air-gapped donde no se permite instalar paquetes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica al gateway en sí; el consumo de memoria vendrá determinado por el modelo "proposer" que se ejecute en `127.0.0.1:8080/v1`. No se publican requisitos de VRAM para el proyecto.
- GPU recomendadas: no disponible; el gateway es CPU-only (Python sin dependencias de terceros). La GPU, si la hay, la usa el modelo upstream.
- GPU de consumo: el gateway funciona en cualquier máquina con Python; el modelo upstream condiciona si cabe en una GPU de consumo.
- Despliegue: ejecución directa con `python aevion_server.py --upstream http://127.0.0.1:8080/v1 --port 8090`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el gateway es agnóstico al servidor upstream siempre que hable la API de OpenAI).
- Latencia y throughput: no disponible. El gateway añade una capa de proxy y validación; no se publican mediciones.
- Requisito adicional: toolchain local de Lean 4 solo para emitir y comprobar por kernel los certificados Lean.

## Comparativa con modelos similares

No disponible. El proyecto no es un modelo de lenguaje y no se han identificado en la información proporcionada alternativas comparables de "gateway verificado local con certificados Lean".

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene pesos, contexto o capacidades de razonamiento propias; el pipeline `text-generation` de la ficha de Hugging Face es engañoso al respecto.
- El autor acota explícitamente el alcance: techo de afirmación `LOCAL_VERIFIED_RUNTIME_IMPLEMENTATION`; no se reclaman garantías de seguridad, certificación de terceros, aprobación regulatoria ni verificación formal completa de comportamiento arbitrario de IA.
- Los veredictos de los plugins son `EVIDENCE_READY` o `FAIL`, nunca `CERTIFIED`; solo un propietario autorizado promueve un veredicto. El estado declarado es `authority: NONE`, `promotion: HOLD`.
- El gate es fail-closed, lo que implica que configuraciones incompletas bloquearán llamadas legítimas; hay que prever el coste de mantenimiento de listas de rutas y herramientas permitidas.
- La emisión y comprobación de certificados Lean depende de una toolchain local de Lean 4.34.1; sin ella solo funcionan las partes de verificación en Python.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB; no hay evidencia de adopción ni de mantenimiento continuado.
- No se declaran idiomas soportados ni datos de sesgo o alucinación porque el proyecto no genera texto; esos riesgos recaen en el modelo upstream.
- Licencia MIT: permisiva para uso comercial, pero sin garantías; el aviso de alcance del autor debe respetarse al citar el proyecto.

## Enlaces

- Hugging Face: https://huggingface.co/aevionai/aevion-server
