# 9x25dillon/kgirl

## Resumen

`kgirl` (ID `9x25dillon/kgirl`) es un repositorio de Hugging Face publicado por el usuario `9x25dillon` que, según su model card, no contiene un modelo de pesos al uso, sino una plataforma completa de ingeniería autónoma, razonamiento intuitivo y computación científica verificada, diseñada para ejecutarse en local sobre hardware de consumo (una GPU de 8 GB de VRAM y una CPU de escritorio). La ficha del repositorio ocupa 0.0 GB, lo que indica que no se han subido pesos del modelo.

La plataforma se organiza en cuatro capas: superficies interactivas (CLI, TUI, consola web y daemon compartido con proxy MCP para Claude Code, Antigravity, Codex y Qwen Code), un harness cognitivo con memoria y razonamiento, modelos auto-evolutivos con puertas de validación estadística y una capa de verificación científica. Todo el estado se persiste en SQLite y las ediciones se registran en un journal con capacidad de deshacer.

Su relevancia actual radica en la propuesta de tratar la memoria, la identidad y las afirmaciones científicas como máquinas de estado auditables con niveles de evidencia explícitos (L0 a L3), en lugar de envoltorios sobre prompts sin estado. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo único: plataforma local-first con un modelo de lenguaje causal propio denominado TA-ULS v2 (RoPE, GQA, Flash SDPA, CausalKFP, EntropyReg, HRM) |
| Parametros totales | No disponible (el repositorio ocupa 0.0 GB y no publica pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se mencionan módulos MatrixLinear con `low_rank_svd`, `int4_outlier` e `int8_outlier` en la capa de evolución de sesión) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no se publican pesos en el repositorio) |

## Arquitectura y entrenamiento

La model card describe una plataforma en cuatro capas interconectadas. La capa 1 agrupa las superficies de interacción: CLI `python -m kgirl.harness` con subcomandos `nexus`, `chat`, `ui`, `console`, `agent`, `daemon` y `doctor`; TUI construida con Textual; consola web en localhost con SSE y protección CSRF (12 paneles en vivo); y un daemon compartido en socket `agent.sock` con permisos 0600 más un proxy MCP stdio para Claude Code, Antigravity, Codex y Qwen Code, con un único slot de GPU y un guardián de claims de fichero sobre SQLite.

La capa 2 es el harness cognitivo: Nexus para continuidad de trayectoria y enrutado System-1/System-2; Atlas y LiveOverlay para un grafo AST multi-repositorio con fusión RRF de BM25 y vectores (diff de símbolos en vivo de unos 3 ms); Holo, con almacenes vectoriales MatrixDB solapados y cadenas de hash SHA-256; Mind, con herramientas de escritorio, MPRIS2 y PipeWire; HELIX-9, con presupuestos de tokens contabilizados por proveedor y comprobación de citas; Jev e Intuition, con enjambres sandbox y rutinas System-1 sin LLM; Soup, Curator y Skills, con memoria Beta-utility, puertas LCB normales, QINCRS y forja de SKILL.md; y Metabolism con la Algorithmic Life Equation para dimensionar enjambres y tasas de olvido.

La capa 3 agrupa los modelos auto-evolutivos: TA-ULS v2, un LM causal con RoPE, GQA, Flash SDPA, CausalKFP, EntropyReg y HRM; Session Evolve, con destilación SFT, morfología de capacidad de brazo de control y MatrixLinear; TEMPER, una puerta estadística G0-G4 para intercambio de modelos basada en McNemar emparejado y comprobaciones de fuga; y Vessel más Resonance, con gramáticas CKA e invariantes de identidad byte-voice, dirección de confianza mediante Schmitt-trigger y métricas MF-DFA, H0 y PLL. La capa 4 corresponde a la verificación científica, que la model card no llega a detallar en la información disponible.

No se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Sí se indica que las extracciones estocásticas de los módulos nuevos se generan con un generador determinista basado en un mapa logístico caótico (ChaosRNG, r = 4, conjugado en arcoseno a U(0,1)) en lugar de `random` o `np.random`, con una excepción documentada en `python -m kgirl.life triage` (que usa `np.random.seed(0)` y `np.random.randn`, fichero `src/kgirl/life/__main__.py:74-78`) y en los fixtures de `data_analyzer`.

## Capacidades

- Edición autónoma de código con protección de secretos, coordinación de claims de fichero, análisis de riesgo AST y journal de deshacer en SQLite (`journal.db`).
- Consolidación de memoria con almacenes vectoriales solapados (Holo/MatrixDB) y cadenas de hash SHA-256.
- Evolución de modelos con destilación SFT y conmutación de pesos sujeta a puertas estadísticas (TEMPER, G0-G4).
- Verificación matemática y científica con niveles de evidencia explícitos L0 (medido en repositorio), L1 (validado en sustrato de referencia o derivado), L2 (hipótesis contrastable con barras pre-registradas) y L3 (motivación especulativa).
- Proxy MCP stdio para integrar la plataforma con Claude Code, Antigravity, Codex y Qwen Code.
- Enrutado System-1/System-2 y rutinas de intuición sin LLM.
- Enjambres de agentes sandbox (Jev/Meeseeks) y forja de skills en formato SKILL.md.
- Presupuestos de tokens versionados por proveedor (HELIX-9) con comprobación de citas.
- Ejecución local sin claves de API en la nube (las claves son opcionales).
- Reproducibilidad bit a bit en simulaciones, particiones y linajes evolutivos gracias a ChaosRNG.
- No se documentan capacidades de visión, audio ni multilingüismo.

