# Jadro-ML/Nejtron-25M-Instruct

## Resumen

Nejtron-25M-Instruct es un modelo de lenguaje conversacional de muy pequeno tamano (24.648.192 parametros) desarrollado por Jadro ML en diciembre de 2026. Se trata de un ajuste fino del modelo base Nejtron-25M-Base, que fue entrenado desde cero sobre TinyStories (relatos infantiles simples en ingles), y posteriormente afinado sobre aproximadamente 20.000 conversaciones sencillas en ingles para dotarlo de comportamiento de chat. Su proposito no es competir con modelos de gran escala, sino servir como experimento reproducible de extremo a extremo: tokenizer propio, entrenamiento desde cero y ajuste conversacional, todo ejecutable en hardware de consumo.

Arquitectura Llama (`LlamaForCausalLM`) con 6 capas, 512 de dimension oculta, 8 cabezas de atencion, 1536 de feed-forward, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida atados. La longitud de contexto es de 512 tokens para la conversacion completa (todos los turnos juntos), y utiliza un tokenizer SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories.

Es relevante ahora como referencia de "small language model" (SLM) para investigacion en eficiencia, destilacion de datos sinteticos (las conversaciones se generaron con Qwen3.5-9B) y estudio de los limites de capacidad en modelos por debajo de 50M de parametros. Su licencia Apache 2.0 y su tamano (99 MB en fp32) lo hacen trivial de desplegar y auditar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): transformer decoder-only, 6 capas, 512 hidden size, 8 cabezas de atencion, 1536 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings atados |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos) |
| Tipos de cuantizacion | no disponible de forma explicita; se distribuyen pesos fp32 y existen ficheros GGUF (con chat template incluida) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 99 MB), GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con layout Llama clasico, adaptado a un presupuesto de computo minimo: 6 capas, dimension 512, 8 cabezas de atencion, 1536 de feed-forward y embeddings de entrada/salida compartidos (tied), lo que reduce el recuento de parametros. Usa RMSNorm, RoPE para posiciones y activacion SwiGLU. El tokenizer es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories, con tokens especiales dedicados: `<|user|>` (id 5), `<|assistant|>` (id 6) y `<|end|>` (id 7); no hay token `<s>` inicial ni system prompt.

El ajuste instructivo se realizo sobre 19.983 conversaciones (2,0M tokens): 18.655 generadas sinteticamente por Qwen3.5-9B (Q4_K_M, ejecutado localmente en llama.cpp) y 332 escritas a mano. El proceso de generacion asignaba a cada peticion un tipo de chat (pregunta, small talk, historia, consejo, "no lo se", saludo), un tema, dos palabras comunes de TinyStories y un numero de turnos; despues se filtraron duplicados y conversaciones defectuosas (de 21.386 a 19.915). Las conversaciones escritas a mano cubren identidad del modelo, autor, tamano, favoritos, limites, respuestas educadas a peticiones rudas o daninas y preguntas trampa (el emoji de caballito de mar, las erres de "strawberry"). Se reservaron 876 conversaciones sobre buhos, cometas, biblioteca y cepillarse los dientes como conjunto de test. La perdida se calcula solo sobre las respuestas del asistente (y su `<|end|>`), no sobre los turnos del usuario.

El entrenamiento uso 835 pasos (3 pasadas sobre los datos, batch 16 x 512 tokens con conversaciones empaquetadas), optimizador AdamW con weight decay 0.1, learning rate 1e-4 con 30 pasos de warm-up y decaimiento coseno hasta 1e-5, gradient clipping 1.0 y precision mixta fp16. Se ejecuto en una unica AMD Radeon RX 6800 (ROCm) en 2,5 minutos. La perdida de validacion final fue 1.695 sobre 387 conversaciones no vistas (solo tokens de respuesta), y seguia bajando lentamente en el ultimo paso.

## Capacidades

