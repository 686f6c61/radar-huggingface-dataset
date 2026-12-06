# flintglass/PrismVerify-4B-v2

## Resumen

PrismVerify-4B-v2 es un modelo verificador de fidelidad (faithfulness) y detección de alucinaciones en pipelines RAG, desarrollado por Flintglass Labs. Se construye como un ajuste fino supervisado y reforzado del modelo base Qwen/Qwen3.5-4B (Apache-2.0), del que hereda la arquitectura multimodal image-text-to-text con aproximadamente 4.660 millones de parámetros. Su función no es generar texto libre, sino actuar como juez estructurado: recibe un contexto y una respuesta, y emite un veredicto JSON con etiqueta FAITHFUL o HALLUCINATED más una justificación basada en evidencia.

El modelo se entrena con GRPO on-policy (PPO-clipped, r=32, alpha=32, K=8 rollouts por prompt) sobre pares contrafactuales de un corpus propio (PrismVerify-Corpus y PrismVerify-Hard), combinando una recompensa determinista de fidelidad con una recompensa de validez JSON estricta. Esta combinación produce más del 99,9 % de validez en la salida JSON estructurada, lo que lo hace directamente integrable en pipelines automatizados de evaluación RAG sin post-procesado frágil.

Su relevancia actual radica en que mejora de forma sustancial al modelo base en detección de alucinaciones con un coste de inferencia reducido: alcanza 81,42 % de Macro F1 en RAGTruth-Test frente al 72,23 % del base, con una tasa de falsos positivos 3 veces menor, y supera al modelo denso de 27B Qwen/Qwen3.8-27B Base (77,59 %) en esa misma prueba. Todo ello en un modelo de 4B parámetros con licencia Apache-2.0 y pesos en safetensors y GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (base Qwen3.5-4B) |
| Parametros totales | 4.659.865.088 (≈4,66B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3.5-4B) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,7 GB), Q5_K_M (3,0 GB), Q6_K (3,4 GB), Q8_0 (4,3 GB); BF16 (repo 9,6 GB); LoRA PEFT standalone |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF, adaptador LoRA PEFT |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,66B parámetros con capacidad image-text-to-text. El ajuste se realiza en dos fases: un merge limpio en BF16 del modelo base y un entrenamiento de refuerzo con GRPO on-policy con clipping estilo PPO (r=32, alpha=32, K=8 rollouts por prompt). La recompensa combina un componente determinista de fidelidad (veredicto correcto frente a la evidencia del contexto) y un componente de validez JSON estricta, aplicado sobre pares contrafactuales generados en PrismVerify-Corpus y PrismVerify-Hard.

La innovación principal es el enfoque de "pares contrafactuales pairwise": el modelo aprende a distinguir respuestas fieles de respuestas manipuladas mínimamente sobre el mismo contexto, lo que reduce la tasa de falsos positivos (FPR) de forma notable. El adaptador LoRA resultante se distribuye de forma independiente en la carpeta lora/ del repositorio, y los GGUFs verificados se publican en un repositorio separado. El modelo soporta el modo thinking del base Qwen3.5, aunque las evaluaciones publicadas se realizan con enable_thinking=False para garantizar salidas JSON deterministas.

## Capacidades

- Detección de alucinaciones en respuestas generadas por LLM sobre un contexto dado (veredicto binario FAITHFUL / HALLUCINATED).
- Evaluación de fidelidad y groundedness en pipelines RAG (respuesta vs. documentos recuperados).
- Salida JSON estructurada estricta con veredicto y razón basada en evidencia (>99,9 % de validez JSON reportada).
- Actuación como LLM-as-a-judge determinista (evaluación con temperature=0, sin juez externo).
- Comparación pairwise de respuestas (pairwise faithfulness, 94,56 % en PrismVerify-Hard).
- Capacidad multimodal heredada del base (image-text-to-text), aunque el entrenamiento se centra en texto.
- Soporte multilingüe heredado del base; el entrenamiento y las evaluaciones se realizan principalmente en inglés.
- Integración con transformers mediante AutoModelForImageTextToText y AutoTokenizer.

## Casos de uso

- Evaluación automática de pipelines RAG: el modelo recibe los documentos recuperados y la respuesta generada, y emite un veredicto JSON de fidelidad, permitiendo medir la tasa de alucinación de un sistema RAG de forma determinista y sin juez externo.
- Filtrado en producción de respuestas antes de mostrarlas al usuario: se puede insertar como paso de verificación entre el generador y la interfaz, descartando o marcando respuestas HALLUCINATED con una FPR baja (11,6 % en RAGTruth-Test), lo que reduce el coste de revisiones manuales.
- Regresión continua en CI/CD de sistemas LLM: al ser un modelo de 4B con salida JSON estricta, se puede ejecutar en cada despliegue para comparar la fidelidad de una nueva versión del generador frente a la anterior sobre un conjunto dorado de pares contexto-respuesta.
- Evaluación de dominios especializados con contexto largo: en pruebas financieras (FinQA-OOD) y de contexto largo (LongRAG-Bench, 92,39 % Macro F1), el modelo mantiene un rendimiento superior al base, lo que lo hace útil para auditar asistentes en dominios regulados.
- Generación de datasets de preferencia y pares contrafactuales: el modelo puede usarse para etiquetar automáticamente respuestas fieles frente a alucinadas, alimentando pipelines de RLHF o DPO con datos de alta calidad y bajo coste.
- Moderación de contenido factual en asistentes conversacionales: integrado como herramienta de function calling dentro de un agente, permite que el propio agente verifique sus respuestas antes de finalizar el turno, aprovechando la salida JSON y la baja latencia de un modelo de 4B.
- Despliegue en entornos con recursos limitados: con cuantización Q4_K_M (2,7 GB) puede ejecutarse en GPUs de consumo, lo que facilita auditorías RAG en local sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados reportados por el autor, evaluados con temperature=0, enable_thinking=False, parser JSON estricto y sin LLM-as-a-judge, sobre 9.923 documentos estrictamente held-out:

