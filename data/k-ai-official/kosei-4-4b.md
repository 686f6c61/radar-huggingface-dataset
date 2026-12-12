# K-Ai-Official/Kosei-4-4B

## Resumen

Kosei 4 4B es un ajuste fino (fine-tune) del modelo instructivo Gemma 4 E4B de Google, desarrollado por K-Ai como sucesor de su anterior K-Oss 9 Mini. Está orientado a asistencia multilingüe en indonesio, inglés y japonés, con un énfasis explícito en matemáticas, generación de código Python y llamada a herramientas de búsqueda web mediante el formato nativo de tool calling de Gemma 4. El autor lo publica como una versión temprana de investigación, entrenada con solo unas 500 iteraciones del optimizador sobre aproximadamente 4000 ejemplos.

El modelo parte de una arquitectura Gemma 4 de tipo multimodal (etiqueta `image-text-to-text`), con unos 4.500 millones de parámetros efectivos y cerca de 8000 millones contando embeddings, según indica la model card. El repositorio en safetensors declara 7.996.156.490 parámetros totales y 16 GB de peso. El ajuste se realizó con QLoRA en 4 bits NF4 sobre una única GPU NVIDIA T4, y el adaptador se fusionó posteriormente en los pesos base.

Su relevancia actual es doble: por un lado, demuestra que es posible especializar un modelo Gemma 4 en un entorno de hardware muy modesto (una T4 de 16 GB) y obtener mejoras notables en tareas concretas como tool calling o matemáticas de primaria; por otro, sirve como caso de estudio de los compromisos que implica un entrenamiento corto, con caídas medibles en MMLU y en comprensión lectora en inglés respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Gemma 4 E4B (image-text-to-text) |
| Parametros totales | 7.996.156.490 (según safetensors); ~4,5B efectivos, ~8B con embeddings según la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con longitud máxima de 2048 tokens) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; pesos publicados en safetensors (FP16/BF16 presumiblemente); no se documentan GGUF ni otras cuantizaciones |
| Idiomas soportados | indonesio (id), inglés (en), japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B en su variante instructiva (`google/gemma-4-E4B-it`), un transformer multimodal capaz de procesar entradas de imagen y texto. El ajuste fino se realizó con QLoRA en precisión 4-bit NF4, con adaptadores LoRA de rango 16 aplicados a las capas de lenguaje, longitud máxima de secuencia de 2048 tokens y precisión FP16 sobre una NVIDIA T4. La pérdida se calculó únicamente sobre los turnos del asistente, enmascarando el contenido de los resultados de búsqueda.

El conjunto de datos combina fuentes públicas y sintéticas: Aya (783 ejemplos), OpenCodeInstruct (709), TyDi QA adaptado a búsqueda web (616), TyDi QA estándar (487), GSM8K (452), MATH de Hendrycks (404), Kai-JP-V1 sintético (403), MBPP (81) e identidad del modelo (39). La distribución por idioma en tokens es 55,9 % inglés, 22,9 % japonés y 21,2 % indonesio. Se aplicó descontaminación por coincidencia exacta para eliminar los conjuntos de evaluación del entrenamiento. El entrenamiento total fue de aproximadamente 500 pasos del optimizador, lo que el propio autor califica de insuficiente para considerarlo un modelo de producción.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones en indonesio, inglés y japonés.
- Razonamiento matemático paso a paso, con especial mejora en problemas tipo GSM8K y capacidad limitada en MATH.
- Generación de código Python, entrenado con OpenCodeInstruct y MBPP.
- Llamada a herramientas de búsqueda web mediante el formato nativo de Gemma 4 (`web_search(query)`), con emisión de etiquetas de tool call que el desarrollador debe interceptar y resolver con su propio backend de búsqueda.
- Soporte de conversaciones multiturno con roles de asistente, usuario y resultados de herramienta.
- Procesamiento multimodal de imagen y texto heredado del modelo base (etiqueta `image-text-to-text`), aunque el ajuste fino se centra en texto.
- No se documenta modo de razonamiento extendido (thinking mode), soporte de audio ni capacidades de agente autónomo más allá del bucle de tool calling.