- Generacion de texto conversacional breve: saludos, small talk, respuestas a preguntas simples.
- Consejos sencillos y respuestas de cortesia.
- Narracion de historias cortas (se muestra un ejemplo sobre buhos, tema reservado en test).
- Reconocimiento de limites: declara cuando una tarea es demasiado dificil para su tamano (por ejemplo, multiplicaciones grandes).
- Respuestas educadas ante peticiones rudas o daninas (cubierto en el dataset escrito a mano).
- Identidad y autoconocimiento basicos: quien es, quien lo hizo, su tamano.
- Soporte de conversacion multi-turno dentro de la ventana de 512 tokens.
- No dispone de tool calling ni function calling.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No tiene capacidades de vision, audio ni multimodalidad.
- Multilingue limitado al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Demo educativa de un LLM entrenado desde cero: permite mostrar el ciclo completo (tokenizer, preentrenamiento en TinyStories, ajuste instructivo) en una unica GPU de consumo, con tiempos de entrenamiento de minutos.
- Chatbot de juguete para prototipos de interfaz: sirve para validar pipelines de UI, formateo de turnos y streaming sin coste de inferencia apreciable, dado su tamano de 99 MB.
- Generacion de micro-relatos para pruebas de sistemas: produce historias cortas coherentes en ingles adecuadas como datos sinteticos de baja calidad para tests de pipelines de NLP.
- Estudio de alineacion y filtrado de datos sinteticos: el dataset generado con Qwen3.5-9B y su proceso de filtrado (de 21.386 a 19.915) son un caso reproducible para investigar la calidad de datos destilados en modelos pequenos.
- Benchmark de infraestructura de inferencia: al caber en CPU y en cualquier GPU, sirve para medir latencia y throughput de vLLM, llama.cpp, TGI u Ollama en entornos de CI antes de desplegar modelos mayores.
- Investigacion sobre limites de capacidad: util para estudiar a partir de que escala un modelo empieza a razonar correctamente (el propio autor documenta que la explicacion del cielo azul es confusa y que el modelo se muestra seguro de si mismo pese a equivocarse).
- Evaluacion de tokenizers pequenos: su BPE de 8.192 tokens entrenado en TinyStories permite comparar eficiencia de tokenizacion frente a vocabularios mayores en corpus infantiles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta perdidas de validacion:

| Modelo | Parametros | Val loss base (historias) | Val loss instruct (chats) |
|---|---|---|---|
| Nejtron-25M-Instruct | 24,6M | 1.192 | 1.695 |
| Nejtron-50M-Instruct | 51,9M | 1.068 | 1.540 |
| Nejtron-100M-Instruct | 105,4M | 1.004 | 1.483 |

El autor advierte que ambas perdidas miden cosas distintas (historias frente a respuestas de chat) y solo deben compararse dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (99 MB de pesos mas cache KV para 512 tokens); en la practica cabe en cualquier GPU o CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, RX 6800) e incluso iGPU; el entrenamiento se realizo en una AMD Radeon RX 6800 con ROCm.
- Cabe en GPU consumer: si, en todas las gamas actuales; tambien en Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: transformers (con sentencepiece), llama.cpp (hay ficheros GGUF con chat template), Ollama, text-generation-inference (el repo esta etiquetado como endpoints_compatible y text-generation-inference).
- Latencia y throughput estimados: no disponibles de forma numerica; por el tamano, la inferencia es del orden de milisegundos por token en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nejtron-25M-Instruct | 24,6M | 512 | Apache 2.0 | Hugging Face | Entrenado desde cero en TinyStories, chat en ingles |
| Nejtron-50M-Instruct | 51,9M | no disponible | Apache 2.0 (presumible, mismo autor) | Hugging Face | Misma familia, val loss instruct 1.540 |
| Nejtron-100M-Instruct | 105,4M | no disponible | Apache 2.0 (presumible, mismo autor) | Hugging Face | Misma familia, val loss instruct 1.483 |
| TinyLlama-1.1B | 1.100M | 2.048 | Apache 2.0 | Hugging Face | Modelo mayor entrenado en TinyStories y corpus general; comparacion solo orientativa |

No se dispone de datos de benchmarks comparativos publicados para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Capacidad muy limitada: con 24,6M de parametros no resuelve aritmetica de varios digitos ni instrucciones largas o complejas; el propio autor lo reconoce.
- Alucinacion y falsa confianza: el ejemplo del cielo azul muestra una explicacion incorrecta expresada con seguridad.
- Ventana de contexto de solo 512 tokens para toda la conversacion, lo que limita el multi-turno y descarta documentos largos.
- Solo ingles; no se documenta soporte de castellano ni de otros idiomas.
- Sin system prompt ni control de rol del sistema; el formato de chat es fijo (`<|user|>`, `<|assistant|>`, `<|end|>`).
- Dataset de ajuste mayoritariamente sintetico generado por Qwen3.5-9B, con posible herencia de sesgos y errores del generador.
- Entrenamiento de solo 2,5 minutos y 835 pasos; la perdida de validacion seguia descendiendo, lo que sugiere infraentrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion real mas alla de demos o tests.
- No apto para tareas de seguridad, atencion al cliente real ni generacion de contenido critico sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-25M-Base
- Nejtron-50M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct
- Nejtron-100M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct
- Generador de datos sinteticos: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
