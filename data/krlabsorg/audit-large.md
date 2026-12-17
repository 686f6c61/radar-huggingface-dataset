# KRLabsOrg/audit-large

## Resumen

audit-large es un modelo de 4.000 millones de parametros desarrollado por KR Labs (KRLabsOrg) para auditar la salida de asistentes y agentes de IA. Su funcion no es generar texto, sino marcar con offsets de caracteres exactos los fragmentos problematicos de una respuesta: alucinaciones tipadas (contradiccion, adicion no soportada, referencia fabricada), omisiones respecto al contexto recuperado, citas que no respaldan la afirmacion, contenido toxico, inyecciones de prompt y datos personales. Tambien extrae las evidencias que sustentan una respuesta dentro de documentos largos.

Tecnicamente es un modelo de token-classification construido sobre el tronco congelado `vllm-sr/d3-mini` (4B, basado en Qwen3.5-4B) al que se le anaden adaptadores LoRA entrenados, uno por cada tipo de comprobacion. El tronco conserva intacta su capacidad de responder preguntas de decision (veredictos de citation y sufficiency, deteccion de inyeccion) mientras los adaptadores anaden la ruta de marcas de span. El repositorio ocupa 3,1 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque las auditorias de RAG y de agentes necesitan senalar las palabras concretas del fallo, no solo devolver una puntuacion global, y porque permite ejecutar varios tipos de comprobacion sobre la misma entrada con un unico modelo. Segun la model card, reporta 73,11 de span-F1 en el test de LettuceDetect v2 (10.698 filas) y esta orientado a auditorias offline donde prima la precision sobre la latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con tronco congelado `vllm-sr/d3-mini` (base Qwen3.5-4B) mas adaptadores LoRA por tarea |
| Parametros totales | 4B (segun la model card: "4B KR Labs audit model") |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles, aleman, multilingue (extraccion de evidencia evaluada en 19 idiomas de ACL-Verbatim) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (libreria `transformers`; repo de 3,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `vllm-sr/d3-mini`, un modelo de decision de 4B construido sobre Qwen3.5-4B que se mantiene congelado. Sobre ese tronco se entrena un adaptador LoRA independiente por cada tipo de comprobacion de spans: deteccion de alucinaciones tipadas, omisiones, extraccion de evidencia, extraccion de campos con etiquetas abiertas y spans de contenido toxico, entre otros. La ruta de decision (preguntas de tipo `choice`, `noul` y `score` con probabilidades) la responde el tronco sin adaptadores activos, por lo que las respuestas de decision no se ven alteradas por el entrenamiento de los adaptadores.

El entrenamiento se realizo sobre datasets propios y publicos: `KRLabsOrg/lettucedect-code-hallucination`, `KRLabsOrg/lettucedect-prose-hallucination`, `KRLabsOrg/verbatim-spans`, `KRLabsOrg/tool-output-extraction-swebench`, `ToxicityPrompts/PolyGuardMix` y `heegyu/toxic-spans`. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion destacable es el diseno de "System One request": una peticion con un `state` (texto o partes nombradas como question, context y answer) y preguntas nombradas, donde cada pregunta de span se enruta al adaptador que determinan sus etiquetas y las preguntas de decision van al tronco. Los adaptadores de vela3-mini se reutilizan sin cambios para etiquetas abiertas y para alucinaciones en descripciones de imagenes.

## Capacidades

- Deteccion de spans de alucinacion con tipado: contradiccion, adicion no soportada y referencia fabricada.
- Deteccion de omisiones: marca en el contexto los fragmentos que la respuesta debia usar y no uso.
- Extraccion de evidencia en documentos largos (articulos completos, contratos, salidas de herramientas) con offsets de caracteres.
- Veredictos de citation y sufficiency (support, contradict, not_found) con probabilidades, respondidos por el tronco en modo zero-shot.
- Deteccion de inyeccion de prompt con decision de clase de ataque.
- Deteccion de spans de contenido toxico y de datos personales (PII) segun las etiquetas del modelo.
- Extraccion de campos con etiquetas abiertas definidas por el usuario (por ejemplo "order id", "company", "date"), con una definicion de una linea por etiqueta.
- Capacidad multimodal limitada a marcar spans de alucinacion en descripciones de imagenes mediante adaptadores heredados de vela3-mini.
- Soporte multilingue en extraccion de evidencia (19 idiomas de ACL-Verbatim) y en deteccion de alucinaciones tipadas (ingles mas 7 traducciones).
- No es un modelo generativo: no produce texto libre ni soporta tool calling ni razonamiento multi-paso por si mismo.

## Casos de uso

- Auditoria de respuestas RAG: se envia pregunta, contexto recuperado y respuesta, y el modelo devuelve las palabras no soportadas o contradichas, cada una tipada, incluidas referencias que el contexto nunca menciona. Es adecuado porque combina la marca de span con el tipo de fallo en una sola pasada.
- Deteccion de omisiones en resumenes y respuestas: se envia pregunta, contexto y respuesta a la pregunta de omision y se obtienen los spans del contexto que la respuesta debia usar y no uso, lo que permite auditar la cobertura de informacion en tareas de resumen o de soporte.
- Verificacion de citas en documentacion tecnica o legal: se envia una afirmacion y su fuente como pregunta `citation` y se obtiene support, contradict o not_found con probabilidades; con `sufficiency` se evalua el contexto recuperado completo. Util para validar informes antes de publicarlos.
- Extraccion de evidencia en documentos largos: se envia una pregunta y un articulo cientifico, contrato o salida de herramienta y se obtienen los spans que responden o sustentan la pregunta. La model card reporta 57,4 de word-F1 en articulos completos de QASPER y 50,3 en 19 idiomas de ACL-Verbatim.
- Extraccion de campos con etiquetas propias: se define una lista de etiquetas (por ejemplo "order id", "company", "date") con una definicion de una linea cada una y el modelo devuelve los spans coincidentes, lo que permite construir extractores ligeros sin entrenamiento adicional.
- Filtrado de seguridad en pipelines de agentes: el modelo marca spans toxicos, PII e intentos de inyeccion de prompt en entradas y salidas; la model card reporta F1 de 89,09 en el conjunto deepset y 94,61 en safe-guard para la clase de ataque.
- Auditoria de respuestas de agentes de codigo y salidas de herramientas: la model card reporta 67,98 de span-F1 en respuestas de agentes de codigo y 76,94 en salidas de herramientas, lo que permite revisar trazas de agentes SWE antes de integrarlas en un pipeline de CI/CD.
- Revision de descripciones de imagenes: mediante los adaptadores de vela3-mini se marcan spans de alucinacion en descripciones generadas de una imagen, util en pipelines de vision-lenguaje con control de calidad.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| LettuceDetect v2 test (10.698 filas) | span-F1 | 73,11 |
| LettuceDetect v2, respuestas de agentes de codigo | span-F1 | 67,98 |
| LettuceDetect v2, salidas de herramientas | span-F1 | 76,94 |
| RAGTruth types (ingles + 7 traducciones) | macro span-F1 | 49,43 |
| QASPER, articulos completos | word-F1 | 57,4 |
| ACL-Verbatim, 19 idiomas | word-F1 | 50,3 |
| AttributionBench, conjuntos in-distribution | macro-F1 | 76,24 |
| AttributionBench, conjuntos out-of-distribution | macro-F1 | 82,86 |
| deepset, clase de ataque | F1 | 89,09 |
| safe-guard, clase de ataque | F1 | 94,61 |

Los resultados de AttributionBench y de inyeccion corresponden a la ruta de decision del tronco congelado; los de LettuceDetect, RAGTruth, QASPER y ACL-Verbatim corresponden a la ruta de spans con adaptadores. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4B de parametros en precision completa se situaria en torno a 8-10 GB, y en cuantizacion de 8 bits en torno a 4-5 GB (estimacion orientativa, no confirmada por la model card).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo de gama alta (por ejemplo RTX 4090) y con GPU de datacenter (A100, H100) para auditorias por lotes.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM, aunque el dato no esta confirmado.
- Opciones de despliegue: libreria `transformers` (pipeline `token-classification`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints gestionados. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card indica que audit-large es la opcion mas precisa para auditorias offline y recomienda `audit-small` para comprobaciones en linea con presupuesto de latencia ajustado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KRLabsOrg/audit-large | 4B | no disponible | Auditoria de spans con adaptadores LoRA sobre tronco de decision congelado | Apache 2.0 | Hugging Face |
| KRLabsOrg/audit-small | no disponible | no disponible | Comprobador de auditoria de un solo modelo, orientado a baja latencia en linea | no disponible | Hugging Face |
| vllm-sr/d3-mini | 4B | no disponible | Modelo de decision base (Qwen3.5-4B) sobre el que se construye audit-large | no disponible | Hugging Face |

La comparativa se limita a los modelos citados en la informacion disponible: audit-small como alternativa para comprobaciones en linea con menor latencia y d3-mini como tronco base sin adaptadores de spans. No se dispone de datos de otros detectores de alucinaciones de la misma categoria para comparar parametros, contexto ni rendimiento.

## Limitaciones y advertencias

- El modelo no es generativo: no produce respuestas ni texto libre, solo marcas de span y veredictos de decision.
- Riesgo de alucinacion del propio auditor: la model card no reporta tasas de falsos positivos ni de falsos negativos por tipo de comprobacion, por lo que el rendimiento en dominios fuera de los datasets de entrenamiento no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el entrenamiento con datasets de toxicidad y PII puede heredar los sesgos de esos corpus.
- Limitaciones de idioma: la evaluacion multilingue se centra en extraccion de evidencia en 19 idiomas y en alucinaciones tipadas en ingles mas 7 traducciones; el soporte para otras tareas en idiomas distintos del ingles y el aleman no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `vllm-sr/d3-mini` y los adaptadores heredados de vela3-mini pueden tener condiciones propias no detalladas en la informacion disponible; conviene verificarlas antes de produccion.
- Dependencia de un tronco congelado: los adaptadores de spans no modifican las respuestas de decision del tronco, de modo que los veredictos de citation y sufficiency dependen exclusivamente de la calidad zero-shot de d3-mini.
- Caveat de produccion: la model card recomienda audit-large para auditorias offline y remite a audit-small cuando el presupuesto de latencia es ajustado; el modelo no esta pensado para comprobaciones sincronas de baja latencia.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KRLabsOrg/audit-large
- Modelo pequeno de auditoria: https://huggingface.co/KRLabsOrg/audit-small
- Modelo base (tronco): https://huggingface.co/vllm-sr/d3-mini
- Dataset de alucinaciones en codigo: https://huggingface.co/datasets/KRLabsOrg/lettucedect-code-hallucination
- Dataset de alucinaciones en prosa: https://huggingface.co/datasets/KRLabsOrg/lettucedect-prose-hallucination
- Dataset de spans verbatim: https://huggingface.co/datasets/KRLabsOrg/verbatim-spans
- Dataset de extraccion de salidas de herramientas (SWE-bench): https://huggingface.co/datasets/KRLabsOrg/tool-output-extraction-swebench
- Dataset de toxicidad PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset de spans toxicos: https://huggingface.co/datasets/heegyu/toxic-spans