## Casos de uso

- Asistente de atención al cliente en indonesio y japonés: el modelo puede mantener conversaciones multiturno en ambos idiomas y, con el backend de búsqueda conectado, consultar información actualizada antes de responder. Es adecuado por su entrenamiento específico en estos idiomas, aunque la escasez de datos de conversación informal limita su naturalidad.
- Resolución de problemas matemáticos de nivel escolar: con una precisión del 95 % en GSM8K en inglés según la evaluación del autor, sirve para tutores automáticos o generación de explicaciones paso a paso en entornos educativos.
- Generación de código Python en asistentes de desarrollo: entrenado con OpenCodeInstruct y MBPP, puede completar funciones y explicar fragmentos, aunque su rendimiento en código no se ha evaluado de forma independiente.
- Búsqueda web aumentada (RAG con tool calling): integrado en un pipeline que ejecute `web_search` y devuelva resultados con título, URL y snippet, el modelo puede responder preguntas de actualidad en los tres idiomas con una tasa de llamada a herramienta del 95-100 % en las pruebas del autor.
- Prototipado de agentes de investigación: el bucle de tool calling permite construir agentes que consulten fuentes externas y sinteticen respuestas, útil para experimentación académica sobre agentes con modelos pequeños.
- Evaluación comparativa de técnicas de ajuste eficiente: al estar entrenado con QLoRA en una T4 y publicar métricas antes/después, sirve como referencia para investigadores que estudian el impacto de fine-tunes cortos en modelos Gemma.
- Asistencia multilingüe en entornos con recursos limitados: su tamaño (~8B con embeddings) permite desplegarlo en GPUs de consumo con cuantización, lo que lo hace viable para organizaciones sin infraestructura de gran escala.

## Benchmarks y rendimiento

Datos publicados por el autor, con n=20 por tarea (MATH n=15), sobre subconjuntos aleatorios pequeños; el propio autor advierte que son solo indicativos. Las filas de tool use emplean resultados de búsqueda simulados.

| Metrica | Modelo original (Gemma 4 E4B-it) | Kosei 4 4B |
|---|---|---|
| mmlu_id | 0,65 | 0,60 |
| mmlu_en | 0,65 | 0,60 |
| mmlu_ja | 0,65 | 0,55 |
| math_en_gsm8k | 0,80 | 0,95 |
| math_ja_mgsm | 0,50 | 0,60 |
| math_en_MATH_boxed | 0,00 | 0,0667 |
| reading_id_contains | 0,80 | 0,75 |
| reading_en_contains | 0,80 | 0,65 |
| reading_ja_contains | 0,70 | 0,90 |
| tool_id_call_rate | 0,50 | 1,00 |
| tool_id_answer_acc | 0,30 | 0,95 |
| tool_en_call_rate | 0,60 | 0,95 |
| tool_en_answer_acc | 0,35 | 0,85 |
| tool_ja_call_rate | 0,35 | 1,00 |
| tool_ja_answer_acc | 0,35 | 0,85 |
| tool_math_false_call_rate | 0,00 | 0,00 |
| latency_s | 4,6919 | 2,6299 |
| tokens_per_s | 21,8149 | 17,5438 |
| peak_vram_gb | 11,4393 | 11,4703 |

## Requisitos de hardware

