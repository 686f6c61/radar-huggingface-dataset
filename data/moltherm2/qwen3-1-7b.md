# moltherm2/Qwen3-1.7B

## Resumen
Qwen3-1.7B es un modelo de lenguaje causal de la serie Qwen3 de Alibaba, en su variante densa de 1.700 millones de parámetros publicada bajo licencia Apache 2.0. Esta ficha corresponde a la réplica subida por el usuario moltherm2 a Hugging Face el 23 de diciembre de 2026, derivada del checkpoint base oficial Qwen/Qwen3-1.7B-Base, con pesos en safetensors y compatibilidad con transformers, text-generation-inference y endpoints compatibles con la API de Hugging Face.

El modelo resuelve la necesidad de un asistente conversacional compacto que alterna entre razonamiento explícito (modo thinking) y diálogo directo (modo non-thinking) dentro del mismo juego de pesos, lo que evita mantener dos despliegues separados. Con 28 capas, atención con GQA (16 cabezas de consulta y 8 de clave-valor) y 32.768 tokens de contexto, está pensado para entornos con recursos limitados como una única GPU de consumo.

Su relevancia actual radica en que ofrece capacidades de agentes, seguimiento de instrucciones y multilingüismo (más de 100 idiomas según la model card) en un tamaño de 1,7B parámetros, un rango donde pocas alternativas Apache 2.0 combinan modo de razonamiento con conmutación en tiempo de inferencia mediante la etiqueta `enable_thinking`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 28 capas, GQA con 16 cabezas Q y 8 cabezas KV |
| Parámetros totales | 1,7B según model card; 2.031.739.904 según metadatos del Hub (incluye embeddings) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Más de 100 idiomas y dialectos según la model card; campo de idiomas del Hub no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

Datos adicionales de la model card: parámetros sin embeddings 1,4B; etapa de entrenamiento, pretraining y post-training; pipeline `text-generation`; librería `transformers`.

## Arquitectura y entrenamiento
Qwen3-1.7B es un transformer causal denso con decodificación autorregresiva, 28 capas y atención con query/key-value grouped attention (16 cabezas de consulta frente a 8 de clave-valor), lo que reduce el coste de memoria de la caché KV respecto a atención multicabezal completa. La ventana de contexto alcanza 32.768 tokens. El checkpoint del Hub deriva de Qwen/Qwen3-1.7B-Base mediante finetuning, según los metadatos de `base_model`.

La model card indica que el entrenamiento cubre pretraining y post-training, con alineación orientada a preferencias humanas para escritura creativa, role-playing, diálogo multiturno y seguimiento de instrucciones. La innovación técnica destacada es la conmutación entre modo thinking y modo non-thinking en el mismo modelo: con `enable_thinking=True` el modelo genera contenido de razonamiento delimitado por las etiquetas think y después la respuesta final; con `enable_thinking=False` responde de forma directa. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF, DPO u otras técnicas concretas.

## Capacidades
- Generación de texto y razonamiento en modo thinking, orientado a lógica, matemáticas y código.
- Modo non-thinking para diálogo general con menor coste de tokens.
- Seguimiento de instrucciones y alineación con preferencias humanas en escritura creativa y role-playing.
- Conversación multiturno con hasta 32.768 tokens de contexto.
- Capacidades de agentes: integración con herramientas externas en ambos modos (thinking y non-thinking).
- Soporte multilingüe de más de 100 idiomas y dialectos, con instrucciones y traducción.
- Compatibilidad con plantillas de chat de `transformers` (`apply_chat_template`).
- Integración con SGLang (parser `qwen3`) y vLLM (parser `deepseek_r1`) para extraer el razonamiento.

