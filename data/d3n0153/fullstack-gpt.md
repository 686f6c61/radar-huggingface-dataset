# d3n0153/fullstack-gpt

## Resumen

`fullstack-gpt` (también publicado como `fullstack-gpt-chat` en formato GGUF) es un modelo de lenguaje de tipo GPT de aproximadamente 176,1 millones de parámetros, desarrollado íntegramente desde cero en PyTorch por el autor individual d3n0153. No se trata de un modelo derivado de un checkpoint existente, sino de un proyecto de aprendizaje de pila completa (tokenizador, pipeline de datos, bucle de entrenamiento, evaluación y despliegue) entrenado de principio a fin en una única GPU RTX 5090 local, sin infraestructura en la nube.

El modelo emplea una arquitectura transformer decoder-only con RoPE, SwiGLU, RMSNorm, cabeza LM atada (*tied LM head*) y atención mediante SDPA (FlashAttention-2). Se preentrenó sobre un subconjunto de FineWeb-Edu (~2.000 millones de tokens) y se ajustó por instrucciones con `smol-smoltalk` (452.637 ejemplos, 1 época, ~48 minutos). La versión publicada en este repositorio es un único archivo GGUF en precisión f16 de 342 MB, con vocabulario de 100.256 tokens y una ventana de contexto de 1.024 tokens.

