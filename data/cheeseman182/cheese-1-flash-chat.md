# cheeseman182/cheese-1-flash-chat

## Resumen

cheese-1-flash-chat es un modelo de lenguaje de 99,1 millones de parametros desarrollado por cheeseman182, consistente en un ajuste fino (finetune) del modelo base cheese-1-flash para convertirlo en un asistente conversacional. Se trata de un proyecto de investigacion "from-scratch" entrenado sobre el dataset TinyStories (roneneldan/TinyStories), orientado a generar historias cortas y mantener conversaciones simples en ingles.

El modelo emplea una arquitectura tipo Qwen3 (transformer decoder-only con 16 capas, dimension 768, atencion GQA con 12 cabezas de query y 4 de key/value, SwiGLU, RMSNorm, QK-norm y RoPE) con embeddings atados y un tokenizador BPE byte-level de 4096 tokens. Su longitud de contexto es de 512 tokens, lo que lo limita a conversaciones muy breves.

Es relevante como ejemplo educativo de entrenamiento completo desde cero en JAX y de ajuste fino conversacional sobre datos sinteticos, pero no esta pensado para uso en produccion: el propio autor advierte de sobreajuste y de que el modelo rechaza responder a preguntas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3 (16 capas, d_model 768, 12 cabezas query / 4 KV con GQA, SwiGLU 1920, RMSNorm, QK-norm, RoPE) |
| Parametros totales | 99.117.824 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (clase `Qwen3ForCausalLM`, requiere `transformers>=4.51`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con embeddings atados (tied embeddings) y una disposicion de capas que replica el diseno de Qwen3: 16 capas, dimension de modelo 768, 12 cabezas de atencion con 4 cabezas de key/value (GQA), capa feed-forward SwiGLU de dimension intermedia 1920, normalizacion RMSNorm, QK-norm y embeddings rotatorios (RoPE). El tokenizador es un BPE byte-level de 4096 tokens con `<|endoftext|>` como id 0.

El ajuste fino conversacional se realizo sobre el modelo base cheese-1-flash (entrenado desde cero en JAX con TinyStories) usando 24.000 pares de conversacion: peticiones de historia derivadas de las propias historias de TinyStories mas 264 lineas de persona escritas a mano. Se entrenaron 3 epocas con la perdida calculada unicamente sobre la respuesta (reply only). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles, orientada a historias cortas y conversacion simple.
- Generacion de historias infantiles breves a partir de una peticion en lenguaje natural.
- Conversacion multi-turno muy limitada (ventana de 512 tokens).
- Persona conversacional definida: se presenta como "Cheese" y ofrece contar historias.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento (thinking).
- Multilingue: solo ingles.

## Casos de uso

- Generacion de cuentos infantiles cortos: el modelo puede producir historias de pocas frases a partir de una peticion como "tell me a story about a dog named Max", aprovechando su entrenamiento sobre TinyStories.
- Prototipado educativo de pipelines de chat: sirve para demostrar el formato de prompt `User: ...\nCheese: ` y la generacion con `transformers` en un entorno de bajo coste (99M de parametros).
- Investigacion sobre sobreajuste y ajuste fino con perdida solo en la respuesta: el modelo documenta explicitamente su curva de validacion (0,865 tras la epoca 1 y 0,978 tras la epoca 3), lo que lo hace util como caso de estudio.
- Pruebas de inferencia en CPU o GPU de gama baja: su tamano reducido permite ejecutar experimentos rapidos sin hardware dedicado.
- Generacion de texto sintetico para aumentar datasets de historias simples: puede producir variaciones de cuentos con vocabulario muy limitado.
- Evaluacion de tokenizadores BPE pequenos (4096 tokens) en tareas de generacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la perdida de validacion del ajuste fino: 0,865 tras la epoca 1 (mejor valor) y 0,978 tras la epoca 3.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4 GB para los pesos (99,1M de parametros), mas el coste de activaciones y cache KV, que con 512 tokens de contexto es minimo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna de gama baja o integrada (por ejemplo, GTX 1650, RTX 3050, RTX 4090 sobradamente).
- Opciones de despliegue: `transformers` (libreria indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se menciona soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| cheese-1-flash-chat | 99,1M | 512 | Ingles | Apache-2.0 | Finetune conversacional de cheese-1-flash sobre TinyStories |
| cheese-1-flash | 99,1M (no confirmado en la informacion) | no disponible | no disponible | no disponible | Modelo base del que deriva; entrenado desde cero en JAX |
| Modelos TinyStories tipicos | ~1M-100M | variable | Ingles | variable | Familia de modelos de investigacion para generar historias simples; no disponible comparativa concreta |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sobreajuste documentado: la perdida de validacion empeora de 0,865 (epoca 1) a 0,978 (epoca 3); las respuestas de persona salen palabra por palabra.
- Rechaza responder a hechos: ante preguntas factuales como la capital de Francia responde "I'm not sure, I only know simple stories", lo que lo hace inadecuado como chatbot general.
- Ventana de contexto muy corta (512 tokens), insuficiente para conversaciones largas o documentos.
- Solo ingles; no hay soporte multilingue.
- Riesgo de alucinacion alto en cualquier tarea fuera de la generacion de historias simples.
- El propio autor advierte: "it's 99M params. don't trust it with anything".
- Licencia Apache-2.0: permite uso comercial, pero el modelo no es apto para produccion por su calidad y limitaciones tecnicas.
- No hay informacion sobre sesgos especificos, aunque el entrenamiento con TinyStories implica un vocabulario y dominio muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cheeseman182/cheese-1-flash-chat
- Modelo base: https://huggingface.co/cheeseman182/cheese-1-flash
- Notas completas (FINDINGS): https://huggingface.co/cheeseman182/cheese-1-flash/blob/main/FINDINGS.md
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
