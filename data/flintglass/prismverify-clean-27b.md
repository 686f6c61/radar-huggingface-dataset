# flintglass/PrismVerify-Clean-27B

## Resumen

PrismVerify-Clean-27B es un modelo de lenguaje denso de 27.781 millones de parámetros desarrollado por Flintglass Labs, especializado en detección de alucinaciones y verificación de fidelidad (groundedness) en pipelines de generación aumentada por recuperación (RAG). Parte del modelo base Qwen/Qwen3.8-27B (licencia Apache-2.0) y se afina mediante RLVR con GRPO de rango 32 sobre un corpus íntegramente sintético y propietario, sin contaminación de conjuntos de referencia habituales como RAGTruth, HaluEval, MS MARCO o Yelp.

El problema que aborda es concreto: dada una afirmación y un contexto de recuperación, el modelo emite un veredicto estructurado en JSON (FAITHFUL, CONTRADICTION o UNSUPPORTED) precedido de un breve paso de comprobación aritmética y factual. Está pensado para reducir falsos positivos en dominios numéricos y financieros, donde una derivación aritmética válida no debe marcarse como alucinación.

Es relevante ahora porque ofrece una alternativa de pesos abiertos y licencia permisiva a verificadores propietarios en arquitecturas RAG de producción, con una mejora medible frente a su base idéntico en precisión por pares y en preguntas financieras numéricas, manteniendo la paridad de formato JSON válido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3.8-27B), ajuste RLVR con GRPO rango 32 |
| Parámetros totales | 27.781.427.952 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q5_K_M, Q6_K (repo separado); pesos originales en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors; GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27B parámetros que hereda la arquitectura de Qwen/Qwen3.8-27B y se afina con GRPO (Group Relative Policy Optimization) con adaptadores de rango 32 bajo un esquema RLVR (Reinforcement Learning with Verifiable Rewards). El entrenamiento usa exclusivamente el corpus flintglass/PrismVerify-Clean-Corpus/train, compuesto por 4.000 pares contrafactuales (8.000 afirmaciones) distribuidos en cinco regímenes, con aproximadamente un 40% dedicado a QA financiero numérico para evitar falsos positivos sobre derivaciones aritméticas correctas. No se empleó texto de terceros.

La selección del checkpoint se hizo estrictamente sobre validación (n=800, 400 pares, precisión por pares del 98,00%), eligiendo el paso 40. La evaluación base frente a afinado se realizó con decodificación idéntica: temperatura 0,0, max_tokens 384, enable_thinking desactivado y el mismo prompt JSON con razonamiento previo al veredicto. El conjunto de test (n=1.000) emplea dominios disjuntos de train y validación, aunque comparte la misma tubería de generación sintética.

## Capacidades

- Verificación de fidelidad de afirmaciones contra un contexto dado, con tres clases de salida: FAITHFUL, CONTRADICTION y UNSUPPORTED.
- Detección de alucinaciones en respuestas generadas por otros modelos dentro de un pipeline RAG.
- Verificación numérica y financiera: comprobación de derivaciones aritméticas para no marcar como alucinación cálculos válidos.
- Salida estructurada en JSON con un campo de comprobación breve (máximo 60 palabras) previo al veredicto.
- Razonamiento paso a paso acotado antes del veredicto (esquema "reason-first").
- Generación de texto conversacional como capacidad heredada del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: la evaluación se realiza con enable_thinking desactivado; no se documentan resultados con etiquetas think activas.

## Casos de uso

- Verificación de respuestas en RAG corporativo: el modelo recibe la respuesta candidata y los fragmentos recuperados, y emite un veredicto JSON que un orquestador puede usar para bloquear, regenerar o marcar respuestas no soportadas antes de mostrarlas al usuario.
- Control de calidad en atención al cliente automatizada: inserción como paso de verificación entre el generador y el usuario final, aprovechando su baja tasa de falsos positivos (0,80% global, 1,44% en financiero) para no degradar respuestas correctas.
- Validación de informes financieros generados: el 40% del corpus de entrenamiento está orientado a QA numérico, lo que lo hace adecuado para comprobar cálculos y cifras en resúmenes de resultados o notas de analistas sin marcar derivaciones aritméticas válidas como errores.
- Auditoría de bases de conocimiento: procesamiento por lotes de pares pregunta-respuesta frente a documentación fuente para detectar afirmaciones no soportadas antes de publicar un corpus.
- Filtrado de datos sintéticos: uso como verificador para descartar pares generados que contradicen o no están respaldados por el contexto de origen, integrándose en la propia tubería de generación de datos.
- Evaluación automática de modelos generadores: puntuación de groundedness de las salidas de otros LLM en un banco de pruebas interno, con salida JSON parseable y longitud de salida contenida (91,7 tokens de media).
- Moderación de contenido factual en dominios regulados: despliegue como servicio de verificación previo a la publicación de contenido donde una afirmación no respaldada tenga consecuencias legales o de cumplimiento.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test PrismVerify-Clean (n=1.000 afirmaciones, 500 pares contrafactuales, incluidos 418 de QA financiero numérico), con decodificación idéntica (temperatura 0,0, max_tokens 384, enable_thinking desactivado):

