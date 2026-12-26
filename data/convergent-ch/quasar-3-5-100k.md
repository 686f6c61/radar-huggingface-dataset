# Convergent-ch/Quasar-3.5-100K

## Resumen

Quasar 3.5-100K es un modelo de lenguaje de chat en inglés de 102.984 parámetros, entrenado desde cero por Convergent, un laboratorio independiente con sede en Suiza. Es el primer modelo de la línea Quasar 3.5 y está diseñado exclusivamente para conversación breve y cordial ("small talk"), no para tareas que requieran conocimiento factual, matemáticas o código.

Su relevancia radica en su escala extrema: con apenas 103K parámetros y un archivo GGUF de 210 KB en precisión F16, está pensado para ejecutarse en dispositivos muy limitados, incluidos CPU sin aceleración. La arquitectura es un decoder de estilo Llama de 3 capas con contexto de 512 tokens y un vocabulario de 320 tokens.

Se publica bajo licencia Apache-2.0 y es un ejemplo de entrenamiento "from scratch" reproducible en hardware de consumo (una única NVIDIA RTX 3060 Ti), lo que lo convierte en un caso de estudio útil más que en un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder estilo Llama: 3 capas, hidden size 56, 4 cabezas (tamaño de cabeza 14) / 2 KV heads, SwiGLU 112, RoPE |
| Parametros totales | 102.984 (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF de 210 KB); pesos en float32 en safetensors |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32), GGUF (F16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder de estilo Llama con 3 capas, dimensión oculta de 56, 4 cabezas de atención (tamaño 14) con 2 KV heads (GQA), FFN SwiGLU de dimensión 112 y RoPE para codificación posicional. El vocabulario es de 320 tokens mediante BPE a nivel de byte (256 bytes, 8 tokens especiales y 56 merges). La plantilla de chat es `<|bos|><|user|>\n...<|end|>\n<|assistant|>\n`.

El preentrenamiento se realizó desde cero en una sola NVIDIA RTX 3060 Ti durante 76.293 pasos de 256 x 512 tokens, equivalentes a 10.000 millones de tokens. La mezcla fue FineWeb-Edu al 75 % (7,29B tokens disponibles, aproximadamente una pasada), TinyStories V2 al 20 % (1,45B tokens, unas 1,4 pasadas) y Wikipedia en inglés simple al 5 % (0,21B tokens, unas 2,4 pasadas). Se usó AdamW con learning rate 3e-3, 1.000 pasos de warmup, decaimiento coseno hasta el 10 % y precisión bf16. La pérdida de validación final fue de 2,054 nats por token en FineWeb-Edu, 1,425 en TinyStories y 2,223 en Wikipedia.

El ajuste fino de chat empleó 145M tokens únicos: la receta propia de Convergent (16,4M), SmolTalk (65,0M), UltraChat (62,7M), OpenAssistant OASST2 en inglés (0,5M) y chats de identidad (0,7M), excluyendo conversaciones de matemáticas y código. Cada respuesta se truncó tras su última frase completa dentro de unos 96 tokens. Se realizaron 91.573 pasos de 64 x 512 tokens (unos 3,0B tokens, 15,5 pasadas) con learning rate 1e-3 y pérdida solo en las respuestas, alcanzando una pérdida de validación final de 1,373. Se probó un paso posterior de DPO antiloop, pero de 76.779 respuestas muestreadas solo 96 fueron rechazadas y ninguna entró en bucle, por lo que los pesos publicados corresponden al modelo ajustado sin DPO.

## Capacidades

- Generación de texto en inglés para conversación breve y cordial (saludos, agradecimientos, respuestas cortas).
- Identificación de sí mismo y respuestas de identidad (6 de 6 checks superados en el test de chat del autor).
- Respuestas de longitud muy corta (media de 14,8 palabras por respuesta).
- Soporte de plantilla de chat para turnos usuario/asistente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni uso como agente.
- No tiene capacidades multilingües (solo inglés).
- No dispone de modo de razonamiento ("thinking"), visión ni audio.

## Casos de uso

- Demostración educativa de entrenamiento desde cero: el modelo permite reproducir todo el pipeline (preentrenamiento y ajuste fino de chat) en una sola GPU de consumo, útil para enseñar cómo se comporta el aprendizaje de un transformer a escala mínima.
- Pruebas de infraestructura de inferencia en CPU: con un GGUF F16 de 210 KB, sirve para validar pipelines de llama.cpp, Ollama o transformers en entornos sin GPU y medir latencias base.
- Chat de "small talk" en prototipos: puede usarse en maquetas de interfaces conversacionales que solo necesitan saludos y respuestas cordiales, sin requisitos de precisión factual.
- Benchmark interno de herramientas de evaluación: su comportamiento conocido (15 de 111 checks, 0 bucles de 180 respuestas) lo convierte en una línea base estable para comparar cambios en tests de chat personalizados.
- Estudio de truncamiento de respuestas: el autor documentó que limitar las respuestas a 96 tokens mejora la calidad (15/111 frente a 9/111 con respuestas completas), lo que lo hace útil como caso de análisis de estrategias de datos para modelos pequeños.
- Prueba de técnicas antiloop: sirve para estudiar por qué el DPO antiloop apenas tuvo señal en este modelo (solo 96 rechazos de 76.779 muestras) y validar metodologías de filtrado de datos.

## Benchmarks y rendimiento

| Metrica | Quasar 3.5-100K | Quasar Talk-105M | Quasar 3.0 Max 800M |
|---|---:|---:|---:|
| Checks superados (de 111) | 15 | 37 | 73 |
| Respuestas con bucles (de 180) | 0 | no disponible | no disponible |
| Identidad | 6/6 | no disponible | no disponible |
| Instrucciones | 6/30 | no disponible | no disponible |
| Edición | 3/15 | no disponible | no disponible |
| Conocimiento | 0/36 | no disponible | no disponible |
| Problemas de palabras | 0/24 | no disponible | no disponible |
| Palabras medias por respuesta | 14,8 | no disponible | no disponible |

Test de chat de Convergent: 60 prompts escritos a mano, cada uno respondido tres veces (semillas 7, 1, 2; temperatura 0,3, top_p 0,9, repetition penalty 1,15), con 37 prompts que tienen comprobación automática (111 checks en total). Un bucle se define como la aparición de alguna secuencia de 6 palabras al menos tres veces en una respuesta. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos en F16 (210 KB el GGUF) y unos 400 KB en float32 (safetensors), más el estado de activación, despreciable a efectos prácticos.
- GPU recomendadas: cualquier GPU existente; el entrenamiento completo se realizó en una NVIDIA RTX 3060 Ti.
- Cabe en GPU de consumo y también en CPU sin aceleración.
- Opciones de despliegue: Ollama (incluye Modelfile con temperatura 0,3, top_k 40, top_p 0,9, repeat_penalty 1,15 y num_ctx 512), llama.cpp, transformers (AutoModelForCausalLM y AutoTokenizer) y text-generation-inference según las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Checks (de 111) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Quasar 3.5-100K | 102.984 | 512 | 15 | Apache-2.0 | Hugging Face (safetensors, GGUF) |
| Quasar Talk-105M | ~105M | no disponible | 37 | no disponible | Hugging Face |
| Quasar 3.0 Max 800M | ~800M | no disponible | 73 | no disponible | Hugging Face |

La comparación natural es con los otros modelos de la propia línea Quasar, dado que no se conocen alternativas externas de escala comparable en la información disponible. El salto de parámetros es de aproximadamente 1.000 veces entre el 100K y el Talk-105M, y la mejora en el test de chat pasa de 15 a 37 checks.

## Limitaciones y advertencias

- Solo inglés y solo conversación breve; preguntas de conocimiento y problemas de palabras fallan (0/36 y 0/24 respectivamente).
- Las respuestas son cortas y a menudo no encajan con la pregunta; en ocasiones se presenta cuando no se le ha pedido.
- No conoce hechos y no debe usarse para nada que importe; el riesgo de alucinación es total en preguntas factuales.
- El autor advierte que el contenido de las respuestas largas suele ser confuso ("word salad").
- El contexto máximo es de 512 tokens, insuficiente para conversaciones largas o documentos.
- La licencia Apache-2.0 permite uso comercial de pesos y código, pero los datos de entrenamiento tienen sus propias licencias (FineWeb-Edu ODC-BY, TinyStories CDLA-Sharing-1.0, Wikipedia CC BY-SA 4.0, SmolTalk Apache-2.0, UltraChat MIT, OASST2 Apache-2.0) que conviene revisar en caso de redistribución.
- No hay soporte de tool calling, agentes ni razonamiento multi-paso; no es apto para pipelines de producción que requieran precisión.

## Enlaces

- [Hugging Face: Convergent-ch/Quasar-3.5-100K](https://huggingface.co/Convergent-ch/Quasar-3.5-100K)
- [Página sobre el modelo en Convergent](https://convergent-web.vercel.app/models/quasar-3-5-100k)
- [Ejecutar modelos localmente (Convergent)](https://convergent-web.vercel.app/run-locally)
- [Todos los modelos de Convergent](https://convergent-web.vercel.app/models)
- [Acerca de Convergent](https://convergent-web.vercel.app/about)
- Datasets citados: [HuggingFaceFW/fineweb-edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu), [roneneldan/TinyStories](https://huggingface.co/datasets/roneneldan/TinyStories), [wikimedia/wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia), [HuggingFaceTB/smoltalk](https://huggingface.co/datasets/HuggingFaceTB/smoltalk), [stingning/ultrachat](https://huggingface.co/datasets/stingning/ultrachat), [OpenAssistant/oasst2](https://huggingface.co/datasets/OpenAssistant/oasst2)
