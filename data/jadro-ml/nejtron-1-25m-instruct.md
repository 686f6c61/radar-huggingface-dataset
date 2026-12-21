# Jadro-ML/Nejtron-1-25M-Instruct

## Resumen

Nejtron-1-25M-Instruct es un modelo de lenguaje conversacional de 24,6 millones de parametros desarrollado por Jadro ML. Se trata de un ajuste fino (fine-tuning) de Nejtron-1-25M-Base, un modelo entrenado desde cero sobre historias infantiles sencillas (TinyStories), al que se le ha ensenado a mantener conversaciones breves en ingles mediante aproximadamente 20.000 chats simples.

El modelo emplea una arquitectura Llama estandar (`LlamaForCausalLM`) con 6 capas, dimension oculta de 512, 8 cabezas de atencion y embeddings de entrada/salida compartidos. Su ventana de contexto es de solo 512 tokens para la conversacion completa (todos los turnos juntos), y utiliza un tokenizador SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories.

Su relevancia es principalmente educativa y de investigacion: demuestra que es posible entrenar y ajustar un modelo conversacional funcional en hardware de consumo (una unica AMD Radeon RX 6800) en apenas 2,5 minutos, con pesos en fp32 de solo 99 MB. No esta pensado para tareas complejas, sino para respuestas cortas, cuentos breves y preguntas sencillas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 6 capas, 512 de dimension oculta, 8 cabezas de atencion, 1536 de tamano feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida compartidos |
| Parametros totales | 24.648.192 (24,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos) |
| Tipos de cuantizacion | GGUF disponible (se mencionan ficheros GGUF con chat template incluida); pesos originales en fp32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 99 MB), GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo Llama con 6 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, normalizacion RMSNorm, RoPE y activacion SwiGLU, con embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories.

El ajuste fino se realizo sobre Nejtron-1-25M-Base con 19.983 chats (18.655 generados sinteticamente por Qwen3.5-9B en Q4_K_M mediante llama.cpp, mas 332 escritos a mano), equivalentes a 2,0 millones de tokens. Los chats generados se filtraron para eliminar duplicados, respuestas donde Nejtron hablaba como si fuera una persona y otros defectos (de 21.386 a 19.915). Los chats escritos a mano cubren identidad del modelo, tamano, favoritos, limites, respuestas educadas a peticiones groseras o daninas y preguntas trampa. Se reservaron 876 chats sobre temas concretos (buho, cometas, biblioteca, cepillarse los dientes) para evaluacion.

El entrenamiento uso solo la perdida sobre las respuestas de Nejtron (y su token `<|end|>`), con los turnos del usuario como contexto. Se realizaron 835 pasos (3 pasadas sobre los datos, batch de 16 x 512 tokens, chats completos empaquetados en cada fila), optimizador AdamW con weight decay 0.1, learning rate 1e-4 con 30 pasos de warm-up y decaimiento coseno hasta 1e-5, clipping de gradiente 1.0 y precision mixta fp16. El entrenamiento completo se ejecuto en 1x AMD Radeon RX 6800 (ROCm) en 2,5 minutos. La perdida de validacion final fue 1.695 sobre 387 chats no vistos (solo tokens de respuesta), y seguia bajando lentamente en el ultimo paso.

## Capacidades

- Generacion de texto conversacional breve en ingles: saludos, preguntas sencillas, charla trivial y consejos simples.
- Generacion de cuentos cortos (por ejemplo, historias sobre animales).
- Reconocimiento de sus propios limites: el modelo puede indicar cuando algo es demasiado dificil para el (por ejemplo, operaciones aritmeticas grandes).
- Respuestas educadas ante peticiones groseras o daninas.
- Formato de chat especifico con tokens especiales: `<|user|>` (ID 5), `<|assistant|>` (ID 6) y `<|end|>` (ID 7).
- No dispone de system prompt ni de token `<s>` inicial.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Prototipado educativo de modelos conversacionales: permite a estudiantes e investigadores experimentar con el ciclo completo de entrenamiento y ajuste fino de un modelo de chat en hardware de consumo, gracias a sus 24,6M de parametros y 2,5 minutos de entrenamiento.
- Demostracion de tecnicas de ajuste fino supervisado (SFT): el modelo sirve como caso de estudio reproducible para entender el enmascarado de perdida solo en respuestas, el empaquetado de conversaciones y el filtrado de datos sinteticos.
- Generacion de cuentos infantiles cortos: el modelo produce historias breves y sencillas en ingles, adecuadas para experimentos de generacion creativa a pequena escala.
- Chatbot de juguete o demostracion: puede gestionar conversaciones multi-turno muy cortas (hasta 512 tokens en total) con saludos, preguntas basicas y respuestas de cortesia, integrado en demos de Hugging Face Spaces o endpoints compatibles con text-generation-inference.
- Evaluacion de pipelines de cuantizacion: al disponer de versiones GGUF y pesos fp32 de 99 MB, es util para probar herramientas como llama.cpp u Ollama con un modelo minimo y rapido de cargar.
- Investigacion sobre alucinacion en modelos pequenos: el modelo ilustra de forma controlada como un LM muy pequeno puede sonar seguro de si mismo mientras da explicaciones confusas (el ejemplo de "por que el cielo es azul" en la model card), lo que lo hace util para estudiar este fenomeno.
- Pruebas de integracion de chat templates: al incluir el chat template en `tokenizer_config.json` y en los ficheros GGUF, sirve para validar implementaciones de plantillas de conversacion en frameworks propios.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados en la model card son las perdidas de validacion (val loss), comparadas entre variantes de la misma familia:

