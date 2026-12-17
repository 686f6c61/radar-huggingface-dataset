# callensxavier/jepa-seclm-v1

## Resumen

JEPA-SecLM v1 es un adaptador LoRA proyectado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el autor callensxavier dentro del proyecto HiveMind. Su objetivo es especializar un modelo de codigo de 7.620 millones de parametros en tareas de ciberseguridad, en concreto la revision de vulnerabilidades CVE, la generacion de pruebas de concepto (PoC) y el parcheo de codigo vulnerable verificado con AddressSanitizer y UndefinedBehaviorSanitizer.

La innovacion tecnica principal es la restriccion de todas las actualizaciones LoRA al espacio nulo ortogonal ker(V_0) mediante la capa ThinProjectedLoRALinear (Delta W = B A P_0), con P_0 = I - V_0^T V_0. Segun el autor, esto garantiza que las direcciones de prosa de referencia permanezcan algebraicamente invariantes (norma de Frobenius de B A V_0^T inferior a 1e-5), lo que se traduce en ausencia de olvido catastrofico del conocimiento general del modelo base y permite componer especialistas de dominio de forma lineal.

El modelo se distribuye bajo licencia AGPL-3.0, con un repositorio de 0.1 GB que incluye pesos del adaptador, artefactos GGUF, un informe tecnico en LaTeX/PDF y recibos de verificacion de pruebas en proyectos reales. El autor reporta metricas internas como 95.0% de precision en un conjunto DPO de 200 casos CVE (AUROC 0.9375) y una mejora en Pass@8 de PoC ASan/UBSan del 37.5% al 75.0%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en espacio nulo ortogonal (ThinProjectedLoRALinear) |
| Parametros totales | 7.620 millones (7.62B) segun el titulo de la model card; tamano del repositorio 0.1 GB (adaptador + artefactos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (mencionado en el titulo del modelo); GGUF como artefacto de release |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador proyectado (.pt) y artefacto GGUF; manifiesto release_manifest.json con verificacion SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.62B parametros orientado a generacion de codigo. Sobre el se aplica un adaptador LoRA con una proyeccion ortogonal P_0 = I - V_0^T V_0 que confina las actualizaciones Delta W = B A P_0 al subespacio ker(V_0). El autor afirma que esta construccion esta verificada formalmente en Lean 4 (archivo lean4/JepaLeanMMLeCunSpec.lean, teoremas T1 a T24 sin sorry), con intrusion maxima medida de 1.57e-07 en las direcciones de referencia.

El entrenamiento combina tecnicas de DPO (Direct Preference Optimization) y GRPO (Group Relative Policy Optimization) sobre dos conjuntos de datos: CyberNative/Code_Vulnerability_Security_DPO y DetectVul/devign, complementados con 364 pares de seguridad extraidos de repositorios locales y casos parametricos CWE de los proyectos HiveMind y xPersonaShield. El autor indica que el entrenamiento se realizo en una NVIDIA Tesla T4 local con un minimo de 4.300 MiB de VRAM libre, y que existe un embedder compatible con CPU sin VRAM en el puerto 8096. El modelo se presenta como parte de un sistema federado (HiveMind Swarm Federated Fusion, teorema T23) que permite fusionar linealmente varios especialistas de dominio.

## Capacidades

- Generacion y analisis de codigo en el dominio de ciberseguridad, con enfasis en revision de vulnerabilidades CVE.
- Deteccion de vulnerabilidades y clasificacion de riesgo en codigo fuente (el autor reporta auditorias con risk_score=0 en repositorios publicos).
- Generacion de pruebas de concepto (PoC) para vulnerabilidades CWE en Python, verificadas con AddressSanitizer y UndefinedBehaviorSanitizer.
- Parcheo de codigo vulnerable con verificacion mediante oraculos ASan/UBSan.
- Razonamiento multi-paso orientado a tareas de auditoria y parcheo (el autor lo denomina "Patcher").
- Ajuste por preferencias (DPO) y optimizacion por politica (GRPO) para alinear respuestas de seguridad.
- Composicion con otros especialistas de dominio via HiveMind Swarm Federated Fusion (teorema T23).
- Capacidad de ejecucion en CPU sin VRAM mediante embedder compatible (puerto 8096).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada de pull requests en busca de vulnerabilidades: el modelo puede integrarse en un pipeline de CI/CD para analizar diffs y emitir un risk_score, tal como el autor reporta con PRSecurityScanner.audit_pull_request sobre cinco repositorios publicos con 0 hallazgos.
- Generacion de PoC para validacion de vulnerabilidades: en un flujo de bug bounty o pentesting interno, el modelo puede producir PoC en Python para CWEs concretos, con una tasa de exito Pass@8 del 75.0% reportada por el autor en pruebas ASan/UBSan.
- Parcheo asistido de codigo vulnerable: dado un fragmento con una vulnerabilidad conocida, el modelo propone un parche que se valida automaticamente con ASan/UBSan antes de abrir un PR, reduciendo el tiempo de remediacion.
- Triaje de avisos CVE: el modelo clasifica y prioriza avisos CVE con una precision reportada del 95.0% en un conjunto DPO de 200 casos (AUROC 0.9375), adecuado para colas de triaje en equipos de seguridad.
- Auditoria de repositorios completos: el autor reporta auditorias con risk_score=0 sobre los repositorios HiveMind y xPersonaShield, lo que sugiere uso en revisiones periodicas de codigo propio.
- Formacion y evaluacion de equipos de seguridad: el modelo puede generar ejercicios de parcheo y PoC verificables con oraculos ASan/UBSan, utiles en programas de entrenamiento internos.
- Composicion multi-dominio en HiveMind: al estar disenado para fusionarse linealmente con otros especialistas (fisica, biologia, Lean 4, Rust/Verus, cuantica), puede desplegarse como uno de los modulos de un sistema federado de agentes.

## Benchmarks y rendimiento

Los datos disponibles provienen exclusivamente de la model card del autor y no han sido verificados de forma independiente.

| Metrica | Valor medido |
|---|---|
| CVE_DPO_200_Acc / AUROC | 95.0% / 0.9375 |
| Wave2_Patcher_Composite / Pass@8 | 81.80/100 / 75.0% (frente a 37.5% inicial) |
| RankMe / Sym R@5 | 72.1 / 95.3% |
| Pares minados en corpus local | 364 (HiveMind security/router + xPersonaShield + CWE parametrico) |
| Max_P0_Intrusion | 1.57e-07 |
| Revisiones en repositorios publicos | 0 hallazgos / risk_score=0 en HiveMind y xPersonaShield |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base es de 7.62B parametros; en cuantizacion NF4 el peso ronda los 4-5 GB, y en GGUF Q4 aproximadamente 4.5 GB. El autor indica que el entrenamiento se realizo en una Tesla T4 con un minimo de 4.300 MiB de VRAM libre.
- GPU recomendadas: NVIDIA Tesla T4 (usada por el autor en entrenamiento e inferencia); el autor menciona verificacion en T4 con al menos 6.675 MiB de VRAM libre para el chequeo multi-dominio.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque el tamano del modelo base (7.62B) y la cuantizacion NF4/GGUF sugieren que podria caber en GPUs de consumo con al menos 8 GB de VRAM.
- Opciones de despliegue: el autor menciona un embedder compatible con CPU sin VRAM en el puerto 8096 y artefactos GGUF. No se especifican vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-SecLM v1 (este modelo) | 7.62B (adaptador sobre Qwen2.5-Coder-7B) | No disponible | Ciberseguridad CVE, PoC, parcheo | AGPL-3.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen2.5-Coder-7B-Instruct (base) | 7.62B | 32K (segun documentacion publica de Qwen) | Generacion de codigo general | Apache 2.0 (segun documentacion publica de Qwen) | Ampliamente disponible |
| Modelos especializados en seguridad comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con otros modelos especializados en seguridad no esta disponible en la informacion proporcionada. El modelo base Qwen2.5-Coder-7B-Instruct se incluye como referencia por ser el punto de partida del adaptador.

## Limitaciones y advertencias

- Los resultados reportados (95.0% en CVE DPO, 75.0% Pass@8 en PoC) provienen exclusivamente del autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica una adopcion practicamente nula y ausencia de validacion por la comunidad.
- La licencia AGPL-3.0 es copyleft fuerte: cualquier uso en red o distribucion de obras derivadas obliga a liberar el codigo fuente bajo la misma licencia, lo que puede ser incompatible con despliegues comerciales propietarios.
- El autor reporta un gap de 13.20 puntos respecto al objetivo de 95.0 en la metrica composite del Patcher (81.80/95.0), por lo que el rendimiento en parcheo no alcanza el objetivo declarado.
- El modelo esta especializado en ciberseguridad y puede degradar su rendimiento en tareas generales de codigo fuera de ese dominio, aunque el autor afirma ausencia de olvido catastrofico en prosa.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; se desconoce si el adaptador preserva el contexto nativo del modelo base.
- Riesgo de alucinacion en la generacion de PoC y parches: las salidas deben validarse siempre con oraculos automaticos (ASan/UBSan) antes de su uso en produccion.
- La documentacion del modelo incluye afirmaciones de verificacion formal en Lean 4 y teoremas T1-T24; estas afirmaciones no han sido auditadas de forma independiente en la informacion disponible.
- El modelo se presenta como parte de un ecosistema (HiveMind) con dependencias externas (repositorio GitHub, dataset benchmark-v1); su uso aislado puede requerir infraestructura adicional no documentada en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-seclm-v1
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- Dataset benchmark: callensxavier/jepa-seclm-benchmark-v1 (referenciado en la model card; URL no proporcionada)
- PR #5 en triangular-universal-optimality-lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #1149 en HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #94 en rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- PR #106 en SocrateAI-Scientific-Agora-K3-DarkMatter: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- PR #4 en SocrateAI-Scientific-Genetic: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
