# naiss-se/ting-nemotron35-8b-v2

## Resumen

`naiss-se/ting-nemotron35-8b-v2` es un modelo de decision de 8.489.553.920 parametros (aproximadamente 8,5B) desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden) y afinado sobre `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Su proposito es emitir decisiones calibradas en el ambito de la administracion publica sueca y el ambito legal, con salidas acompanadas de temperaturas de calibracion congeladas que se aplican en inferencia para obtener probabilidades fiables. El modelo se presenta como un "decision model" de tipo "system-one" bidireccional, orientado a tareas de clasificacion y decision administrativa en sueco e ingles.

Su relevancia actual radica en que ocupa la primera posicion entre los modelos open-weight en el benchmark `SwedishDecisionBench v1` con una puntuacion SDB de 96,73, una exactitud del 97,39%, un AURC de 0,0013 y un 99,65% de Sel@90%. Ademas, mantiene un rendimiento solido en un conjunto ciego de auditoria con seis dominios no vistos (96,23 SDB, 95,04% de exactitud), lo que sugiere capacidad de generalizacion fuera de los dominios de entrenamiento. Se construye mediante souping lineal en el espacio de pesos entre el modelo base y la version v1 con un coeficiente alpha de 0,55.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de NVIDIA-Nemotron-3.5-Decision-8B-BF16; se describe como bidireccional y de tipo "decision model") |
| Parametros totales | 8.489.553.920 (aproximadamente 8,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16 por el sufijo del modelo base) |
| Idiomas soportados | sueco (sv) e ingles (en) |
| Licencia | open-model-data-workflow-1.1 (OpenMDW-1.1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`; unicamente se indica que el modelo resultante es un "decision model" bidireccional de tipo "system-one", lo que sugiere un diseno orientado a decisiones rapidas y calibradas mas que a generacion abierta de texto largo. El modelo se obtiene mediante souping lineal en el espacio de pesos entre el modelo base y `naiss-se/ting-nemotron35-8b-v1` con un coeficiente alpha de 0,55, una tecnica de fusion de pesos que combina las capacidades de ambos checkpoints sin necesidad de reentrenamiento adicional.

El aspecto tecnico mas destacable es la calibracion: las temperaturas por tipo de salida (`choice` y `noul`) se congelan a partir del conjunto de desarrollo y se escriben de forma nativa en el fichero `decision.json`, aplicandose automaticamente en inferencia. Esto permite obtener probabilidades calibradas (ECE de 0,0083 en el benchmark abierto) sin necesidad de post-procesado adicional. El entrenamiento y la evaluacion se realizaron en el cluster NAISS Berzelius con GPU NVIDIA H200 (Hopper), financiado por la Knut and Alice Wallenberg Foundation. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Emision de decisiones calibradas con probabilidades fiables (ECE bajo) en tareas administrativas y legales.
- Clasificacion de tipo `choice` y `noul` con temperaturas de calibracion especificas por tipo, almacenadas en `decision.json`.
- Capacidad de absteccion o seleccion selectiva: Sel@90% del 99,65% en el benchmark abierto, lo que indica que el modelo puede identificar cuando no debe decidir con alta confianza.
- Razonamiento contrafactual ("WhatIf") con un 95,0% en el benchmark abierto y un 96,0% en la auditoria ciega.
- Soporte multilingue limitado a sueco e ingles.
- Integracion con un especialista LoRA (`specialist-skol-onh`) para enrutado en dominios concretos como Skolinspektionen y ÖNH, elevando la exactitud de ÖNH del 71,6% al 78,4%.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Tramitacion de solicitudes de estudios (CSN Studiemedel): el modelo alcanza un 99,7% de exactitud en este dominio, por lo que puede emplearse para clasificar y decidir solicitudes de ayudas al estudio con alto grado de automatizacion y probabilidades calibradas que permiten derivar los casos dudosos a revision humana.
- Gestion de recursos administrativos (ÖKS y ÖNH): con exactitudes del 94,4% y 71,6% respectivamente, el modelo puede asistir en la clasificacion de apelaciones administrativas; en el caso de ÖNH se recomienda combinarlo con el especialista `specialist-skol-onh` para alcanzar el 78,4%.
- Supervision escolar (Skolinspektionen Tillsyn): con un 90,4% de exactitud (90,7% con enrutado), es adecuado para triage de expedientes de inspeccion y priorizacion de casos.
- Analisis contrafactual de decisiones: la capacidad WhatIf del 95,0% permite evaluar como cambiaria una decision si se modificaran ciertos hechos o requisitos, util en formacion de funcionarios y en la revision de criterios.
- Sistemas de decision con absteccion selectiva: gracias a Sel@90% del 99,65%, el modelo puede integrarse en flujos donde solo emite decision cuando la confianza supera un umbral, derivando el resto a revision humana, lo que reduce el riesgo de errores en produccion.
- Auditoria y generalizacion a dominios nuevos: con un 95,04% de exactitud en la auditoria ciega sobre seis dominios no vistos, el modelo es apto para pilotos en nuevas areas de la administracion antes de un afinado especifico.
- Cascada de decision multi-tamano: como modelo de 8,5B dentro de la cascada `ting-cascade-v2` (4B → 8,5B → 31B), puede actuar como nivel intermedio para filtrar casos antes de recurrir a un modelo mayor.

