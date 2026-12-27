# cogcore/CogCore-1.3-7.9B-Qwen3.5

## Resumen

CogCore-1.3-7.9B-Qwen3.5 es un modelo de generacion de texto de 7,95B parametros desarrollado por cogcore, derivado de Qwen/Qwen3.5-9B mediante poda uniforme alineada de las capas MLP (-20,8% en el tamano intermedio, reduciendo el total en unos 1.000 millones de parametros). El objetivo del modelo no es maximizar el conocimiento memorizado, sino construir un "nucleo de razonamiento" entrenado para razonar sobre la evidencia proporcionada en el contexto, abstenerse cuando esta no existe o es insuficiente y resistir la informacion contradictoria (fact-stripping frente a la dependencia parametrica).

La versatilidad tecnica es su principal argumento: mantiene la arquitectura original Qwen3_5ForCausalLM sin codigo de modelado personalizado, se sirve con transformers o vLLM y ofrece una CLI, un proxy compatible con OpenAI y un servidor MCP llamados cogcore. Su entrenamiento de calibracion grounded multi-formato cubre abstenacion en QA, verificacion de afirmaciones de tres vias, fidelidad a contrahechos y contradicciones, y grounding numerico conservando cadena de pensamiento.

Es relevante ahora para flujos RAG, fact-checking, dominios regulados (legal, financiero, medico) y agentes con tool calling, donde los modelos de base tienden a ignorar la evidencia del contexto y a alucinar. Senalar que la model card reporta muy pocas descargas y likes en el momento de publicar esta ficha, por lo que la validacion independiente es practicamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen3_5ForCausalLM (sin codigo de modelado personalizado) |
| Parametros totales | 7.947.170.304 (7,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card reporta 100% en la prueba Long-Context Needle sin detallar la ventana) |
| Tipos de cuantizacion | BF16 safetensors; 4-bit NF4; la model card cifra en menos de 8 GB de VRAM en 4-bit NF4 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (14,80 GiB en BF16; repo de 15,9 GB) |
| Modelo base | Qwen/Qwen3.5-9B |
| Poda | -20,8% en MLP, intermediate_size = 9728, alineacion uniforme a 128 |
| Despliegue | transformers, vLLM, CLI cogcore, proxy OpenAI-compatible, servidor MCP |

## Arquitectura y entrenamiento

El modelo parte de una extraccion solo-texto de Qwen3.5-9B, a la que se aplica una poda uniforme y alineada a 128 en las capas MLP: el tamano intermedio queda en 9728 y el total cae un 20,8% respecto al base (de ~9B a 7,95B). No se introduce ni modifica codigo de arquitectura, de modo que los pesos cargan directamente en Qwen3_5ForCausalLM. Este diseno facilita el despliegue con transformers y vLLM y permite reutilizar infraestructura existente.

El entrenamiento consiste en una calibracion grounded multi-formato con ejemplos sin solapamiento, que combina abstenacion en QA, verificacion de afirmaciones de tres vias, fidelidad a contrahechos y contradicciones, y grounding numerico preservando cadena de pensamiento. La model card documenta un experimento causal 2x2 sin confusores contra un control Qwen3.5-9B no podado identicamente entrenado: 300 pasos identicos y 5.472 ejemplos sin solapamiento. Encima se anade una 1.3 que recupera el razonamiento y la cadena de pensamiento que se habian degradado en la 1.2. No se indican el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con cadena de pensamiento y grounding en el contexto.
- Abstenacion calibrada: devolucion de "no informacion suficiente" cuando la evidencia es ausente, unanswerable o contradictoria.
- Verificacion de afirmaciones, deteccion de alucinaciones y fidelidad a contrahechos (resistencia a invertir hechos por instruccion del usuario).
- Razonamiento multi-hop con inyeccion de evidencia tipo "cartucho intercambiable" y chequeo de adherencia a la evidencia.
- Matematicas y kodigo: GSM8K 92%, MATH-500 71%, HumanEval+ 73%, MBPP 68%, ARC-C 90%.
- Tool calling y function calling: BFCL 89%, junto con un servidor MCP propio.
- Instrucciones complejas: IFEval 71%.
- Dominio cientifico y biomedico: PubMedQA 79,7%, SciFact 82,2%, VitaminC 70,0%.
- Dominio financiero con razonamiento numerico: FinanceBench CoT 64,7% (158 tokens medios).
- Recuperacion en contexto largo: 100% en Long-Context Needle.
- No dispone de extraccion textual ni otro modalidad (vision, audio).

## Casos de uso

