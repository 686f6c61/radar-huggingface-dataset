# flintglass/PrismVerify-35B-A3B-v2

## Resumen

PrismVerify-35B-A3B-v2 es un modelo especializado en la deteccion de alucinaciones y la evaluacion de fidelidad (groundedness/faithfulness) en pipelines de recuperacion aumentada por generacion (RAG). Lo desarrolla Flintglass Labs como un fine-tuning del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura Mixture of Experts (MoE) con 35.951.822.704 parametros totales y aproximadamente 3B parametros activos por token. Su proposito es actuar como juez automatico (LLM-as-a-judge) que clasifica si una afirmacion generada esta respaldada por el contexto recuperado, emitindo un veredicto estructurado en JSON con tres categorias: FAITHFUL, UNSUPPORTED o CONTRADICTION.

El modelo se entrena mediante aprendizaje por refuerzo (PPO-Clipped GRPO con r=32, alpha=32 y K=8 rollouts por prompt) sobre un corpus propio denominado PrismVerify-Corpus combinado con pares contrafactuales de PrismVerify-Hard, usando una recompensa determinista de fidelidad y cumplimiento estricto de JSON. El resultado es un verificador que, segun la model card, supera al modelo base en seis benchmarks de alucinacion estrictamente reservados (9.923 documentos), con una mejora de +11,49 puntos en Macro F1 promedio de cinco benchmarks y una reduccion de falsos positivos de hasta 4,4 veces en RAGTruth-Test.

