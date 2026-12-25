# Jadro-ML/Nejtron-50M-Instruct

## Resumen

Nejtron-50M-Instruct es un modelo de lenguaje de 51,9 millones de parámetros desarrollado por Jadro-ML, consistente en un ajuste fino con instrucciones (*instruct*) del modelo base Nejtron-1-50M-Base, entrenado desde cero sobre historias infantiles sencillas (TinyStories). El ajuste se realizó sobre aproximadamente 20.000 conversaciones simples en inglés, orientadas a un estilo de chat breve y directo.

El modelo emplea una arquitectura Llama (`LlamaForCausalLM`) con 14 capas, dimensión oculta de 512, 8 cabezas de atención y tamaño de feed-forward de 1536, con RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados. Su ventana de contexto es de 512 tokens, suficiente para conversaciones cortas pero muy limitada para tareas extensas.

Su relevancia radica en su extremo minimalismo: puede ejecutarse en CPU sin GPU y a velocidades muy altas (miles de tokens por segundo en cuantización Q4_K_M), lo que lo convierte en una herramienta útil para experimentación educativa, prototipado ligero y estudios sobre modelos pequeños. No obstante, su conocimiento del mundo real es muy reducido y su rendimiento en benchmarks estándar se sitúa cerca del azar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 512 de dimensión oculta, 8 cabezas de atención, 1536 de feed-forward, RMSNorm, RoPE, SwiGLU, embeddings atados |
| Parámetros totales | 51,9 M (51.919.360 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (toda la conversación, todos los turnos juntos) |
| Tipos de cuantización | No disponible (se menciona Q4_K_M en la model card para pruebas de velocidad; el resto no se detalla) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); se mencionan archivos GGUF con plantilla de chat incluida |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama estándar con 14 capas, dimensión oculta de 512, 8 cabezas de atención y tamaño de feed-forward de 1536, usando RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados. El tokenizador es un SentencePiece BPE propio de 8.192 tokens, entrenado sobre TinyStories.

El entrenamiento parte de Nejtron-1-50M-Base, un modelo entrenado desde cero sobre historias infantiles sencillas (TinyStories), y se ajusta posteriormente sobre aproximadamente 20.000 chats simples en inglés. La model card indica que los modelos base escriben historias simples de forma comparable a otros modelos entrenados sobre historias y mejor que GPT-2, aunque su conocimiento del mundo real es muy limitado. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa o atención lineal. La pérdida de validación reportada para la versión Instruct es de 1,540 (sobre chats), frente a 1,068 del modelo base (sobre historias).

## Capacidades

- Generación de texto breve en inglés: saludos, respuestas simples, consejos sencillos y cuentos cortos.
- Conversación multi-turno dentro de un contexto muy limitado (512 tokens en total).
- Reconocimiento explícito de sus propias limitaciones: el modelo declara cuándo una tarea es demasiado compleja para él (por ejemplo, aritmética de varios dígitos).
- Generación de historias cortas sobre temas no vistos durante el entrenamiento (la model card indica que los búhos se excluyeron a propósito de los chats de entrenamiento y el modelo genera una historia nueva sobre ellos).
- No se menciona soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (*thinking*).
- Capacidad multilingüe: solo inglés.

## Casos de uso

- Experimentación educativa con modelos de lenguaje: el modelo permite estudiar el ciclo completo de entrenamiento desde cero (preentrenamiento sobre TinyStories y ajuste instruct) en un entorno de recursos muy reducidos, con pérdidas de validación reproducibles y comparables entre las tres tallas de la familia Nejtron 1.
- Prototipado de interfaces de chat en CPU: al ejecutarse sin GPU y a miles de tokens por segundo en cuantización Q4_K_M (la model card cita unas 2.900 tok/s para el modelo de 25M en un procesador de escritorio), sirve para validar pipelines de chat, plantillas y formatos de turno antes de escalar a modelos mayores.
- Demostraciones interactivas en navegador: el modelo está disponible en chat.jadroml.com sin instalación, lo que lo hace adecuado para talleres, charlas o material didáctico sobre IA.
- Generación de cuentos infantiles cortos: el modelo base fue entrenado sobre TinyStories y el ajuste instruct conserva la capacidad de producir historias simples de pocas frases, útil para juguetes educativos o generadores de microcuentos.
- Evaluación comparativa de modelos pequeños: la familia Nejtron 1 incluye versiones de 24,6M, 51,9M y 105,4M parámetros con métricas publicadas (pérdida de validación en historias y en chats), lo que facilita estudios sobre escalado en modelos de menos de 110M de parámetros.
- Pruebas de cuantización y despliegue ligero: al disponer de pesos safetensors y GGUF con plantilla de chat incluida, puede usarse para validar flujos de conversión, cuantización y despliegue en entornos sin GPU (llama.cpp, Ollama y similares).
- Filtro o asistente de respuestas triviales: en un sistema mayor, podría actuar como capa rápida para saludos y respuestas de cortesía antes de derivar consultas complejas a un modelo más grande, aprovechando su baja latencia.

