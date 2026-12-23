# naiss-se/ting-nemotron35-8b-v2-ood

## Resumen

`naiss-se/ting-nemotron35-8b-v2-ood` es un modelo de decisión de 8.489.553.920 parámetros (aproximadamente 8,5B) desarrollado por el grupo NAISS-SE, derivado del modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16`. Se trata de un ajuste fino orientado a tareas de decisión administrativa en sueco, con especial énfasis en generalización fuera de dominio (OOD) y calibración de probabilidades. El modelo se distribuye en formato safetensors con código personalizado (`custom_code`) y requiere confiar en código remoto para su carga.

La propuesta técnica del modelo es un "souping" lineal conservador en el espacio de pesos entre el modelo base y una versión previa (`ting-nemotron35-8b-v1`) con un coeficiente alfa de 0,25, combinado con temperaturas de calibración congeladas e interpoladas linealmente en el archivo `decision.json`. Según la model card, este enfoque preserva la generalización zero-shot del modelo base mientras reduce el Expected Calibration Error (ECE) en un factor de 1,75 (de 0,0237 a 0,0135) y eleva la métrica Sel@90% hasta el 99,55%.

El modelo está etiquetado como "decision-model" y "system-one", lo que sugiere un diseño orientado a inferencia rápida de tipo Sistema 1 (respuestas directas sin razonamiento extendido), con soporte para sueco (`sv`) e inglés (`en`). Su relevancia radica en que aborda un nicho poco cubierto: la clasificación y decisión calibrada en dominios administrativos suecos no vistos durante el entrenamiento, con métricas de calibración explícitas (ECE, AURC) que son críticas en aplicaciones donde las probabilidades deben ser fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado como `ministral3` en los tags del Hub; modelo base Nemotron 3.5 Decision) |
| Parametros totales | 8.489.553.920 (~8,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors, presumiblemente BF16) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | open-model-data-workflow-1.1 (OpenMDW-1.1) |
| Formato de pesos | safetensors (tamano del repo: 17,0 GB) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` en la informacion proporcionada, salvo que los tags del Hub incluyen `ministral3`, lo que podria indicar la familia arquitectonica subyacente, aunque no se confirma en la model card. El modelo se presenta como un "decision-model" de tipo "system-one", es decir, orientado a decisiones directas y calibradas mas que a razonamiento multi-paso extendido.

El entrenamiento o ajuste descrito consiste en un souping lineal conservador en el espacio de pesos entre el modelo base y `ting-nemotron35-8b-v1` con alfa = 0,25, junto con temperaturas de calibracion congeladas e interpoladas linealmente en `decision.json`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El modelo fue entrenado y evaluado en el cluster NAISS Berzelius con GPUs NVIDIA H200 (Hopper).

## Capacidades

- Clasificacion y decision calibrada en dominios administrativos suecos, con probabilidades calibradas (ECE de 0,0135 en el benchmark ciego).
- Generalizacion fuera de dominio (OOD): evaluado en 6 dominios no vistos (A-F) con 2.700 preguntas y 200 casos WhatIf.
- Capacidad de respuesta a preguntas contrafactuales ("WhatIf"), con un 96,0% de acierto en el conjunto ciego.
- Soporte bilingue sueco-ingles (segun los metadatos de idioma).
- Selectividad calibrada: metrica Sel@90% del 99,55%, orientada a decidir cuando el modelo debe responder y cuando abstenerse.
- Actua como backbone Tier-1 dentro de la cascada `naiss-se/ting-cascade-v2`.
- No se documentan capacidades de generacion de codigo, matematicas, vision, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de solicitudes administrativas suecas: el modelo puede asignar solicitudes ciudadanas a categorias o tramites concretos con probabilidades calibradas (ECE bajo), lo que permite umbralizar la confianza y derivar casos dudosos a revision humana.
- Enrutamiento de consultas en atencion al ciudadano: gracias a su calibracion y a la metrica Sel@90%, puede decidir automaticamente que consultas responder y cuales escalar, reduciendo el coste de revision manual.
- Evaluacion de politicas publicas con preguntas contrafactuales: el soporte WhatIf (96,0% en el conjunto ciego) permite simular escenarios "que pasaria si" sobre normativa o criterios administrativos.
- Backbone de una cascada de decision: integrado como Tier-1 en `ting-cascade-v2`, atiende la mayoria de consultas y delega las dificiles a niveles superiores, optimizando coste y latencia.
- Auditoria de decisiones automatizadas: las probabilidades calibradas y las metricas ECE/AURC publicadas facilitan la trazabilidad y el cumplimiento en entornos donde se exige justificar el nivel de confianza de cada decision.
- Filtrado previo en pipelines de documentacion sueca: puede clasificar y priorizar documentos o expedientes antes de pasarlos a un modelo generativo mayor, actuando como primera etapa de bajo coste.

