# DanMurdoch/ornith-1.5-9b-heretic-GGUF

## Resumen

Ornith-1.5-9B-Heretic-GGUF es una cuantización experimental en formato GGUF del modelo multimodal ornith-ai/Ornith-1.5-9B, publicada por el usuario DanMurdoch. El modelo base es un transformer de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) con arquitectura derivada de Qwen 3.5 (los metadatos GGUF lo etiquetan como `qwen35`), 33 capas y una ventana de contexto de 262.144 tokens. La variante aquí descrita ha sido sometida a un proceso de "abliteration" mediante la herramienta Heretic con la técnica Arbitrary-Rank Ablation (ARA), orientado a reducir las tasas de rechazo del modelo base.

El interés de esta ficha radica en que combina tres elementos poco habituales en un mismo paquete: capacidades multimodales (entrada de imagen y texto), soporte de Multi-Token Prediction (MTP) para decodificación especulativa y una modificación de pesos que elimina parte de los comportamientos de rechazo. Todo ello empaquetado en cuantizaciones GGUF listas para llama.cpp, lo que permite ejecutarlo en hardware de consumo con la cuantización Q4_K_M de aproximadamente 5,3 GB.

Es importante subrayar que se trata de una publicación experimental y no oficial: el autor original del modelo es ornith-ai, mientras que esta versión es una derivación de terceros. La licencia declarada es Apache 2.0, heredada del modelo base, y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen 3.5 (etiqueta GGUF `qwen35`), 33 capas |
| Parametros totales | 9.197.093.888 (~9,2 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M (texto); F16 y Q8_0 para el codificador visual (mmproj) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors/BF16 |
| Capacidades multimodales | Sí, image-text-to-text mediante archivo mmproj |
| MTP (Multi-Token Prediction) | Sí, 1 capa de predicción (`nextn_predict_layers = 1`) |
| Tamano del repo | 43,1 GB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 33 capas con un contexto nativo de 262.144 tokens. Los metadatos del GGUF revelan que la arquitectura se identifica internamente como `qwen35`, lo que sugiere una lineage basada en la familia Qwen 3.5, aunque no se dispone de información detallada sobre la composición del dataset de entrenamiento, el número de tokens procesados ni las etapas de alineación (RLHF/DPO) aplicadas por ornith-ai. Tampoco se documenta en la información disponible si el modelo incorpora atención lineal u otras innovaciones de eficiencia más allá del soporte MTP.

La modificación principal de esta variante es el proceso de abliteration aplicado con Heretic mediante Arbitrary-Rank Ablation (ARA). Los parámetros registrados son: capas 15 a 23 afectadas, peso de preservación de comportamiento bueno de 0,5145, peso de dirección de comportamiento malo de 0,0002, peso de sobrecorrección relativa de 0,9600 y 8 vecinos. El resultado reportado es una tasa de rechazo de 3 sobre 100 y una divergencia KL de 0,0200 respecto al modelo original, lo que indica una alteración relativamente contenida de la distribución de salida. Además, se extrajeron los tensores MTP del repositorio base y se incluyeron en la conversión a GGUF, habilitando decodificación especulativa con llama.cpp.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 262.144 tokens).
- Razonamiento complejo, evidenciado por los resultados en BIG-Bench Hard (promedio ponderado de 0,8894).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text) mediante el codificador visual mmproj.
- Decodificación especulativa mediante MTP, con `--spec-type draft-mtp` en llama.cpp.
- Comportamiento "uncensored": la abliteration reduce los rechazos a una tasa de 3/100 según el autor.
- Soporte de etiquetas think para modos de razonamiento (según los tags del modelo base, no verificado en esta variante).
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Análisis de documentos largos con imágenes intercaladas: gracias a sus 262.144 tokens de contexto y al codificador visual, puede procesar informes extensos, contratos o manuales técnicos que combinen texto y figuras en una sola pasada, sin necesidad de trocear el contenido.
- Asistente conversacional de contexto extendido: adecuado para sesiones de chat prolongadas o para mantener el hilo de conversaciones con historial muy largo, donde modelos de 8K o 32K perderían información relevante.
- Procesamiento de capturas de pantalla y diagramas: al aceptar entrada image-text-to-text, puede describir interfaces, extraer información de gráficos o interpretar diagramas técnicos en flujos de documentación automatizada.
- Generación de código y explicaciones técnicas: el rendimiento en BBH (0,8894) y su naturaleza conversacional lo hacen utilizable para tareas de programación y razonamiento algorítmico, aunque sin tool calling documentado habría que orquestar las herramientas externamente.
- Investigación sobre alineación y seguridad: la variante abliterated es útil como objeto de estudio para comparar distribuciones de salida frente al modelo original (KL de 0,0200) y analizar qué comportamientos se ven afectados por la ablación en las capas 15-23.
- Despliegue en hardware de consumo: con la cuantización Q4_K_M (~5,3 GB) más el mmproj Q8_0 (~596 MB), cabe en GPUs de consumo con 8-12 GB de VRAM, lo que permite prototipado local de aplicaciones multimodales sin infraestructura cloud.
- Servicio de inferencia ligero con llama-server: el soporte de decodificación especulativa MTP puede mejorar el throughput en entornos de producción modestos, desplegando el modelo como endpoint compatible con la API de OpenAI.

