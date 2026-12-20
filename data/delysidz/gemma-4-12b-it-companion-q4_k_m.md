# Delysidz/gemma-4-12b-it-companion-Q4_K_M

## Resumen

`Delysidz/gemma-4-12b-it-companion-Q4_K_M` es un fine-tuning de tipo companion del modelo base `google/gemma-4-12B-it`, publicado por el usuario Delysidz en formato GGUF con cuantización Q4_K_M. El modelo se presenta como un asistente con interfaz de companion conversacional, con etiquetas que indican que ha sido abliterated (eliminación de mecanismos de rechazo) y uncensored, orientado a roleplay y conversación de largo recorrido. Su principal reclamo es un contexto "sticky" o persistente, pensado para mantener coherencia en diálogos extensos.

El modelo base es Gemma 4 en su variante 12B instruction-tuned de Google, de arquitectura transformer densa. Según la model card, la versión cuantizada ocupa 7,38 GB, tiene 11,9B de parámetros, 48 capas, ventana de contexto de 131,1K tokens, vocabulario de 262,1K tokens y RoPE base de 1,0M. La cuantización Q4_K_M lo hace desplegable en GPUs de consumo, lo que explica su tracción (más de 5.700 descargas en el momento de la consulta).

Es relevante ahora porque combina un modelo base reciente de Google con un ajuste orientado a personalidad y conversación sin censura, publicado bajo licencia Apache 2.0 y con compatibilidad declarada con LM Studio y endpoints compatibles. Ahora bien, conviene tratarlo con cautela: el autor no aporta datos de entrenamiento, benchmarks ni evaluación de seguridad, y el modelo base Gemma 4 no está verificado de forma independiente en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), 48 capas, 16 cabezas de atención, head dim 240, RoPE base 1,0M |
| Parametros totales | 11,9B (según model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131,1K tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF v3); no se listan otras cuantizaciones en la información disponible |
| Idiomas soportados | en, de, fr, it, es, uk, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |
| Tamano del repo | 97,8 GB (incluye artefactos adicionales; el archivo Q4_K_M pesa 7,38 GB) |
| Vocabulario | 262,1K tokens |
| FFN size | 15,4K |
| Embedding | 3,8K |
| Modelo base | google/gemma-4-12B-it |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso de la familia Gemma 4, con 48 capas, 16 cabezas de atención y un patrón de KV heads que alterna bloques de 8 cabezas con cabezas únicas (1) cada seis capas, lo que sugiere un esquema de atención con compartición de KV en capas concretas para reducir el coste de memoria en contexto largo. El vocabulario es de 262,1K tokens y el RoPE base de 1,0M, coherente con la ventana declarada de 131,1K tokens.