| Modelo | Pairwise Acc ↑ | Halluc F1 ↑ | FPR ↓ | 3-Class Acc ↑ | FinQA Pairwise ↑ | FinQA FPR ↓ | JSON válido ↑ | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base, reason-first) | 96,40% | 98,19% | 1,00% | 97,70% | 92,82% | 1,44% | 100,00% | 94,3 |
| PrismVerify-Clean-27B | 97,60% | 98,80% | 0,80% | 98,50% | 95,69% | 1,44% | 100,00% | 91,7 |
| Delta vs base idéntico | +1,20 pts | +0,61 pts | -0,20 pts | +0,80 pts | +2,87 pts | 0,00 pts | 0,00 pts | -2,6 |

Referencias no afinadas evaluadas vía OpenRouter (n=1.000, prompt estándar veredicto-primero con razonamiento activado en modelos de razonamiento; no directamente comparable con las filas anteriores):

| Modelo | Pairwise Acc ↑ | Halluc F1 ↑ | FPR ↓ | 3-Class Acc ↑ | FinQA Pairwise ↑ | FinQA FPR ↓ |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-120B (verificador) | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% | 0,96% |
| Qwen3.6-35B-A3B | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% | 2,39% |
| Gemma-4-31B-IT (generador) | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% | 1,44% |
| Qwen3.8-27B (OpenRouter) | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% | 1,91% |
| DeepSeek-V3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% | 0,96% |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 56,5 GB en el repositorio (27,78B parámetros); en BF16 se requiere del orden de 56 GB solo para pesos, más caché KV. Con cuantización GGUF Q4_K_M la huella se reduce aproximadamente a 16-17 GB; Q5_K_M en torno a 19-20 GB; Q6_K en torno a 22-23 GB (estimaciones a partir del recuento de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para BF16 sin cuantizar; A100 40 GB o L40S para Q6_K/Q5_K_M; RTX 4090 (24 GB) viable con Q4_K_M o Q5_K_M, con Q6_K al límite.
- Cabe en GPU de consumo: sí, con cuantizaciones GGUF Q4_K_M y Q5_K_M en tarjetas de 24 GB (RTX 3090, RTX 4090); en 16 GB solo con cuantizaciones menores no publicadas por el autor.
- Opciones de despliegue: llama.cpp y Ollama mediante los GGUF del repositorio flintglass/PrismVerify-Clean-27B-GGUF; vLLM o TGI con los pesos safetensors en BF16 para producción de mayor throughput.
- Latencia y throughput: no disponibles en la información proporcionada. La salida media de 91,7 tokens por verificación da una referencia útil para dimensionar el coste por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pairwise Acc (test PrismVerify) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-Clean-27B | 27,78B densos | no disponible | 97,60% | Apache-2.0 | Pesos abiertos (HF) |
| Qwen/Qwen3.8-27B (base) | 27B densos | no disponible | 96,40% | Apache-2.0 | Pesos abiertos (HF) |
| Qwen3.6-35B-A3B | 35B totales, MoE | no disponible | 97,20% | no disponible | Referencia vía OpenRouter |
| GPT-OSS-120B | 120B | no disponible | 98,40% | no disponible | Referencia vía OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible | Referencia vía OpenRouter |

La comparación con las referencias de OpenRouter no es estrictamente equivalente: aquellas usaron un prompt veredicto-primero con razonamiento activado, mientras que PrismVerify y su base usaron decodificación greedosa sin thinking con prompt JSON reason-first.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se documenta soporte multilingüe.
- La evaluación se realizó íntegramente sobre un corpus sintético generado por la propia tubería del autor; el conjunto de test usa dominios disjuntos pero comparte el mismo generador, lo que puede sobreestimar el rendimiento en datos reales.
- No hay resultados publicados en benchmarks de propósito general ni en conjuntos de detección de alucinaciones de terceros, al haberse excluido deliberadamente RAGTruth, HaluEval, MS MARCO y Yelp del entrenamiento.
- Riesgo de alucinación inherente al modelo base Qwen3.8-27B; el ajuste optimiza la tarea de verificación, no elimina sesgos del modelo original.
- La tasa de falsos positivos en QA financiero numérico se mantiene en 1,44%, idéntica al base: las derivaciones aritméticas complejas siguen siendo un punto débil relativo.
- El formato de salida depende de un prompt JSON específico con comprobación previa al veredicto; desviarse de ese esquema puede degradar la calidad de la verificación.
- El modelo está pensado como verificador, no como generador principal; su uso como LLM conversacional general no está evaluado.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el rendimiento en dominios fuera de la distribución sintética de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-Clean-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-Clean-27B-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
