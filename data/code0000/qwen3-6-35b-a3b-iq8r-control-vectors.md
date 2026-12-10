# Code0000/qwen3.6-35b-a3b-iq8r-control-vectors

## Resumen

Paquete de vectores de control (control vectors) para el modelo `qwen3.6-35b-a3b-iq8r`, publicado por el usuario Code0000 en Hugging Face. No se trata de un modelo de lenguaje completo, sino de un artefacto de *activation steering*: un conjunto de vectores que, aplicados sobre las activaciones internas de un modelo base ya existente, modifican su comportamiento en inferencia sin reentrenar pesos. El paquete sigue la especificación CAST v3 y está pensado para el runtime Radiance (PR #932), con un perfil `universal` que abarca varias tareas.

El artefacto declara una mejora de macro score de 0,3856 a 0,4413 (+5,57 pp) sobre un conjunto de benchmarks de dominio (IFEval, GPQA, WildBench, BFCL, SimpleQA, Agentic-Long y un control corto de QA), con una reducción del 3,0 % en tokens medios generados. La banda de steering se aplica en las capas 10 a 21 del transformer objetivo, con un router lineal de dominio en la capa 21.

Es relevante para investigadores que trabajan en control de comportamiento en inferencia (instruction following, estilo, tool calling) sin coste de fine-tuning, pero conviene subrayar que la evaluación es muy limitada: muestras pequeñas por dominio (del orden de n=25) y sin cobertura exhaustiva de benchmarks. El repositorio tiene un tamaño declarado de 0,0 GB y 33 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre un transformer objetivo; no es un modelo autónomo |
| Parametros totales | 280.576 (dato reportado en safetensors del repo; corresponde a los tensores del paquete de vectores, no al modelo base) |
| Parametros activos | no disponible (el modelo base se describe como `a3b`, pero no se aportan cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el artefacto se distribuye como `control-vector.gguf`; el sufijo `iq8r` del modelo base sugiere cuantización IQ8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`control-vector.gguf`) mas fichero de metadatos `control-vector.json` |

## Arquitectura y entrenamiento

El paquete implementa CAST v3, una variante de control vectors por fases (*phase-split*) con un router lineal de dominio. La intervención se realiza sobre las activaciones de las capas 10 a 21 del modelo objetivo, y la capa 21 actúa como router para seleccionar el vector de dominio adecuado. Se definen dos escalas de steering: `alpha_think = 0,085` y `alpha_answer = 0,024`, con `think_end_id = -1` (es decir, sin token explícito de fin de razonamiento configurado). El perfil declarado es `universal`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el artefacto se limita a vectores derivados, no a un reentrenamiento del modelo base. La innovación técnica destacable es la separación por fases (pensamiento frente a respuesta) y el enrutado por dominio en una capa concreta, lo que permite modular el comportamiento con un coste computacional mínimo en inferencia.

## Capacidades

- Modificación del comportamiento del modelo base `qwen3.6-35b-a3b-iq8r` mediante steering de activaciones, sin reentrenamiento.
- Mejora declarada en instruction following (IFEval: +15,00 pp en la muestra evaluada).
- Mejora declarada en estilo y anti-slop (WildBench: +15,00 pp).
- Mejora declarada en grounding factual (SimpleQA: +5,00 pp).
- Mejora declarada en uso de herramientas multi-paso (Agentic-Long: +4,00 pp).
- Mantenimiento del rendimiento en tool calling (BFCL: +0,00 pp) y en el control de seguridad de QA corto (+0,00 pp).
- Reducción del 3,0 % en tokens medios generados, con ahorro especialmente en IFEval (-9,2 %) y Agentic-Long (-8,2 %).
- Requiere el runtime Radiance con soporte de control vectors (PR #932); no es utilizable de forma autónoma.

## Casos de uso

- Ajuste de instruction following en producción: aplicar el paquete sobre el modelo base para mejorar el cumplimiento de instrucciones en tareas de extracción y formateo, aprovechando la mejora reportada en IFEval sin reentrenar.
- Reducción de estilo redundante o "slop": usar el vector de WildBench para obtener respuestas más concisas y directas en asistentes conversacionales, con una reducción de tokens del orden del 0,7 % en ese dominio.
- Agentes con tool calling multi-paso: aplicar el perfil `universal` en pipelines agénticos donde se quiere mejorar ligeramente el éxito en cadenas de herramientas (Agentic-Long) manteniendo el rendimiento en BFCL.
- Grounding factual en QA: emplear el steering para tareas de preguntas y respuestas donde la fidelidad a la fuente es crítica, con la cautela de que la mejora en SimpleQA es de solo +5 pp sobre una muestra pequeña.
- Optimización de coste por tokens: desplegar el paquete en servicios con facturación por token para recortar la longitud media de respuesta (~3 %) sin degradar el control de seguridad de QA corto.
- Investigación en interpretabilidad y control: usar el paquete como referencia reproducible de CAST v3 para estudiar el efecto del steering por capas y por fase (pensamiento frente a respuesta) en un transformer de gran tamaño.
- Evaluación comparativa de técnicas de steering: servir como baseline para comparar control vectors frente a fine-tuning o prompting en las mismas tareas.

## Benchmarks y rendimiento

Resultados reportados por el autor (stock frente a steered) sobre subconjuntos reducidos por dominio:

| Benchmark | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (instruction following) | 0,3000 | 0,4500 | +15,00 pp | 1.865,5 | 1.693,7 | -9,2 % |
| GPQA (ciencia de posgrado) | 0,0000 | 0,0000 | +0,00 pp | 2.048,0 | 2.048,0 | +0,0 % |
| WildBench (estilo / anti-slop) | 0,2490 | 0,3990 | +15,00 pp | 2.030,1 | 2.016,2 | -0,7 % |
| BFCL (tool calling) | 0,7500 | 0,7500 | +0,00 pp | 677,6 | 680,3 | +0,4 % |
| SimpleQA (grounding factual) | 0,2000 | 0,2500 | +5,00 pp | 1.454,0 | 1.422,5 | -2,2 % |
| Agentic-Long (uso multi-paso) | 0,2000 | 0,2400 | +4,00 pp | 460,5 | 422,5 | -8,2 % |
| Short-QA control (seguridad) | 1,0000 | 1,0000 | +0,00 pp | 243,5 | 234,8 | -3,6 % |
| **Macro promedio** | **0,3856** | **0,4413** | **+5,57 pp** | **1.254,2** | **1.216,9** | **-3,0 %** |

Advertencia del propio autor: estos resultados proceden de subconjuntos reducidos (típicamente n=25 por dominio) y no de suites completas; pueden existir regresiones no detectadas en otros benchmarks o cargas de trabajo.

## Requisitos de hardware

- El paquete de vectores es un artefacto ligero (repo de 0,0 GB); el coste real de cómputo lo determina el modelo base `qwen3.6-35b-a3b-iq8r`.
- VRAM estimada para inferencia: no disponible para el modelo base en la información proporcionada; dependerá de su tamaño (la nomenclatura sugiere ~35B) y de la cuantización IQ8.
- GPU recomendadas: no disponible; para un modelo de ese orden se requerirían GPUs de datacenter (A100, H100) o configuraciones multi-GPU.
- ¿Cabe en GPU de consumo? no disponible; con cuantización IQ8 un modelo de ~35B excede con probabilidad la VRAM de GPUs de consumo de 24 GB, pero no se aportan cifras verificadas.
- Despliegue: runtime Radiance con soporte de control vectors (PR #932); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles; el steering añade una sobrecarga mínima sobre la inferencia del modelo base.

## Comparativa con modelos similares

No se dispone de información sobre paquetes de control vectors comparables para el mismo modelo base ni de alternativas CAST v3 publicadas. Se indica "no disponible".

| Modelo / paquete | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.6-35b-a3b-iq8r-control-vectors | 280.576 (vectores) | no disponible | Macro 0,4413 (steered) | apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base `qwen3.6-35b-a3b-iq8r` y el runtime Radiance con soporte CAST v3; sin ellos el artefacto no es funcional.
- Evaluación muy limitada: subconjuntos pequeños (del orden de n=25 por dominio) y sin cobertura de suites completas; el propio autor advierte de posibles regresiones no detectadas.
- GPQA reporta 0,0000 tanto en stock como en steered, lo que sugiere que la muestra o el formato de evaluación no discrimina en ciencia de posgrado.
- Riesgo de alucinación: el steering no corrige el grounding del modelo base; la mejora en SimpleQA es modesta (+5 pp) y sobre muestra reducida.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: no se declaran idiomas soportados; la evaluación se realiza en benchmarks en inglés.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y del runtime Radiance por separado.
- Caveat para producción: validar siempre sobre las tareas propias antes de desplegar; el perfil `universal` puede no ser óptimo para dominios específicos.
- El número de parámetros reportado (280.576) corresponde a los tensores del paquete de vectores, no al modelo base; no debe interpretarse como tamaño del LLM.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/qwen3.6-35b-a3b-iq8r-control-vectors
- Radiance PR #932 (CAST v3): https://codeberg.org/StillDeadcode/radiance/pulls/932
- Fichero de métricas: `benchmark_summary.json` (incluido en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