Su relevancia es principalmente educativa y de referencia: demuestra que es viable construir y desplegar un LLM conversacional completo con recursos de consumo, y sirve como caso de estudio reproducible de ingeniería de extremo a extremo. El propio autor lo describe explícitamente como un "juguete" (*toy*) con conocimiento del mundo superficial y deriva temática frecuente; no está pensado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT) con RoPE, SwiGLU, RMSNorm, tied LM head y SDPA (FlashAttention-2) |
| Parametros totales | 176.106.240 (~176,1 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | f16 (único formato publicado en este repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único `fullstack-gpt-chat.gguf`, 342 MB, 110 tensores) |
| Vocabulario | 100.256 tokens |
| Pipeline | text-generation |
| Modelo base | d3n0153/fullstack-gpt |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de escala pequeña (~176 M de parámetros) implementado en PyTorch puro. Incorpora las mejoras estándar de los LLM modernos: codificación posicional rotatoria (RoPE), activación SwiGLU en el bloque feed-forward, normalización RMSNorm, cabeza de lenguaje atada a los embeddings de entrada y atención escalada con SDPA, que en GPU aprovecha kernels tipo FlashAttention-2. El vocabulario es de 100.256 tokens y la ventana de contexto de 1.024 posiciones.

El entrenamiento se dividió en dos fases. El preentrenamiento utilizó un subconjunto de FineWeb-Edu de aproximadamente 2.000 millones de tokens (licencia ODC-By), partiendo de cero. El ajuste por instrucciones (SFT) empleó el conjunto `smol-smoltalk` (452.637 ejemplos, licencia Apache-2.0) durante 1 época, equivalente a 28.289 pasos, con una duración aproximada de 48 minutos en una sola RTX 5090. No se documenta RLHF ni DPO. La exportación a GGUF se realizó en precisión f16 tras pruebas de paridad frente a llama.cpp. La plantilla de chat es `### Instruction:` / `### Response:` con token de parada `<|end|>`, y debe coincidir exactamente entre entrenamiento e inferencia.

## Capacidades

- Generación de texto en inglés con coherencia local y gramática mayoritariamente correcta.
- Conversación de un solo turno o multi-turno muy corto, siempre dentro de una ventana de 1.024 tokens.
- Adherencia básica a formato tras el ajuste por instrucciones (plantilla `### Instruction:` / `### Response:`).
- Respuestas plausibles a preguntas de conocimiento común muy elemental (por ejemplo, capitales de países).
- Generación de párrafos de estilo blog que mantienen un tema durante frases cortas.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fiables.
- No es multimodal (sin visión ni audio).
- No dispone de modo de razonamiento explícito ni etiquetas think.
- Multilingüe: no; solo inglés.

## Casos de uso

- Docencia y aprendizaje de LLM de extremo a extremo: el modelo y su repositorio de código permiten recorrer todas las etapas (tokenizador, pipeline de datos, entrenamiento, evaluación, exportación a GGUF y despliegue en llama.cpp u Ollama) con un coste de cómputo de una sola GPU de consumo. Es adecuado porque el proyecto está diseñado explícitamente como artefacto formativo reproducible.
- Experimentación con cuantización y exportación GGUF: al publicarse un único archivo f16 de 342 MB, sirve para practicar la conversión a otras precisiones (q8_0, q4_K_M, etc.) y medir el impacto en perplejidad y latencia en llama.cpp, sin necesidad de GPUs de datacenter.
- Pruebas de integración de plantillas de chat: su plantilla estricta (`### Instruction:` / `### Response:` con `<|end|>`) y su `Modelfile` de ejemplo permiten validar pipelines de despliegue en Ollama y llama.cpp, incluyendo la coincidencia exacta entre plantilla de entrenamiento e inferencia.
- Evaluación comparativa de perplejidad en FineWeb-Edu: el autor reporta métricas sobre 4,21 M de tokens retenidos (loss 3,1426; perplejidad 23,16; 4,534 bits/token), lo que permite usar el modelo como línea base de referencia en experimentos de preentrenamiento a pequeña escala.
- Generación de texto de relleno o prototipado de interfaces: para demos locales de chat, pruebas de UI o validación de flujos de streaming en llama.cpp/Ollama donde no se requiere calidad de producción y se prioriza un modelo ligero y de licencia permisiva.
- Estudio de deriva temática y alucinación en modelos pequeños: su comportamiento documentado (respuestas que se desvían tras una frase, errores aritméticos como devolver "2, 3, 4, 5" al pedir tres primos) lo convierte en un caso útil para ilustrar los límites de los LLM de escala reducida y diseñar métricas de evaluación de factualidad.

## Benchmarks y rendimiento

El autor reporta únicamente métricas de perplejidad sobre el split de preentrenamiento (FineWeb-Edu, 4,21 M de tokens retenidos, respetando fronteras de documento):

| Metrica | Checkpoint base (`ckpt_003815`) | Checkpoint SFT |
|---|---|---|
| Loss | 3,1426 | no disponible |
| Perplejidad | 23,16 | 161,59 |
| Bits por token | 4,534 | no disponible |

El autor advierte que la perplejidad de 161,59 del checkpoint SFT sobre el split de preentrenamiento es esperable, ya que el ajuste por instrucciones desplaza la distribución fuera del texto web crudo, y no constituye una métrica de calidad conversacional. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,35 GB en f16 (archivo de 342 MB) más overhead de contexto y runtime; en cuantizaciones de 4 bits cabría por debajo de 150 MB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre es suficiente; el modelo se entrenó en una RTX 5090, pero la inferencia funciona en GPUs muy modestas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli -m fullstack-gpt-chat.gguf -sn 1024 -t 8`), Ollama (con el `Modelfile` proporcionado por el autor) y cualquier runtime compatible con GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| fullstack-gpt (este) | ~176 M | 1.024 | Inglés | Apache-2.0 | Entrenado desde cero, proyecto individual, GGUF f16 |
| SmolLM2-135M | 135 M | 8.192 | Inglés | Apache-2.0 | Entrenado por Hugging Face con corpus mayor y contexto mucho mayor |
| GPT-2 (124M) | 124 M | 1.024 | Inglés | MIT | Modelo histórico de OpenAI, ampliamente disponible en GGUF |
| Qwen2.5-0.5B | ~500 M | 32.768 | Multilingüe | Apache-2.0 | Mayor escala y contexto, adecuado para tareas algo más exigentes |

La comparativa se ofrece a título orientativo por categoría (modelos de menos de 1.000 M de parámetros); no se dispone de benchmarks comparativos publicados en la información proporcionada para establecer diferencias cuantitativas de rendimiento.

## Limitaciones y advertencias

- El propio autor lo califica como "toy": conocimiento del mundo superficial, deriva temática frecuente y coherencia limitada a frases o párrafos cortos.
- Riesgo alto de alucinación factual: los hechos se degradan más allá de una frase (el ejemplo documentado mezcla la Revolución Francesa con el Acuerdo de París).
- Errores aritméticos y lógicos evidentes (por ejemplo, devolver "2, 3, 4, 5" al pedir tres números primos).
- Ventana de contexto muy reducida (1.024 tokens), lo que limita conversaciones multi-turno y documentos largos.
- Solo inglés; no hay soporte multilingüe.
- La plantilla de chat debe coincidir exactamente con la de entrenamiento (`### Instruction:` / `### Response:` y token de parada `<|end|>`); cualquier desviación degrada la calidad de forma notable.
- La licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-By, smol-smoltalk Apache-2.0) que conviene revisar en despliegues reales.
- No apto para producción ni para tareas que requieran fiabilidad factual, razonamiento multi-paso o tool calling.
- El proyecto no documenta evaluación de sesgos; al entrenarse sobre FineWeb-Edu y smol-smoltalk, puede heredar sesgos presentes en esos corpus.

## Enlaces

- Hugging Face: https://huggingface.co/d3n0153/fullstack-gpt
- Código del proyecto: https://github.com/dennishenle/fullstack-gpt
- Demo en vivo (Space): pendiente de publicación según la model card
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Dataset de preentrenamiento: FineWeb-Edu (ODC-By)