- VRAM estimada: los benchmarks del autor reportan un pico de 11,47 GB en FP16 sobre una T4, por lo que se necesita al menos una GPU de 16 GB para inferencia sin cuantizar.
- GPU recomendadas: NVIDIA T4 (16 GB) es suficiente según las pruebas del autor; también cabe en RTX 4090 (24 GB), A100 (40/80 GB) y H100 para mayor throughput. Para GPUs de 8-12 GB sería necesaria cuantización a 8 o 4 bits, no documentada oficialmente.
- Cabe en GPU de consumo: sí, en modelos con 16 GB o más (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 4090). En GPUs de 8 GB no cabría en FP16.
- Opciones de despliegue: transformers con `AutoModelForMultimodalLM` y `AutoProcessor` (método oficial documentado). No se han publicado pesos GGUF, por lo que llama.cpp y Ollama no están soportados de forma nativa; vLLM y TGI no se mencionan en la model card.
- Latencia y throughput: 2,63 s de latencia y 17,54 tokens/s medidos en la T4 del autor, frente a 4,69 s y 21,81 tokens/s del modelo original en el mismo hardware. La latencia mejora pero el throughput baja ligeramente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Kosei 4 4B | ~8B totales (~4,5B efectivos) | no disponible | Apache 2.0 | Fine-tune de Gemma 4 E4B-it, especializado en id/en/ja y tool calling |
| Gemma 4 E4B-it (base) | ~8B totales (~4,5B efectivos) | no disponible | Gemma license (no Apache 2.0) | Modelo original de Google; mejor MMLU y lectura en inglés, peor tool calling y GSM8K |
| Qwen2.5-Coder (familia) | 1,5B a 32B según variante | hasta 128K en algunas variantes | Apache 2.0 (mayoría) | Usado para generar parte de OpenCodeInstruct; referencia en código, no especializado en id/ja |
| Aya Expanse (familia Cohere) | 8B y 32B | 8K-128K según variante | CC-BY-NC (no comercial en varias versiones) | Multilingüe fuerte; fuente del dataset Aya usado en el entrenamiento |

La comparación directa con Gemma 4 E4B-it es la más significativa: Kosei mejora tool calling (de 0,35-0,60 a 0,85-1,00 en tasa de llamada y precisión) y GSM8K (de 0,80 a 0,95), pero empeora MMLU en los tres idiomas y lectura en inglés (de 0,80 a 0,65). No se dispone de comparaciones con otros fine-tunes específicos de indonesio o japonés en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento muy corto (~500 pasos, ~4000 ejemplos): el autor lo describe explícitamente como modelo de investigación, no apto para producción sin validación adicional.
- El conocimiento general proviene casi por completo de Gemma 4 E4B; el fine-tune no lo amplía y en MMLU se observa una caída de 5 puntos en los tres idiomas.
- No hay datos nativos de matemáticas en indonesio ni japonés: la habilidad matemática se transfiere principalmente del inglés, con resultados limitados en MATH (0,0667).
- Los datos de japonés e indonesio provienen en gran parte de Kai-JP-V1, generado automáticamente y no revisado por hablantes nativos; los errores de ese corpus pueden haberse aprendido.
- Escasez de datos de conversación informal en indonesio y japonés, lo que puede producir un registro poco natural en contextos coloquiales.
- El tool calling se entrenó con conversaciones sintéticas construidas a partir de pasajes de Wikipedia; los resultados de motores de búsqueda reales pueden ser más ruidosos y degradar la precisión.
- Riesgo de alucinación inherente al modelo base, agravado por la evaluación con subconjuntos pequeños (n=20) que no permite conclusiones robustas.
- La licencia Apache 2.0 del fine-tune no exime de verificar las condiciones del modelo base Gemma 4, cuyos términos pueden imponer restricciones adicionales al uso comercial.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja.
- Las métricas de tool use emplean resultados simulados; el rendimiento en producción con APIs reales no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/K-Ai-Official/Kosei-4-4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH (Hendrycks): https://huggingface.co/datasets/EleutherAI/hendrycks_math
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset Kai-JP-V1: https://huggingface.co/datasets/Keanualfahd/Kai-JP-V1
- Paper Aya (Singh et al., 2024): no disponible en la información proporcionada
- Paper TyDi QA (Clark et al., 2020): no disponible en la información proporcionada
- Paper GSM8K (Cobbe et al., 2021): no disponible en la información proporcionada
- Paper MATH (Hendrycks et al., 2021): no disponible en la información proporcionada
- Paper MBPP (Austin et al., 2021): no disponible en la información proporcionada
- Paper OpenCodeInstruct (Ahmad et al., 2025): no disponible en la información proporcionada
