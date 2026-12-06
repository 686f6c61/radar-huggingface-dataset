# flintglass/Gemma-4-26B-A4B-PrismVerify

## Resumen

Flintglass Gemma-4-26B-A4B-PrismVerify es un ajuste fino especializado del modelo multimodal `google/gemma-4-26b-a4b-it` (26B parámetros totales, 4B activos, arquitectura MoE) orientado a una única tarea: la verificación de fidelidad (groundedness) y detección de alucinaciones en pipelines de RAG. Lo desarrolla el usuario independiente flintglass y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo recibe un contexto, una consulta y una respuesta candidata, y emite un objeto JSON compacto con un veredicto binario (FAITHFUL o HALLUCINATED) y una justificación breve basada en evidencia. Según la model card, el ajuste se realizó sobre pares contrafactuales del corpus `flintglass/PrismVerify-Hard-Corpus`, congelando el resto de capacidades del modelo base (visión, audio y expertos enrutados).

Su relevancia radica en el equilibrio entre coste computacional y rendimiento: con solo 4B parámetros activos, el autor reporta un F1 de detección de alucinaciones del 98,31% y una precisión pairwise contrafactual del 96,62%, superando ligeramente a un denso de 27B (Qwen3.8-27B) en la tarea específica. Es, por tanto, una pieza pensada para integrarse como juez intermedio en arquitecturas RAG y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (hereda de Gemma-4-26B-A4B) |
| Parametros totales | 25.805.933.872 (≈25,8B) |
| Parametros activos | ≈4B (por token, según nomenclatura A4B) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF Q4_K_M y Q5_K_M publicadas por el autor; bfloat16 en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26b-a4b-it`, un transformer multimodal con mezcla de expertos (MoE) de 26B parámetros totales y aproximadamente 4B activos por token, capaz de procesar texto e imágenes (pipeline `image-text-to-text`). El ajuste de flintglass se limita a la tarea de verificación de fidelidad: según la model card, los expertos enrutados, las capacidades de visión y audio y el resto de la red permanecen congelados, de modo que se preserva la fidelidad multimodal y de enrutamiento del modelo base.

El entrenamiento se realizó sobre pares contrafactuales de groundedness del dataset `flintglass/PrismVerify-Hard-Corpus`, íntegramente bajo licencia Apache-2.0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; la model card solo indica que el ajuste se centra en la tarea de verificación. La salida está fuertemente restringida a JSON compacto, con un 99,72% de salidas JSON válidas reportadas sobre el conjunto de evaluación.

## Capacidades

- Verificación de fidelidad (groundedness) de respuestas generadas frente a un contexto dado.
- Detección de alucinaciones con veredicto binario y justificación breve en JSON.
- Evaluación de pares contrafactuales: distingue respuestas correctas de variantes manipuladas mínimamente.
- Salida estructurada JSON con alta tasa de validez (99,72% reportado).
- Capacidades multimodales heredadas del modelo base (imagen-texto), aunque el ajuste se centra en texto.
- Soporte de plantilla de chat y modo de pensamiento desactivable (`enable_thinking=False` en el ejemplo).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de razonamiento agéntico multi-paso en la información disponible.

## Casos de uso

- Verificación de respuestas en RAG: dado un contexto recuperado, una consulta y la respuesta del generador, el modelo emite un veredicto FAITHFUL/HALLUCINATED que permite filtrar o regenerar respuestas antes de mostrarlas al usuario.
- Control de calidad en pipelines de atención al cliente: validar que las respuestas automáticas se apoyan en la documentación recuperada y no inventan datos (precios, plazos, condiciones).
- Auditoría de contratos y documentos legales: comprobar si una respuesta sobre una cláusula se ajusta al texto fuente, con la ventaja de que el modelo compara cifras y umbrales de forma estricta.
- Fact-checking automatizado en redacciones: contrastar afirmaciones generadas o extraídas contra fuentes citadas y marcar discrepancias antes de publicar.
- Evaluación de modelos generativos: usar el verificador como juez automático en procesos de evaluación de otros LLM, midiendo la tasa de alucinación sobre un corpus de referencia.
- Moderación de contenido informativo: detectar afirmaciones no sustentadas en bases de conocimiento internas antes de reenviarlas a canales públicos.
- Enrutamiento de consultas en agentes: integrar el verificador como paso previo a la ejecución de acciones, bloqueando respuestas no fundamentadas en el contexto disponible.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto estrictamente held-out OOD `PrismVerify-Hard` (1.066 filas / 533 pares contrafactuales):

| Modelo | Activos / Totales | F1 alucinación | Precisión pairwise | FPR hard-faithful | JSON válido |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 27B / 27B | 98,15% | 96,25% | 3,19% | 100,0% |
| google/gemma-4-26b-a4b-it (base) | 4B / 26B | 97,96% | 95,87% | 3,00% | 99,53% |
| flintglass/Gemma-4-26B-A4B-PrismVerify | 4B / 26B | 98,31% | 96,62% | 1,88% | 99,72% |
| Delta vs base gemma-4-26b-a4b-it | — | +0,35 pts | +0,75 pts | -1,12 pts (-37%) | +0,19 pts |

Los datos proceden exclusivamente de la model card del autor; no se han publicado resultados independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 52 GB para los pesos completos (el repo ocupa 51,6 GB), más overhead de activaciones y KV cache; requiere GPU de 80 GB (A100/H100) o reparto multi-GPU.
- Cuantización GGUF Q4_K_M: aproximadamente 16 GB, viable en GPUs consumer de 24 GB (RTX 4090, RTX 3090) y en configuraciones con offload parcial.
- Cuantización GGUF Q5_K_M: aproximadamente 18 GB, también compatible con GPUs de 24 GB.
- Despliegue: `transformers` (referencia en la model card), llama.cpp/Ollama para GGUF, y potencialmente vLLM/TGI para el formato safetensors (no documentado explícitamente por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 alucinación (PrismVerify-Hard) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/Gemma-4-26B-A4B-PrismVerify | 4B activos / 26B totales | no disponible | 98,31% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| google/gemma-4-26b-a4b-it | 4B activos / 26B totales | no disponible | 97,96% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B | 27B densos | no disponible | 98,15% | no disponible en la información | Hugging Face |

La comparación se limita a la tarea de verificación de fidelidad evaluada por el propio autor; no hay datos de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible para comparar capacidades generales.

## Limitaciones y advertencias

- El modelo está especializado en verificación de fidelidad; su uso como generador general puede degradar la calidad respecto al modelo base.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Riesgo de sesgo heredado del modelo base Gemma-4, no analizado en la model card.
- Riesgo de alucinación en las justificaciones del propio verificador: aunque el veredicto sea correcto, la razón puede contener imprecisiones.
- Los benchmarks proceden exclusivamente del autor y del conjunto de evaluación del propio autor; no hay validación independiente.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento por si hubiera obligaciones adicionales no reflejadas.
- No se documentan límites de contexto ni comportamiento en contextos muy largos.
- El formato JSON de salida requiere prompts de sistema estrictos; fuera de ese formato el comportamiento no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Hard-Corpus
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-GGUF
- Colección Flintglass Prism Open Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
