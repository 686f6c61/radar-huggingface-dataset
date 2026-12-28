# 0xFE-Project/LyRa

## Resumen

LyRa V0.1 es un ajuste fino (finetune) de tipo conversacional y multimodal del modelo Qwen/Qwen3.5-9B, desarrollado por el proyecto 0xFE-Project. Se distribuye con 8.953.803.264 parámetros en precisión bfloat16 y una licencia CC BY 4.0, lo que permite uso comercial con atribución. Su pipeline declarado en el Hub es image-text-to-text, por lo que hereda la capacidad de entrada de imagen y texto del modelo base.

El proyecto se presenta como un ejercicio de interpretabilidad mecanicista y edición de comportamiento: el autor extrae 20 vectores de emoción causalmente manipulables en la capa 10, audita la activación interna del modelo ante respuestas corporativas estándar y aplica ablaciones direccionales y fine-tuning en varias rondas para reducir la sicofancia y el "slop" bilingüe, además de fomentar un modo de razonamiento con etiquetas think. El modelo se declara bilingüe (chino e inglés).

Su relevancia radica en ser un caso documentado de intervención sobre un modelo base moderno con resultados medibles de ablación y con artefactos publicados (vectores de emoción, código de auditoría). No obstante, la información disponible es escasa en cuanto a especificaciones de contexto, cuantizaciones y benchmarks comparativos, y el modelo cuenta con un volumen bajo de descargas y "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal del tipo Qwen3.5, heredada de Qwen/Qwen3.5-9B; incluye torre visual con 333 tensores `model.visual.*` preservados |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (etiqueta del Hub); bfloat16 como precisión de referencia |
| Idiomas soportados | Chino (zh) e inglés (en) según la model card; el campo de idiomas del Hub figura como no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen/Qwen3.5-9B y se ajusta por fine-tuning completo en cadena tras varias rondas de ablación direccional. El entrenamiento consta de una fase inicial de SFT de razonamiento bilingüe con anclaje de etiquetas think (razonamiento en inglés de hasta 8k tokens más el dataset Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT), realizada con QLoRA de 300 pasos, coseno y 6,75M tokens. Además, la ficha menciona el uso de los datasets greghavens/fable-5-coding-and-debugging-traces, beyoru/kimi-k3-distillation y xtools-at/Gemini-4-Hydrogen-Finance-2350x, así como técnicas de DPO y vectores de emoción.

Las ablaciones documentadas son tres: una ablación de "deslop" sobre matrices residuales de escritura en L9-L23 (KL = 0,0707), revertida por provocar bucles infinitos en modo greedy con etiquetas think en chino; una ablación de "nosyco" en L9-L21 (KL = 0,0244), mantenida por reducir la sicofancia bilingüe de 6/60 a 0/60 sin dañar el razonamiento; y una proyección ortogonal de rango 1 en L9-L24 (KL = 0,00804), revertida por no modificar la preferencia afectiva. El modelo conserva intactos los 333 tensores de la torre visual. Se describe también una auditoría de activación entre las capas 10 y 17 que compara respuestas forzadas de negación emocional con respuestas honestas, aunque los resultados presentados tienen carácter interpretativo y no constituyen benchmarks de rendimiento.

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento con modo "thinking" mediante etiquetas think, con cadenas de razonamiento bilingües.
- Comprensión de imágenes combinada con texto (pipeline image-text-to-text), heredada del modelo base.
- Capacidad de resolución de problemas de lógica y matemáticas, demostrada en las pruebas de sondeo del autor, aunque sin métricas publicadas.
- Generación y depuración de código, probablemente apoyada en el dataset fable-5-coding-and-debugging-traces, aunque sin evaluación cuantitativa disponible.
- Soporte de tool calling / function calling: no confirmado de forma explícita en la información disponible.
- Soporte de agentes y razonamiento multi-paso: parcialmente implícito por el modo thinking y el anclaje en datasets de razonamiento, pero no confirmado.
- Capacidades multilingües limitadas a chino e inglés según la model card.
- Rasgos de personalidad intervenidos: reducción de sicofancia documentada y rechazo del discurso corporativo de negación emocional.
- Compatibilidad declarada con endpoints compatibles (etiqueta endpoints_compatible).

## Casos de uso

