# mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3

## Resumen

Tenet-106B-A12B-GLM4.5-Unslop-v3 es un ajuste fino (finetune) del modelo MoE zai-org/GLM-4.5-Air, publicado por el autor mr-andrey-isachenko dentro de su línea de trabajo "Tenet". El modelo conserva la arquitectura GLM-4.5-Air (tipo glm4_moe) y el tamaño del modelo base: 110.468.824.832 parámetros totales en pesos (etiquetado comercialmente como 106B-A12B, es decir, del orden de 106.000 millones de parámetros totales y unos 12.000 millones activos por token). El repo ocupa 286,5 GB en formato safetensors, lo que indica pesos en FP8.

El ajuste se orienta a tres ejes declarados por el autor: "unslop" (reducción de respuestas genéricas o de relleno), capacidades agénticas con uso de herramientas (tool-use) y generación de código, todo ello mediante GRPO sobre datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR). El modelo se distribuye bajo licencia Apache-2.0 y está pensado para despliegue en vLLM y para su uso vía OpenRouter.

Su relevancia práctica radica en que ofrece una alternativa afinada y abierta sobre un MoE de ~106B con solo ~12B activos, lo que reduce el coste de inferencia frente a modelos densos de tamaño comparable, y en que el autor publica además una escalera de cuantizaciones GGUF oficiales para llama.cpp/Ollama/LM Studio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe (transformer Mixture-of-Experts del linaje GLM-4.5-Air) |
| Parametros totales | 110.468.824.832 (~106B nominales) |
| Parametros activos | ~12B (según denominación A12B del autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (pesos publicados); GGUF oficiales IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repo complementario |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo complementario |

## Arquitectura y entrenamiento

El modelo es un transformer Mixture-of-Experts de tipo glm4_moe, derivado directamente de zai-org/GLM-4.5-Air mediante finetune. Con 110.468.824.832 parámetros totales y una activación nominal de ~12B por token, sigue el patrón de los MoE modernos: muchos expertos disponibles, pero solo un subconjunto activado en cada paso, lo que permite un rendimiento de modelo grande con coste de inferencia de modelo mediano. Los pesos se publican en safetensors con precisión FP8, y el repo incluye etiquetas de decodificación especulativa (MTP, multi-token prediction), lo que sugiere que se conserva el mecanismo de predicción multi-token del modelo base para acelerar la generación.

El entrenamiento posterior al base se describe mediante GRPO (Group Relative Policy Optimization) sobre tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El autor menciona además una receta de "Lancet" con protección CKA de subespacios para las cuantizaciones GGUF oficiales, advirtiendo que los cuantizadores uniformes genéricos comprimen las compuertas del router MoE de forma uniforme y degradan la ortogonalidad del subespacio Lancet. No se detalla el número de tokens de entrenamiento, la composición exacta de los datasets ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Razonamiento y matemáticas: resultados declarados en MATH-500 (75,6 % de precisión) y GSM8K (88,8 % de precisión).
- Generación de código y tareas de SQL, reforzadas mediante el dataset Tenet-Incident-SQL-RLVR.
- Uso de herramientas (tool calling / function calling) y flujos agénticos, según las etiquetas agentic y tool-use del autor.
- Razonamiento multi-paso y comportamiento orientado a agentes.
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la inferencia.
- Reducción de respuestas genéricas o de relleno ("unslop") como objetivo explícito del ajuste.
- Compatible con endpoints y con despliegue en vLLM; también con OpenRouter según las etiquetas.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes de programación gracias a su ajuste en código y a su soporte de tool calling, lo que permite invocar linters, ejecutar tests o consultar documentación desde el propio flujo agéntico.
- Agentes autónomos multi-paso: su naturaleza MoE con ~12B parámetros activos abarata las llamadas repetidas típicas de los bucles agénticos, y el ajuste GRPO orientado a tool-use facilita la planificación y ejecución de tareas encadenadas.
- Consultas y análisis sobre SQL: el dataset Tenet-Incident-SQL-RLVR apunta a escenarios de incidentes y consultas SQL; el modelo puede usarse para generar, revisar o depurar consultas en herramientas de observabilidad y bases de datos analíticas.
- Atención al cliente multilingüe: cubre inglés, chino y ruso, por lo que resulta adecuado para soporte automatizado en esos tres idiomas, con respuestas más concisas gracias al ajuste "unslop".
- Asistente de razonamiento matemático: con un 88,8 % en GSM8K y un 75,6 % en MATH-500, puede emplearse en tutores o verificadores de problemas de nivel escolar y preuniversitario.
- Evaluación de instrucciones complejas: el 82,4 % de precisión estricta a nivel de prompt en IFEval lo hace útil para tareas que exigen seguir formatos y restricciones estrictas, como generación de informes estructurados o extracción con plantillas.
- Despliegue en entornos con GPU limitada: la disponibilidad de GGUF oficiales (IQ2_XS a Q8_0) permite ejecutar el modelo en llama.cpp, Ollama o LM Studio en equipos con menos VRAM que la necesaria para FP8 completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,824399 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,784685 |
| GSM8K | Accuracy | 0,887794 |
| GSM8K | Flexible Extract | 0,887794 |
| GPQA Diamond | Accuracy | 0,414141 |
| GPQA Diamond | Zero-shot Accuracy | 0,414141 |
| MMLU-Pro | Accuracy | 0,462302 |

No se han publicado en la información disponible resultados de benchmarks de código (HumanEval, MBPP) ni comparativas directas con el modelo base GLM-4.5-Air.

## Requisitos de hardware

- VRAM estimada en FP8: el repo pesa 286,5 GB, por lo que la inferencia en FP8 requiere del orden de 280 GB de VRAM, lo que exige múltiples GPU de centro de datos.
- GPU recomendadas para FP8: varias H100 (80 GB) o A100 (80 GB) en paralelo; no cabe en una sola GPU de 80 GB.
- Cuantizaciones GGUF oficiales: IQ2_XS, IQ3_M, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 en el repo complementario Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF. Las variantes bajas (IQ2_XS, IQ3_M) son las únicas plausibles en consumer GPU de gama alta (RTX 4090 de 24 GB) o en Mac con memoria unificada; Q4_K_M y superiores requieren más memoria.
- Opciones de despliegue: vLLM (recomendado por el autor, usado en sus evaluaciones), llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput: no disponibles. El modelo incluye MTP para decodificación especulativa, lo que debería mejorar el throughput frente a decodificación autoregresiva estándar, pero no se publican cifras.
- Advertencia del autor: evitar cuantizadores automáticos de terceros, que degradan las compuertas del router MoE y la ortogonalidad del subespacio Lancet; usar los GGUF oficiales con protección CKA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-106B-A12B-GLM4.5-Unslop-v3 | ~106B totales / ~12B activos | no disponible | Apache-2.0 | Finetune GRPO de GLM-4.5-Air, orientado a agentes y tool-use |
| zai-org/GLM-4.5-Air (base) | ~106B totales / ~12B activos | no disponible | no disponible en esta ficha | Modelo base del que deriva este finetune |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de comparativas publicadas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; conviene reproducirlos antes de tomar decisiones de producción.
- MMLU-Pro (46,2 %) y GPQA Diamond (41,4 %) son resultados moderados, lo que sugiere que el ajuste no prioriza conocimiento enciclopédico ni razonamiento científico avanzado.
- Solo se declaran tres idiomas (inglés, chino y ruso); el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información disponible; no debe asumirse la del modelo base sin verificación.
- Riesgo de alucinación estándar en modelos de lenguaje; no se documentan medidas específicas de mitigación.
- Sesgos conocidos: no documentados por el autor.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de GLM-4.5-Air conviene revisar también las condiciones del modelo base.
- El autor advierte explícitamente contra cuantizaciones automáticas de terceros por degradación del router MoE; en producción deben usarse los GGUF oficiales.
- El modelo se distribuye en FP8, lo que implica requisitos de hardware de centro de datos para la versión completa; el despliegue en consumer GPU depende de cuantizaciones GGUF de baja precisión con la consiguiente pérdida de calidad.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- Repo GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repo SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Systems Report: https://doi.org/10.5281/zenodo.24845085
- DOI v4 Paper: https://doi.org/10.5281/zenodo.24945467
