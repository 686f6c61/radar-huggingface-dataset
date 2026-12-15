# Fixodrill/Tessra-100M

## Resumen

Tessra-100M es un modelo de lenguaje de 100,8 millones de parámetros entrenado desde cero por Fixodrill (proyecto Tantax), con tokenizador propio, preentrenamiento y ajuste fino conversacional. Se trata de un decoder estilo Llama con RMSNorm, SwiGLU, RoPE con theta 500k y atención con query grouping (GQA), con una ventana de contexto de 4096 tokens y embeddings de entrada/salida atados.

El modelo se entrenó sobre 5.000 millones de tokens (70% FineWeb-Edu, 20% OpenCoder annealing corpus, 10% FineMath) y se ajustó para chat con unos 0,5B tokens de SmolTalk2, incluyendo razonamiento paso a paso en bloques think, código y tool calling. Su relevancia radica en ser un ejercicio de entrenamiento completo de bajo coste (unos 30 dólares de GPU en Modal con una H100) y en servir como base de una serie orientada a asistencia científica (matemáticas, biología, química y diseño 3D).

Es un modelo muy pequeño, pensado para experimentación e investigación más que para producción: mantiene conversaciones sencillas y responde preguntas factuales básicas, pero no es fiable en tareas que requieran precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama (RMSNorm, SwiGLU, RoPE theta=500k, GQA) |
| Parametros totales | 100.780.800 (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Capas / hidden size / cabezas | 12 / 768 / 12 query heads, 4 key-value heads |
| Tokenizador | BPE propio, 32.896 tokens |
| Precisión de entrenamiento | bfloat16 |

## Arquitectura y entrenamiento

Tessra-100M es un transformer decoder-only de 12 capas con hidden size 768, 12 cabezas de consulta y 4 cabezas clave-valor (GQA), RMSNorm, activación SwiGLU y RoPE con theta 500k. Los embeddings de entrada y salida están atados, lo que reduce el recuento total a 100,8M parámetros. El tokenizador es un BPE propio de 32.896 tokens, entrenado específicamente para este modelo.

El preentrenamiento consumió 5.000 millones de tokens en 19.073 pasos con un batch de 262k tokens, alcanzando una pérdida final aproximada de 2,4. La mezcla de datos fue 70% FineWeb-Edu (texto web educativo), 20% OpenCoder annealing corpus (código) y 10% FineMath (matemáticas). El ajuste fino supervisado (SFT) para chat usó unos 0,5B tokens de SmolTalk2, cubriendo conversación cotidiana, razonamiento paso a paso en bloques think, código y tool calling, con pérdida final aproximada de 1,43. El coste de cómputo del preentrenamiento se estima en unos 30 dólares (una H100 en Modal), y el ajuste fino se realizó en una RTX 5060 de consumo.

## Capacidades

- Generación de texto en inglés con formato de chat estructurado mediante tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y `<|end|>`.
- Modo de razonamiento opcional: la etiqueta `/think` en el mensaje de sistema activa bloques think antes de responder; `/no_think` los desactiva.
- Conocimiento factual básico y respuesta a preguntas simples (capitales, conceptos científicos elementales).
- Nociones de código y matemáticas derivadas de la mezcla de entrenamiento (OpenCoder, FineMath), aunque sin fiabilidad en código funcional.
- Tool calling y function calling, cubiertos durante el SFT con SmolTalk2.
- Conversación multi-turno dentro de la ventana de 4096 tokens.
- Capacidades multilingües: no disponibles; el modelo está entrenado y evaluado solo en inglés.

## Casos de uso

- Experimentación educativa en entrenamiento de LLM: el modelo permite reproducir el pipeline completo (tokenizador propio, preentrenamiento y SFT) con un presupuesto de decenas de dólares, útil para cursos y laboratorios de investigación.
- Prototipado rápido de pipelines de chat: su formato de tokens especiales y su integración con transformers permiten validar plantillas de prompt y flujos de conversación antes de escalar a modelos mayores.
- Base para ajuste fino específico: con 100,8M parámetros y pesos en bfloat16 (repo de 0,2 GB), cabe en una GPU de consumo y sirve como punto de partida para SFT en dominios acotados como preguntas científicas simples.
- Investigación sobre modos de razonamiento: la alternancia `/think` y `/no_think` permite estudiar el efecto de bloques de razonamiento en modelos pequeños y comparar latencia y calidad.
- Evaluación comparativa de modelos pequeños: útil como referencia de línea base en benchmarks tipo lm-evaluation-harness junto a GPT-2 small o Pythia-160M.
- Demos locales de generación de texto: al ser un modelo de 0,2 GB, se puede desplegar en portátiles o entornos con recursos limitados para pruebas de inferencia y docencia.
- Prototipos de asistentes conversacionales de dominio muy restringido: conversación cotidiana y preguntas factuales sencillas, siempre con supervisión humana y sin uso en escenarios donde la exactitud sea crítica.

## Benchmarks y rendimiento

Evaluación zero-shot con lm-evaluation-harness 0.4.13, según la model card:

| Benchmark | Tessra-100M | Azar |
|---|---|---|
| SciQ (acc) | 73,5% | 25% |
| PIQA (acc) | 60,9% | 50% |
| ARC-Easy (acc) | 47,1% | 25% |
| HellaSwag (acc_norm) | 31,4% | 25% |
| LAMBADA (acc) | 27,1% | – |
| ARC-Challenge (acc_norm) | 25,2% | 25% |
| WinoGrande (acc) | 52,1% | 50% |

El autor sitúa estos resultados en el mismo rango que GPT-2 small (124M) y Pythia-160M, modelos entrenados con muchos más tokens.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 0,2-0,3 GB de pesos más la caché KV; con contexto de 4096 tokens y GQA (4 cabezas KV), la caché es pequeña, por lo que el modelo cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna, desde RTX 3060/4060/5060 hasta A100 o H100; el modelo no requiere hardware de centro de datos.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo actual e incluso en CPU para pruebas.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub); no se documentan instrucciones para llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tessra-100M | 100,8M | 4096 | SciQ 73,5%, PIQA 60,9%, HellaSwag 31,4% | Apache 2.0 | Hugging Face (transformers) |
| GPT-2 small | 124M | 1024 | Referencia citada por el autor como rango comparable | MIT (según publicación original) | Hugging Face |
| Pythia-160M | 160M | 2048 | Referencia citada por el autor como rango comparable | Apache 2.0 | Hugging Face |