| Benchmark | Documentos | Qwen3.5-4B (base) | PrismVerify-4B-v2 | Delta |
|---|---:|---:|---:|---:|
| 5-Benchmark Macro F1 Avg | 8.857 | 66,08 % | 73,52 % | +7,44 pts |
| 5-Benchmark Hallucination F1 Avg | 8.857 | 66,74 % | 69,12 % | +2,38 pts |
| RAGTruth-Test | 2.700 | 72,23 % Macro F1 (35,0 % FPR) | 81,42 % Macro F1 (11,6 % FPR) | +9,19 pts / FPR 3,0x menor |
| HaluEval-Test | 1.500 | 66,38 % Macro F1 (45,2 % FPR) | 70,85 % Macro F1 (31,3 % FPR) | +4,47 pts / -13,9 FPR |
| DocNLI-Test | 2.000 | 77,15 % Macro F1 (27,4 % FPR) | 79,86 % Macro F1 (13,3 % FPR) | +2,71 pts / FPR 2,1x menor |
| FinQA-OOD | 1.657 | 24,35 % Macro F1 (86,9 % FPR) | 43,08 % Macro F1 (56,3 % FPR) | +18,73 pts / -30,6 FPR |
| LongRAG-Bench | 1.000 | 90,30 % Macro F1 | 92,39 % Macro F1 | +2,09 pts |
| PrismVerify-Hard (OOD) | 1.066 | 96,32 % F1 / 92,68 % Pair (3,19 % FPR) | 97,25 % F1 / 94,56 % Pair (1,50 % FPR) | +1,88 Pair / FPR 2,1x menor |

El autor indica además que PrismVerify-4B-v2 supera a Qwen/Qwen3.8-27B Base (77,59 % en RAGTruth-Test) por +3,83 pts con un modelo de 4B. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 9-10 GB (tamaño del repo 9,6 GB); Q8_0 unos 4,3 GB; Q6_K unos 3,4 GB; Q5_K_M unos 3,0 GB; Q4_K_M unos 2,7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 y despliegues de alta concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para BF16 sin cuantizar con holgura.
- GPU de consumo: cabe en GPUs con 8-12 GB usando cuantizaciones GGUF Q4_K_M o Q5_K_M; en 4-6 GB solo con cuantizaciones más agresivas no publicadas en el repo.
- Opciones de despliegue: transformers (AutoModelForImageTextToText), llama.cpp / Ollama y otras herramientas compatibles con GGUF (repositorio flintglass/PrismVerify-4B-v2-GGUF), vLLM y TGI para servido en producción, y el adaptador LoRA PEFT para fusionar o servir con el base.
- Latencia y throughput: no disponibles en la información proporcionada. La salida está limitada a 160 tokens nuevos en el ejemplo de quickstart y el modelo es determinista con do_sample=False, lo que reduce la varianza de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RAGTruth-Test Macro F1 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| PrismVerify-4B-v2 | ≈4,66B | no disponible | 81,42 % (11,6 % FPR) | Apache-2.0 | HF (safetensors, GGUF, LoRA) |
| Qwen/Qwen3.5-4B (base) | ≈4,66B | no disponible | 72,23 % (35,0 % FPR) | Apache-2.0 | HF |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | no disponible | 77,59 % | no disponible en la informacion | HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros verificadores de alucinaciones comparables (por ejemplo, jueces RAG de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado como verificador binario de fidelidad; no es un generador de propósito general y no debe usarse para tareas abiertas de generación de texto.
- En FinQA-OOD el rendimiento cae de forma notable (43,08 % Macro F1, 56,3 % FPR): el dominio financiero y las preguntas numéricas siguen siendo un punto débil, con alta tasa de falsos positivos.
- HaluEval-Test muestra una FPR del 31,3 %, superior a la de RAGTruth y DocNLI; conviene calibrar el umbral o combinar con heurísticas en dominios con alta prevalencia de respuestas ambiguas.
- El entrenamiento y las evaluaciones se centran en inglés; el soporte multilingüe es heredado del base y no está validado con benchmarks propios.
- Riesgo de alucinación inherente al modelo base: aunque el modelo emite un veredicto estructurado, la justificación puede contener errores; se recomienda tratar la salida como señal, no como verdad absoluta.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al heredar el base Qwen3.5, puede reproducir sesgos presentes en sus datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios no evaluados.
- Las cifras de benchmarks son reportadas por el autor y no han sido replicadas de forma independiente en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-4B-v2
- GGUFs verificados: https://huggingface.co/flintglass/PrismVerify-4B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismVerify-4B
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
