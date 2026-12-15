# flintglass/PrismVerify-Clean-35B-A3B

## Resumen

PrismVerify-Clean-35B-A3B es un ajuste fino de Qwen/Qwen3.6-35B-A3B desarrollado por Flintglass Labs, especializado en verificación de afirmaciones frente a contexto (groundedness), detección de alucinaciones y verificación numérica en entornos RAG. El modelo emplea una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token, y se distribuye bajo licencia Apache-2.0.

El ajuste se realizó mediante GRPO RLVR (aprendizaje por refuerzo con recompensas verificables) con rango 32, usando exclusivamente un corpus sintético propio de 4.000 pares contrafactuales (8.000 afirmaciones) en el que aproximadamente el 40% corresponde a preguntas financieras y numéricas. El objetivo declarado es reducir falsos positivos en la verificación de respuestas generadas, especialmente en dominios donde las derivaciones aritméticas válidas pueden confundirse con alucinaciones.

Su relevancia actual radica en que propone un flujo de verificación "reason-first" (el modelo emite primero un paso de comprobación breve y después el veredicto FAITHFUL / CONTRADICTION / UNSUPPORTED) y publica métricas comparativas frente al modelo base y a referencias externas, con una reducción declarada de la tasa de falsos positivos de 1,80% a 0,80% manteniendo la precisión por pares en 97,60%.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen3.5 MoE según tags; transformer decoder-only |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, Q5_K_M, Q6_K (repositorio separado); pesos originales en safetensors |
| Idiomas soportados | inglés (tag `language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 74,1 GB); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un MoE con 35.000 millones de parámetros totales y 3.000 millones activos. El ajuste fino se realizó con GRPO (Group Relative Policy Optimization) en modalidad RLVR, con rango 32, sobre el corpus sintético flintglass/PrismVerify-Clean-Corpus: 4.000 pares contrafactuales (8.000 afirmaciones) repartidos en cinco regímenes, con aproximadamente un 40% de preguntas financieras y numéricas para evitar falsos positivos en derivaciones aritméticas correctas. El autor declara que no se usaron RAGTruth, Yelp, MS MARCO, HaluEval ni OpenDialKG.

El checkpoint seleccionado es el paso 20, elegido estrictamente sobre el conjunto de validación (n = 800, precisión por pares del 97,00%). La evaluación base frente a ajustado se hizo con decodificación idéntica: temperatura 0,0, max_tokens 384, modo de pensamiento desactivado y el mismo prompt JSON "reason-first". El test (n = 1.000, con 418 afirmaciones financieras/numéricas) usa dominios disjuntos de train y validation, pero comparte el mismo generador sintético. La innovación principal es el formato de salida: el modelo emite primero un campo `check` (comprobación aritmética y factual breve, máximo 60 palabras) y después `verdict` (FAITHFUL, CONTRADICTION o UNSUPPORTED) junto a `hallucinated` booleano.

## Capacidades

- Verificación de afirmaciones frente a contexto (groundedness) con salida JSON estructurada de tres clases.
- Detección de alucinaciones en respuestas generadas por otros modelos.
- Verificación numérica y financiera, incluyendo comprobación de derivaciones aritméticas.
- Flujo "reason-first": paso de comprobación explícito antes del veredicto.
- Generación de texto conversacional (pipeline text-generation).
- Soporte de prompt JSON estricto con salida válida en el 100% de los casos evaluados.
- Capacidad de razonamiento en modo no-thinking (la evaluación se hizo con `enable_thinking=False`).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Verificación de respuestas RAG en producción: el modelo recibe la pregunta, el contexto recuperado y la respuesta candidata, y devuelve un veredicto JSON con comprobación previa. Su tasa de falsos positivos del 0,80% reduce el riesgo de descartar respuestas correctas en pipelines automáticos.
- Auditoría de respuestas financieras: con un 40% del entrenamiento dedicado a QA numérica, es adecuado para validar cálculos y cifras en informes antes de publicarlos, con una tasa de falsos positivos del 0,96% en el subconjunto FinQA.
- Filtrado de alucinaciones en asistentes conversacionales: puede integrarse como capa de post-procesado que marca afirmaciones no soportadas por las fuentes citadas.
- Evaluación automática de modelos generativos: sirve como juez de groundedness en pipelines de evaluación interna, comparando respuestas de distintos modelos contra un contexto de referencia.
- Control de calidad en bases de conocimiento: detección de contradicciones entre documentos y resúmenes generados antes de indexarlos.
- Verificación de extracción de datos estructurados: comprobar que los campos extraídos de documentos (facturas, contratos, informes) son fieles al texto fuente.
- Moderación de contenido factual: marcar afirmaciones no respaldadas en respuestas públicas generadas automáticamente.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de test PrismVerify-Clean (n = 1.000 afirmaciones, 500 pares contrafactuales, incluyendo 418 afirmaciones financieras/numéricas). Base y ajustado evaluados con decodificación greedy idéntica (temperatura 0,0, max_tokens 384, modo no-thinking, prompt JSON reason-first).

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR | JSON válido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base, reason-first) | 97,60% | 98,81% | 1,80% | 97,60% | 95,69% | 2,87% | 100,00% | 121,6 |
| PrismVerify-Clean-35B-A3B | 97,60% | 98,80% | 0,80% | 98,50% | 96,17% | 0,96% | 100,00% | 108,1 |
| Delta frente al base | 0,00 pts | -0,01 pts | -1,00 pts | +0,90 pts | +0,48 pts | -1,91 pts | 0,00 pts | -13,5 |

Referencias externas evaluadas por el autor vía OpenRouter (n = 1.000, prompt verdict-first con razonamiento activado en modelos de razonamiento):

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-120B (verificador) | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% | 0,96% |
| Qwen3.6-35B-A3B (OpenRouter) | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% | 2,39% |
| Gemma-4-31B-IT (generador) | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% | 1,44% |
| Qwen3.8-27B | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% | 1,91% |
| DeepSeek-V3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% | 0,96% |

Nota: las filas de referencias externas usaron un prompt distinto (verdict-first con razonamiento), por lo que la comparación directa con las filas base/ajustado no es homogénea.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El repositorio de pesos ocupa 74,1 GB en safetensors, lo que es coherente con un modelo de 35B en precisión alta, pero el autor no publica cifras de VRAM por cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible. Existen cuantizaciones GGUF Q4_K_M, Q5_K_M y Q6_K en un repositorio separado, pero no se detallan requisitos de memoria.
- Opciones de despliegue: transformers (librería declarada); GGUF compatible con llama.cpp/Ollama, aunque el autor no lo especifica explícitamente. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta la longitud media de salida (108,1 tokens en el modelo ajustado frente a 121,6 en el base, una reducción del 11,1%).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pairwise Acc (test autor) | FPR | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PrismVerify-Clean-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | 97,60% | 0,80% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible | 97,60% | 1,80% | Apache-2.0 | Hugging Face |
| GPT-OSS-120B | 120B (no confirmado) | no disponible | 98,40% | 1,20% | no disponible | OpenRouter (referencia) |
| Gemma-4-31B-IT | 31B (no confirmado) | no disponible | 97,00% | 1,00% | no disponible | OpenRouter (referencia) |
| Qwen3.8-27B | 27B (no confirmado) | no disponible | 96,40% | 2,00% | no disponible | OpenRouter (referencia) |

La ventaja diferencial del modelo frente a su base es la reducción de falsos positivos (de 1,80% a 0,80%) y de tokens de salida, con precisión por pares idéntica. Frente a GPT-OSS-120B, el modelo ajustado queda por debajo en precisión por pares (97,60% frente a 98,40%) pero con menor tasa de falsos positivos (0,80% frente a 1,20%), aunque la comparación no es homogénea por diferencias de prompt y modo de razonamiento.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no hay evidencia de rendimiento multilingüe.
- El corpus de entrenamiento y el de test son 100% sintéticos y comparten el mismo generador, por lo que el rendimiento en datos reales de producción puede diferir.
- El test usa dominios disjuntos de train/validation, pero la distribución subyacente es la misma; no hay validación externa con datasets de terceros.
- El modelo está especializado en verificación de groundedness; su uso como generador general no está evaluado.
- La comparación con referencias externas usa prompts y configuraciones distintas (verdict-first con razonamiento frente a reason-first sin razonamiento), lo que limita la comparabilidad.
- No se publican datos de sesgos, toxicidad ni robustez frente a ataques de prompt.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera de los evaluados.
- El recuento de parámetros (35B/3B) procede del nombre del modelo y no está verificado; el tamaño del repositorio (74,1 GB) sugiere pesos en precisión alta, pero no se detalla la cuantización de los safetensors.
- No se especifica la longitud de contexto soportada, dato crítico para casos de uso RAG con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-Clean-35B-A3B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
