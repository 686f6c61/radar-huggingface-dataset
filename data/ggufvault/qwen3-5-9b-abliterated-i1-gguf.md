# ggufvault/Qwen3.5-9B-abliterated-i1-GGUF

## Resumen

Qwen3.5-9B-abliterated-i1-GGUF es una versión cuantizada en formato GGUF del modelo lukey03/Qwen3.5-9B-abliterated, que a su vez deriva del Qwen/Qwen3.5-9B. El modelo original pertenece a la familia Qwen3.5 de Alibaba, con arquitectura Qwen3_5ForCausalLM (qwen3_5_text), 8.953.803.264 parámetros (aproximadamente 8,95B) y una ventana de contexto máxima de 262.144 tokens. La variante "abliterated" aplica una técnica de modificación de pesos para reducir los rechazos del modelo ante peticiones sensibles, orientándolo a un uso menos restrictivo.

Esta ficha concreta la publica el usuario ggufvault bajo licencia Apache 2.0, con cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp mediante calibración iMatrix (perfil sota_protect, corpus bartowski_v6). El repositorio ocupa 12,3 GB y está pensado para despliegue local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Es relevante ahora porque permite ejecutar un modelo de ~9B con contexto de 256K en hardware de consumo, a costa de una cuantización agresiva de 4 bits y de las implicaciones de la variante abliterated.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text), transformer causal |
| Parametros totales | 8.953.803.264 (~8,95B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors via transformers |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForCausalLM, un transformer causal de 8,95B parámetros con ventana de contexto de 262.144 tokens y plantilla de chat ChatML (Qwen / Thinking-Ready), con etiquetas think y soporte de tool calling mediante bloques `<tool_call>`. La plantilla Jinja2 embebida en el GGUF incluye además marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el modelo está etiquetado únicamente como texto (`qwen3_5_text`) y en inglés.

Los datos de entrenamiento del modelo original no se detallan en la información proporcionada. La model card sí documenta el proceso de cuantización: cuantizaciones no lineales IQ* con protección de tensores de salida/embedding en Q8_0, perfil sota_protect, calibración con el corpus bartowski_v6 (mezcla de chat multi-turno, tool calling, matemáticas CoT y código), con `--chunks 40 --chunk 512` (~20.480 tokens de calibración). La variante abliterated modifica los pesos del modelo base para suprimir direcciones de rechazo; no se especifica el método exacto ni el impacto medido.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML.
- Razonamiento con modo de pensamiento (etiquetas think) según la plantilla "Thinking-Ready".
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con JSON de herramientas.
- Capacidad de razonamiento matemático y generación de código inferida por la composición del corpus de calibración (GSM8K, instrucciones de código Python), aunque no se reportan evaluaciones específicas.
- Contexto largo de hasta 262.144 tokens.
- La plantilla incluye marcadores de imagen y vídeo, pero el modelo está etiquetado como texto; no se confirma soporte multimodal real.
- Variante abliterated: menor tendencia a rechazar peticiones sensibles (comportamiento no cuantificado en la información disponible).

## Casos de uso

- Asistente conversacional local en inglés: el modelo se ejecuta en Ollama o LM Studio con cuantización IQ4_XS, ofreciendo conversaciones multi-turno con plantilla ChatML y contexto de hasta 262K tokens para mantener historiales largos.
- Agentes con tool calling: la plantilla soporta herramientas en formato JSON y respuestas `<tool_call>`, lo que permite integrarlo en flujos de automatización que invocan APIs o funciones locales.
- Análisis de documentos extensos: con 262.144 tokens de contexto puede procesar informes, contratos o bases de código completas en una sola pasada, siempre que la VRAM disponible permita la ventana completa.
- Generación de código en entornos sin conexión: al ser GGUF y ejecutarse con llama.cpp, encaja en estaciones de trabajo aisladas para autocompletado y explicación de código.
- Prototipado de investigación sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento de modelos con rechazos reducidos en tareas de red teaming o evaluación de seguridad.
- Chatbot de soporte interno con contexto largo: puede gestionar hilos de conversación extensos y consultar documentación inyectada en el contexto sin fragmentar en exceso.
- Evaluación de cuantizaciones: el repositorio sirve para comparar IQ4_NL frente a IQ4_XS y frente a los K-quants del repo hermano en tareas de calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con IQ4_XS/IQ4_NL (~4 bits) los pesos ocupan aproximadamente 5-6 GB; el KV cache crece con la longitud de contexto y puede requerir decenas de GB para ventanas cercanas a 262K tokens.
- GPU recomendadas: RTX 4090 (24 GB) para contexto medio-alto; A100 40/80 GB o H100 para ventanas muy largas o lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas de 8-12 GB con cuantización IQ4_XS y contextos moderados (por ejemplo, RTX 3060 12 GB, RTX 4070); en 8 GB con reducción de contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-abliterated-i1-GGUF (este) | 8,95B | 262.144 | apache-2.0 | GGUF, IQ4_NL/IQ4_XS | Variante abliterated, solo inglés |
| Qwen3.5-9B-abliterated-GGUF (ggufvault) | 8,95B | 262.144 | apache-2.0 | GGUF, Q8_0/Q6_K/Q5_K_M/Q4_K_M | Mismo base, cuantizaciones K-quants estándar |
| lukey03/Qwen3.5-9B-abliterated | 8,95B | 262.144 | no disponible | Pesos completos (transformers) | Modelo base de esta cuantización |
| Qwen/Qwen3.5-9B | 8,95B | 262.144 | no disponible en la información | Pesos completos | Modelo upstream sin abliterar |

## Limitaciones y advertencias

- La variante abliterated reduce los rechazos del modelo; puede producir contenido sensible o inapropiado y no se han publicado evaluaciones de seguridad sobre esta modificación.
- Solo se declara soporte de inglés (`en`); el rendimiento en castellano no está garantizado.
- La cuantización a 4 bits (IQ4_NL/IQ4_XS) introduce pérdida de calidad frente a los pesos completos o a Q8_0; no hay benchmarks que la cuantifiquen.
- Riesgo de alucinación no evaluado en la información disponible.
- Aunque la plantilla incluye marcadores de visión, el modelo está etiquetado como texto; no asumir capacidades multimodales.
- Contexto de 262K tokens: el uso práctico depende de la VRAM y del KV cache; ventanas muy largas pueden degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento de la variante abliterated recae en el desplegador.
- Repositorio con 3.442 descargas y 0 likes; sin validación comunitaria destacada en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repo de K-quants del mismo modelo: https://huggingface.co/ggufvault/Qwen3.5-9B-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp: https://github.com/ggml-org/llama.cpp
