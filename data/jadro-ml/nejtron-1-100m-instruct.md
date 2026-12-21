# Jadro-ML/Nejtron-1-100M-Instruct

## Resumen
Nejtron-1-100M-Instruct es un modelo de lenguaje conversacional de 105,4 millones de parámetros desarrollado por Jadro ML. Se trata de un ajuste fino (fine-tuning) de Nejtron-1-100M-Base, un modelo entrenado desde cero sobre TinyStories (historias infantiles en inglés), que ha sido posteriormente entrenado para mantener conversaciones sencillas en inglés. El modelo sigue una arquitectura tipo Llama (`LlamaForCausalLM`) con 14 capas, tamaño oculto de 768, 12 cabezas de atención y embeddings de entrada/salida compartidos.

Su relevancia radica en ser un ejemplo de modelo extremadamente pequeño, entrenado íntegramente en una única GPU de consumo (AMD Radeon RX 6800 con ROCm) en menos de 9 minutos, lo que lo convierte en un caso de estudio útil para investigar el comportamiento de modelos de lenguaje a muy baja escala, el ajuste fino conversacional y las limitaciones de los modelos pequeños. No está pensado para tareas complejas, sino para respuestas cortas y sencillas, con una ventana de contexto de tan solo 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`): 14 capas, 768 hidden size, 12 cabezas de atencion, 2048 feed-forward, RMSNorm, RoPE, SwiGLU, embeddings de entrada/salida compartidos |
| Parametros totales | 105.404.160 (105,4M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (conversacion completa, todos los turnos juntos) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; se publican pesos fp32 y ficheros GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32, 422 MB) y GGUF |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer decoder-only tipo Llama con normalizacion RMSNorm, codificacion posicional rotatoria (RoPE), activacion SwiGLU y embeddings de entrada y salida compartidos. El tokenizador es un SentencePiece BPE propio de 8.192 tokens entrenado sobre TinyStories. El modelo base se entrenó desde cero sobre historias infantiles simples en ingles, y el ajuste fino instruct se realizo sobre 19.983 conversaciones (18.655 generadas por Qwen3.5-9B en cuantizacion Q4_K_M y 332 escritas a mano), que suman unos 2,0 millones de tokens.

El entrenamiento se ejecuto en 835 pasos (3 pasadas sobre los datos, batch de 16 x 512 tokens), con optimizador AdamW (weight decay 0.1), learning rate de 1e-4 con 30 pasos de warm-up y decaimiento coseno hasta 1e-5, gradient clipping de 1.0 y precision mixta fp16. Todo el proceso de ajuste fino se completo en 8,6 minutos sobre una unica AMD Radeon RX 6800 con ROCm. La perdida se calcula unicamente sobre las respuestas del asistente (y su token `<|end|>`), usando los turnos del usuario solo como contexto. El formato de chat utiliza tokens especiales propios: `<|user|>` (id 5), `<|assistant|>` (id 6) y `<|end|>` (id 7), sin system prompt ni token `<s>` inicial.

## Capacidades
- Generacion de texto conversacional en ingles para peticiones cortas y simples.
- Saludos, preguntas basicas, consejos sencillos y cuentos breves.
- Reconocimiento explicito de sus propias limitaciones (por ejemplo, declara no poder hacer multiplicaciones grandes).
- Respuestas educadas a peticiones groseras o daninas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de capacidades de vision o audio.
- Multilingue: no; unicamente ingles.
- Contexto muy limitado (512 tokens totales de conversacion).

## Casos de uso
- Docencia e investigacion sobre modelos de lenguaje a muy baja escala: permite estudiar fenomenos como sobreajuste, memorizacion y calidad de respuestas en modelos de ~100M de parametros con un coste de entrenamiento minimo.
- Prototipado rapido de pipelines de chat: sirve para validar integraciones con `transformers`, `text-generation-inference` o endpoints compatibles antes de migrar a modelos mayores, gracias a su formato de chat documentado y a su tamano reducido.
- Demostraciones educativas de ajuste fino (SFT): el modelo documenta de forma transparente el dataset, hiperparametros y curva de perdida, lo que lo hace util como ejemplo reproducible de fine-tuning conversacional.
- Generacion de microcuentos infantiles en ingles: el modelo ha sido entrenado sobre TinyStories y puede producir historias cortas coherentes sobre temas sencillos, aunque limitadas a 512 tokens.
- Asistente conversacional embebido en dispositivos con recursos muy limitados: al ocupar unos 422 MB en fp32 (y menos en GGUF cuantizado), puede ejecutarse en CPUs o GPUs de gama baja para tareas de chat trivial.
- Evaluacion de tecnicas de cuantizacion: al publicarse en GGUF, es un banco de pruebas para medir el impacto de la cuantizacion en modelos pequenos.

## Benchmarks y rendimiento
Los unicos datos de rendimiento publicados son las perdidas de validacion del autor:

| Modelo | Parametros | Val loss base (historias) | Val loss instruct (chats) |
|---|---|---|---|
| Nejtron-1-25M-Instruct | 24,6M | 1,192 | 1,695 |
| Nejtron-1-50M-Instruct | 51,9M | 1,068 | 1,540 |
| Nejtron-1-100M-Instruct | 105,4M | 1,004 | 1,483 |

La perdida de validacion final del modelo instruct es 1,483 sobre 387 chats no vistos (solo tokens de respuesta). El autor senala que la perdida fue minima (1,434) al final de la segunda pasada y subio a 1,48 en la tercera, indicando cierto sobreajuste. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 0,5 GB en fp32 (422 MB de pesos) mas overhead de activaciones; en GGUF cuantizado puede bajar a menos de 200 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor lo entreno en una AMD Radeon RX 6800 con ROCm.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: `transformers` con SentencePiece, llama.cpp (ficheros GGUF publicados), Ollama (via GGUF), text-generation-inference y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nejtron-1-100M-Instruct | 105,4M | 512 | Apache 2.0 | Ajuste fino conversacional sobre TinyStories; solo ingles |
| Nejtron-1-50M-Instruct | 51,9M | 512 | Apache 2.0 | Version menor de la misma familia; val loss instruct 1,540 |
| Nejtron-1-25M-Instruct | 24,6M | 512 | Apache 2.0 | Version minima de la familia; val loss instruct 1,695 |
| Modelos comparables de otros autores | No disponible | No disponible | No disponible | No se dispone de datos de alternativas externas en la informacion proporcionada |

## Limitaciones y advertencias
- Modelo extremadamente pequeno: solo maneja peticiones cortas y sencillas; falla en matematicas, razonamiento complejo o instrucciones largas.
- Ventana de contexto de 512 tokens para toda la conversacion, lo que limita el multi-turno.
- Entrenado unicamente en ingles; no soporta castellano ni otros idiomas.
- Riesgo de alucinacion alto en temas fuera de su dominio (cuentos infantiles y chats simples).
- Dataset de ajuste fino generado por un modelo mayor (Qwen3.5-9B), por lo que puede heredar sesgos o patrones de este.
- Sobreajuste detectado: la perdida de validacion empeoro en la tercera pasada de entrenamiento.
- Sin system prompt ni soporte de herramientas; el formato de chat depende de tokens especiales propios (ids 5, 6, 7).
- Licencia Apache 2.0: permite uso comercial, pero el modelo no es adecuado para produccion real por su calidad limitada.
- No se han publicado evaluaciones de sesgo ni de seguridad.

## Enlaces
- Hugging Face: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Instruct
- Modelo base: https://huggingface.co/Jadro-ML/Nejtron-1-100M-Base
- Nejtron-1-50M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-50M-Instruct
- Nejtron-1-25M-Instruct: https://huggingface.co/Jadro-ML/Nejtron-1-25M-Instruct
- Qwen3.5-9B (generador del dataset): https://huggingface.co/Qwen/Qwen3.5-9B
- Paper TinyStories (arxiv:2305.07759): https://arxiv.org/abs/2305.07759
- Paper LLaMA (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
