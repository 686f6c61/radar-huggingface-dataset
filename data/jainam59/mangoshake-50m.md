# Jainam59/MangoShake-50M

## Resumen

MangoShake-50M es un modelo de lenguaje de 52,7 millones de parámetros entrenado desde cero por el desarrollador independiente Jainam59 sobre un MacBook Pro con chip M5 y 24 GB de memoria unificada. Se trata de un ejercicio de entrenamiento completo de un transformer decoder-only, sin pesos preentrenados ni uso de la librería `transformers`: el tokenizador, la arquitectura y el código de entrenamiento se escribieron específicamente para este modelo. Resuelve el problema de demostrar que es viable entrenar un modelo conversacional pequeño y funcional con recursos de hardware de consumo.

El repositorio incluye dos variantes del mismo modelo: MangoShake-50M (ajustado para chat) y MangoShake-50M-Base (solo preentrenado), este último útil como punto de partida para ajuste fino propio. La arquitectura es un transformer de 14 capas, anchura 512, 8 cabezas de atención, MLP SwiGLU de 1376, RMSNorm pre-norm, RoPE y embeddings atados. La longitud de contexto es de 512 tokens.

Es relevante ahora como ejemplo educativo de entrenamiento end-to-end en hardware asequible (Apple Silicon), con documentación transparente de las curvas de pérdida y del proceso de ajuste conversacional. No obstante, sus capacidades son muy limitadas: el modelo no conoce hechos del mundo, no hace matemáticas ni programa, y el modelo de chat declina responder a preguntas factuales de forma deliberada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (14 capas, anchura 512, 8 cabezas, SwiGLU MLP 1376, RMSNorm pre-norm, RoPE, embeddings atados) |
| Parametros totales | 52.673.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en bf16; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); `model.safetensors` para chat y `base.safetensors` para base |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 14 capas con anchura 512, 8 cabezas de atención, MLP SwiGLU de dimensión intermedia 1376, normalización RMSNorm en configuración pre-norm, embeddings posicionales rotatorios (RoPE) y embeddings de entrada/salida atados. El tokenizador es un BPE a nivel de byte con 16.384 tokens entrenado desde cero, donde el id 16383 corresponde al token de fin de texto. El formato de chat es `<eot><|user|>\n…\n<|assistant|>\n…<eot>`, cerrando cada respuesta con `<eot>`.

El preentrenamiento se realizó con MLX sobre la GPU del M5 a aproximadamente 15.000 tokens por segundo, consumiendo 530 millones de tokens (unos 10 tokens por parámetro), con una composición del 65% de FineWeb-Edu y 35% de TinyStories, durante unas 7,5 horas repartidas en cuatro ejecuciones que continuaron desde el checkpoint anterior sobre datos no vistos. Se usó AdamW (β 0,9/0,95, weight decay 0,1), learning rate máximo de 1,5e-3 con warmup y decaimiento coseno, 65.000 tokens por paso y precisión mixta bf16. La pérdida de validación final fue de 3,499 en FineWeb-Edu y 1,335 en TinyStories. El ajuste fino conversacional se hizo en 15 minutos desde el modelo base, con 13,2 millones de tokens y cálculo de pérdida solo sobre las respuestas del asistente, a partir de 40.000 conversaciones construidas con plantillas de persona, preguntas reales de everyday-conversations (respondidas con un "no lo sé" honesto) e historias de TinyStories, alcanzando una pérdida de validación de 0,49.

## Capacidades

- Generación de texto en inglés con vocabulario sencillo y sintaxis gramatical.
- Conversación multi-turno breve (modelo de chat) con tono educado y honesto sobre sus limitaciones.
- Declinación deliberada de preguntas factuales en lugar de inventar respuestas.
- Generación de historias infantiles cortas (pueden ser repetitivas o ignorar el tema solicitado).
- Continuación de texto libre con el modelo base.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- Multilingüe: no, solo inglés.

## Casos de uso

