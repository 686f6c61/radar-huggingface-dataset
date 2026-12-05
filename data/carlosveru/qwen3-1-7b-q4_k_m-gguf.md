# CarlosVeRu/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-1.7B-Q4_K_M-GGUF es una conversión a formato GGUF del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario CarlosVeRu. No se trata de un modelo nuevo, sino de una cuantización en Q4_K_M generada con la herramienta GGUF-my-repo de ggml.ai a partir de los pesos originales en safetensors. El modelo base cuenta con 2.031.739.904 parámetros totales y está pensado para inferencia local eficiente mediante llama.cpp y Ollama.

La relevancia de esta ficha reside en que permite ejecutar un modelo de la familia Qwen3 en hardware de consumo con un peso de tan solo 1,28 GB y velocidades superiores a 390 tokens por segundo en una GPU RTX 5080, según las pruebas del propio autor. El modelo base Qwen3-1.7B incorpora capacidades de razonamiento, generación de código y soporte multilingüe, y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

El repositorio incluye pruebas cualitativas en castellano realizadas por el autor, así como comparativas entre las cuantizaciones Q4_K_M y Q8_0, lo que aporta información práctica sobre el compromiso entre tamaño, velocidad y precisión. No obstante, la información sobre arquitectura detallada, datos de entrenamiento y benchmarks oficiales no está incluida en el repositorio y debe consultarse en la model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3-1.7B; detalles no disponibles en este repositorio) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en este repositorio; el ejemplo de servidor usa `-c 2048` y el Modelfile de Ollama fija `num_ctx 4096` |
| Tipos de cuantizacion | Q4_K_M (este repositorio); el autor compara también con Q8_0 |
| Idiomas soportados | no disponible (las pruebas del autor están en castellano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Este repositorio no contiene información sobre la arquitectura ni el proceso de entrenamiento del modelo original. Se sabe que deriva de Qwen/Qwen3-1.7B, un transformer decoder-only de 2.031.739.904 parámetros, y que ha sido convertido a GGUF mediante la herramienta GGUF-my-repo de ggml.ai, que emplea llama.cpp para generar los pesos cuantizados. La cuantización Q4_K_M aplica bloques de cuantización de 4 bits con escalas K-quant, un esquema que habitualmente reduce el tamaño a aproximadamente un 25-30 % del original con una pérdida de precisión moderada.

Para conocer detalles sobre tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO) o innovaciones como decodificación especulativa o atención lineal, es necesario consultar la model card y el informe técnico del modelo base Qwen3-1.7B, que no se incluyen en este repositorio.

## Capacidades

- Generación de texto conversacional en formato multi-turno, tal como demuestran las pruebas incluidas en la model card.
- Razonamiento aritmético básico con explicación paso a paso (el autor incluye un ejemplo de resolución de un problema de manzanas).
- Generación de estructuras JSON a partir de texto libre, aunque con errores de formato detectados en la cuantización Q4_K_M.
- Respuesta a preguntas factuales simples (por ejemplo, capitales de países).
- Capacidad de asumir roles definidos mediante system prompt, como asistente para estudiantes de informática.
- Soporte de inferencia local mediante llama.cpp, llama-server y Ollama.
- Capacidades multilingües: no confirmadas oficialmente en este repositorio, aunque las pruebas del autor en castellano funcionan.
- Tool calling, function calling, agentes y modos de razonamiento extendido: no disponible en la información de este repositorio (deben verificarse en el modelo base).

## Casos de uso

