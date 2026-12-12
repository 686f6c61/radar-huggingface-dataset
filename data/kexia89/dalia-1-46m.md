# Kexia89/Dalia-1-46M

## Resumen

Dalia-1-46M es un modelo de lenguaje causal decoder-only desarrollado por Kexia, entrenado desde cero sobre texto predominantemente en español. Con 46.187.008 parámetros, se posiciona como un prototipo de investigación orientado a explorar arquitecturas compactas y eficientes para el idioma español, un nicho tradicionalmente poco cubierto por modelos de este tamaño. Su elemento diferencial es PlasticGLU, una variante de SwiGLU que incorpora parámetros aprendibles por canal para adaptar la curvatura y la contribución lineal de la compuerta durante el entrenamiento.

El modelo emplea una arquitectura transformer convencional con 12 capas, dimensión 512, atención con grouped-query attention (8 cabezas de consulta y 4 de clave/valor), RoPE con theta 10.000, RMSNorm y embedding de salida compartido con el de entrada. El vocabulario es de 16.384 tokens con tokenizador Byte-Level BPE, y la longitud de contexto máxima es de 1.024 tokens.

El ciclo completo de desarrollo (adquisición de datos, limpieza, tokenización, preentrenamiento, SFT y empaquetado) se extendió aproximadamente cinco meses. El autor lo presenta explícitamente como un prototipo de investigación, no como un sistema de propósito general listo para decisiones de alto impacto. Su relevancia radica en la experimentación con activaciones aprendibles y en la documentación detallada de un entrenamiento desde cero para español, útil para docencia e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con PlasticGLU, GQA, RoPE y RMSNorm |
| Parametros totales | 46.187.008 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el ejemplo de uso emplea float32) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas Transformer | 12 |
| Dimension del modelo | 512 |
| Cabezas Q / KV | 8 / 4 |
| Dimension FFN | 1.536 |
| Vocabulario | 16.384 tokens (Byte-Level BPE) |
| Parametros PlasticGLU | 36.864 (12 x 1.536 x 2) |
| Proporcion plastica | 0,0798 % |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

Cada bloque sigue el esquema de pre-normalización con conexiones residuales: la atención GQA se aplica sobre la salida de RMSNorm y la FFN PlasticGLU sobre la normalización del resultado intermedio. PlasticGLU se define como una compuerta que combina una componente SiLU escalada por un vector alpha y una componente lineal escalada por un vector beta, ambas multiplicadas por la proyección de valor. Los vectores alpha y beta son independientes por bloque, se inicializan en alpha=1 y beta=0, y en el último registro de preentrenamiento presentan valores de 0,9529 ± 0,0905 y -0,0089 ± 0,1445 respectivamente, lo que indica que la plasticidad aprendida se mantiene cercana a la inicialización con desviaciones moderadas.

El preentrenamiento utilizó 3.070.361.600 tokens en 46.850 pasos de 65.536 tokens por paso. El corpus limpio contiene 3.690.329 documentos y aproximadamente 3,10 mil millones de tokens tokenizados antes de la división train/validation. La composición por caracteres es: 69,24 % FineWeb-2 ES (lenguaje general), 30,66 % Wikipedia ES (ciencia y conocimiento) y 0,10 % OASST1 ES (conversación). El SFT combinó conversaciones en español de OASST1/OASST2 con ejemplos curados por Kexia, con 15.398 conversaciones de entrenamiento y 810 de validación (semilla 42), supervisando únicamente los tokens del asistente. La mejor val loss de preentrenamiento fue 2,8529 (paso 39.000, PPL 17,34) y la de SFT 1,9889 (época 3, PPL 7,31); el autor advierte que ambas pérdidas usan objetivos distintos y no son comparables directamente.

## Capacidades