- Docencia y experimentación en entrenamiento de LLM: sirve como ejemplo reproducible de pipeline completo (tokenizador, arquitectura, preentrenamiento y ajuste conversacional) sobre Apple Silicon, con curvas de pérdida documentadas.
- Punto de partida para ajuste fino propio: el modelo base `base.safetensors` permite continuar el preentrenamiento o especializarlo en un dominio concreto con recursos modestos.
- Generación de cuentos infantiles sintéticos: el modelo base produce historias cortas fluidas en inglés, útil para aumentar datasets de narrativa simple.
- Prototipado de interfaces conversacionales de bajo coste: el modelo de chat puede integrarse en demos de atención al cliente muy básicas donde la honestidad sobre el desconocimiento sea preferible a la alucinación.
- Pruebas de pipelines de inferencia en CPU, CUDA o MPS: al ser un modelo de 52,7M parámetros en bf16, permite validar integraciones de despliegue sin GPU dedicada.
- Investigación sobre calibración y abstención: el ajuste fino enseña al modelo a responder "no lo sé", lo que lo convierte en un caso de estudio sobre comportamiento de abstención en modelos pequeños.
- Generación de texto de relleno controlado: para tareas de aumento de datos o pruebas de carga donde no se requiera corrección factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta pérdidas de validación durante el entrenamiento:

| Tokens vistos | Val loss FineWeb-Edu | Val loss TinyStories |
|---|---|---|
| 192M | 3,707 | 1,458 |
| 298M | 3,590 | 1,369 |
| 457M | 3,532 | 1,341 |
| 530M | 3,499 | 1,335 |

El ajuste fino conversacional alcanzó una pérdida de validación de 0,49.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (52,7M parámetros × 2 bytes ≈ 105 MB de pesos, más activaciones y caché KV para 512 tokens).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se entrenó en una GPU integrada Apple M5.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: el repositorio proporciona scripts `chat.py` y `generate.py` basados en PyTorch y safetensors; soporta `--device cpu`, `--device cuda` y `--device mps`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento se realizó a ~15.000 tokens/s en la GPU del M5; no se reportan cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación rigurosa de rendimiento. A continuación se comparan características estructurales con alternativas de tamaño similar de la familia TinyStories/TinyLlama:

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| MangoShake-50M | 52,7M | 512 | Apache 2.0 | safetensors (bf16) | Hugging Face |
| TinyStories-33M (Eldan & Li) | ~33M | 512 (típico) | CDLA-Sharing-1.0 (datos) | safetensors | Hugging Face |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | safetensors, GGUF | Hugging Face |

MangoShake-50M se distingue por incluir un ajuste conversacional y por documentar el proceso completo de entrenamiento desde cero, mientras que los modelos TinyStories se centran en generación narrativa y TinyLlama es un modelo considerablemente mayor con capacidades generales superiores.

## Limitaciones y advertencias

- Conocimiento del mundo casi nulo: el modelo de chat declina la mayoría de preguntas factuales.
- Solo inglés, con vocabulario simple; no soporta otros idiomas.
- Ventana de contexto de 512 tokens: las conversaciones largas pierden los turnos más antiguos.
- Las historias pueden ser repetitivas, ilógicas o ignorar el tema solicitado.
- No realiza matemáticas ni genera código.
- Riesgo de alucinación en el modelo base al continuar texto: produce frases gramaticales pero a menudo incorrectas o vagas.
- El autor advierte explícitamente que no debe usarse para nada que importe ("shouldn't be used for anything that matters").
- Licencia Apache 2.0 para pesos y código, pero los datos de entrenamiento tienen licencias propias: FineWeb-Edu (ODC-By 1.0), TinyStories (CDLA-Sharing-1.0, historias generadas con GPT-3.5/GPT-4) y everyday-conversations-llama3.1-2k (Apache 2.0); conviene revisar las implicaciones de la licencia CDLA-Sharing-1.0 para uso comercial.
- Sin soporte documentado de cuantización ni de motores de inferencia de producción (vLLM, llama.cpp, TGI).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jainam59/MangoShake-50M
- MLX (framework de entrenamiento): https://github.com/ml-explore/mlx
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset everyday-conversations-llama3.1-2k: https://huggingface.co/datasets/HuggingFaceTB/everyday-conversations-llama3.1-2k