Su relevancia actual radica en que ofrece capacidades de verificacion de fidelidad con solo 3B parametros activos, lo que reduce el coste de inferencia frente a modelos densos de mayor tamano (como el base denso de 27B que, segun la model card, queda por debajo en varios benchmarks). La licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF lo hacen desplegable tanto en entornos de produccion como en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), familia Qwen3.6 (tag qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | Aproximadamente 3B (segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (verificados por el autor); bfloat16 en safetensors |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (26 shards en BF16) y GGUF; incluye adaptador LoRA PEFT independiente en lora/ |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer MoE con 35B parametros totales y unos 3B activos por token. El fine-tuning se realizo mediante PPO-Clipped GRPO (r=32, alpha=32, K=8 rollouts por prompt) en modo on-policy, con una funcion de recompensa determinista que combina fidelidad estricta y cumplimiento de formato JSON, entrenada sobre PrismVerify-Corpus y pares contrafactuales de PrismVerify-Hard. Los 430 pares LoRA se fusionaron limpiamente sobre 330 tensores base distribuidos en 26 shards BF16, y el adaptador PEFT original se conserva en el directorio lora/ del repositorio.

La innovacion principal es el uso de RL con recompensas verificables (RLVR) para forzar un comportamiento de juicio estricto y salida JSON parseable, sin depender de un LLM-as-a-judge durante la evaluacion. El modelo se evalua con temperature=0, enable_thinking=False y un parser JSON estricto, lo que indica que el modo de razonamiento extendido (etiquetas think) esta desactivado por defecto en el flujo de verificacion.

## Capacidades

- Deteccion de alucinaciones: clasifica afirmaciones como FAITHFUL, UNSUPPORTED o CONTRADICTION respecto a un contexto dado.
- Evaluacion de fidelidad en RAG: verifica si la respuesta generada esta respaldada por los documentos recuperados.
- Salida estructurada JSON: emite veredicto, campo booleano hallucinated y justificacion basada en evidencia.
- LLM-as-a-judge: actua como juez automatico determinista sin necesidad de un segundo modelo evaluador.
- Razonamiento multi-paso sobre pares contexto-afirmacion, incluidos casos contrafactuales.
- Capacidades multilingues (segun tag multilingual), aunque el entrenamiento y los benchmarks documentados son en ingles.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision: el pipeline es image-text-to-text, pero no se documentan tareas de vision en la model card.
- Modo thinking: desactivado en la evaluacion (enable_thinking=False); no se detalla su comportamiento con etiquetas think activas.

## Casos de uso

- Verificacion de respuestas en produccion RAG: el modelo recibe el contexto recuperado y la afirmacion generada, y devuelve un veredicto JSON que un orquestador puede usar para bloquear o marcar respuestas no soportadas, gracias a su baja tasa de falsos positivos (0,00% en PrismVerify-Hard).
- Evaluacion offline de pipelines RAG: se integra como juez automatico en suites de evaluacion para medir la fidelidad de las respuestas sin coste de anotacion humana, con la ventaja de sus 3B parametros activos.
- Filtrado de datos sinteticos: detecta afirmaciones no soportadas en datasets generados por LLM antes de usarlos para entrenamiento, reduciendo la propagacion de alucinaciones.
- Auditoria documental en finanzas: el benchmark FinQA-OOD (62,14% Macro F1, 3,1 veces menos falsos positivos que el base) sugiere uso en verificacion de afirmaciones sobre informes financieros frente a documentos fuente.
- Moderacion de contenido factual: comprobacion de que respuestas de atencion al cliente no contradicen la documentacion oficial, con salida estructurada facil de integrar en reglas de negocio.
- Verificacion en contextos largos: LongRAG-Bench (94,40% Macro F1) indica utilidad en tareas donde el contexto recuperado es extenso y se necesita comprobar soporte de afirmaciones concretas.
- Generacion de senales de recompensa: el modelo puede actuar como componente de reward en pipelines de RLHF/RLVR para penalizar respuestas no fieles al contexto.

## Benchmarks y rendimiento

Resultados segun la model card, evaluados con temperature=0, enable_thinking=False, parser JSON estricto y sin LLM-as-a-judge, sobre 9.923 documentos estrictamente reservados:

| Benchmark | Documentos | Base Qwen3.6-35B-A3B | PrismVerify-35B-A3B-v2 | Delta |
|---|---:|---:|---:|---:|
| Macro F1 promedio (5 benchmarks) | 8.857 | 67,14% | 78,63% | +11,49 pts |
| F1 de alucinacion promedio (5 benchmarks) | 8.857 | 67,34% | 73,26% | +5,92 pts |
| RAGTruth-Test | 2.700 | 66,74% Macro F1 (49,2% FPR) | 85,23% Macro F1 (11,2% FPR) | +18,49 pts / FPR 4,4 veces menor |
| HaluEval-Test | 1.500 | 66,23% Macro F1 (52,9% FPR) | 72,27% Macro F1 (32,3% FPR) | +6,04 pts |
| DocNLI-Test | 2.000 | 69,74% Macro F1 (47,1% FPR) | 79,12% Macro F1 (17,3% FPR) | +9,38 pts / FPR 2,7 veces menor |
| FinQA-OOD | 1.657 | 42,11% Macro F1 (61,6% FPR) | 62,14% Macro F1 (19,6% FPR) | +20,03 pts / FPR 3,1 veces menor |
| LongRAG-Bench | 1.000 | 90,86% Macro F1 (15,8% FPR) | 94,40% Macro F1 (8,0% FPR) | +3,54 pts / FPR 2,0 veces menor |
| PrismVerify-Hard (OOD) | 533 pares | 97,70% F1 / 95,31% Pair (4,13% FPR) | 98,86% F1 / 97,75% Pair (0,00% FPR) | 0/533 falsos positivos |

Ademas, la model card afirma que el modelo supera al base denso de 27B (75,55% Macro F1) por +3,08 puntos en el promedio de cinco benchmarks, con solo 3B parametros activos. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 72 GB para los 35,95B parametros totales (el repositorio ocupa 74,1 GB en safetensors), por lo que requiere multiples GPU o GPU de gran memoria.
- Cuantizacion GGUF Q4_K_M: reduce el peso a una fraccion del original; con 35B parametros totales se estima en torno a 20-22 GB, apto para una RTX 4090 de 24 GB con contexto limitado.
- Cuantizacion GGUF Q6_K: en torno a 28-30 GB, requiere GPU de 32 GB o mas (A100 40GB, RTX 5090, etc.).
- GPU recomendadas: A100 80GB, H100 80GB, H200 para bfloat16 sin cuantizar; RTX 4090 o RTX 5090 para cuantizaciones GGUF.
- Despliegue: transformers (AutoModelForImageTextToText), llama.cpp/Ollama con los GGUF verificados, y potencialmente vLLM o TGI si soportan la arquitectura qwen3_5_moe (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles; al ser MoE con 3B activos, el coste por token deberia ser inferior al de un denso de 35B, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|
| PrismVerify-35B-A3B-v2 | 35,95B totales / ~3B activos | no disponible | 78,63% | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen/Qwen3.6-35B-A3B (base) | 35,95B totales / ~3B activos | no disponible | 67,14% | Apache-2.0 | HF |
| Base denso de 27B (referenciado en model card) | 27B | no disponible | 75,55% | no disponible | no disponible |
| PrismVerify-35B-A3B (v1) | 35,95B totales / ~3B activos | no disponible | no disponible | Apache-2.0 | HF |

La comparativa se limita a los datos publicados por el autor; no se dispone de resultados de otros verificadores de alucinaciones de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en ingles, el rendimiento multilingue puede degradarse.
- Riesgo de alucinacion: aunque el modelo esta disenado para detectarla, sigue siendo un LLM y puede emitir veredictos incorrectos, especialmente en dominios fuera de distribucion no cubiertos por sus benchmarks.
- Dependencia del formato: el modelo espera un prompt con etiquetas [CONTEXT] y [CLAIM] y un system prompt concreto; desviarse del formato puede degradar la calidad del JSON.
- Contexto maximo: no disponible; los resultados de LongRAG-Bench sugieren buen comportamiento en contextos largos, pero no se especifica la ventana exacta.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios especificos.
- Evaluacion propia: todos los benchmarks proceden de la model card del autor y no han sido verificados de forma independiente; conviene replicarlos antes de adoptar el modelo en produccion.
- Modo thinking: la evaluacion se realiza con enable_thinking=False; el comportamiento con razonamiento extendido activado no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismVerify-35B-A3B-v2
- GGUF verificados: https://huggingface.co/flintglass/PrismVerify-35B-A3B-v2-GGUF
- Version anterior: https://huggingface.co/flintglass/PrismVerify-35B-A3B
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
