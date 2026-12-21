# Jadro-ML/Nejtron-1-50M-Instruct

## Resumen

Nejtron-1-50M-Instruct es un modelo de lenguaje conversacional de 51,9 millones de parametros desarrollado por Jadro ML en diciembre de 2026. Se trata de un ajuste fino (fine-tuning) del modelo base Nejtron-1-50M-Base, que fue entrenado desde cero sobre TinyStories, un corpus de cuentos infantiles simples en ingles. El ajuste se realizo sobre aproximadamente 20.000 conversaciones sencillas en ingles, generadas en su mayoria por Qwen3.5-9B y complementadas con 332 chats escritos a mano.

El modelo emplea una arquitectura Llama estandar (`LlamaForCausalLM`) con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, RMSNorm, RoPE, SwiGLU y embeddings de entrada/salida compartidos. Su ventana de contexto es de 512 tokens para toda la conversacion (todos los turnos juntos). Es relevante como ejemplo de modelo extremadamente pequeno que puede ejecutarse en hardware muy modesto, incluso en CPU, y que ilustra tecnicas de ajuste conversacional sobre corpus sinteticos con un presupuesto de computo minimo (5,4 minutos en una AMD Radeon RX 6800).

No obstante, sus capacidades estan deliberadamente acotadas: maneja saludos, preguntas simples, consejos basicos, cuentos cortos y es capaz de admitir cuando algo le supera. No es un modelo apto para tareas complejas de razonamiento, codigo o matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 512 hidden size, 8 attention heads, 1536 feed-forward size, RMSNorm, RoPE, SwiGLU, embeddings input/output compartidos |
| Parametros totales | 51.919.360 (51,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos juntos) |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32; se mencionan archivos GGUF con chat template incluido, pero no se detallan los tipos de cuantizacion disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, `model.safetensors`, 208 MB); tambien GGUF para llama.cpp, LM Studio, Ollama |
| Tokenizer | SentencePiece BPE propio, 8.192 tokens, entrenado sobre TinyStories |
| Modelo base | Jadro-ML/Nejtron-1-50M-Base |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo Llama con 14 capas, dimension oculta de 512, 8 cabezas de atencion, tamano feed-forward de 1536, normalizacion RMSNorm, embeddings posicionales rotatorios (RoPE), activacion SwiGLU y embeddings de entrada y salida compartidos (tied embeddings). El tokenizer es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories.

El entrenamiento del ajuste fino conversacional se realizo con 19.983 chats en total (2,0 millones de tokens): 18.655 chats generados por Qwen3.5-9B (cuantizacion Q4_K_M, ejecutado localmente en llama.cpp) y 332 chats escritos a mano, cada uno usado 4 veces. Los chats generados se filtraron para eliminar duplicados, conversaciones donde Nejtron hablaba como si fuera una persona y casos con 3 o mas preguntas seguidas de Nejtron, entre otros defectos (de 21.386 se paso a 19.915). Los chats escritos a mano cubren identidad del modelo, su creador, su tamano, sus favoritos, lo que no puede hacer, respuestas educadas a peticiones rudas o daninas y preguntas trampa (el emoji de caballito de mar, las erres de "strawberry").

Se reservaron 876 chats sobre buhos, cometas, la biblioteca y cepillarse los dientes para evaluacion. La perdida se calculo unicamente sobre las respuestas de Nejtron (y su token `<|end|>`), usando los turnos del usuario solo como contexto. Se realizaron 835 pasos: 3 pasadas sobre los datos, batch de 16 x 512 tokens, con los chats completos empaquetados en cada fila. Optimizador AdamW (weight decay 0,1), learning rate 1e-4 con 30 pasos de warm-up y decaimiento coseno hasta 1e-5, gradient clipping 1,0, precision mixta fp16. El entrenamiento completo duro 5,4 minutos en una AMD Radeon RX 6800 con ROCm. La perdida de validacion final fue 1,540 sobre 387 chats no vistos (solo tokens de respuesta); fue minima (1,532) al final de la segunda pasada y subio ligeramente en la tercera, indicando cierto sobreajuste, aunque se mantuvo el modelo final por la escasa diferencia.

El formato de chat utiliza tokens especiales: `<|user|>` (id 5), `<|assistant|>` (id 6) y `<|end|>` (id 7). No hay system prompt ni token `<s>` al inicio. El chat template esta incluido en `tokenizer_config.json` y en los archivos GGUF.

## Capacidades

- Generacion de texto conversacional en ingles para peticiones cortas y simples.
- Saludos e identificacion basica ("I am Nejtron. I am a small AI made by Jadro ML.").
- Respuestas a preguntas simples de conocimiento general (por ejemplo, por que el cielo es azul).
- Consejos simples y charla informal de pocos turnos.
- Generacion de cuentos cortos (por ejemplo, sobre buhos, con contenido no visto en entrenamiento).
- Capacidad de admitir limitaciones ("I do not know how to do that. I am a very small model, so I can only do simple things.").
- Respuestas educadas a peticiones rudas o daninas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de pensamiento (thinking), vision ni audio.
- Multilingue: solo ingles.
- No maneja matematicas complejas (reconoce que no sabe y sugiere una calculadora).