El fine-tuning se describe únicamente como "companion", "abliterated", "uncensored" y orientado a roleplay y conversación. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o similares. Tampoco se documenta el método concreto de abliteration aplicado. La model card incluye texto generado por el propio modelo describiéndose como "un asistente con la interfaz de un companion", lo que es material promocional y no una especificación técnica verificable.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de 131,1K tokens, pensada para mantener contexto persistente en diálogos largos.
- Roleplay y simulación de personalidad companion, con un tono extrovertido según la model card.
- Capacidad multilingüe declarada en siete idiomas: inglés, alemán, francés, italiano, español, ucraniano y ruso.
- Al estar basado en Gemma 4 12B-it, se heredan las capacidades del modelo base (razonamiento, código, matemáticas), aunque no se documentan evaluaciones específicas tras el fine-tuning.
- Comportamiento "uncensored" por abliteration: el autor indica que se han eliminado mecanismos de rechazo, lo que afecta a la gestión de contenido sensible.
- Compatibilidad declarada con LM Studio y endpoints compatibles con la API de OpenAI.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo está ajustado para mantener personajes y contexto a lo largo de conversaciones extensas, aprovechando la ventana de 131,1K tokens para conservar detalles de la historia sin resumir.
- Asistente personal conversacional en local: al caber en 7,38 GB en Q4_K_M, puede ejecutarse en un portátil con GPU de consumo mediante LM Studio u Ollama, ofreciendo un chat privado sin dependencia de la nube.
- Simulación de entrevistas o entrenamiento de habilidades sociales: el tono companion y la persistencia de contexto permiten escenarios de práctica conversacional con retroalimentación continua.
- Generación creativa de ficción y guiones: la ventana larga y el ajuste conversacional facilitan mantener arcos narrativos y consistencia de personajes en capítulos extensos.
- Prototipado de interfaces de voz o chat para productos de entretenimiento: la compatibilidad con endpoints OpenAI permite integrarlo en backends existentes sin reescribir la capa de integración.
- Investigación sobre comportamiento de modelos abliterated: útil para estudiar cómo la eliminación de rechazos afecta a la utilidad, la seguridad y la coherencia en tareas conversacionales, siempre en entornos controlados.
- Soporte multilingüe en conversación informal para los siete idiomas declarados, especialmente en escenarios de práctica de idiomas o atención lúdica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad o de calidad conversacional, ni comparaciones con el modelo base `google/gemma-4-12B-it`.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M pesa 7,38 GB; con overhead de contexto y KV cache, se recomienda al menos 10-12 GB de VRAM para contexto moderado y 16 GB o más para aprovechar ventanas largas cercanas a 131K tokens.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 4080/4070 Ti Super (16 GB) para uso cómodo en consumer; A100 40/80 GB o H100 para despliegue con contexto completo y concurrencia.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con cuantización Q4_K_M y contexto reducido; en 8 GB requeriría cuantizaciones menores no listadas en la información disponible.
- Opciones de despliegue: LM Studio (declarado por el autor), llama.cpp, Ollama y servidores compatibles con GGUF; vLLM y TGI no están confirmados para este artefacto en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Delysidz/gemma-4-12b-it-companion-Q4_K_M | 11,9B | 131,1K | Apache 2.0 | GGUF Q4_K_M | Fine-tuning companion abliterated sobre Gemma 4 12B-it |
| google/gemma-4-12B-it | 12B (aprox.) | no disponible en la información | Gemma (términos de Google) | safetensors y derivados | Modelo base oficial, sin ajuste companion ni abliteration |
| Fine-tunings companion de la familia Llama/Mistral | variable (7B-13B) | variable | variable | GGUF | Categoría comparable, pero sin datos concretos en la información disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas opciones. La comparación se limita a parámetros, contexto, licencia y formato.

## Limitaciones y advertencias

- Alucinación: como todo modelo de lenguaje de 12B, puede generar información falsa con apariencia de veracidad; el ajuste conversacional no reduce este riesgo y puede aumentarlo en contextos de roleplay.
- Abliteration y uncensored: la eliminación de mecanismos de rechazo implica que el modelo puede producir contenido sensible, ofensivo o inseguro sin filtros; no es apto para despliegues públicos sin moderación adicional.
- Sesgos: no se documenta ninguna evaluación de sesgos; los sesgos del modelo base Gemma 4 persisten y pueden verse amplificados por el fine-tuning.
- Licencia: aunque la model card declara Apache 2.0, el modelo base es Gemma 4, sujeto a los términos de uso de Google; conviene verificar la compatibilidad de la licencia declarada con las obligaciones del modelo base antes de uso comercial.
- Idiomas: el soporte se declara para siete idiomas, pero no hay evaluación de calidad por idioma; el español y el ucraniano podrían rendir peor que el inglés.
- Contexto: la ventana de 131,1K tokens es teórica; el rendimiento real en contextos muy largos no está evaluado y el coste de KV cache puede ser elevado.
- Producción: no hay benchmarks, ni evaluación de seguridad, ni documentación del proceso de entrenamiento; el repositorio de 97,8 GB sugiere artefactos adicionales no descritos, lo que dificulta la reproducibilidad.
- El pipeline no está disponible en la información de Hugging Face, lo que complica la integración automática en algunas plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/Delysidz/gemma-4-12b-it-companion-Q4_K_M
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Imagen de portada citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6accf10eea7d4e851d395883/ikEf6LQDq4ykb_me19OK7.jpeg
- Imagen "Architect approved" citada en la model card: https://cdn-uploads.huggingface.co/production/uploads/6accf10eea7d4e851d395883/Rf8cS71SXqeAVKtNd0Ic.jpeg