- Generación de texto causal en español con contexto de hasta 1.024 tokens.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`) con roles system, user y assistant.
- Razonamiento básico y respuesta a preguntas sobre conocimiento general, apoyado en el corpus de Wikipedia ES.
- Generación de texto con decodificación por muestreo (temperatura, top-p, repetition penalty) o greedy.
- Soporte de batches con padding y `attention_mask` (se recomienda `padding_side = "left"` para generación por lotes).
- Capacidad experimental de activaciones aprendibles (PlasticGLU) como objeto de estudio, no como funcionalidad de usuario.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación sobre modelos compactos en español: el modelo sirve como línea base reproducible para estudiar el efecto del tamaño, la tokenización y la composición del corpus en un idioma concreto, con todos los hiperparámetros y métricas documentados.
- Experimentación con activaciones aprendibles: PlasticGLU permite analizar cómo evolucionan los parámetros alpha y beta por bloque durante el entrenamiento y comparar su dinámica frente a SwiGLU estándar en configuraciones equivalentes.
- Docencia sobre entrenamiento desde cero: el repositorio documenta el ciclo completo (datos, tokenización, preentrenamiento, SFT y empaquetado), lo que lo convierte en material didáctico para cursos de NLP.
- Generación de texto asistida en español para prototipos: con 1.024 tokens de contexto y ajuste por SFT, puede emplearse en demos de chat o completado de texto donde no se requiera alta fiabilidad.
- Evaluación de arquitecturas pequeñas y eficientes: útil para medir latencia, throughput y consumo de memoria en hardware modesto y comparar con otras arquitecturas compactas.
- Filtrado o clasificación ligera de texto en español: al ser un modelo pequeño, puede adaptarse mediante fine-tuning a tareas de etiquetado o generación de resúmenes cortos en entornos con recursos limitados.
- Estudio de sesgos y comportamiento en español: su tamaño reducido y su corpus acotado permiten analizar de forma controlada qué conocimiento y qué sesgos emergen con 3.070 millones de tokens.

## Benchmarks y rendimiento

| Métrica | Resultado | Protocolo |
|---|---:|---|
| Parámetros entrenables únicos | 46.187.008 | Embedding de entrada y salida compartido |
| Parámetros PlasticGLU | 36.864 | 12 x 1.536 x 2 |
| Proporción plástica | 0,0798 % | Plásticos / entrenables |
| Tokens de preentrenamiento | 3.070.361.600 | 46.850 pasos x 65.536 tokens/paso |
| Mejor val loss de preentrenamiento | 2,8529 | Paso 39.000 |
| Mejor PPL de preentrenamiento | 17,34 | exp(2,8529) |
| Val loss SFT | 1,9889 | Mejor checkpoint, época 3 |
| PPL SFT | 7,31 | exp(1,9889) |
| SFT train / validation | 15.398 / 810 conversaciones | Semilla 42 |
| Contexto máximo | 1.024 tokens | Configuración de entrenamiento |

El autor indica que HumanEval, MMLU, Belebele y benchmarks equivalentes no se reportan todavía porque no existe una corrida formal y reproducible. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 46,19 millones de parámetros en float32, los pesos ocupan aproximadamente 185 MB; en float16 unos 92 MB. El ejemplo de la model card usa float32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. También cabe en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la vía documentada. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, y la arquitectura personalizada (PlasticGLU) probablemente requiera adaptaciones para esos motores.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Dalia-1-46M | 46,19 M | 1.024 | Español | Apache 2.0 | Hugging Face |
| Modelos compactos multilingües tipo GPT-2 small | ~124 M | 1.024 | Multilingüe (inglés dominante) | MIT / Apache 2.0 | Hugging Face |
| Modelos compactos en español de la familia BERT/RoBERTa | ~110 M | 512 | Español | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos publicados para Dalia-1-46M, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. La información sobre alternativas concretas de la misma categoría (modelos causales compactos entrenados desde cero en español) no está disponible en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe como prototipo y no lo recomienda para decisiones médicas, legales, financieras o de seguridad, ni para automatización sin supervisión.
- Riesgo de alucinación: con 3.070 millones de tokens de preentrenamiento y 46 millones de parámetros, la cobertura factual es limitada y la generación puede inventar datos con facilidad.
- Contexto corto: 1.024 tokens restringen conversaciones largas, documentos extensos y razonamiento multi-paso.
- Solo español: no se documenta capacidad multilingüe; el rendimiento en otros idiomas no está evaluado.
- Sesgos: el corpus combina FineWeb-2 ES y Wikipedia ES, por lo que puede heredar sesgos de esas fuentes; no se documenta una evaluación de sesgos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo se distribuye con código de arquitectura personalizado que requiere `trust_remote_code=True`; conviene revisar los archivos Python del repositorio antes de habilitarlo.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni Belebele, lo que impide comparar su calidad de forma objetiva con otros modelos.
- Compatibilidad limitada: la arquitectura PlasticGLU y el código personalizado pueden no funcionar directamente en motores de inferencia optimizados (vLLM, llama.cpp, TGI) sin adaptaciones.
- Advertencia de producción: no se recomienda su uso en pipelines de producción sin supervisión humana y sin una evaluación previa en el dominio concreto de aplicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kexia89/Dalia-1-46M
- Documentación de procedencia de datos: https://huggingface.co/Kexia89/Dalia-1-46M/blob/main/DATA_PROVENANCE.md
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset OASST2: https://huggingface.co/datasets/OpenAssistant/oasst2