## Casos de uso

- Chatbot educativo para demostraciones: el modelo puede gestionar conversaciones de varios turnos dentro de la ventana de 512 tokens, respondiendo a preguntas simples y admitiendo cuando no sabe algo, lo que lo hace adecuado para ensenar conceptos basicos de IA conversacional.
- Generacion de cuentos infantiles cortos: entrenado sobre TinyStories y con capacidad demostrada para generar historias sobre temas no vistos (buhos), puede usarse para producir relatos breves y simples en ingles.
- Prototipado de pipelines de inferencia en CPU: con 51,9M de parametros y pesos fp32 de 208 MB, sirve para validar integraciones con transformers, llama.cpp, LM Studio u Ollama en equipos sin GPU.
- Evaluacion de tecnicas de ajuste fino: su entrenamiento documentado (835 pasos, 5,4 minutos en una RX 6800) lo convierte en un caso de estudio reproducible para experimentar con LoRA, cuantizacion o chat templates.
- Filtrado y clasificacion de conversaciones simples: puede actuar como generador de respuestas plantilla para tareas de etiquetado o generacion de datos sinteticos de baja complejidad en ingles.
- Asistente de compania o entretenimiento en aplicaciones educativas: capaz de mantener charla informal y dar consejos basicos, con respuestas educadas ante peticiones inapropiadas.
- Pruebas de robustez y seguridad: los chats escritos a mano incluyen respuestas a peticiones rudas o daninas y preguntas trampa, lo que permite evaluar el comportamiento del modelo ante entradas adversas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor proporciona unicamente perdidas de validacion:

| Modelo | Parametros | Val loss base (cuentos) | Val loss instruct (chats) |
|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-1-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-1-100M-Instruct | 105,4M | 1,004 | 1,483 |

Nota del autor: las dos perdidas miden cosas distintas (cuentos frente a respuestas de chat de Nejtron), por lo que solo deben compararse dentro de la misma columna. La perdida de validacion final de Nejtron-1-50M-Instruct es 1,540 sobre 387 chats no vistos (solo tokens de respuesta).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (208 MB de pesos mas overhead de contexto y activaciones para 512 tokens). En cuantizacion de 4 bits el peso seria de aproximadamente 26 MB, aunque no se detallan los tipos de cuantizacion disponibles.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en tarjetas integradas y en CPU. El autor lo entreno en una AMD Radeon RX 6800 (ROCm) en 5,4 minutos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, y tambien en CPU.
- Opciones de despliegue: transformers (con `sentencepiece`), llama.cpp, LM Studio, Ollama, text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Val loss instruct (chats) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-1-50M-Instruct | 51,9M | 512 tokens | 1,540 | Apache 2.0 | Hugging Face (Jadro-ML) |
| Nejtron-1-25M-Instruct | 24,6M | no disponible | 1,695 | Apache 2.0 | Hugging Face (Jadro-ML) |
| Nejtron-1-100M-Instruct | 105,4M | no disponible | 1,483 | Apache 2.0 | Hugging Face (Jadro-ML) |

Los tres modelos pertenecen a la misma familia y comparten metodologia de entrenamiento; la comparativa se limita a parametros y perdida de validacion, ya que no hay benchmarks publicados. No se dispone de datos de otros modelos comparables de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse sobre TinyStories y chats sinteticos generados por Qwen3.5-9B, puede heredar sesgos de esos datos; el ingles es el unico idioma soportado.
- Riesgo de alucinacion: alto en preguntas de conocimiento general, ya que el modelo es muy pequeno y su corpus de entrenamiento es limitado; el autor lo entrena para admitir cuando no sabe, pero no hay garantia.
- Limitaciones de contexto: 512 tokens para toda la conversacion (todos los turnos juntos), lo que restringe el numero de turnos y la longitud de las respuestas.
- Limitaciones de idioma: solo ingles; no soporta castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveats para produccion: el modelo esta pensado para peticiones cortas y simples; no es apto para razonamiento complejo, matematicas, codigo, tool calling ni agentes. El sobreajuste leve en la tercera pasada (val loss 1,532 en la segunda frente a 1,540 en la tercera) sugiere que la memorizacion de los chats de entrenamiento es un riesgo. No hay system prompt ni token `<s>` al inicio; el formato de chat debe respetarse estrictamente con los IDs de tokens especiales (5, 6, 7).

## Enlaces

- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Base
- Nejtron-1-25M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Nejtron-1-100M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Qwen3.5-9B (generador de chats sinteticos): https://huggingface.co/Qwen/Qwen3.5-9B
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