## Benchmarks y rendimiento

| Benchmark | SDB Score | Acc (%) | Macro-F1 (%) | ECE ↓ | AURC ↓ | Sel@90% | WhatIf (%) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Closed `Blind Audit v1` (6 dominios no vistos A-F, 2.700 Q + 200 WhatIf) | 97,21 | 96,33 | 95,91 | 0,0135 | 0,0019 | 99,55 | 96,0 |
| Open `SwedishDecisionBench v1` (5 agencias, 5.949 Q + 200 WhatIf) | 94,94 | 94,59 | 89,05 | 0,0118 | 0,0042 | 98,52 | 95,0 |

La model card afirma que el modelo es el "#1 single open-weight 8.5B model" en el `SwedishDecisionBench Blind Audit v1`. No se proporcionan resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,5B parametros en BF16, aproximadamente 17 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache. En cuantizacion de 8 bits, alrededor de 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: el modelo fue entrenado y evaluado en NVIDIA H200 (Hopper); para inferencia son adecuadas A100 80GB, H100 o H200 para BF16 sin cuantizar.
- Cabe en GPU de consumo: en cuantizacion 4 bits podria caber en GPUs de 8-12 GB (por ejemplo RTX 3060 12GB, RTX 4070), aunque no se confirma soporte de cuantizacion en la informacion disponible.
- Opciones de despliegue: no se documentan en la model card; al requerir `custom_code`, sera necesario usar `trust_remote_code=True` con transformers, y no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/ting-nemotron35-8b-v2-ood` | ~8,5B | no disponible | SDB Blind 97,21; Acc 96,33% | OpenMDW-1.1 | Hugging Face |
| `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (base) | ~8,5B | no disponible | ECE 0,0237 (referencia base en la card) | OpenMDW-1.1 | Hugging Face |
| `naiss-se/ting-nemotron35-8b-v1` | ~8,5B | no disponible | no disponible | OpenMDW-1.1 (presumible) | Hugging Face |
| `naiss-se/ting-cascade-v2` | no disponible | no disponible | SDB Blind 98,20; WhatIf 99,5% | no disponible | Hugging Face |

No se dispone de comparativas con modelos de proposito general (Llama, Mistral, Qwen) en la informacion proporcionada, ya que el modelo esta especializado en decision administrativa sueca y no se han publicado resultados en benchmarks estandar.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al estar especializado en dominios administrativos suecos, su comportamiento fuera de ese ambito no esta documentado.
- Riesgo de alucinacion: al ser un modelo de decision/clasificacion, el riesgo principal es una clasificacion erronea con confianza alta; la calibracion publicada (ECE 0,0135) mitiga este riesgo pero no lo elimina.
- Limitaciones de idioma: solo sueco e ingles; no se garantiza rendimiento en castellano ni en otras lenguas.
- Restricciones de licencia: OpenMDW-1.1 (open-model-data-workflow-1.1); es necesario revisar los terminos exactos para uso comercial, ya que la licencia se etiqueta como "other".
- Requiere `custom_code` y confianza en codigo remoto (`trust_remote_code=True`), lo que implica un riesgo de seguridad en entornos de produccion.
- El modelo base es de NVIDIA y el ajuste es de NAISS-SE; la atribucion y el cumplimiento de la licencia del modelo base son responsabilidad del usuario.
- No se documentan la longitud de contexto ni los formatos de cuantizacion soportados, lo que limita la planificacion de despliegue.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/ting-nemotron35-8b-v2-ood
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Cascada relacionada: https://huggingface.co/naiss-se/ting-cascade-v2
- Version previa: https://huggingface.co/naiss-se/ting-nemotron35-8b-v1