## Casos de uso

- Desarrollo autónomo en local: el agente edita el repositorio con coordinación de claims de fichero y journal de deshacer, lo que permite revertir cambios de forma granular cuando el usuario trabaja en un equipo o en ramas concurrentes.
- Integración con Claude Code o Codex como backend local: el proxy MCP expone las herramientas de la plataforma y el daemon compartido serializa el acceso a una única GPU mediante un slot gate.
- Análisis de código a escala de repositorio: Atlas y LiveOverlay construyen un grafo AST con fusión RRF de BM25 y vectores, de utilidad para localizar símbolos con diffs en vivo de unos 3 ms.
- Consolidación de memoria en asistentes persistentes: Holo almacena vectores con cadenas de hash SHA-256 y los módulos Soup/Curator aplican memoria Beta-utility con puertas LCB para retener o descartar recuerdos.
- Verificación matemática y científica reproducible: los niveles L0-L3 permiten distinguir resultados medidos en repositorio de hipótesis contrastables, y ChaosRNG garantiza réplicas bit a bit de los experimentos.
- Evaluación de cambios de modelo en producción: TEMPER aplica pruebas de McNemar emparejadas y comprobaciones de fuga antes de promover un modelo nuevo, con retroceso automático si no supera las barras pre-registradas.
- Investigación sobre auto-evolución de modelos: la destilación SFT y la morfología de capacidad permiten experimentar con actualizaciones de pesos en hardware de 8 GB de VRAM sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona métricas propias del sistema (diff de símbolos de unos 3 ms, niveles de evidencia L0-L3, puertas TEMPER G0-G4) pero no incluye cifras comparables a MMLU, HumanEval o GSM8K, y el repositorio no contiene pesos que puedan evaluarse.

## Requisitos de hardware

- VRAM estimada: 8 GB según la model card, que especifica una GPU de 8 GB de VRAM más una CPU de escritorio como objetivo de ejecución de extremo a extremo.
- GPU recomendadas: no se enumeran modelos concretos; el requisito declarado es de 8 GB de VRAM. Cualquier tarjeta de gama media o superior con esa capacidad (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090) cumpliría el mínimo documentado.
- Cabe en GPU de consumo: sí, según el requisito declarado de 8 GB.
- Opciones de despliegue: Ollama (etiqueta `ollama` en los tags del repositorio) y TA-ULS propio; la model card menciona además un daemon compartido sobre `agent.sock` y un proxy MCP stdio, y la ejecución como librería Python 3.10 o superior.
- Latencia y throughput: no disponibles. El único dato de latencia es que el diff de símbolos en vivo de LiveOverlay se estima en unos 3 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad | Nota |
|---|---|---|---|---|---|---|
| kgirl | No disponible | No disponible | No disponible | Apache 2.0 | Repositorio Hugging Face, 0 descargas, 1 like, 0.0 GB | Plataforma local-first, no un modelo de pesos |
| Ollama (runtime) | No aplica | No aplica | No aplica | MIT | ollama.com | Motor de inferencia local citado en los tags |
| Claude Code / Codex (referencias MCP) | No disponible | No disponible | No disponible | No disponible | Servicios propietarios | Clientes con los que la plataforma se integra mediante MCP |

No se identifican en la información proporcionada modelos de pesos comparables del mismo autor o con el mismo nombre y tamaño, ya que el repositorio no publica pesos.

## Limitaciones y advertencias

- El repositorio ocupa 0.0 GB y no incluye pesos: no es posible descargar ni ejecutar un modelo preentrenado desde este repositorio.
- El pipeline no está definido y los idiomas soportados no están disponibles, lo que impide inferir comportamiento multilingüe.
- La model card advierte de que la unificación de la rama `main` es solo local (a fecha de 2026-12-04, `main` está 88 commits por delante de `origin/main`) mientras se mantiene un bloqueo de push del propietario; el código publicado puede no corresponder a la versión descrita.
- Las afirmaciones del repositorio están etiquetadas por niveles de evidencia (L0-L3). Muchas de las capacidades descritas son hipótesis contrastables (L2) o motivación especulativa (L3), no resultados medidos.
- Existe una excepción documentada al uso de ChaosRNG en `kgirl.life triage`, que recurre a `np.random.seed(0)` y `np.random.randn`; los fixtures de `data_analyzer` también usan `np.random`. Quien dependa de reproducibilidad bit a bit en esos caminos debe auditar el resultado.
- Riesgo de alucinación: al tratarse de una plataforma que orquesta LLMs externos (Claude Code, Codex, Qwen Code y otros clientes MCP), los errores de generación provienen de esos modelos subyacentes y no de módulos de esta plataforma; la model card no documenta tasas de alucinación ni mitigaciones en ese nivel.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se detallan restricciones adicionales ni excepciones de patentes más allá de las del propio texto de la licencia.
- No se documentan requisitos de entorno más allá de Python 3.10 o superior y el hardware indicado; la consola web requiere protección CSRF, que la model card indica estar endurecida pero no se especifica la versión de seguridad.
- Para producción en entornos compartidos, el uso de un único slot de GPU con un daemon compartido en `agent.sock` (permisos 0600) implica que los clientes se serializan; no se documentan mecanismos de escalado horizontal.

## Enlaces

- Hugging Face: https://huggingface.co/9x25dillon/kgirl
- Ollama: https://ollama.com
- Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Python: https://www.python.org/
- Documentación de determinismo del repositorio (referida en la model card): `docs/evolve/README.md`
- El resto de referencias (papers, blogs, repositorios y demos) no están disponibles en la información proporcionada.