## Casos de uso
- Asistente conversacional local en estación de trabajo: con 1,7B parámetros y cuantización a 4 u 8 bits cabe en GPU de consumo; el modo non-thinking reduce latencia en consultas simples y el modo thinking mejora respuestas complejas.
- Atención al cliente automatizada: el contexto de 32.768 tokens permite mantener historiales largos y múltiples documentos de referencia en una tubería de diálogo multiturno con la plantilla de chat oficial.
- Generación y revisión de código en pipelines de CI/CD: el modelo puede emplearse vía vLLM o SGLang con una API compatible con OpenAI para tareas de autocompletado, explicación de errores y revisión de parches en repositorios de pequeño y medio tamaño.
- Traducción multilingüe en aplicaciones internas: la cobertura de más de 100 idiomas permite construir servicios de traducción sin depender de APIs externas, con la ventaja de una licencia Apache 2.0 sin coste por token.
- Agentes con herramientas en entornos con recursos limitados: el soporte de integración con herramientas externas en ambos modos permite orquestar llamadas a APIs y ejecutar tareas de varios pasos en un servidor con una sola GPU.
- Prototipado de razonamiento matemático y educativo: el modo thinking, activable por petición, permite generar explicaciones paso a paso para tutores o generadores de ejercicios.
- Extracción y resumen de documentos largos: hasta 32.768 tokens de contexto permiten resumir informes técnicos, contratos o artículos sin troceado agresivo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para este repositorio replica. La model card indica que, en modo thinking, Qwen3 supera a QwQ en matemáticas, generación de código y razonamiento lógico de sentido común, y en modo non-thinking supera a los modelos instruct de Qwen2.5, pero no incluye cifras en la información proporcionada. Para tablas detalladas remite al blog, GitHub y documentación oficiales de Qwen3.

## Requisitos de hardware
- VRAM estimada en fp16/bf16: aproximadamente 3,4 GB solo para pesos, más la caché KV para 32.768 tokens con GQA; en torno a 6-10 GB en función del lote confirma la viabilidad en GPU de consumo.
- VRAM estimada con cuantización a 8 bits: en torno a 2 GB de pesos; a 4 bits, alrededor de 1-1,2 GB.
- GPU recomendadas: tarjetas consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 y similares pueden ejecutar el modelo sin problema; para servicio multiusuario con contexto largo se recomienda A10G, L4, L40S o superiores.
- Despliegue: soporte nativo en SGLang (>=0.4.6.post1), vLLM (>=0.8.5) con `--enable-reasoning`, transformers (>=4.51.0, necesario para no obtener `KeyError: 'qwen3'`), además de Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers según la model card.
- Latencia y throughput: no disponibles en la información proporcionada. La model card recomienda, para evitar repeticiones infinitas, `presence_penalty=1.5`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modo de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B (este) | 1,7B (2,03B con embeddings) | 32.768 | Sí, conmutable | Apache 2.0 | Hugging Face, vLLM, SGLang, Ollama |
| Qwen2.5-1.5B-Instruct | 1,5B | No disponible en este fichero | No | Apache 2.0 | Hugging Face y múltiples runtimes |
| QwQ-32B | 32B | No disponible en este fichero | Sí | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3B | No disponible en este fichero | No | Apache 2.0 | Hugging Face |

La model card afirma superioridad frente a Qwen2.5 instruct en modo non-thinking y frente a QwQ en modo thinking, sin cifras en la información disponible.

## Limitaciones y advertencias
- Este repositorio es una replica de usuario (moltherm2) con 0 descargas y 0 likes, no el checkpoint oficial de Qwen; para producción se recomienda usar Qwen/Qwen3-1.7B y verificar la integridad de los pesos.
- Riesgo de repeticiones infinitas si no se ajustan los parámetros de muestreo; la model card recomienda `presence_penalty=1.5` y, en modo thinking, `Temperature=0.6`, `TopP=0.95`, `TopK=20`, `MinP=0`.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en tareas factuales y en contextos muy largos.
- El contexto de 32.768 tokens puede degradar la coherencia con entradas muy largas; no se han publicado evaluaciones de aguja en un pajar en la información disponible.
- Licencia Apache 2.0 permite uso comercial y modificación; no obstante, conviene conservar la atribución y el fichero de licencia vinculado por la model card.
- Requiere `transformers>=4.51.0`; versiones anteriores fallan con `KeyError: 'qwen3'`.
- El campo de idiomas del Hub está vacío; la cobertura multilingüe proviene solo de la model card y no ha sido verificada de forma independiente en esta información.
- Los datos de benchmarks, latencia y throughput no están disponibles en la información proporcionada.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/moltherm2/Qwen3-1.7B
- Repositorio base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentación: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai/
- Guía de despliegue en SGLang: https://qwen.readthedocs.io/en/latest/deployment/sglang.html#thinking-non-thinking-modes
- Guía de despliegue en vLLM: https://qwen.readthedocs.io/en/latest/deployment/vllm.html#thinking-non-thinking-modes
- Paper citado en los tags (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