## Benchmarks y rendimiento

La model card no publica resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en forma de tabla. Sí incluye gráficas (HellaSwag, ARC-Easy, PIQA, BLiMP y LAMBADA para modelos base pequeños) y afirma que en la mayoría de benchmarks estándar los modelos Nejtron 1 puntúan cerca del azar. También reporta evaluaciones a ciegas de calidad de historias y de respuestas de chat (30 preguntas por modelo Instruct, con margen de 12 a 16 puntos), sin cifras concretas en el texto disponible.

| Métrica | Nejtron-1-25M-Instruct | Nejtron-1-50M-Instruct | Nejtron-1-100M-Instruct |
|---|---|---|---|
| Parámetros | 24,6M | 51,9M | 105,4M |
| Pérdida de validación del base (historias) | 1,192 | 1,068 | 1,004 |
| Pérdida de validación Instruct (chats) | 1,695 | 1,540 | 1,483 |

No se han publicado resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,9M de parámetros en fp16 los pesos ocupan aproximadamente 104 MB, y en cuantización Q4_K_M alrededor de 30-35 MB (estimación a partir del tamaño del modelo, no publicada por el autor).
- GPU recomendadas: no se especifican; el modelo está diseñado para ejecutarse en CPU. La model card menciona pruebas de velocidad en una RX 6800 y un i5-12600K.
- Cabe en cualquier GPU de consumo, incluso en tarjetas con muy poca VRAM, y también en CPU sin GPU dedicada.
- Opciones de despliegue: transformers (safetensors), GGUF (con plantilla de chat incluida, compatible con llama.cpp y Ollama), text-generation-inference y endpoints compatibles según las etiquetas del Hub.
- Latencia y throughput: la model card indica que, con Q4_K_M, el modelo de 25M escribe unos 2.900 tokens por segundo en un procesador de escritorio; no se da la cifra concreta para el modelo de 50M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-50M-Instruct | 51,9M | 512 tokens | Pérdida Instruct 1,540; cerca del azar en benchmarks estándar según la model card | Apache 2.0 | Hugging Face, chat web |
| Nejtron-1-25M-Instruct | 24,6M | No disponible | Pérdida Instruct 1,695 | Apache 2.0 | Hugging Face |
| Nejtron-1-100M-Instruct | 105,4M | No disponible | Pérdida Instruct 1,483 | Apache 2.0 | Hugging Face |
| SmolLM2-135M | 135M | No disponible en la información proporcionada | Comparado en la evaluación a ciegas de chat de la model card (sin cifras) | No disponible en la información proporcionada | No disponible en la información proporcionada |
| TinyLlama-1.1B | 1.100M | No disponible en la información proporcionada | Comparado en la evaluación a ciegas de chat de la model card (sin cifras) | No disponible en la información proporcionada | No disponible en la información proporcionada |

La model card señala que, en la evaluación a ciegas de chat, las tres tallas de Nejtron 1 quedan aproximadamente al mismo nivel entre sí y por detrás de SmolLM2-135M y TinyLlama-1.1B, con un margen de 12 a 16 puntos.

## Limitaciones y advertencias

- Conocimiento del mundo real muy limitado: la model card indica que en la mayoría de benchmarks estándar el modelo puntúa cerca del azar.
- Contexto muy corto (512 tokens en total, incluyendo todos los turnos), lo que impide conversaciones largas o instrucciones complejas.
- Solo inglés; no hay soporte multilingüe.
- Riesgo alto de alucinación en preguntas factuales o cálculos: el modelo está entrenado sobre historias infantiles y chats simples, no sobre datos factuales.
- No maneja instrucciones largas ni complicadas; la model card lo describe explícitamente como un modelo para peticiones cortas y sencillas.
- Sin prompt de sistema: el formato de chat usa etiquetas `<|user|>`, `<|assistant|>` y `<|end|>`, sin `<s>` inicial ni system prompt.
- Licencia Apache 2.0: permite uso comercial, pero el modelo carece de garantías de calidad para producción.
- En chat queda por detrás de modelos pequeños más grandes como SmolLM2-135M y TinyLlama-1.1B según la evaluación a ciegas del autor.
- No se han publicado datos sobre sesgos, seguridad o filtrado de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Nejtron-1-25M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Nejtron-1-100M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Chat web: https://chat.jadroml.com
- Página de la familia Nejtron 1: https://jadroml.com/nejtron
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
