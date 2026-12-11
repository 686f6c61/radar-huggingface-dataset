# Jadro-ML/Nejtron-100M-Instruct

## Resumen

Nejtron-100M-Instruct es un modelo de lenguaje conversacional de muy pequeno tamano (105,4 millones de parametros) desarrollado por Jadro ML en diciembre de 2026. Se trata de un ajuste fino supervisado de Nejtron-100M-Base, un modelo entrenado desde cero sobre relatos infantiles simples del corpus TinyStories, y posteriormente afinado sobre aproximadamente 20.000 conversaciones breves en ingles. Su proposito no es competir con modelos de gran escala, sino servir como modelo de referencia, experimentacion y despliegue en entornos con recursos minimos.

La arquitectura es un transformer tipo Llama (`LlamaForCausalLM`) con 14 capas, dimension oculta de 768, 12 cabezas de atencion, tamano feed-forward de 2048, normalizacion RMSNorm, embeddings rotatorios (RoPE), activacion SwiGLU y embeddings de entrada y salida compartidos. Emplea un tokenizador SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories y una ventana de contexto de solo 512 tokens.

Su relevancia actual reside en su naturaleza reproducible y ligera: entrena en 8,6 minutos sobre una unica GPU de consumo (AMD Radeon RX 6800) y se distribuye bajo licencia Apache 2.0. Es util para investigar el comportamiento de modelos pequenos en tareas conversacionales, para pruebas de pipelines de inferencia y como ejemplo didactico de ajuste fino con datos generados sinteticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (`LlamaForCausalLM`): 14 capas, 768 de dimension oculta, 12 cabezas de atencion, 2048 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings atados |
| Parametros totales | 105.404.160 (105,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos juntos) |
| Tipos de cuantizacion | No especificados en la model card; se distribuyen pesos fp32 y existen ficheros GGUF (con plantilla de chat incluida) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 422 MB) y GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 14 capas, dimension oculta de 768 y 12 cabezas de atencion (64 dimensiones por cabeza), feed-forward de 2048 y embeddings de entrada y salida atados. Usa RMSNorm, RoPE y SwiGLU. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories. La ventana de contexto es de 512 tokens e incluye la totalidad de la conversacion.

El ajuste fino se realizo sobre 19.983 conversaciones (2,0 millones de tokens): 18.655 generadas por Qwen3.5-9B ejecutado localmente en llama.cpp con cuantizacion Q4_K_M y 332 escritas a mano. Cada conversacion se uso cuatro veces. Las generadas se filtraron (de 21.386 a 19.915) eliminando duplicados, respuestas donde Nejtron hablaba como una persona y turnos con tres o mas preguntas seguidas. Las conversaciones escritas a mano cubren identidad, autor, tamano, favoritos, limitaciones, respuestas educadas a peticiones groseras o daninas y preguntas trampa (el emoji de la morsa, las erres de "strawberry"). Se reservaron 876 conversaciones sobre buhos, cometas, la biblioteca y cepillarse los dientes como conjunto de prueba. La perdida se calcula unicamente sobre las respuestas del asistente y sus tokens de fin, no sobre los turnos del usuario.

El entrenamiento consistio en 835 pasos (tres pasadas sobre los datos, lote de 16 x 512 tokens, conversaciones empaquetadas por fila) con AdamW (weight decay 0,1), tasa de aprendizaje 1e-4 con 30 pasos de calentamiento y decaimiento coseno hasta 1e-5, recorte de gradiente 1,0 y precision mixta fp16. Se ejecuto en una unica AMD Radeon RX 6800 con ROCm en 8,6 minutos. La perdida de validacion final fue 1,483 sobre 387 conversaciones no vistas; el minimo (1,434) se alcanzo al final de la segunda pasada y repunto en la tercera por memorizacion, aunque el autor conservo el modelo final por calidad percibida en pruebas.

## Capacidades

