# FINAL-Bench/Darwin-31B-Opus

## Resumen

Darwin-31B-Opus es un modelo de lenguaje de 31.273 millones de parámetros desarrollado por FINAL-Bench mediante fusión evolutiva de dos modelos derivados de la familia Gemma 4. Concretamente, se construye a partir de google/gemma-4-31B-it (modelo "padre") y TeichAI/gemma-4-31B-it-Claude-Opus-Distill (modelo "madre"), combinados con el motor propietario Darwin V6, que asigna un ratio de mezcla independiente a cada uno de los 1.188 tensores del modelo en lugar de aplicar una proporción uniforme.

El modelo hereda del padre la arquitectura densa de Gemma 4 de 31B, su naturaleza multimodal (image-text-to-text) y una ventana de contexto de 256K tokens, mientras que de la madre incorpora la destilación de razonamiento de alta intensidad de Claude 4.6 Opus, orientada a código, ciencia y análisis. El resultado es un modelo con modo de razonamiento explícito (thinking) y soporte declarado de más de 140 idiomas, publicado bajo licencia Apache 2.0.

Su relevancia actual radica en dos factores: por un lado, declara un 85,9 % de precisión en GPQA Diamond, un benchmark de preguntas científicas de nivel doctorado, lo que sitúa su rendimiento en razonamiento muy por encima de lo habitual en modelos densos de ~31B; por otro, mantiene una licencia permisiva y pesos abiertos en safetensors, lo que facilita su evaluación y despliegue por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4), multimodal image-text-to-text |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (declarado en la model card) |
| Tipos de cuantizacion | no disponible para este checkpoint (existen builds GGUF de otros modelos de la familia Darwin) |
| Idiomas soportados | en, ko, ja, zh, multilingual (140+ idiomas declarados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), libreria transformers |

## Arquitectura y entrenamiento

Darwin-31B-Opus no es un modelo entrenado desde cero, sino el resultado de una fusión de pesos (model merging) entre dos checkpoints de Gemma 4 de 31B. El motor Darwin V6 realiza un diagnóstico a nivel de tensor (Model Diagnostic Scan, MDS) de ambos progenitores antes de la mezcla y asigna a cada uno de los 1.188 tensores un ratio óptimo independiente. La model card menciona también técnicas de fusión tipo DARE-TIES y una guía basada en MRI, aunque no se detalla el procedimiento exacto ni los hiperparámetros empleados.

El modelo padre aporta la base arquitectónica densa, el tokenizador multilingüe y la ventana de 256K tokens; el modelo madre aporta la destilación de razonamiento de Claude 4.6 Opus con "high-effort reasoning". No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset de destilación ni si hubo fases adicionales de RLHF o DPO posteriores a la fusión. Tampoco se documentan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 256K tokens.
- Razonamiento explícito en modo thinking, con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento científico y de nivel doctorado, evidenciado por el resultado declarado en GPQA Diamond.
- Capacidades multimodales de entrada image-text-to-text heredadas de Gemma 4.
- Generación y análisis de código, reforzado por la destilación de Claude Opus en código, ciencia y análisis.
- Soporte multilingüe amplio: inglés, coreano, japonés, chino y más de 140 idiomas declarados.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Razonamiento científico asistido: el modelo puede resolver preguntas de nivel doctorado en física, química y biología, lo que lo hace útil como asistente de investigación para revisión de hipótesis y explicación de conceptos avanzados.
- Análisis de documentación técnica extensa: con 256K tokens de contexto puede ingerir manuales completos, especificaciones o bases de código y responder preguntas cruzadas sin truncar el material.
- Asistente de programación: la destilación de Claude Opus en código permite generar, revisar y explicar fragmentos de código, así como depurar errores en pipelines de desarrollo.
- Atención al cliente multilingüe: el soporte de más de 140 idiomas y su naturaleza conversacional permiten gestionar conversaciones multi-turno en inglés, coreano, japonés o chino con contexto largo de historial.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados combinados con texto.
- Evaluación comparativa de modelos: su licencia Apache 2.0 y pesos en safetensors lo hacen adecuado como baseline reproducible en estudios de razonamiento y fusión de modelos.
- Generación de material didáctico técnico: puede producir explicaciones paso a paso con razonamiento visible, útil para tutoriales y formación interna.

## Benchmarks y rendimiento

| Benchmark | Metrica | Darwin-31B-Opus | Notas |
|---|---|---|---|
| GPQA Diamond | Accuracy | 85,9 | Resultado declarado por el autor, no verificado de forma independiente |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks adicionales para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 70-80 GB para inferencia cómoda.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU (2x RTX 4090 24GB o 2x A6000 48GB) para BF16.
- En consumer GPU: no cabe en una única RTX 4090 en BF16; sería necesario cuantizar a 8 bits o 4 bits, aunque no se documentan cuantizaciones oficiales de este checkpoint concreto.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI son compatibles con arquitecturas Gemma; llama.cpp u Ollama requerirían una conversión GGUF no publicada para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darwin-31B-Opus | 31,27B | 256K | 85,9 (declarado) | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | ~31B | 256K | no disponible | Gemma license | Hugging Face |
| TeichAI/gemma-4-31B-it-Claude-Opus-Distill | ~31B | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los dos modelos progenitores, ya que no se dispone de datos de benchmarks de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El resultado de GPQA Diamond (85,9) está declarado por el autor y marcado como no verificado; debe tratarse con cautela hasta que exista replicación independiente.
- Al ser una fusión de pesos, puede heredar sesgos de ambos progenitores, incluidos los del corpus de destilación de Claude Opus y los de Gemma 4.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en dominios científicos donde el modelo puede producir razonamientos plausibles pero incorrectos.
- El modo thinking puede aumentar la latencia y el consumo de tokens; en producción conviene evaluar cuándo activarlo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines que requieran invocación de funciones.
- Aunque declara más de 140 idiomas, la calidad fuera de inglés, coreano, japonés y chino no está validada en la información disponible.
- El tamaño del repositorio (62,6 GB) y la ausencia de cuantizaciones oficiales dificultan el despliegue en hardware de consumo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones derivadas de los modelos progenitores, en particular las de Gemma 4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FINAL-Bench/Darwin-31B-Opus
- Demo Space: https://huggingface.co/spaces/FINAL-Bench/Darwin-31B-Opus
- Modelo padre: https://huggingface.co/google/gemma-4-31B-it
- Modelo madre: https://huggingface.co/TeichAI/gemma-4-31B-it-Claude-Opus-Distill
- Leaderboard FINAL Bench: https://huggingface.co/spaces/FINAL-Bench/Leaderboard
- Leaderboard ALL Bench: https://huggingface.co/spaces/FINAL-Bench/all-bench-leaderboard
- Colección POCKET: https://huggingface.co/collections/FINAL-Bench/pocket-models-6a618ee5d23eafb7e185a5c6
- Paper DARE (arXiv:2311.03099): https://arxiv.org/abs/2311.03099
- Paper referenciado (arXiv:2605.14386): https://arxiv.org/abs/2605.14386