La comparativa se basa en la afirmación del autor de que los resultados están en el mismo rango que GPT-2 small y Pythia-160M; no se han publicado tablas comparativas detalladas en la información disponible.

## Limitaciones y advertencias

- Modelo muy pequeño: el propio autor advierte que afirma hechos incorrectos con confianza, no escribe código funcional de forma fiable y falla en razonamiento multi-paso.
- No debe usarse en aplicaciones donde la exactitud sea crítica.
- Entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- Ventana de contexto limitada a 4096 tokens, suficiente para conversaciones cortas pero no para documentos largos.
- Riesgo de alucinación elevado por el tamaño y la cantidad de datos de entrenamiento (5B tokens).
- Licencia Apache 2.0: permite uso comercial, pero no hay garantías de calidad ni soporte.
- No se documentan sesgos específicos ni evaluaciones de seguridad; el modelo no ha pasado por RLHF ni por procesos de alineación más allá del SFT.
- No se han publicado instrucciones de cuantización (GGUF, GPTQ, AWQ) ni benchmarks de latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fixodrill/Tessra-100M
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset OpenCoder annealing corpus: https://huggingface.co/datasets/OpenCoder-LLM/opc-annealing-corpus
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset SmolTalk2: https://huggingface.co/datasets/HuggingFaceTB/smoltalk2
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
