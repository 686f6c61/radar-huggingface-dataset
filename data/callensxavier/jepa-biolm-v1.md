# callensxavier/jepa-biolm-v1

## Resumen

JEPA-BioLM v1 es un adaptador LoRA publicado en Hugging Face por el usuario callensxavier, construido sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct. El artefacto se enmarca en el proyecto HiveMind y se orienta a tareas de bioinformática y genomica computacional, con enfasis en la generacion y evaluacion de codigo BioPython y analisis topologico de datos (TDA) mediante la libreria GUDHI. La model card describe una variante v2 (JEPA-BioLM v2) con proyeccion en el espacio nulo ortogonal (`P_0 = I - V_0^T V_0`) para evitar olvido catastrofico, aunque el identificador del repositorio corresponde a v1.

El repositorio incluye un artefacto recomendado adicional, `dpo-v4-20261223/`, consistente en adaptadores LoRA entrenados con DPO sobre Qwen2.5-Coder-7B-Instruct en cuantizacion NF4. Este artefacto funciona como juez o ranker de soluciones candidatas, no como generador. En la evaluacion held-out de 36 clusters con control de longitud, los adaptadores alcanzan un AUROC de 0,740 a 0,746 frente a 0,572 del modelo base y 0,505 de la linea base basada solo en longitud.

La relevancia del proyecto radica en su propuesta metodologica: aplicar restricciones de proyeccion ortogonal a las actualizaciones LoRA para preservar el conocimiento del modelo base, junto con un protocolo de evaluacion con pre-registro, controles de longitud y verificacion formal en Lean 4. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, la documentacion mezcla resultados de versiones anteriores no comparables y no se proporcionan especificaciones completas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-7B-Instruct) con adaptadores LoRA proyectados en espacio nulo ortogonal (`Delta W = B A P_0`) |
| Parametros totales | 7B (modelo base Qwen2.5-Coder-7B-Instruct); tamano de adaptadores no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 (mencionado para el entrenamiento DPO v4); GGUF mencionado en artefactos de release; no se detallan otros formatos |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (tag del repositorio); GGUF mencionado en la model card; `.pt` mencionado para el checkpoint `jepa_bio_v2_7b_p0.pt` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. Sobre el se aplican adaptadores LoRA con una restriccion de proyeccion: `ThinProjectedLoRALinear` impone que la actualizacion de pesos `Delta W = B A P_0` quede confinada al espacio nulo ortogonal `ker(V_0)`, donde `P_0 = I - V_0^T V_0`. El objetivo declarado es que las direcciones de prosa de referencia permanezcan algebraicamente invariantes (`||B A V_0^T||_F < 10^-5`) y que multiples especialistas de dominio puedan componerse de forma lineal mediante HiveMind Swarm Federated Fusion. Esta propiedad se presenta como verificada formalmente en Lean 4 con los teoremas T1 a T24 sin `sorry`.

El entrenamiento del artefacto v2 incluye una fase de GRPO de dos turnos sobre tareas de BioPython 1.88 y GUDHI 3.13.0, con un corpus minado local de 300 pares de los datasets SocrateAI-Scientific-Genetic y Epigenetics. Tambien se menciona el uso de los datasets InstaDeepAI/nucleotide_transformer_downstream_tasks_revised y SocrateAI-Scientific-Genetic. El adaptador DPO v4 se entreno con DPO normalizado, beta 0,5, learning rate 2e-5, label smoothing 0,05, 400 pasos y 306 pares de entrenamiento, en tres semillas, sobre Qwen2.5-Coder-7B-Instruct en NF4. El entrenamiento se realizo en una NVIDIA Tesla T4 local, con un minimo de 4.300 MiB de VRAM libre como requisito de gobierno de hardware.

## Capacidades

- Evaluacion y ranking de soluciones candidatas (el artefacto DPO v4 actua como juez, no como generador): distingue soluciones validas de cuasi-aciertos.
- Generacion de codigo en el dominio de bioinformatica: BioPython 1.88 para manipulacion de secuencias, ORFs y calculo de puntos isoelectricos.
- Analisis topologico de datos con GUDHI 3.13.0 (TDA).
- Razonamiento multi-turno en tareas de dos turnos (Turn-1 y Turn-2), segun la evaluacion Pass@8 reportada.
- Contribucion a proyectos formales en Lean 4 (teoremas `PSR_4`, `PSR_5` en Lean v4.34.1).
- Verificacion contra oraculos de proofreading (`proofreading_oracle_passed=True` reportado sobre un modelo biolm_15B).
- Compatibilidad con capacidades del modelo base Qwen2.5-Coder-7B-Instruct (generacion de texto y codigo general), aunque no se documenta especificamente.
- Capacidades multilingues: no disponibles.
- Soporte de tool calling: no documentado en la informacion proporcionada.

