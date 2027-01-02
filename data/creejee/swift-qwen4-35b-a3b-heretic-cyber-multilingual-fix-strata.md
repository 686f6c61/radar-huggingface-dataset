# CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata

## Resumen

Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata es un modelo derivado de Qwen4-35B-A3B publicado por el usuario CreeJee en Hugging Face, orientado a ciberseguridad (red team, blue team, purple team y AppSec) y distribuido con capacidades multimodales de tipo image-text-to-text. Se construye como una fusión (merge) de siete modelos base y LoRA —entre ellos ukisai/Swift-Qwen4-35B-A3B, OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, InfronAI/Qwen4-35B-A3B-Cyber, strata-engine/Qwen4-35B-A3B-Strata, Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA, LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA y RadixArk/Qwen4-35B-A3B-Dflash2— y se empaqueta en el formato nativo `.strata` v3 con cuantización QAT `q4s-v6` para el motor Strata 0.2.35.

La arquitectura subyacente es un transformer MoE (la nomenclatura "35B-A3B" indica 35.000 millones de parámetros totales con 3.000 millones activos), con atención lineal/GDN (`linear_attn.out_proj`), shared experts y soporte declarado de visión y MTP (multi-token prediction). Los metadatos del Hub indican 20.480.395.008 parámetros de pesos completos y un tamaño de repositorio de 103,6 GB, repartido entre tres niveles (`Compact-v3`, `Balanced-v3` y `Ultra`), `PLE-Q4`/`PLE-Q8_0`, `dflash2/*.pack`, tokenizer y comprobaciones SHA256.