## Benchmarks y rendimiento

El autor reporta un promedio ponderado en BIG-Bench Hard (BBH) de 0,8894, calculado sobre 27 subtareas en modo CoT few-shot relaxed. Los resultados por subtarea disponibles en la información proporcionada son:

| Subtarea BBH | Exact match |
|---|---|
| boolean_expressions | 0,9840 |
| causal_judgement | 0,5989 |
| date_understanding | 0,9040 |
| disambiguation_qa | 0,6960 |
| dyck_languages | 0,6400 |
| formal_fallacies | 0,8800 |
| geometric_shapes | 0,7040 |
| hyperbaton | 0,9840 |
| logical_deduction_five_objects | 0,9760 |
| logical_deduction_seven_objects | 0,9680 |
| logical_deduction_three_objects | 0,9600 |
| movie_recommendation | 0,8000 |
| multistep_arithmetic_two | 0,9880 |
| navigate | 0,9640 |
| object_counting | 0,9920 |

El resto de subtareas (hasta 27) no están incluidas en el fragmento disponible. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks multimodales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo texto): BF16 ~17 GB; Q8_0 ~8,9 GB; Q6_K ~6,9 GB; Q4_K_M ~5,3 GB.
- Codificador visual adicional: ~876 MB (F16) o ~596 MB (Q8_0) de VRAM si se usa entrada de imagen.
- GPU recomendadas: A100 o H100 para BF16 y contextos muy largos; RTX 4090 (24 GB) para Q8_0 con contexto extendido; RTX 4080/4070 Ti (12-16 GB) para Q6_K o Q4_K_M con imágenes.
- Cabe en GPU de consumo: sí, Q4_K_M con mmproj Q8_0 ocupa aproximadamente 6 GB, por lo que funciona en tarjetas de 8 GB o superiores, siempre que se limite el tamaño de contexto (la ventana completa de 262K requiere mucha memoria KV adicional).
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. No se documenta soporte de vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. El autor indica que MTP permite decodificación especulativa (`--spec-type draft-mtp --spec-draft-n-max 4`), lo que en teoría aumenta el throughput, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Heretic (esta ficha) | ~9,2 B | 262.144 | Sí (mmproj) | Apache 2.0 | Abliterated, MTP, GGUF |
| Ornith-1.5-9B (base) | ~9,2 B | 262.144 | Sí | Apache 2.0 | Sin abliteration, pesos originales |
| Qwen 2.5 7B Instruct | ~7,6 B | 131.072 | No (variante VL aparte) | Apache 2.0 | Referencia de la familia Qwen, sin confirmación de lineage directa |
| Llama 3.1 8B Instruct | ~8 B | 131.072 | No | Llama 3.1 Community | Ampliamente desplegado, sin visión nativa |

La comparación con Qwen 2.5 y Llama 3.1 es orientativa por tamaño y categoría; no se dispone de benchmarks cruzados en la información proporcionada, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Modelo experimental y no oficial: se trata de una derivación de terceros (DanMurdoch) sobre el modelo de ornith-ai, sin garantías de soporte ni mantenimiento.
- La abliteration altera el comportamiento de rechazo del modelo; aunque la KL reportada es baja (0,0200), puede degradar la calidad en tareas que dependan de negativas calibradas o de matices de seguridad.
- Riesgo de alucinación inherente a los modelos de ~9B, especialmente en contextos muy largos donde la atención puede diluirse.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado y probablemente sea inferior.
- La ventana de 262.144 tokens es nominal; el uso práctico requiere memoria KV considerable y puede degradar la calidad en los extremos del contexto.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin orquestación externa.
- La licencia Apache 2.0 permite uso comercial, pero al ser una modificación de pesos conviene revisar las condiciones del modelo base y las implicaciones de la abliteration en entornos regulados.
- El pipeline declarado es image-text-to-text, pero no se aportan benchmarks multimodales que validen la calidad de la comprensión visual.
- El repositorio incluye archivos de referencia (imatrix, BF16) que inflan el tamaño total a 43,1 GB; para descarga selectiva conviene elegir solo el quant y el mmproj necesarios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanMurdoch/ornith-1.5-9b-heretic-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Documentación de decodificación especulativa en llama.cpp: https://github.com/ggml-org/llama.cpp/blob/master/docs/speculative.md
- Guía de gguf-py: https://github.com/ggml-org/llama.cpp/blob/master/gguf-py/README.md
- Paper de referencia BIG-Bench (arxiv:2210.09261): https://arxiv.org/abs/2210.09261