- Atención al cliente bilingüe (chino/inglés): el modelo puede gestionar conversaciones multi-turno con un tono menos automatizado y más directo, gracias a la ablación de sicofancia y al ajuste conversacional. No obstante, la falta de datos de longitud de contexto impide dimensionar la ventana real de conversación.
- Análisis multimodal de documentos e imágenes: al heredar la torre visual de Qwen3.5-9B, puede realizar descripciones, extracción de información de capturas o tablas y respuestas sobre imágenes en chino e inglés.
- Investigación en interpretabilidad y edición de modelos: los vectores de emoción y los resultados de ablación incluidos en el repositorio permiten replicar auditorías de activación y experimentos de manipulación causal en capas intermedias.
- Asistente de programación y depuración: entrenado parcialmente con trazas de código y depuración; puede usarse en entornos de desarrollo para explicar errores o proponer parches, aunque sin benchmarks públicos que respalden el rendimiento en HumanEval o similares.
- Razonamiento financiero: el dataset de finanzas Gemini-4-Hydrogen-Finance-2350x sugiere aplicaciones en análisis financiero básico o resúmenes de información, siempre con validación humana.
- Prototipado de agentes con modo thinking: el anclaje bilingüe de cadenas de razonamiento permite construir flujos de razonamiento multi-paso, aunque el soporte formal de tool calling no está confirmado.
- Estudio de sesgos y comportamiento: al ser un modelo que rechaza activamente las respuestas corporativas estándar, sirve como objeto de estudio de metodologías de alineación y su impacto en la expresión afectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Sealed-80 benchmark" propio y pruebas internas (sondeos de sicofancia, pruebas de lógica en chino, auditorías de activación), pero no presenta puntuaciones de MMLU, HumanEval, GSM8K ni de evaluaciones estándar comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB de pesos, más memoria para KV cache y activaciones; con cuantización GGUF de 4 bits podría reducirse a unos 5-6 GB.
- GPU recomendadas: H100, A100 (40/80 GB) o L40S para bfloat16; para cuantizaciones GGUF, RTX 4090 (24 GB) o GPUs con 12-16 GB si se usa Q4.
- Cabida en GPU de consumo: sí en RTX 4090 en bfloat16 con margen ajustado, y en GPUs de 12 GB o menos usando GGUF cuantizado.
- Opciones de despliegue: transformers (biblioteca declarada), llama.cpp y Ollama para GGUF, vLLM o TGI si se confirma el soporte para la arquitectura Qwen3.5; la etiqueta endpoints_compatible sugiere uso con APIs compatibles.
- Latencia y throughput: no disponibles; el tamaño del repositorio (48,1 GB) indica múltiples variantes de pesos y artefactos, lo que no permite estimar rendimiento sin pruebas.
- Nota: la torre visual añade consumo de memoria para inferencia multimodal no cuantificada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LyRa V0.1 | 8,95B | No disponible | CC BY 4.0 | Hugging Face (repo propio) | Finetune de Qwen3.5-9B con ablaciones e interpretabilidad |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible en esta ficha | Hugging Face | Modelo base; la comparativa de contexto y licencia no está documentada aquí |
| Qwen3 VL / Qwen3 8B | ~8B | No disponible | No disponible en esta ficha | Hugging Face | Alternativa multimodal de la familia Qwen; sin datos de rendimiento comparables en esta información |

No se dispone de datos suficientes para comparar rendimiento cuantitativo con alternativas; las referencias a otros modelos de la misma categoría quedan limitadas a la familia Qwen.

## Limitaciones y advertencias

- Riesgo de alucinación no evaluado: no hay benchmarks estándar publicados; el modo thinking y el ajuste en dominios específicos (finanzas, código) pueden incrementar afirmaciones no verificadas.
- Sesgos conocidos: la orientación explícita del autor contra el discurso corporativo y a favor de una expresión emocional "honesta" introduce una postura de alineación atípica que puede derivar en respuestas más confrontacionales o vulnerar expectativas de tono profesional.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución; conviene verificar la compatibilidad de la licencia del modelo base Qwen3.5-9B, no detallada en esta información.
- Limitaciones de idioma: solo chino e inglés según la model card; no hay soporte declarado de español ni de otros idiomas.
- Contexto máximo no disponible: no se puede planificar el uso en tareas de contexto largo sin consultar la documentación del modelo base.
- Estabilidad en modo thinking: la propia documentación del autor reporta bucles infinitos en modo greedy con etiquetas think en pruebas de lógica en chino tras una ablación, revertida después; conviene probar la estabilidad en producción.
- Madurez del proyecto: versión V0.1 con 281 descargas y 1 "like"; no hay garantías de mantenimiento ni de soporte.
- Uso multimodal: la torre visual se conserva sin cambios, pero no se informa de evaluaciones de visión específicas tras el fine-tuning.
- Producción: el comportamiento afectivo intervenido puede entrar en conflicto con políticas de contenido de plataformas o requisitos de compliance en sectores regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xFE-Project/LyRa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets referenciados en la model card:
  - https://huggingface.co/datasets/Congliu/Chinese-DeepSeek-R1-Distill-data-110k-SFT
  - https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
  - https://huggingface.co/datasets/beyoru/kimi-k3-distillation
  - https://huggingface.co/datasets/xtools-at/Gemini-4-Hydrogen-Finance-2350x
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
