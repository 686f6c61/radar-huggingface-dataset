# aaro765/BanBTP-comparison

## Resumen

BanBTP-comparison es una model card comparativa alojada en Hugging Face por el usuario aaro765, que documenta la familia experimental BanBTP: una serie de modelos de lenguaje de tipo GPT-2 entrenados desde cero (o destilados a partir de modelos previos y de terceros como GPT-2 large, TinyLlama 1.1B y Gemma 3 270M) por un autor individual. El repositorio no contiene un modelo único, sino una tabla comparativa de nueve variantes (V1 a V9) con parámetros que van de 19M a 783M y contextos de 128 a 1024 tokens.

El proyecto se presenta explícitamente como experimental: el propio autor describe varios modelos como repetitivos, con salidas corruptas o incapaces de realizar RAG correctamente, y señala que la model card no se actualiza con frecuencia. La relevancia es limitada desde el punto de vista de producción, pero resulta útil como registro de iteraciones de entrenamiento, destilación y ajuste conversacional a pequeña escala.

La licencia declarada es Apache 2.0. No hay información sobre idiomas soportados, pipeline, descargas ni likes (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (from scratch) en todas las variantes; V2 basada en DialoGPT |
| Parámetros totales | 19M (V3), 41M (V4), 54M (V5 y V6), 67M (V7), 110M (V8), 124M (V1), 783M (V2); V9 no especificado ("same") |
| Parámetros activos | No aplica (modelos densos, no MoE) |
| Longitud de contexto | 128 (V3, V4), 256 (V5, V6, V7, V8, V9), 1024 (V1, V2) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

Todas las variantes emplean una arquitectura transformer decoder-only de tipo GPT-2. La V1 (124M) se entrenó desde cero con el dataset BanBTP, descrito por el autor como "internet data" de origen cerrado. La V2 (783M) parte de DialoGPT y el autor la considera peor que la V1 (repetitiva). Las V3 (19M) y V4 (41M) se entrenaron sobre el mismo dataset BanBTP y se describen como modelos de prueba para comprobar si la familia funcionaba a escalas menores; la conclusión del autor es que no.

Las versiones V5 (54M) y V6 (54M) se basan en destilación: la V5 se destila de las V1–V4 y de modelos de terceros (Gemma 3 270M, GPT-2 large) sobre un dataset destilado; la V6 se construye destilando V5 y V1 junto con TinyLlama 1.1B y GPT-2 large. La V7 (67M) se entrenó sobre un dataset denominado BanRAG con el objetivo de hacer RAG, aunque el autor reconoce que el modelo no logra hacer RAG correctamente. La V8 (110M) se reconstruyó como chatbot tras el fallo de V7, y la V9 cierra la serie 1.0 sin tool calling ni RAG, solo conversación. No se documentan técnicas de RLHF, DPO, decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional (objetivo principal de V1, V8 y V9).
- Destilación de conocimiento desde modelos previos y de terceros (V5 y V6).
- RAG experimental en V7, aunque el autor indica que no funciona correctamente.
- Tool calling y function calling: descartados explícitamente para V9.
- Capacidades multilingües: no disponibles.
- Razonamiento multi-paso, matemáticas, código, visión o audio: no documentados.
- Modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Experimentación académica con modelos GPT-2 de escala reducida: la serie V3–V6 permite estudiar el efecto del tamaño (19M–54M) y de la destilación sobre la calidad conversacional en contextos de 128–256 tokens.
- Prototipado de chatbots de juguete en local: la V1 (124M, contexto 1024) es la variante de mayor calidad según el autor y puede ejecutarse en CPU o en GPU de gama baja para demos de conversación.
- Estudio de fallos de destilación: las V5 y V6 documentan cómo se destila de modelos mayores (GPT-2 large, TinyLlama 1.1B, Gemma 3 270M) a 54M de parámetros, útil como caso práctico de knowledge distillation.
- Investigación sobre RAG en modelos pequeños: la V7 (67M) sirve como caso negativo documentado de un intento de RAG que no funcionó, útil para analizar por qué los modelos de este tamaño fallan en tareas de recuperación.
- Benchmarking de pipelines de entrenamiento desde cero: la comparativa V1–V9 permite reproducir y comparar configuraciones de entrenamiento con datasets propios.
- Educación sobre licencias y publicación de modelos: el repositorio ilustra el uso de Apache 2.0 en modelos derivados de GPT-2 y de modelos de terceros, con las obligaciones de atribución correspondientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño, las variantes de 19M–124M caben holgadamente en menos de 1 GB en FP32 y en unos pocos cientos de MB en cuantización de 8 o 4 bits; la V2 (783M) requeriría aproximadamente 3 GB en FP16 y alrededor de 1,5 GB en 4 bits (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es suficiente para todas las variantes; también es viable la inferencia en CPU.
- Cabe en GPU consumer: sí, en todas las variantes.
- Opciones de despliegue: no documentadas por el autor. Por arquitectura GPT-2, serían compatibles con llama.cpp, Ollama (si se convierte a GGUF), transformers y vLLM, aunque no hay confirmación en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BanBTP V1 | 124M | 1024 | Apache 2.0 | Hugging Face (aaro765) |
| BanBTP V8 | 110M | 256 | Apache 2.0 | Hugging Face (aaro765) |
| GPT-2 small | 124M | 1024 | MIT | Hugging Face (openai-community) |
| TinyLlama 1.1B | 1.1B | 2048 | Apache 2.0 | Hugging Face (TinyLlama) |
| Gemma 3 270M | 270M | no disponible | Gemma Terms | Hugging Face (google) |

La comparativa se limita a parámetros, contexto, licencia y disponibilidad porque no hay datos de rendimiento publicados para BanBTP. Frente a GPT-2 small (mismo tamaño y contexto), BanBTP V1 se presenta como una variante conversacional ajustada, pero sin benchmarks que permitan verificar la mejora. TinyLlama 1.1B y Gemma 3 270M son alternativas de mayor tamaño y con documentación más completa.

## Limitaciones y advertencias

- El propio autor califica la familia como experimental y reconoce que varias versiones producen salidas repetitivas (V2), corruptas (V4) o fallan en RAG (V7).
- La model card está desactualizada según el autor; la información de V9 y de la serie 2.0 se remite a otro repositorio.
- No hay datos de sesgos, alucinación, idiomas ni evaluación de calidad.
- La licencia Apache 2.0 permite uso comercial, pero los modelos derivados de GPT-2 large, TinyLlama 1.1B y Gemma 3 270M pueden estar sujetos a las licencias de esos modelos base (MIT, Apache 2.0 y Gemma Terms respectivamente), lo que conviene verificar antes de un uso comercial.
- El contexto máximo es de 128 a 1024 tokens, insuficiente para la mayoría de aplicaciones de producción.
- No se documentan formatos de pesos ni métodos de cuantización, lo que dificulta el despliegue reproducible.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validación por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aaro765/BanBTP-comparison
- Repositorio de la serie 2.0 (referenciado en la model card): https://huggingface.co/aaro765/BanBTP-2.0-BannerBTP-comparison