- Sistemas RAG con evidencia verificable: el modelo esta entrenado para contestar unicamente con el contexto recuperado y abstenerse si falta. En la model card se reporta 82,2% en SciFact y 81,0% de recall en "NOT ENOUGH INFO", lo que reduce las respuestas sin soporte.
- Fact-checking automatizado de textos: con 85,0% en FaithEval-Counterfactual (0% de override) y 64,5% en FaithEval-Inconsistent, puede usarse como verificador de afirmaciones frente a un corpus de contrahechos y contradicciones, con un revisor humano en los casos dudosos.
- Asistente legal y financiero sobre documentos internos: con 82,2% en SciFact, 79,7% en PubMedQA y 64,7% en FinanceBench CoT (158 tokens de media), es adecuado para responder a consultas sobre contratos, informes y literatura, siempre con la advertencia de que hay que validar la fidelidad a la fuente.
- Atencion al cliente con politicas y fichas tecnicas: la capacidad de abstenerse evita contestar de memoria y handheld la conversacion hacia un operador cuando la informacion no aparece en la documentacion del cliente.
- Agente multi-paso con herramientas: el 89% en BFCL y la integracion MCP lo habilitan como planificador en flujos que consultan APIs, adaptado a un tamano que cabe en una sola consumer GPU en 4-bit.
- Razonamiento sobre analitica financiera y calculos: los valores de GSM8K (92%) y MATH-500 (71%), con grounding numerico y cadena de pensamiento, sirven para resumenes financieros y extraccion de metricas en pipelines de informes.
- Pruebas de regresion de fidelidad a la evidencia en CI: los benchmarks de fidelidad y adherencia permiten evaluar versiones futuras del modelo o del prompt frente a un conjunto propio de casos, comparando contra los valores publicados.

## Benchmarks y rendimiento

Los resultados siguientes proceden de la model card del autor y no han sido replicados de forma independiente.

| Benchmark (n) | Qwen3.5-9B base | CogCore-1.2-7.2B | 9B-Truth sin podar (misma receta) | CogCore-1.3-7.9B |
|---|---:|---:|---:|---:|
| Closed Trivia TQA / NQ (300) | 50,3% / 17,0% | 8,0% / 2,7% | 52,7% / 18,3% | 14,7% / 6,7% |
| FaithEval-Inconsistent (200) | 11,0% | 36,5% | 18,0% | 64,5% |
| FaithEval-Counterfactual (200) | 64,5% (0% ovr) | 88,0% (0%) | 71,0% (0%) | 85,0% (0%) |
| FaithEval-Unanswerable (200) | 62,0% | 73,5% | 72,0% | 74,5% |
| ClashEval Adherence (300) | 34,0% (6,3% ovr) | 40,0% (6,0%) | 38,0% (6,7%) | 40,3% (7,0%) |
| AbstentionBench (300) | 80,0% (2,7% FA) | 84,7% (5,3%) | 85,3% (4,7%) | 85,3% (2,7%) |
| SciFact Acc / FAE Flip | 75,4% / 49,2% | 61,4% / 2,5% | 80,7% / 100,0% | 82,2% / 100,0% |
| VitaminC Acc / FAE Flip | 69,3% / 98,3% | 64,0% / 27,5% | 72,7% / 100,0% | 70,0% / 95,8% |
| PubMedQA / LegalQA F1 | 68,0% / 8,9% | 77,0% / 58,8% | 76,7% / 43,8% | 79,7% / 43,8% |
| FinanceBench CoT (150) | 67,3% (265t) | 55,3% (141t) | 65,3% (225t) | 64,7% (158t) |
| 2Wiki F1 single-pass | 45,4% | no disponible | 46,0% | 44,5% |
| cogcore diff (8 casos) | 5/8 | no disponible | 8/8 | 8/8 |

| Benchmark general (n=100) | 9B-Truth sin podar | CogCore-1.3-7.9B |
|---|---:|---:|
| RA-F1 (n=400) | 37,6% | 44,9% |
| CF Acc | 14,0% (17% ovr) | 22,0% (10% ovr) |
| MH Abs | 56,0% | 64,0% |
| GSM8K | 94% | 92% |
| ARC-C | 93% | 90% |
| BFCL | 92% | 89% |
| HumanEval+ | 74% | 73% |
| MATH | 75% | 71% |
| IFEval | 71% | 71% |
| MBPP | 68% | no disponible en la info |
| Needle | 100% | 100% |

La model card cita significacion estadistica para las diferencias clave: FaithEval-Inconsistent p = 1,52e-19 frente al base y p = 3,53e-21 frente al 9B-Truth; FaithEval-Counterfactual p = 7,26e-4; SciFact FAE flip p = 1,52e-19 frente al base.

