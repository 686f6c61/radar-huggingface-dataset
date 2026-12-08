# KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft-v2

## Resumen

KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft-v2 es un ajuste fino (SFT) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario KBayoud en el contexto de la competición HALO (white-circle). El objetivo declarado del ajuste es la "abstención" (abstention): enseñar al modelo a reconocer cuándo no sabe responder a una pregunta en lugar de alucinar, un comportamiento crítico en entornos de producción donde una respuesta incorrecta con alta confianza puede ser más costosa que un "no lo sé".

Se trata de un adaptador LoRA fusionado sobre el modelo base de Google, con 25.805.936.206 parámetros totales (unos 25,8 mil millones) y un repositorio de 51,6 GB en formato safetensors. El pipeline declarado es image-text-to-text, lo que confirma que conserva la capacidad multimodal del modelo original, aunque la mayor parte de los datasets de entrenamiento citados son de texto (SQuAD v2, GSM8K, MMLU, TriviaQA, When2Call y un conjunto sintético de matemáticas no respondibles).

El modelo es relevante por dos motivos: por un lado, aplica una técnica de alineación específica (entrenamiento para la abstención) sobre un modelo MoE de última generación; por otro, es un ejemplo de ajuste comunitario sobre un modelo gated, con licencia Apache 2.0 heredada del base. La información pública disponible es escasa (0 descargas, 0 likes en el momento de la consulta) y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), basado en google/gemma-4-26B-A4B-it |
| Parametros totales | 25.805.936.206 (25,8 B) |
| Parametros activos | 4 B (según el sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (51,6 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26B-A4B-it: un transformer con mezcla de expertos (MoE) de aproximadamente 25,8 mil millones de parámetros totales y unos 4 mil millones activos por token, con capacidad multimodal de entrada de imagen y texto. Sobre este base se aplicó un ajuste supervisado (SFT) mediante LoRA, posteriormente fusionado en los pesos finales, orientado a la abstención. El autor etiqueta el resultado con "lora", "halo" y "halo-competition", lo que sitúa el trabajo en el marco de la competición HALO (white-circle) sobre calibración y reconocimiento de límites del conocimiento.

Los datos de entrenamiento citados en la model card incluyen KBayoud/know-your-limits-sft-v2, KBayoud/know-your-limits-raw y KBayoud/know-your-limits-eval como conjuntos propios, junto con rajpurkar/squad_v2 (preguntas no respondibles), lime-nlp/Synthetic_Unanswerable_Math (matemáticas sin solución), nvidia/When2Call (decisión de invocar herramientas), openai/gsm8k, cais/mmlu y mandarjoshi/trivia_qa. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias más allá del propio objetivo de abstención.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con respuestas condicionadas a entradas visuales.
- Abstención calibrada: el ajuste entrena al modelo para declarar desconocimiento ante preguntas sin respuesta verificable, en lugar de generar contenido inventado.
- Razonamiento matemático básico y de varios pasos (entrenado con GSM8K y matemáticas sintéticas no respondibles).
- Conocimiento general y respuesta a preguntas de opción múltiple (MMLU, TriviaQA).
- Decisión sobre cuándo invocar herramientas (dataset When2Call), lo que sugiere soporte de tool calling condicionado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta un modo de razonamiento explícito (thinking mode) ni soporte de audio.

## Casos de uso

- Asistentes de atención al cliente con política de abstención: el modelo puede responder consultas frecuentes y, cuando la pregunta queda fuera de la base de conocimiento, declarar que no dispone de la información en lugar de improvisar, reduciendo el riesgo de respuestas erróneas ante el usuario.
- Sistemas de preguntas y respuestas sobre documentación técnica: gracias al entrenamiento con SQuAD v2 y conjuntos de preguntas no respondibles, puede señalar cuándo la respuesta no está en el corpus proporcionado, lo que facilita el enrutado a un humano o a una búsqueda adicional.
- Verificación de contenido multimodal: al conservar la entrada de imagen y texto, puede analizar capturas, formularios o gráficos y abstenerse cuando la imagen no contiene los datos necesarios para responder.
- Agentes con invocación de herramientas condicionada: el entrenamiento con When2Call permite decidir si una consulta requiere llamar a una API externa o puede resolverse con conocimiento propio, evitando llamadas innecesarias.
- Evaluación de la calibración en pipelines de I+D: útil como referencia para estudiar cómo el SFT sobre datos de abstención afecta a la tasa de respuestas correctas frente a la tasa de abstención en modelos MoE.
- Filtrado de preguntas en entornos educativos o de soporte interno: el modelo puede clasificar preguntas sin respuesta verificable y derivarlas, reduciendo el coste de revisión manual.
- Moderación y control de calidad de respuestas generadas: como segundo modelo en un pipeline, puede marcar respuestas de otros sistemas que excedan los límites de conocimiento documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 52 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB para un despliegue cómodo.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB o H200; en configuraciones multi-GPU, dos A100 40 GB o dos RTX 4090 con tensor parallelism.
- Cuantización a 8 bits: alrededor de 26 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantización más agresiva o con offloading parcial; a 4 bits (unos 13-14 GB) cabe en RTX 4090, RTX 3090 y GPUs de 16 GB con margen limitado.
- No se han publicado cuantizaciones GGUF en el repositorio; habría que generarlas a partir de los safetensors.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para servidores con soporte del modelo base; llama.cpp/Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles; al ser un MoE con 4 B de parámetros activos, el coste por token debería aproximarse al de un modelo denso de 4 B, pero no hay mediciones publicadas para este ajuste.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft-v2 | 25,8 B totales / 4 B activos | no disponible | Apache 2.0 | Gated en HF | SFT para abstención sobre Gemma 4 |
| google/gemma-4-26B-A4B-it | 25,8 B totales / 4 B activos | no disponible | Gemma (términos propios) | Gated en HF | Modelo base sin ajuste de abstención |
| Modelos densos de ~27 B (p. ej. familia Gemma 3 27B) | ~27 B | no disponible | Gemma | Público | Sin capacidad MoE; mayor coste por token |
| Mezclas MoE abiertas de tamaño similar (p. ej. Mixtral 8x7B) | ~47 B totales / ~13 B activos | no disponible | Apache 2.0 | Público | Más parámetros activos y sin ajuste específico de abstención |

La comparación directa con alternativas de la misma categoría (MoE multimodal con ajuste de abstención) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está marcado como gated en Hugging Face: es necesario aceptar las condiciones de acceso antes de descargarlo.
- No se han publicado evaluaciones de sesgo, toxicidad ni robustez; se desconoce el comportamiento fuera del dominio de entrenamiento.
- El ajuste de abstención puede incrementar los falsos negativos: el modelo podría declarar desconocimiento ante preguntas que sí sabe responder, lo que afecta a la tasa de respuesta útil.
- No hay datos sobre la longitud de contexto soportada ni sobre el rendimiento multilingüe; no se recomienda asumir capacidades no documentadas.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar los términos de Gemma 4 de Google antes de un uso comercial, ya que el base está sujeto a condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, sin historial de uso en producción; la madurez del ajuste es baja.
- No se documenta el proceso de entrenamiento (hiperparámetros, número de épocas, composición exacta del dataset), lo que dificulta la reproducibilidad.
- Riesgo de alucinación residual: aunque el objetivo del ajuste es reducirlo, no hay métricas publicadas que cuantifiquen la mejora respecto al base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KBayoud/gemma-4-26B-A4B-it-know-your-limits-sft-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de SFT: https://huggingface.co/datasets/KBayoud/know-your-limits-sft-v2
- Dataset raw: https://huggingface.co/datasets/KBayoud/know-your-limits-raw
- Dataset de evaluación: https://huggingface.co/datasets/KBayoud/know-your-limits-eval
- SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- Synthetic Unanswerable Math: https://huggingface.co/datasets/lime-nlp/Synthetic_Unanswerable_Math
- When2Call: https://huggingface.co/datasets/nvidia/When2Call
- GSM8K: https://huggingface.co/datasets/openai/gsm8k
- MMLU: https://huggingface.co/datasets/cais/mmlu
- TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
