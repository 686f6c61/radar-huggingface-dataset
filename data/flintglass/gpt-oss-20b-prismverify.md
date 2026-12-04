# flintglass/GPT-OSS-20B-PrismVerify

## Resumen

GPT-OSS-20B-PrismVerify es un ajuste fino del modelo abierto de OpenAI `openai/gpt-oss-20b`, desarrollado por flintglass, especializado en la verificación de fidelidad (groundedness) y detección de alucinaciones en respuestas generadas dentro de pipelines de generación aumentada por recuperación (RAG). El modelo recibe un contexto y una respuesta candidata, y emite un veredicto JSON estricto indicando si cada afirmación está respaldada por el contexto. Forma parte del conjunto Flintglass Prism Quintet, junto con PrismAgent, PrismSQL, PrismCode y PrismGuard.

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 20.914.757.184 parámetros totales y aproximadamente 3.600 millones activos por token, heredados del modelo base. El ajuste se realizó mediante GRPO puro on-policy (RLVR) con rango 32, 8 rollouts y learning rate 1,5e-5 con decaimiento coseno, sobre el corpus PrismVerify-Corpus con separación estricta entre entrenamiento y prueba.

Su relevancia radica en que ofrece una licencia Apache-2.0 sin restricciones para uso comercial y un rendimiento medido sobre 8.857 tareas de verificación sin fuga de datos, con una F1 de alucinación agregada de 0,7444 en cinco benchmarks y un 99,7% de cumplimiento estricto de JSON. Está pensado como componente de control de calidad en sistemas RAG en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), derivado de `openai/gpt-oss-20b` |
| Parametros totales | 20.914.757.184 (aprox. 20,9 mil millones) |
| Parametros activos | Aprox. 3.600 millones por token (MoE) |
| Longitud de contexto | Hasta 16.384 tokens en el ejemplo de despliegue con vLLM; evaluado en contexto de 8K en LongRAG-Bench |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M publicados en el repositorio GGUF; bfloat16 para pesos completos |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (repo principal), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de `openai/gpt-oss-20b`, un transformer con mezcla de expertos de aproximadamente 20,9 mil millones de parámetros totales y unos 3,6 mil millones activos por token. El ajuste fino se realizó con GRPO puro on-policy (RLVR), con rango 32, K=8 rollouts por prompt, learning rate de 1,5e-5 con decaimiento coseno, sin destilación de profesor sintético ni técnicas de colapso de concisión. El corpus de entrenamiento es `flintglass/PrismVerify-Corpus`, con separación estricta y sin fuga entre entrenamiento y prueba.

La innovación principal es la formulación de la verificación como tarea de recompensa verificable: el modelo aprende a emitir un veredicto JSON con los campos `verdict`, `is_hallucinated` y `reason` (máximo 25 palabras), evaluado sobre cinco benchmarks de fidelidad y detección de alucinaciones. El checkpoint publicado corresponde al paso 30, seleccionado por lograr la mayor F1 agregada y el mejor rendimiento en FinQA-OOD, DocNLI y LongRAG-Bench, aunque el paso 15 también superaba al modelo base. No se documentan innovaciones de atención lineal ni decodificación especulativa propias.

## Capacidades

- Verificación de fidelidad RAG: determina si cada afirmación, número, fecha y atribución de una respuesta candidata está respaldada estrictamente por el contexto proporcionado.
- Detección de alucinaciones: clasifica respuestas como FAITHFUL o HALLUCINATED con justificación breve.
- Salida JSON estricta: cumple el esquema `{"verdict":"FAITHFUL"|"HALLUCINATED","is_hallucinated":false|true,"reason":"<=25 words"}` con un 99,7% de cumplimiento medio y un 100% en contexto de 8K.
- Manejo de contexto largo: evaluado en tareas de 8K tokens (LongRAG-Bench) con F1 de alucinación de 0,9431.
- Dominio financiero zero-shot: evaluado en FinQA-OOD con F1 de alucinación de 0,5047.
- Soporte de plantilla de chat y despliegue en transformers y vLLM.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Control de calidad en pipelines RAG: insertar el modelo como verificador posterior a la generación, comparando cada respuesta con los documentos recuperados antes de mostrarla al usuario; su salida JSON estricta facilita el filtrado automático.
- Evaluación automática de sistemas RAG: usar el modelo como juez de fidelidad sobre lotes de pares contexto-respuesta, sustituyendo revisiones manuales en entornos de integración continua.
- Moderación de contenido generado en atención al cliente: verificar que las respuestas del chatbot no inventen cifras, fechas o políticas antes de enviarlas, aprovechando su rendimiento en HaluEval y RAGTruth.
- Verificación en dominios financieros: aplicar el modelo en modo zero-shot sobre informes y respuestas de asistentes financieros, dado su rendimiento medido en FinQA-OOD.
- Auditoría de documentación larga: procesar contextos de hasta 8K tokens para validar resúmenes o respuestas sobre informes extensos, con el 100% de cumplimiento JSON observado en LongRAG-Bench.
- Despliegue en local con cuantización GGUF: ejecutar el modelo con llama.cpp, Ollama o LM Studio usando Q4_K_M o Q5_K_M para verificación en entornos sin GPU de datacenter.
- Generación de datos de evaluación: producir etiquetas de fidelidad y justificaciones breves para construir conjuntos de prueba de sistemas RAG.