- Generacion de texto conversacional breve en ingles: saludos, presentacion de identidad, preguntas simples y consejos sencillos.
- Narracion de cuentos cortos, heredada del entrenamiento base sobre TinyStories.
- Reconocimiento explicito de limitaciones: declara cuando una tarea (por ejemplo, multiplicaciones grandes) excede su capacidad y sugiere alternativas.
- Respuestas educadas ante peticiones groseras o daninas, gracias a las conversaciones escritas a mano.
- Formato de chat estructurado mediante tokens especiales: `<|user|>` (id 5), `<|assistant|>` (id 6) y `<|end|>` (id 7), con parada automatica al generar `<|end|>`.
- Sin prompt de sistema y sin token `<s>` inicial; la plantilla de chat esta incluida en `tokenizer_config.json` y en los ficheros GGUF.
- Capacidades multilingues: unicamente ingles.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentacion didactica con modelos de lenguaje: sirve para estudiar el ciclo completo de entrenamiento y ajuste fino de un transformer desde cero, dado su tamano reducido y su entrenamiento en menos de nueve minutos en una GPU de consumo.
- Pruebas de pipelines de inferencia: al ser compatible con `transformers` y text-generation-inference, permite validar integraciones, plantillas de chat y servidores de inferencia sin coste de GPU significativo.
- Despliegue en entornos con recursos minimos: cabe en CPU y en GPUs de gama baja, por lo que puede ejecutarse en dispositivos embebidos o portatiles para demostraciones de chatbot.
- Generacion de cuentos cortos infantiles: el modelo base se entreno sobre TinyStories y conserva la capacidad de producir narraciones simples y coherentes en ingles.
- Evaluacion de tecnicas de filtrado de datos sinteticos: el proceso de generacion con Qwen3.5-9B y los filtros aplicados (duplicados, roles incorrectos, preguntas encadenadas) constituyen un caso documentado de depuracion de datasets generados.
- Referencia para comparativas de escalado: la familia Nejtron (25M, 50M y 100M) permite analizar como evoluciona la perdida de validacion con el tamano manteniendo el mismo pipeline.
- Base para ajuste fino adicional: al estar bajo Apache 2.0 y con pesos safetensors, puede reentrenarse sobre dominios concretos con recursos modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta perdidas de validacion comparativas dentro de la familia Nejtron:

| Modelo | Parametros | Perdida de validacion base (relatos) | Perdida de validacion instruct (chats) |
|---|---|---|---|
| Nejtron-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-100M-Instruct | 105,4M | 1,004 | 1,483 |

El autor advierte que ambas perdidas miden cosas distintas (relatos frente a respuestas de chat) y solo deben compararse dentro de la misma columna.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan 422 MB; en fp16 aproximadamente 211 MB y en cuantizacion de 8 bits alrededor de 105 MB, sin contar el coste del contexto (512 tokens, despreciable).
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de memoria libre es suficiente; el modelo se entreno en una AMD Radeon RX 6800 (16 GB) pero no la necesita para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` con `sentencepiece`, llama.cpp (existen ficheros GGUF), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y potencialmente Ollama a partir de los GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera una latencia de milisegundos por token en GPU moderna, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nejtron-100M-Instruct | 105,4M | 512 | Apache 2.0 | Chat simple en ingles, base TinyStories | Hugging Face |
| Nejtron-50M-Instruct | 51,9M | 512 (no confirmado) | Apache 2.0 | Misma familia, menor tamano | Hugging Face |
| Nejtron-25M-Instruct | 24,6M | 512 (no confirmado) | Apache 2.0 | Misma familia, menor tamano | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada. Las alternativas mas directas documentadas son los propios modelos de la familia Nejtron, que comparten arquitectura, tokenizador y pipeline de entrenamiento.

## Limitaciones y advertencias

- Capacidad muy limitada: solo maneja peticiones cortas y simples; el autor indica explicitamente que no procesa instrucciones largas o complicadas.
- Contexto de solo 512 tokens para la conversacion completa, lo que restringe el numero de turnos y la longitud de las respuestas.
- Solo ingles; no soporta castellano ni otros idiomas.
- Riesgo elevado de alucinacion y de respuestas incorrectas en tareas de razonamiento, matematicas o conocimiento factual, dado su entrenamiento sobre relatos infantiles y conversaciones sinteticas.
- Memorizacion parcial de los datos de entrenamiento: la perdida de validacion repunto en la tercera pasada, lo que sugiere cierto sobreajuste.
- Sesgos potenciales derivados de los datos generados por Qwen3.5-9B y de las conversaciones escritas a mano; no se documenta una evaluacion de sesgos.
- Sin soporte de prompt de sistema, tool calling ni capacidades de agente, lo que limita su uso en aplicaciones complejas.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo no ofrece garantias de calidad para produccion.
- El modelo fue creado en diciembre de 2026 y cuenta con cero descargas y cero likes en el momento de la consulta; no hay validacion independiente de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-100M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-100M-Base
- Nejtron-25M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-25M-Instruct
- Nejtron-50M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-50M-Instruct
- Qwen3.5-9B (generador de las conversaciones sinteticas): https://huggingface.co/Qwen/Qwen3.5-9B
- Paper de TinyStories (arXiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper de LLaMA (arXiv:2302.13971): https://arxiv.org/abs/2302.13971