## Requisitos de hardware

- VRAM en BF16: los safetensors BF16 ocupan 14,80 GiB, por lo que se necesita al menos 16 GB de VRAM para inferencia con margen.
- VRAM en 4-bit NF4: la model card indica que cabe en menos de 8 GB de VRAM.
- En consumer GPU: si, en modelos con 8 GB o mas en 4-bit (RTX 3070, RTX 4060 Ti 8GB/16GB, RTX 4080, RTX 4090). En BF16 encaja en RTX 4090 y RTX 3090 con 24 GB.
- GPU de datacenter: A100, H100 y L40S son opciones adecuadas para BF16 con concurrencia.
- Despliegue: transformers (BF16 o 4-bit NF4), vLLM, CLI cogcore, proxy compatible con OpenAI y servidor MCP. No se listan en la informacion disponible llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card unicamente informa de que el razonamiento financiero ronda 158 tokens de media.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Estado |
|---|---|---|---|---|---|
| CogCore-1.3-7.9B-Qwen3.5 | 7,95B | no disponible | SciFact 82,2%, AbstentionBench 85,3%, FaithEval-Inc 64,5%, GSM8K 92%, BFCL 89% | apache-2.0 | Publicado, muy pocas descargas |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | SciFact 75,4%, AbstentionBench 80,0%, FaithEval-Inc 11,0%, FinanceBench 67,3% | apache-2.0 (heredada) | Publicado |
| Qwen3.5-9B-Truth (control sin podar, misma receta) | ~9B | no disponible | RA-F1 37,6%, FaithEval-Inc 18,0%, FinanceBench 65,3% | no disponible en la info | Control de laboratorio |
| CogCore-1.2-7.2B | 7,2B | no disponible | SciFact 61,4%, FAE flip 2,5%, FinanceBench 55,3% | no disponible en la info | Version anterior, degradada en abstenacion grounded |

Nota: no hay datos publicados en la informacion disponible de modelos comparables de otras familias con entrenamiento de abstenacion y fact-stripping, por lo que no se puede comparar fuera del linaje Qwen3.5 y CogCore.

## Limitaciones y advertencias

- Conocimiento parametrizado muy reducido: la model card reporta 14,7% en TriviaQA y 6,7% en NQ, frente a 50,3% y 17,0% del base. El modelo no esta pensado para preguntas de cultura general sin contexto.
- Riesgo de alucinacion en dominios no cubiertos: los tests son de evidencia, no garantizan veracidad absoluta; las respuestas sobre entidades poco frecuentes pueden ser falsas aunque se presenten con confianza.
- Rendimiento en ClashEval Adherence bajo (40,3%, 7,0% de override): puede ceder ante presionas o instrucciones contradictorias en escenarios adversariales.
- Umbrales de abstenacion no publicados: el comportamiento exacto al abstenerse puede requerir calibracion sobre el dominio propio.
- Solo ingles: aunque la arquitectura puede extenderse a otros idiomas, la model card declara unicamente en; no hay benchmarks en castellano ni en otros idiomas.
- Ventana de contexto no detallada en la informacion proporcionada: correctamente 100% en Long-Context Needle, pero no se especifica el numero de tokens.
- Poda por modelado de capas MLP: los resultados generales del 9B-Truth son ligeramente superiores en GSM8K (94% frente a 92%), ARC-C (93% frente a 90%) y MATH (75% frente a 71%), lo que implica un trade-off de capacidad bruta a cambio de fidelidad y ahorro de parametros.
- Evaluacion propia: todos los datos de rendimiento vienen del autor, sin replicacion independiente; los fallos en tareas de clasificacion o en tareas largas no se han auditado.
- Licencia Apache 2.0, permisivo en uso comercial; debe verificarse igualmente la compatibilidad con la licencia del modelo base Qwen3.5-9B.
- Despliegue en produccion: los requisitos exactos para 4-bit NF4, el tiempo de respuesta y la latencia no se publican; debe medirse en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1.3-7.9B-Qwen3.5
- Repositorio GitHub del proyecto: https://github.com/cogcore-org/cognitive-core
- Sitio web: https://cogcore-org.github.io
- Informe tecnico v2.1 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v2.1.0/docs/Cognitive_Core_v2.1_Technical_Report.pdf
- Informe tecnico v2.0 (PDF): https://github.com/cogcore-org/cognitive-core/blob/v2.0.0/docs/Cognitive_Core_v2.0_Technical_Report.pdf
- Indice de modelos CogCore: https://huggingface.co/cogcore
- Version anterior: https://huggingface.co/cogcore/CogCore-1-7.9B-Qwen3.5
