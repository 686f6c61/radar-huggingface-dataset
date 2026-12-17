# callensxavier/jepa-leanlm-v3

## Resumen

JEPA-LeanLM v3 es un adaptador LoRA proyectado sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, desarrollado por el usuario callensxavier dentro del proyecto HiveMind. Su dominio declarado es el razonamiento formal en Lean 4, con incursiones en seguridad (CVE) y otros dominios cientificos mediante un esquema de fusion federada entre especialistas. El modelo aplica una restriccion algebraica de espacio nulo ortogonal (P_0 = I - V_0^T V_0) sobre las actualizaciones LoRA (Delta W = B A P_0), de modo que las direcciones de prosa de referencia permanecen invariantes y se evita el olvido catastrofico al especializar el modelo.

La relevancia del proyecto reside en su enfoque metodologico: verificacion formal en Lean 4 de los propios teoremas que garantizan la invariancia (T1-T26, sin `sorry`), evaluacion sobre MiniF2F-Test y ProofNet-Lean4 con GRPO, y publicacion de recibos de verificacion sobre repositorios reales. El autor reporta un Pass@8 del 12,5% en MiniF2F-Test para la variante de 7B (3,00x respecto al base) y un 98,0% de precision en CVE DPO, aunque estos datos provienen unicamente de la model card y no han sido replicados de forma independiente.