- Asistente educativo local para estudiantes de informática: el modelo puede configurarse con un system prompt específico (como el Modelfile incluido) para responder dudas de programación, sistemas y redes en castellano, ejecutándose en un portátil o sobremesa sin conexión a internet.
- Prototipado rápido de chatbots: gracias a su tamaño reducido (1,28 GB) y a la velocidad de más de 390 tokens/s en GPU de consumo, permite iterar sobre prompts y flujos conversacionales sin costes de API.
- Extracción de datos estructurados en pipelines ligeros: puede convertir frases en JSON para tareas de parsing, aunque el autor advierte de errores de formato en Q4_K_M, por lo que se recomienda Q8_0 o validación posterior.
- Despliegue en entornos con recursos limitados: cabe en GPUs de gama media y en CPU con RAM suficiente, lo que lo hace apto para dispositivos edge, Raspberry Pi de gama alta o portátiles sin GPU dedicada.
- Generación de texto offline para aplicaciones de escritorio: integrable mediante llama.cpp en herramientas locales de escritura, resumen o respuesta automática sin depender de servicios en la nube.
- Base para fine-tuning o experimentación con cuantizaciones: al estar en GGUF y disponible en varias precisiones, sirve para comparar el impacto de la cuantización en tareas concretas antes de elegir una variante para producción.
- Evaluación comparativa de cuantizaciones: el repositorio incluye datos de velocidad y precisión entre Q4_K_M y Q8_0 que pueden guiar la elección de la variante adecuada según el caso.

## Benchmarks y rendimiento

El autor incluye una comparativa de rendimiento entre las cuantizaciones Q4_K_M y Q8_0, ejecutada en un equipo con CPU Ryzen 7 9850X3D, 32 GB de RAM, GPU RTX 5080 y Windows 11:

| Medida | Q4_K_M | Q8_0 |
|---|---|---|
| Tamaño GGUF | 1,28 GB | 2,17 GB |
| Velocidad (tokens/s) | 399,52 | 281,16 |
| Memoria (ollama ps) | 1,6 GB | 2,4 GB |
| Puntuación (sobre 10) | 7 | 10 |

La puntuación se basa en cinco preguntas de prueba (capital de Australia, problema aritmético, extracción JSON, pregunta con trampa sobre el Mundial de 2030 y presentación del asistente). Q4_K_M falló en el formato JSON y alucinó en la pregunta sobre el Mundial, mientras que Q8_0 respondió correctamente a las cinco. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para Q4_K_M y 2,4 GB para Q8_0, según las mediciones del autor con Ollama.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM libre; el autor emplea una RTX 5080, pero el modelo cabe en GTX 1650, RTX 3050, RTX 4060 y similares.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (mediante Modelfile incluido), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 399,52 tokens/s en Q4_K_M y 281,16 tokens/s en Q8_0 sobre RTX 5080 según el autor; en CPU el rendimiento será considerablemente menor y no se proporcionan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_K_M-GGUF (este) | 2.031.739.904 | no disponible | Q4_K_M, Q8_0 | Apache 2.0 | Hugging Face, Ollama |
| Qwen3-1.7B (original) | 2.031.739.904 | no disponible | safetensors (BF16/FP16) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | no disponible en esta ficha | no disponible | múltiples | Apache 2.0 | Hugging Face |

La comparación con Qwen2.5-1.5B-Instruct se ofrece como referencia de la generación anterior de la familia, pero no se dispone de datos de rendimiento comparativo en la información proporcionada. No se han publicado benchmarks que permitan una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce pérdida de precisión: el autor documenta errores de formato JSON y una alucinación factual (atribución incorrecta del ganador del Mundial de 2026) que no se producen en Q8_0.
- Riesgo de alucinación inherente a modelos de 1.700 millones de parámetros, especialmente en preguntas factuales sobre eventos recientes o futuros.
- El modelo base puede presentar sesgos de entrenamiento no documentados en este repositorio; se recomienda consultar la model card original.
- Longitud de contexto no especificada en este repositorio; los ejemplos usan 2048 y 4096 tokens, por lo que no debe asumirse una ventana mayor sin verificar el modelo base.
- Idiomas oficialmente soportados no confirmados; las pruebas en castellano funcionan, pero no hay garantía de calidad en otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base mantiene la misma licencia (así consta en el enlace incluido).
- Repositorio con 0 likes y 249 descargas en el momento de la consulta: no es una publicación oficial de Qwen, sino una conversión de terceros, por lo que la fiabilidad del empaquetado depende del autor.
- Para producción se recomienda validar las respuestas con Q8_0 o con el modelo original en BF16 antes de desplegar Q4_K_M en tareas sensibles a formato o precisión factual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CarlosVeRu/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Herramienta GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
