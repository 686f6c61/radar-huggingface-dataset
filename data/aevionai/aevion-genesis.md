# aevionai/aevion-genesis

## Resumen

Aevion Genesis es un repositorio publicado por el usuario aevionai en Hugging Face que no contiene un modelo de lenguaje en el sentido habitual, sino un nodo de referencia sin dependencias para un runtime local de IA verificable y fail-closed, acompanado de certificados Lean 4.34.1 de alcance limitado y un verificador de release determinista. El repositorio incluye un gateway local compatible con la API de OpenAI (`aevion_server.py`), admision de cartuchos (adaptadores) con control de deriva, una pasarela de herramientas fail-closed, un registro encadenado por hash en SQLite y generadores de certificados Lean para modelos COBOL (`COMP-3`) y criptografia post-cuantica FIPS 203 ML-KEM.

El propio autor delimita el alcance de forma explicita: el techo de afirmacion es `LOCAL_FAIL_CLOSED_RUNTIME_AND_NARROW_LEAN_CERTIFICATES`, con `authority: NONE` y `promotion: HOLD`, y no se reclama ninguna garantia de seguridad, certificacion de terceros ni verificacion formal de comportamiento arbitrario de IA. Los veredictos del runtime son `EVIDENCE_READY`, `HOLD` o `FAIL`, nunca `CERTIFIED`.

Es relevante ahora porque propone un patron concreto de runtime local con controles de integridad verificables (hash-chaining, Merkle root, replay del kernel de Lean) aplicable a despliegues de IA en entornos donde se exige trazabilidad y rechazo por defecto ante entradas no admitidas. No se dispone de informacion sobre arquitectura de red neuronal, parametros, contexto o idiomas, ya que el repositorio no contiene pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; runtime local de referencia con gateway compatible con OpenAI y certificados Lean 4.34.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamano del repo: 0.0 GB) |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado. Describe un runtime local fail-closed con cuatro invariantes: autoridad no auto-certificante (los agentes de ejecucion tienen `authority: NONE` y `promotion: HOLD`, y se rechaza un veredicto `CERTIFIED` autoafirmado); admision de cartuchos con deriva cero (solo se admite un adaptador si las ediciones en capas bloqueadas son cero, la deriva es exactamente `0.0` con rechazo de NaN/Inf y el SHA-256 del adaptador coincide); pasarela de herramientas y frontera fail-closed (rechazo previo a la ejecucion de path traversal, incluido percent-encoded, inyeccion de shell y SSRF a loopback o metadata); y registro append-only encadenado por hash en SQLite, donde una fila mutada rompe la cadena.

Los componentes incluyen `aevion_server.py` (gateway local en `127.0.0.1:8090` hacia un proponente local, con `presence_penalty` adaptativo, pasarela de herramientas, despacho a verificador y ledger), `aevion_cobol_cert/` (layout de copybook COBOL, modelo exacto `COMP-3`, generador de certificados Lean y CLI `aevion-cobol-cert`), `aevion_pqc_cert/` (modelo de anillo/NTT de ML-KEM FIPS 203 con `q=3329, n=256`, generador de certificados Lean y CLI `aevion-pqc-cert`), `aevion_lean_auditor.py` (auditor anti-trampas de Lean con witness, bloqueo de hash de enunciado transitivo, whitelist de axiomas y kill-check de mutaciones 3/3), `demo_attack_vs_kernel.py`, `verify_genesis.py` y `genesis_proofs/` (siete certificados Lean de Breakthrough Sprint mas el bundle 004c Born/LatticeGate con 41/41 replay de kernel).

No se describe entrenamiento, dataset, RLHF ni DPO, porque el artefacto no es un modelo entrenado. La emision y el replay de certificados Lean requieren una toolchain local de Lean 4.34.1 (`LEAN_BIN` o `--lean`); el runtime en si no tiene dependencias de terceros.

## Capacidades