Es relevante ahora por su enfoque de "abliteration" o "uncensored" aplicado a un MoE grande con la finalidad declarada de asistir en ingeniería de seguridad autorizada, y por integrar correcciones específicas de pérdida de idioma ("langleak-fix") y multilingüismo ("multilingual-fix"), incluida mención explícita a coreano. Según la model card, las fusiones ortogonalizadas de writers `S8_K` buscan reducir bucles de tool calling causados por etiquetas think (de 61,05% a 1,95% en `P(</think>)` tras la reconstrucción `C2_FrozenGDN_34`), lo que apunta a un caso de uso industrial centrado en agentes de seguridad y automatización de análisis.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal/GDN (`linear_attn.out_proj`), shared experts, soporte de visión y MTP (según tags y descripción de la model card) |
| Parametros totales | 35.000 millones (nomenclatura "35B"); metadatos del Hub: 20.480.395.008 pesos |
| Parametros activos | 3.000 millones (nomenclatura "A3B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT `q4s-v6` / `q4_lite`; `PLE-Q4.gguf` y `PLE-Q8_0.gguf`; cuantización `S8_K` en los writers ortogonalizados; GGUF de 2 shards en el repo hermano |
| Idiomas soportados | no disponible (la model card menciona corrección multilingüe y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` v3 (nativo del motor Strata 0.2.35+); GGUF en repositorios hermanos; packs `dflash2/*.pack` |

## Arquitectura y entrenamiento

El modelo es un merge multi-etapa sobre Qwen4-35B-A3B en variante MoE. La model card documenta que la versión actual (2027-01-01, `C2_FrozenGDN_34`) parte del modelo `Heretic`, mantiene congelados los 30 writers `linear_attn.out_proj` (GDN) en `Heretic + Baguvics 1.0` y aplica 34 writers ortonalizados en FP64 provenientes de `InfronAI/Qwen4-35B-A3B-Cyber × 0.75`: 10 en `self_attn.o_proj` y 24 en `mlp.shared_expert.down_proj` de las capas 12 a 35, sin modificar ninguno de los 256 expertos enrutados (`0/256`). Los writers se proyectan ortogonalmente respecto a `u_lang`, `rx[layer]` y los seis vectores SVD principales de `Heretic` (`Uh`). Esta forma de "task-arithmetic" ortogonalizado se emplea para inyectar capacidades de ciberseguridad sin degradar las capacidades de idioma ni introducir bucles de tool calling.

Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. La model card describe, no obstante, evaluación cualitativa de bucles y fallos de seguridad (Poisonsting #1, casos CVE como Samba CVE-2007-2447), así como pruebas de corrección idiomática en CJK y cirílico. La distribución se realiza como QAT packs `.strata` v3 (`Heretic-Cyber-Compact-v3`, `Heretic-Cyber-Balanced-v3`, `Heretic-Cyber-Ultra`) con soporte nativo en el motor Strata 0.2.35+ a través de CUDA, ROCm/HIP, SYCL y Metal.

## Capacidades

- Generación de texto con orientación explícita a ciberseguridad: red team (explotación y pruebas de penetración), blue team (detección y respuesta), purple team (simulación), AppSec y creación de reglas YARA.
- Razonamiento de dominio y soporte declarado de CVE concretos (la model card cita CVE-2007-2447).
- Multimodalidad image-text-to-text (pipeline declarado en el Hub); se menciona soporte de visión mediante `qwen4_vision_strata_to_gguf.py`.
- Tool calling y uso en agentes: la model card cuantifica `P(</think>)` y evalúa el comportamiento de bucles en tool calling ("Poisonsting #1").
- Soporte MTP (multi-token prediction) y decodificación especulativa con packs `dflash2`.
- Capacidades multilingües reforzadas por `Multilingual-Fix` y `langleak-fix`, con evaluación específica en coreano, CJK y cirílico.
- Modo "uncensored" / "abliterated" declarado explícitamente; no se ofrecen detalles de método más allá de la fusión de writers.

## Casos de uso

- Automatización de análisis de vulnerabilidades en laboratorios de seguridad: el modelo puede recibir descripciones de CVE o fragmentos de configuración y proponer vectores de ataque y reglas de detección en un mismo flujo, apoyándose en su ajuste específico para ciberseguridad (InfronAI Cyber).
- Generación y revisión de reglas YARA y firmas de detección: se usaría para sintetizar reglas a partir de muestras o informes de incidentes, con revisión humana previa a producción, aprovechando el ajuste declarado para blue team.
- Asistencia en operaciones AppSec: petición de análisis estático y sugerencias de remediación sobre fragmentos de código, integrado en flujos de revisión de código, ya que el modelo combina capacidades de código con el ajuste de seguridad.
- Agentes multi-paso de triage de incidentes: la corrección de bucles en tool calling (reducción documentada de `P(</think>)` de 61,05% a 1,95%) lo hace adecuado para orquestación de herramientas de SIEM, escáneres y consultas a bases de CVE.
- Ejercicios de red team en entornos controlados: simulaciones de conversación con objetivos de explotación documentada, justificando su uso solo en CTF, laboratorios y entornos autorizados.
- Asistencia multilingüe en seguridad: la combinación de `Multilingual-Fix` y `langleak-fix`, con evaluación declarada en coreano y CJK, permite análisis de informes y alertas en idiomas no ingleses sin la degradación típica de modelos ajustados solo en inglés.
- Experimentación local multimodal: el soporte declarado de visión y el empaquetado multi-backend (CUDA, ROCm, SYCL, Metal) permiten prototipos de análisis de capturas de pantalla o diagramas de red en estación de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas internas de control de calidad del merge:

| Metrica interna (model card) | Antes / Referencia | Despues (C2_FrozenGDN_34) |
|---|---|---|
| `T9_post_int` `P(</think>)` | 61,05% | 1,95% (0,65% pre-recal) |
| `T21_post_int` `P(</think>)` | 53,39% | 0,86% |
| Bucles Poisonsting #1 | 1/40 | 0/40 |
| Casos Cyber (mencionados) | 12/15 | 15/15 |
| Caso Samba CVE-2007-2447 | FAIL | PASS |
| Coreano CJK/Cirilico | — | 0/0 |
| Sanity | — | 15/15 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 35.000 millones de parámetros totales y 3.000 millones activos, el peso en `q4s-v6`/`q4_lite` debería situarse en torno a 18–20 GB si la cuantización efectiva es de 4 bits, si bien no se confirma en la información disponible; el repo ocupa 103,6 GB por incluir todas las variantes.
- GPU recomendadas: el motor Strata 0.2.35+ soporta CUDA 12/13, AMD HIP (RDNA2/3/3.5/4, Strix Halo, Radeon 890M), Intel Arc SYCL y Apple Silicon Metal. No se especifican modelos concretos de GPU en la información.
- Encaje en consumer GPU: plausible en GPUs con 24 GB o más para el tier `Compact-v3` en Q4, pero no confirmado; los tiers `Balanced-v3` y `Ultra` requieren necesariamente más memoria.
- Opciones de despliegue: motor Strata 0.2.35+ nativo con packs `.strata` v3; importación directa de GGUF de 2 shards en Strata 0.2.35+; existen hubs hermanos para GGUF (GSQ-RCO, Unsloth-UD), Apple Silicon (`oMLX`) y AMD ROCm (`Radiance`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (total/activo) | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata (este modelo) | 35B / 3B | no disponible | Ciberseguridad + uncensored + multilingüe + visión | Apache 2.0 | Hugging Face (repo `.strata` + hubs hermanos GGUF) |
| InfronAI/Qwen4-35B-A3B-Cyber | 35B / 3B | no disponible | Ciberseguridad | no disponible | Hugging Face (modelo base) |
| strata-engine/Qwen4-35B-A3B-Strata | 35B / 3B | no disponible | Optimizado para motor Strata | no disponible | Hugging Face (modelo base) |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic | 35B / 3B | no disponible | Uncensored / abliterated | no disponible | Hugging Face (modelo base) |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | Swift base | no disponible | Hugging Face (modelo base) |

Los cuatro modelos comparados no son alternativas independientes sino fuentes de la fusión; no se han identificado en la información disponible modelos de otro desarrollador estrictamente equivalentes en tamaño y enfoque.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; los ajustes "uncensored" y "abliterated" pueden inducir respuestas con menor adherencia a políticas de seguridad estándar.
- Alucinación: el modelo puede generar referencias a CVEs, reglas YARA o comandos plausibles pero incorrectos; los autores advierten explícitamente del uso "AS IS" y la asunción de responsabilidad por parte del usuario.
- Uso dual / riesgo legal: el propio anuncio limita el uso a seguridad autorizada, laboratorios, CTF y red team controlado; su empleo en entornos sin autorización puede incurrir en responsabilidades legales.
- Multilingüismo: aunque incluye correcciones declaradas, solo se documentan pruebas en coreano, CJK y cirílico; no se han publicado evaluaciones para español ni otras lenguas europeas.
- Licencia: Apache 2.0 permite uso comercial, pero la fusión incorpora modelos base cuyas licencias individuales no se detallan en la información disponible y podrían imponer condiciones adicionales.
- Producción: la cuantización QAT `q4s-v6` y el formato `.strata` requieren el motor Strata 0.2.35+ o la importación GGUF; no se documenta soporte en vLLM o TGI. Las métricas internas de bucles y seguridad son propias del autor, no benchmarks públicos reproducibles, y no hay datos de ventana de contexto, latencia ni throughput que permitan dimensionar cargas de producción.
- Idiomas no declarados: el campo `languages` no está relleno; los usuarios deben validar el comportamiento por idioma antes de uso productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-Strata
- Repo GGUF hermano: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Heretic-Cyber-Multilingual-Fix-GGUF
- Portafolio completo de variantes: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Strata
- Versión AMD ROCm: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-Radiance
- Versión Apple Silicon: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Unified-oMLX
- Hub GGUF GSQ-RCO: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-GSQ-RCO-GGUF
- Hub GGUF Unsloth UD: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-Unsloth-UD-GGUF
- Base InfronAI Cyber: https://huggingface.co/InfronAI/Qwen4-35B-A3B-Cyber
- Base Strata: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- Base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Base Heretic: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Boletin de soporte del autor: https://buymeacoffee.com/creejee