## Benchmarks y rendimiento

| Benchmark | SDB Score | Acc (%) | Macro-F1 (%) | ECE ↓ | AURC ↓ | Sel@90% | WhatIf (%) |
|---|---|---|---|---|---|---|---|
| Open `SwedishDecisionBench v1` (5 agencias, 5.949 Q + 200 WhatIf) | 96,73 | 97,39 | 91,66 | 0,0083 | 0,0013 | 99,65 | 95,0 |
| Open `SwedishDecisionBench v1` (enrutado con `specialist-skol-onh`) | 96,73 | 97,56 | 91,47 | 0,0087 | 0,0014 | 99,61 | 95,0 |
| Closed `Blind Audit v1` (6 dominios no vistos A–F, 2.700 Q + 200 WhatIf) | 96,23 | 95,04 | 94,49 | 0,0199 | 0,0033 | 98,85 | 96,0 |

Exactitud por agencia en el benchmark abierto: CSN Studiemedel 99,7%; Förvaltning Nästa Steg 99,5%; ÖKS Överklagande 94,4%; Skolinspektionen Tillsyn 90,4% (90,7% con enrutado); ÖNH Överklagande 71,6% (78,4% con enrutado mediante `specialist-skol-onh`).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.489.553.920 parametros en BF16 se requieren aproximadamente 17 GB de VRAM solo para pesos, mas overhead de activaciones y contexto; el tamano del repositorio es de 17,0 GB.
- GPU recomendadas: el modelo se entreno y evaluo en NVIDIA H200; para inferencia en BF16 se recomienda al menos una GPU con 24 GB o superior (A100 40GB/80GB, H100, H200, L40S).
- Cabe en GPU consumer: si, en tarjetas con 24 GB o mas (RTX 4090, RTX 3090) en BF16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 16 GB o menos, aunque no se documentan formatos de cuantizacion especificos.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModel` y `AutoTokenizer` con `trust_remote_code=True` y `dtype=torch.bfloat16`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, y el uso de `custom_code` sugiere que puede requerir soporte especifico en el runtime.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-nemotron35-8b-v2` | 8,5B | no disponible | 96,73 SDB (open), 96,23 SDB (blind) | OpenMDW-1.1 | Hugging Face |
| `naiss-se/ting-nemotron35-8b-v2-ood` | 8,5B | no disponible | 97,21 SDB (blind) | OpenMDW-1.1 | Hugging Face |
| `naiss-se/ting-nemotron35-8b-specialist-skol-onh` | 8,5B (LoRA especialista) | no disponible | 78,4% en ÖNH | OpenMDW-1.1 | Hugging Face |
| `naiss-se/ting-cascade-v2` | cascada 4B → 8,5B → 31B | no disponible | 98,20 SDB (blind), 99,5% WhatIf | OpenMDW-1.1 | Hugging Face |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` | 8B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- El rendimiento es desigual por dominio: ÖNH Överklagande cae al 71,6% de exactitud, muy por debajo del resto de agencias; en dominios fuera de la administracion publica sueca no hay garantia de comportamiento.
- El modelo esta especializado en decision administrativa y legal en sueco; su uso para generacion abierta de texto, codigo o matematicas no esta documentado ni respaldado por benchmarks.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual en generacion libre; el modelo esta disenado para tareas de decision cerrada, no para respuestas abiertas.
- La licencia OpenMDW-1.1 es una licencia de modelo abierto con condiciones especificas; debe revisarse antes de uso comercial, especialmente por las obligaciones de atribucion derivadas del modelo base de NVIDIA.
- El modelo requiere `trust_remote_code=True` y contiene codigo personalizado (`custom_code`), lo que implica revisar el codigo remoto antes de ejecutarlo en entornos de produccion.
- La calibracion depende de las temperaturas congeladas en `decision.json`; si se modifica el entorno de inferencia o se re-cuantiza el modelo, la calibracion puede degradarse y deberia revalidarse.
- El benchmark principal (`SwedishDecisionBench v1`) es propio de NAISS, por lo que la comparacion con modelos externos no es directa.
- No se dispone de informacion sobre sesgos demograficos, linguisticos o de otro tipo, ni sobre el dataset de entrenamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un lanzamiento muy reciente y sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/ting-nemotron35-8b-v2
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Version OOD: https://huggingface.co/naiss-se/ting-nemotron35-8b-v2-ood
- Especialista Skolinspektionen / ÖNH: https://huggingface.co/naiss-se/ting-nemotron35-8b-specialist-skol-onh
- Cascada 4B → 8,5B → 31B: https://huggingface.co/naiss-se/ting-cascade-v2
- Leaderboards en vivo: https://ai.naiss.se/ting/leaderboard/