## Benchmarks y rendimiento

Evaluación con prompts idénticos, decodificación greedy determinista (temperatura 0,0) y análisis JSON estricto, sobre 8.857 tareas sin fuga.

| Benchmark (tareas) | Base `openai/gpt-oss-20b` (F1 aluc. / F1 macro) | PrismVerify (F1 aluc. / F1 macro) | Delta | Tasa JSON |
|---|---:|---:|---:|---:|
| Media 5 benchmarks (8.857) | 0,7375 / 0,7772 | 0,7444 / 0,7836 | +0,69 / +0,64 | 99,7% |
| RAGTruth Test (2.700) | 0,7617 / 0,8145 | 0,7587 / 0,8113 | -0,30 / -0,32 | 99,9% |
| HaluEval Test (1.500) | 0,7143 / 0,6787 | 0,7159 / 0,6841 | +0,16 / +0,54 | 99,1% |
| DocNLI Test (2.000) | 0,7842 / 0,7757 | 0,7996 / 0,7878 | +1,54 / +1,21 | 99,7% |
| FinQA-OOD zero-shot financiero (1.657) | 0,4939 / 0,6849 | 0,5047 / 0,6928 | +1,08 / +0,79 | 99,9% |
| LongRAG-Bench contexto 8K (1.000) | 0,9332 / 0,9320 | 0,9431 / 0,9420 | +0,99 / +1,00 | 100,0% |

El modelo supera al base en 4 de 5 benchmarks; en RAGTruth queda ligeramente por debajo. El checkpoint publicado es el paso 30; el paso 15 también superaba al base en los dos compuestos agregados.

## Requisitos de hardware

- Pesos completos en bfloat16: aproximadamente 41,9 GB de repositorio; se recomienda GPU con al menos 48 GB de VRAM (A100 80 GB, H100, L40S) para inferencia cómoda con contexto largo.
- Cuantización GGUF Q4_K_M: reduce el peso a un rango manejable para GPUs de consumo; Q5_K_M ofrece mayor calidad con algo más de memoria. No se especifican cifras exactas de VRAM en la información disponible.
- GPU de consumo: las versiones GGUF Q4_K_M y Q5_K_M están verificadas con `llama-cli`, por lo que son aptas para GPUs consumer con memoria suficiente; no se detalla el mínimo exacto.
- Despliegue: transformers (con `device_map="auto"`), vLLM (ejemplo con `--dtype bfloat16 --max-model-len 16384`), llama.cpp, Ollama y LM Studio mediante los GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 alucinación media (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismVerify | 20,9B totales / 3,6B activos | Hasta 16K en despliegue; evaluado en 8K | 0,7444 | Apache-2.0 | Hugging Face, GGUF |
| openai/gpt-oss-20b (base) | 20,9B totales / 3,6B activos | No disponible en la información | 0,7375 | Apache-2.0 | Hugging Face |
| GPT-OSS-20B-PrismGuard | 20,9B totales / 3,6B activos | 8K | No disponible | Apache-2.0 | Hugging Face, GGUF |
| GPT-OSS-20B-PrismAgent | 20,9B totales / 3,6B activos | No disponible | No disponible | Apache-2.0 | Hugging Face, GGUF |

La comparación directa con verificadores de alucinaciones de otros autores no está disponible en la información proporcionada. Dentro de la familia Flintglass, PrismVerify es el modelo especializado en verificación de fidelidad, mientras que PrismGuard se orienta a seguridad de agentes y prompt injection.

## Limitaciones y advertencias

- Idiomas: la model card indica únicamente inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Dominio: el ajuste se centra en verificación de fidelidad RAG; su uso como modelo generativo general puede degradar la calidad respecto al base.
- RAGTruth: el modelo queda ligeramente por debajo del base en este benchmark (-0,30 F1 de alucinación), por lo que no mejora en todos los conjuntos.
- FinQA-OOD: la F1 de alucinación de 0,5047 en dominio financiero zero-shot es moderada; no debe asumirse precisión alta fuera de la distribución de entrenamiento.
- Riesgo de alucinación del propio verificador: aunque el modelo está entrenado para detectar alucinaciones, no se documentan garantías formales; sus veredictos deben tratarse como señales probabilísticas.
- Formato: requiere respetar el esquema JSON y la plantilla de chat; fuera de ese formato el rendimiento puede degradarse.
- Licencia Apache-2.0: permite uso comercial sin restricciones, pero no se ofrece garantía ni soporte por parte del autor.
- Adopción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify
- GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismVerify-GGUF
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Colección Prism Quintet: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- PrismAgent: https://huggingface.co/flintglass/GPT-OSS-20B-PrismAgent
- PrismSQL: https://huggingface.co/flintglass/GPT-OSS-20B-PrismSQL
- PrismCode: https://huggingface.co/flintglass/GPT-OSS-20B-PrismCode
- PrismGuard: https://huggingface.co/flintglass/GPT-OSS-20B-PrismGuard
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