- Gateway local compatible con la API de OpenAI en `127.0.0.1:8090` hacia un proponente local.
- Admision de cartuchos (adaptadores) con verificacion de deriva de capas bloqueadas y SHA-256.
- Pasarela de herramientas fail-closed con rechazo de path traversal (incluido percent-encoded), inyeccion de shell y SSRF a loopback/metadata.
- Registro append-only encadenado por SHA-256 en SQLite con deteccion de filas mutadas.
- Despacho a verificador con veredictos `EVIDENCE_READY`, `HOLD` o `FAIL`.
- Generacion y replay de certificados Lean 4.34.1 para layout de copybook COBOL con modelo exacto `COMP-3`.
- Generacion y replay de certificados Lean para el modelo de anillo/NTT de ML-KEM FIPS 203 (`q=3329, n=256`).
- Auditoria anti-trampas de Lean: rechazo de `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, axiomas no incluidos en la whitelist o ausencia de informe de axiomas del kernel.
- Verificacion determinista de bundle: hashes de manifiesto, Merkle root, escaneo de fuentes Lean y replay del kernel de Lean.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling generico, agentes ni multilingue, porque no hay modelo de lenguaje en el repositorio.

## Casos de uso

- Auditoria de integridad de despliegues locales: el runtime registra cada admision, decision de herramienta y veredicto del verificador en un ledger encadenado por SHA-256, de modo que cualquier manipulacion de una fila se detecta al romperse la cadena y se puede usar como evidencia en revisiones post-mortem.
- Control de acceso a herramientas en entornos restringidos: la pasarela fail-closed bloquea antes de la ejecucion llamadas con path traversal, inyeccion de shell o SSRF a loopback/metadata, lo que resulta adecuado para gateways locales que exponen herramientas a un proponente de IA sin confianza previa.
- Gestion de adaptadores y cartuchos en produccion: la admision con deriva cero y comprobacion de SHA-256 permite validar adaptadores antes de cargarlos, rechazando cambios en capas bloqueadas o valores NaN/Inf.
- Verificacion de conformidad de layouts COBOL: los generadores de `aevion_cobol_cert` emiten certificados Lean para copybooks y el modelo exacto `COMP-3`, utiles en migraciones o validaciones de registros financieros y de seguros (el repositorio incluye un fixture estilo VA).
- Validacion de parametros criptograficos post-cuanticos: `aevion_pqc_cert` modela el anillo/NTT de ML-KEM FIPS 203 con `q=3329, n=256` y emite certificados Lean verificables por el kernel, aplicable a revisiones de implementaciones de ML-KEM-768.
- Integracion en pipelines de CI/CD: `verify_genesis.py` reejecuta el replay del kernel de Lean sobre los 48 ficheros incluidos, verifica manifiesto y Merkle root y rechaza tokens prohibidos o axiomas no permitidos, lo que permite usarlo como paso de verificacion determinista en una pipeline.
- Demostracion de rechazo ante ataques: `demo_attack_vs_kernel.py` ejecuta un cartucho envenenado, una llamada de herramienta con traversal, parametros de verificador invalidos y una fila de ledger manipulada, y comprueba que todos son rechazados o detectados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor documenta unicamente resultados de verificacion local antes del release:

| Comprobacion | Resultado |
|---|---|
| `aevion_server.py --selftest` | exit 0, `SELFTEST_PASS` |
| `demo_attack_vs_kernel.py` | exit 0, `GENESIS_DEMO_PASS` (cartucho envenenado rechazado, traversal bloqueado, parametros de verificador invalidos rechazados, fila de ledger manipulada detectada en seq 1) |
| `python -m pytest -p no:cacheprovider tests -q` | `143 passed` |
| `verify_genesis.py` | exit 0, `GENESIS_VERIFY_PASS`; 48 ficheros Lean (7 Breakthrough Sprint + 41 004c) comprobados por el kernel, manifiesto y Merkle root verificados, sin tokens prohibidos ni axiomas fuera de la whitelist |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el repositorio no contiene pesos de modelo (tamano del repo: 0.0 GB).
- GPU recomendadas: no disponible; no se requiere GPU para el runtime descrito.
- Cabe en consumer GPU: no aplica, al no haber modelo de lenguaje que cargar.
- Opciones de despliegue: ejecucion directa con Python (`python aevion_server.py --selftest`, `python demo_attack_vs_kernel.py`, `python verify_genesis.py`, `python -m pytest -p no:cacheprovider tests -q`). El runtime no tiene dependencias de terceros. Para la emision y el replay de certificados Lean se requiere una toolchain local de Lean 4.34.1 (`LEAN_BIN` o `--lean`).
- Latencia y throughput estimados: no disponible. El gateway escucha en `127.0.0.1:8090` y despacha a un proponente local, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. El repositorio no contiene un modelo de lenguaje ni pesos, por lo que no hay una categoria de modelos comparables en parametros, contexto o rendimiento. Como referencia de categoria funcional (gateways locales compatibles con OpenAI), podrian citarse servidores de inferencia como vLLM, llama.cpp u Ollama, pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor limita el alcance: el techo de afirmacion es `LOCAL_FAIL_CLOSED_RUNTIME_AND_NARROW_LEAN_CERTIFICATES`; no se reclama garantia de seguridad, certificacion de terceros, aprobacion regulatoria ni verificacion formal de comportamiento arbitrario de IA.
- Los veredictos del runtime son `EVIDENCE_READY`, `HOLD` o `FAIL`; nunca `CERTIFIED`. `authority: NONE` y `promotion: HOLD`. La promocion o publicacion externa es una accion del propietario.
- Los certificados Lean son finitos y de alcance estrecho; no se afirma que resuelvan los problemas del Milenio de Clay ni que establezcan enunciados de limite continuo.
- La emision y el replay de certificados Lean dependen de una toolchain local de Lean 4.34.1; sin ella no se pueden ejecutar esas partes del flujo.
- No hay informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o de idioma, porque no existe un modelo de lenguaje en el repositorio.
- La licencia MIT permite uso comercial, pero la ausencia de pesos, benchmarks y documentacion de rendimiento impide evaluar el artefacto como modelo de IA en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo es 0.0 GB; no hay evidencia de adopcion externa ni de revision independiente.

## Enlaces

- Hugging Face: https://huggingface.co/aevionai/aevion-genesis
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