El modelo se distribuye bajo licencia AGPL-3.0, con un tamano de repositorio de 0,1 GB (compatible con pesos de adaptador o artefacto GGUF, no con un modelo completo de 7B en precision completa). El proyecto se declara entrenado en una NVIDIA Tesla T4 local y GPUs voluntarias de HiveMind.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA proyectado en espacio nulo ortogonal (ThinProjectedLoRALinear) |
| Parametros totales | 7,62B (variante principal); el autor menciona tambien una variante de 1,54B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (mencionada en el titulo del modelo); GGUF como artefacto de release |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | Adaptador LoRA proyectado y artefacto GGUF; `release_manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct y le superpone un adaptador LoRA cuya actualizacion de pesos se proyecta sobre el complemento ortogonal de un subespacio V_0 (Delta W = B A P_0, con P_0 = I - V_0^T V_0). El autor denomina a este mecanismo JEPA (por analogia con Joint Embedding Predictive Architectures) y afirma que garantiza que las direcciones de prosa de referencia queden algebraicamente invariantes, con una norma de Frobenius de B A V_0^T inferior a 1e-5. La propiedad se verifica formalmente en Lean 4 en el fichero `lean4/JepaLeanMMLeCunSpec.lean` con los teoremas T1-T24 (y T25-T26 en el repositorio HiveMind), todos sin `sorry`.

El entrenamiento combina datos de Lean 4 (yangky11/miniF2F-lean4, rahul3613/ProofNet-lean4) y de seguridad (CyberNative/Code_Vulnerability_Security_DPO), con optimizacion GRPO sobre el kernel P_0 y DPO para el dominio CVE. El autor reporta un corpus minado de 425 pares Lean 4 y una fase de RL Wave 2 pendiente. La fusion entre especialistas de dominio se describe mediante el teorema T23 (HiveMind Swarm Federated Fusion). No se especifican el numero total de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto tecnico y de codigo, heredada del modelo base Qwen2.5-Coder-7B-Instruct.
- Razonamiento formal en Lean 4: generacion y verificacion de teoremas y pruebas con Mathlib4 (v4.34.1 reportada).
- Resolucion de problemas de matematica formal (MiniF2F-Test, ProofNet-Lean4) mediante GRPO.
- Clasificacion y analisis de vulnerabilidades (CVE) con DPO, con 98,0% de precision reportada.
- Capacidades de agente y razonamiento multi-paso no documentadas explicitamente; el autor menciona despliegue en HiveMind y un embedder CPU sin VRAM en el puerto 8096.
- Soporte multilingue no disponible.
- Modo de razonamiento extendido (thinking) no disponible.
- Capacidades de vision o audio no disponibles.

## Casos de uso

- Asistencia en demostracion formal de teoremas en Lean 4: el modelo puede generar borradores de pruebas para Mathlib4 que luego se validan con `lake env lean`, reduciendo el tiempo de iteracion en proyectos de verificacion formal.
- Integracion en pipelines de CI para repositorios Lean: dado que el autor publica recibos de verificacion sobre PRs reales, el modelo puede usarse para proponer parches de pruebas y comprobar que no introducen `sorry` ni axiomas no deseados.
- Analisis de vulnerabilidades en revision de codigo: el adaptador entrenado con DPO sobre CVE puede clasificar fragmentos de codigo y priorizar hallazgos en herramientas de analisis estatico.
- Especializacion por dominio sin perdida de capacidades generales: gracias a la proyeccion P_0, el adaptador puede combinarse con otros especialistas (fisica, biologia, Rust/Verus) en un esquema de fusion federada, util para equipos que mantienen varios dominios sobre un mismo modelo base.
- Generacion de codigo asistida en entornos con recursos limitados: la variante NF4 y el embedder CPU sin VRAM permiten desplegar en una Tesla T4 con al menos 4.300 MiB libres, adecuado para prototipos en infraestructura modesta.
- Investigacion en metodos de adaptacion sin olvido: el modelo sirve como caso de estudio reproducible para evaluar tecnicas de proyeccion en espacio nulo y su verificacion formal, con artefactos publicados (paper, manifiesto SHA-256, recibos JSON).
- Evaluacion comparativa de razonamiento formal: util como baseline especializado en Lean 4 frente a modelos generalistas en tareas de MiniF2F y ProofNet.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Metrica | Valor reportado |
|---|---|
| MiniF2F-Test 7B P_0 GRPO Pass@8 | 12,5% (6/48, 3,00x respecto al base) |
| ProofNet-Lean4 | 3,1% |
| Run8F RankMe / LeanTrap AUROC | 106,2 / 0,9187 |
| Run7C 7B CVE DPO | 98,0% precision / 0,9741 AUROC |
| Pares Lean 4 minados | 425 |
| Teoremas verificados en HiveMind | 29/29 sin `sorry` (T1-T26) |
| PR #5 triangular-universal-optimality-lean | 4/4 teoremas sin `sorryAx` |
| PR #106 K3-DarkMatter | Lean v4.34.0 sin `sorry` |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica entrenamiento e inferencia en NVIDIA Tesla T4 con un minimo de 4.300 MiB libres; las pruebas multi-dominio se realizaron con al menos 6.675 MiB libres.
- GPU recomendadas: Tesla T4 como hardware de referencia; no se especifican A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada explicitamente; el requisito de ~4,3 GB sugiere que podria caber en GPUs de 8 GB o superiores con cuantizacion NF4, pero no hay datos de prueba.
- Opciones de despliegue: artefacto GGUF (compatible con llama.cpp y Ollama en principio), adaptador LoRA sobre Qwen2.5-Coder-7B-Instruct, y un embedder CPU sin VRAM en el puerto 8096 dentro de HiveMind. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-LeanLM v3 | 7,62B (base 7B + LoRA) | No disponible | Lean 4 + CVE, LoRA proyectado en espacio nulo | AGPL-3.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-7B-Instruct | 7,6B | 32K (segun documentacion publica de Qwen) | Codigo generalista | Apache 2.0 (segun documentacion publica de Qwen) | Hugging Face, ampliamente usado |
| DeepSeek-Prover (familia) | Variable (7B en algunas variantes) | No disponible | Demostracion formal en Lean | MIT en algunas variantes (no confirmado para todas) | Hugging Face |
| Goedel-Prover (familia) | Variable | No disponible | Demostracion formal en Lean 4 | No disponible | Hugging Face / GitHub |

La comparativa con DeepSeek-Prover y Goedel-Prover se ofrece solo como referencia de categoria; no se dispone de datos verificados en la informacion proporcionada para establecer comparaciones cuantitativas directas.

## Limitaciones y advertencias

- Los resultados de benchmarks (12,5% Pass@8 en MiniF2F, 98,0% en CVE DPO) proceden unicamente de la model card del autor y no han sido replicados de forma independiente; deben tratarse como no verificados.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso en servicios en red puede requerir la publicacion del codigo fuente derivado, lo que condiciona su adopcion en productos comerciales cerrados.
- El autor declara que la meta del 95% esta en estado "PARTIAL" (8 de 9 puertas de produccion superadas, bucle Wave 2 pendiente), por lo que el modelo no se presenta como una release final estable.
- El repositorio ocupa 0,1 GB, lo que sugiere que no contiene pesos completos del modelo base de 7B; es necesario descargar Qwen2.5-Coder-7B-Instruct por separado y aplicar el adaptador.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estas carencias dificultan evaluar su idoneidad en produccion multilingue o con contextos largos.
- El enfasis en verificacion formal en Lean 4 y en un esquema propietario de fusion (HiveMind) implica una curva de adopcion alta y dependencia de infraestructura propia del autor.
- Riesgo de alucinacion en generacion de pruebas: como en cualquier modelo de lenguaje aplicado a Lean, las pruebas generadas deben validarse siempre con el kernel de Lean antes de aceptarse.

## Enlaces

- Hugging Face: https://huggingface.co/callensxavier/jepa-leanlm-v3
- Repositorio GitHub HiveMind: https://github.com/xaviercallens/HiveMind
- PR #1149 HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #5 triangular-universal-optimality-lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #94 rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- PR #106 SocrateAI-Scientific-Agora-K3-DarkMatter: https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/pull/106
- PR #4 SocrateAI-Scientific-Genetic: https://github.com/xaviercallens/SocrateAI-Scientific-Genetic/pull/4
- DOI Zenodo: 10.5281/zenodo.24767491
- Dataset asociado: callensxavier/jepa-leanlm-v3-benchmark (en Hugging Face)
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