| Modelo | Parametros | Base val loss (historias) | Instruct val loss (chats) |
|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 1.192 | 1.695 |
| Nejtron-1-50M-Instruct | 51,9M | 1.068 | 1.540 |
| Nejtron-1-100M-Instruct | 105,4M | 1.004 | 1.483 |

Nota del autor: las dos perdidas miden cosas distintas (historias frente a respuestas de chat de Nejtron), por lo que solo deben compararse dentro de la misma columna. La perdida de validacion final de 1.695 corresponde a 387 chats no vistos, calculada solo sobre los tokens de respuesta.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de 99 MB mas overhead de activaciones y contexto de 512 tokens); aun menor con cuantizacion GGUF.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se entreno en una AMD Radeon RX 6800 (ROCm), y funciona en GPUs consumer muy basicas o incluso en CPU.
- Cabe en cualquier GPU consumer, incluidas integradas, y en CPU sin problemas.
- Opciones de despliegue: transformers (con sentencepiece), llama.cpp (hay ficheros GGUF con chat template incluida), Ollama mediante GGUF, text-generation-inference (el repo esta marcado como endpoints_compatible) y Hugging Face Spaces.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano (24,6M de parametros) se espera una inferencia muy rapida en cualquier hardware, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Base val loss (historias) | Instruct val loss (chats) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 512 tokens | 1.192 | 1.695 | Apache 2.0 | Hugging Face (30 descargas) |
| Nejtron-1-50M-Instruct | 51,9M | no disponible | 1.068 | 1.540 | Apache 2.0 (segun familia) | Hugging Face |
| Nejtron-1-100M-Instruct | 105,4M | no disponible | 1.004 | 1.483 | Apache 2.0 (segun familia) | Hugging Face |

Las variantes de mayor tamano de la misma familia obtienen perdidas de validacion menores tanto en historias como en chats, lo que sugiere mejor calidad de respuesta a cambio de mayor coste computacional. No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Tamano muy reducido (24,6M de parametros): solo maneja peticiones cortas y sencillas, no instrucciones largas ni complicadas.
- Riesgo alto de alucinacion: el modelo puede sonar seguro de si mismo mientras da explicaciones confusas o incorrectas (el propio autor lo ilustra con la respuesta sobre por que el cielo es azul).
- Ventana de contexto de solo 512 tokens para toda la conversacion, lo que limita el numero de turnos y la longitud de las respuestas.
- Solo soporta ingles; no hay capacidades multilingues.
- No puede realizar operaciones aritmeticas complejas (el propio modelo admite que no puede con sumas grandes).
- No dispone de system prompt ni de soporte para tool calling, agentes o razonamiento multi-paso.
- La perdida de validacion seguia bajando lentamente en el ultimo paso de entrenamiento, lo que indica que el ajuste fino podria no estar completamente convergido.
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion en tareas que requieran fiabilidad, precision factual o contextos largos.
- Datos de entrenamiento generados sinteticamente por Qwen3.5-9B, con los sesgos y limitaciones que ello puede introducir; no se han publicado analisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Base
- Variante de 50M: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Variante de 100M: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Modelo generador de datos sinteticos: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper TinyStories (referencia arXiv): https://arxiv.org/abs/2305.07759
- Paper LLaMA (referencia arXiv): https://arxiv.org/abs/2302.13971
