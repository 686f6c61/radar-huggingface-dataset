# ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF

## Resumen

Qwen3.5-0.8B-weight-space-programming-i1-GGUF es un repositorio de cuantizaciones GGUF del modelo RikiyaT/Qwen3.5-0.8B-weight-space-programming, un ajuste de Qwen/Qwen3.5-0.8B orientado a "weight-space programming" y tareas de razonamiento y codigo. Lo publica el usuario ggufvault (no el autor original del modelo base) y ofrece variantes IQ4_NL, IQ4_XS e IQ3_M generadas con llama.cpp e iMatrix, pensadas para ejecucion local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo base tiene 772.845.888 parametros segun los metadatos del Hub (la model card indica 873M), una arquitectura Qwen3_5ForConditionalGeneration con plantilla ChatML "thinking-ready" y soporte declarado de vision (tags image-text-to-text y la plantilla Jinja incluye tokens de imagen y video). Su relevancia actual radica en que permite desplegar un modelo conversacional multimodal de menos de 1.000 millones de parametros en hardware de consumo, con cuantizaciones agresivas de 3 y 4 bits que reducen el peso a unos cientos de MB.

La licencia es Apache 2.0, lo que facilita uso comercial. El repositorio acumula 1.899 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, multimodal texto-imagen) |
| Parametros totales | 772.845.888 (metadatos Hub); la model card indica 873M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura es Qwen3_5ForConditionalGeneration, la clase multimodal de la familia Qwen3.5 que combina un backbone de lenguaje con proyeccion de vision, tal como refleja la plantilla Jinja embebida con tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>`. El ajuste "weight-space programming" sobre Qwen3.5-0.8B es obra de RikiyaT; no se dispone de detalles sobre el dataset de ajuste, numero de tokens ni si se empleo RLHF o DPO.

La cuantizacion la realiza ggufvault con llama.cpp usando iMatrix y un perfil "sota_protect" con proteccion de tensores de salida y embeddings en Q8_0. El corpus de calibracion es "bartowski_v6 (GGUFVault v6 Hybrid Chat + Tool + Code + CoT)", compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. La plantilla de chat es ChatML (Qwen / Thinking-Ready) con tokens de parada `<|im_end|>` y `<|im_start|>`, compatible con `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento y modo "thinking" (la plantilla se etiqueta como thinking-ready).
- Capacidad multimodal texto-imagen (y posible video, segun los tokens de la plantilla).
- Soporte de tool calling / function calling mediante bloque `<tools>` y `<tool_call>`.
- Generacion de codigo y resolucion de problemas matematicos (el corpus de calibracion incluye GSM8K y codigo Python).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Compatible con ecosistema llama.cpp: Ollama, LM Studio, Jan, Open WebUI.
- Tamano reducido (sub-1B) apto para entornos con recursos limitados.

## Casos de uso

- Asistente conversacional local en portatiles: con menos de 1.000 millones de parametros y cuantizacion IQ4, el modelo cabe en CPU o GPU de gama baja y permite chatbots privados sin conexion.
- Generacion y autocompletado de codigo en editores ligeros: el modelo fue ajustado sobre instrucciones de codigo Python y soporta tool calling, lo que permite integrarlo en asistentes de IDE que invocan funciones.
- Automatizacion de agentes con function calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite construir agentes multi-paso que llaman APIs externas.
- Razonamiento matematico basico en entornos educativos: el corpus de calibracion incluye GSM8K, adecuado para tutoria de problemas aritmeticos.
- Clasificacion y extraccion en pipelines de bajo coste: con 0,8B de parametros se puede desplegar en contenedores pequenos para tareas de etiquetado o resumen.
- Prototipado de modelos multimodales: los tokens de vision permiten experimentar con descripcion de imagenes en local antes de escalar a modelos mayores.
- Evaluacion de cuantizaciones: el repo i1-GGUF sirve para comparar IQ4_NL, IQ4_XS e IQ3_M frente a los K-quants estandar en tareas de codigo y chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 772M-873M de parametros, IQ4_NL/IQ4_XS ocupan aproximadamente 500-700 MB de pesos; IQ3_M alrededor de 400-500 MB. El repo completo pesa 1,8 GB por incluir varias cuantizaciones.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien funciona en CPU.
- Cabe en consumer GPU: si, incluso en GPUs integradas o Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; tambien transformers con el modelo base.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-weight-space-programming (ajuste) | ~0,8B | no disponible | Apache 2.0 | Hugging Face |
| Este repo (i1-GGUF) | ~0,8B | no disponible | Apache 2.0 | Hugging Face |
| ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF (K-quants) | ~0,8B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para comparar frente a alternativas de otros autores (Llama 3.2 1B, Gemma 3 1B, Phi-4-mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de menos de 1.000 millones de parametros: capacidad de razonamiento y conocimiento factual limitada en comparacion con modelos de 7B o superiores.
- Riesgo de alucinacion elevado en tareas abiertas, especialmente con cuantizaciones IQ3_M.
- La cuantizacion IQ3_M puede degradar la calidad respecto a Q4_K_M o Q8_0; conviene validar en la tarea concreta.
- No se especifican idiomas soportados; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada en la informacion disponible.
- El ajuste "weight-space programming" es de un autor tercero (RikiyaT) y no cuenta con evaluacion publica en este repo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen3.5-0.8B antes de uso comercial.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; su mantenimiento futuro no esta garantizado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-i1-GGUF
- Modelo base ajustado: https://huggingface.co/RikiyaT/Qwen3.5-0.8B-weight-space-programming
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-0.8B
- K-quants estandar: https://huggingface.co/ggufvault/Qwen3.5-0.8B-weight-space-programming-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