## Casos de uso

- **Evaluacion automatizada de soluciones genomicas**: el adaptador DPO v4 puede actuar como juez para rankear respuestas candidatas en tareas de BioPython y TDA, con un AUROC held-out de 0,740-0,746 frente a 0,572 del modelo base, lo que permite filtrar cuasi-aciertos antes de validacion humana.
- **Generacion de scripts de analisis de secuencias**: el modelo ha sido entrenado sobre tareas BioPython 1.88 y reporta 8/8 en Pass@8 sobre tareas held-out, por lo que resulta adecuado para asistir en la escritura de pipelines de manipulacion de ADN y proteina.
- **Calculo de topologia de datos con GUDHI**: para proyectos que requieren persistencia homologica y analisis de filtración, el modelo esta afinado especificamente sobre GUDHI 3.13.0 y puede generar fragmentos de codigo TDA.
- **Integracion en pipelines de codigo con verificacion formal**: los adaptadores se han aplicado a PRs reales en repositorios Lean y Rust (HiveMind PR #1149, rusty-SUNDIALS PR #94), por lo que pueden integrarse en flujos de revision con test automatico y oraculos.
- **Aprendizaje federado de especialistas sin olvido**: la proyeccion en espacio nulo permite entrenar adaptadores de nuevos dominios sin degradar el conocimiento del modelo base, lo que facilita la especializacion incremental en un despliegue multi-equipo.
- **Despliegue ligero en hardware modesto**: el proyecto declara ejecucion en T4 con 4.300 MiB de VRAM y compatibilidad con embedder CPU sin VRAM, lo que lo hace viable para prototipado en equipos de investigacion con recursos limitados.
- **Evaluacion reproducible con pre-registro**: el protocolo de evaluacion con pre-registro, control de longitud e intervalos de confianza bootstrap por cluster es reutilizable como plantilla metodologica para proyectos de investigacion que quieran evitar atajos espurios.

## Benchmarks y rendimiento

Resultados del artefacto DPO v4 (23 de diciembre de 2026) sobre 36 clusters held-out con candidatos de longitud neutra (`candidates_v3`):

| Modelo / condicion | AUROC |
|---|---|
| Adaptador DPO v4, semilla 1 | 0,740 |
| Adaptador DPO v4, semilla 2 | 0,741 |
| Adaptador DPO v4, semilla 3 | 0,746 |
| Modelo base Qwen2.5-Coder-7B-Instruct | 0,572 |
| Linea base solo longitud | 0,505 |
| Delta semilla 1 vs base (IC bootstrap 95 %) | +0,168 [0,111; 0,235] |
| Delta semilla 1 vs solo longitud (IC bootstrap 95 %) | +0,236 [0,179; 0,301] |

Resultados de la version v2 (5 de diciembre de 2026, previos al control de longitud y declarados no comparables con los anteriores):

| Metrica | Valor reportado |
|---|---|
| Pass@8 en Turn-1 y Turn-2 held-out | 100,0 % / 100,0 % (8/8) |
| Puntuacion compuesta | 94,84 / 100 |
| RankMe y Sym R5 | 54,62 / 65,62 % (pico iter2 80,47 %) |
| Zero forgetting (Wiki / Lamb / norma P_0) | +0,00093 / +0,00047 / 4,12e-07 |
| Pares minados del corpus local | 300 |
| Verificacion GPU T4 sobre biolm_15B | `proofreading_oracle_passed=True` |
| PR #4 en SocrateAI-Scientific-Genetic | 9/9 teoremas Lean (0 `sorryAx`) y 25/25 pytest PASS |

Advertencia del autor: los resultados de v1 a v3 en DPO estaban mayoritariamente influidos por un atajo de longitud; v4 es el primer resultado que supera el control de longitud. El criterio pre-registrado se cumple (cotas inferiores de IC por encima de cero frente a base y frente a solo-longitud, ganancia >= +0,01, y ganancias positivas en las semillas 2 y 3).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento se realizo en NVIDIA Tesla T4 con un minimo de 4.300 MiB de VRAM libre. El adaptador DPO v4 se entreno sobre Qwen2.5-Coder-7B-Instruct en cuantizacion NF4, lo que reduce la huella de memoria respecto a pesos BF16.
- GPU recomendadas: Tesla T4 es la unica GPU mencionada en la model card. Para el modelo base de 7B en precision completa serian necesarias GPUs de mayor VRAM (no documentado).
- Cabida en GPU de consumo: no se documenta explicitamente; por las cifras de VRAM mencionadas, cabe en T4 y probablemente en GPUs de consumo con >= 8 GB en cuantizacion de 4 bits, aunque no se proporciona confirmacion del autor.
- Opciones de despliegue: GGUF para inferencia local; compatibilidad con embedder CPU sin VRAM en el puerto 8096; el proyecto menciona un torch-free project scanner. No se documenta soporte para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Entrenamiento: NVIDIA Tesla T4 con governance de 4.300 MiB de VRAM libre minimo, y GPUs voluntarias de la red HiveMind.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JEPA-BioLM v1 / adaptador DPO v4 | 7B (base Qwen2.5-Coder-7B-Instruct) + adaptadores LoRA | No disponible | AUROC 0,740-0,746 en tarea de juez de soluciones genomicas | AGPL-3.0 | Hugging Face (0 descargas, 0 likes en la fecha de consulta) |
| Qwen/Qwen2.5-Coder-7B-Instruct (base) | 7B | No documentado en esta informacion | AUROC 0,572 en la misma tarea de juez | No disponible en esta informacion | Ampliamente disponible; modelo de referencia |
| Nucleotido Transformer (referencia de datos, InstaDeepAI/nucleotide_transformer_downstream_tasks_revised) | No disponible | No disponible | No disponible en esta informacion | No disponible | Disponible como dataset, no como modelo comparable directo |
| Modelos de codigo general de 7B (por ejemplo, familia CodeLlama o DeepSeek-Coder) | 7B | No disponible | No disponible en esta informacion | No disponible | No evaluados en esta tarea especifica |

La comparativa se limita a los datos proporcionados: el unico punto de comparacion con cifras medidas es el modelo base Qwen2.5-Coder-7B-Instruct y la linea base de solo longitud. No hay benchmarks publicados que comparen este adaptador con otros modelos de bioinformatica en la informacion disponible.

## Limitaciones y advertencias

- El artefacto DPO v4 es un juez o ranker, no un generador: no debe emplearse para producir soluciones, solo para evaluarlas y ordenarlas.
- La receta es unica (un solo protocolo DPO), lo que limita la generalizacion de los resultados.
- El conjunto de entrenamiento es pequeno (306 pares) y algunos clusters held-out aparecieron en la validacion interna anterior, segun admite el propio autor.
- No existe test de regresion en otros dominios; la validez fuera de genomica y TDA no esta establecida.
- El historial de versiones anterior (DPO v1-v3 y los resultados v2 del 5 de diciembre) estaba contaminado por un atajo de longitud; las cifras del 100 % Pass@8 y 94,84/100 no son comparables con las de v4 y no deben citarse como rendimiento vigente.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y puede ser restrictiva para uso comercial propietario.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado; al derivar de un modelo de codigo general y no publicarse evaluaciones de seguridad ni de calibracion, debe asumirse riesgo no medido.
- Idiomas soportados: no disponibles; no se documenta soporte multilingue distinto del modelo base.
- Longitud de contexto: no disponible, por lo que no puede planificarse su uso en conversaciones o documentos largos sin verificar en el modelo base.
- Estado del repositorio: cero descargas y cero likes en la fecha de consulta; el proyecto no ha sido validado de forma independiente por la comunidad.
- Las afirmaciones de verificacion formal en Lean 4 y de cero olvido deben tratarse como declaraciones del autor hasta que terceros reproduzcan los recibos publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/callensxavier/jepa-biolm-v1
- Repositorio GitHub del proyecto HiveMind: https://github.com/xaviercallens/HiveMind
- PR #1149 en HiveMind: https://github.com/xaviercallens/HiveMind/pull/1149
- PR #5 en triangular-universal-optimality-lean: https://github.com/xaviercallens/triangular-universal-optimality-lean/pull/5
- PR #94 en rusty-SUNDIALS: https://github.com/xaviercallens/rusty-SUNDIALS/pull/94
- Dataset de benchmark del proyecto: dataset `callensxavier/jepa-biolm-benchmark-v1` (carpeta `candidates_v3/`)
- Dataset InstaDeepAI/nucleotide_transformer_downstream_tasks_revised
- Dataset SocrateAI-Scientific-Genetic
- Zenodo JEPA-X y GWAYA v2.2.0: DOI 10.5281/zenodo.25561187
- Zenodo Honest Progress Ledger v3.9.0: concepto 10.5281/zenodo.25445978
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
