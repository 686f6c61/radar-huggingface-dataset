# ggufvault/Qwen3.5-4B-Base-i1-GGUF

## Resumen
Qwen3.5-4B-Base-i1-GGUF es una cuantización en formato GGUF del modelo base Qwen/Qwen3.5-4B-Base, publicada por el usuario ggufvault. Se distribuye una única variante `IQ4_XS` generada con llama.cpp y calibrada con un corpus híbrido (chat, tool calling, código y chain-of-thought), pensada para ejecución local en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

El modelo subyacente tiene 4,66B parámetros (metadatos del Hub: 4.326.350.848 pesos) y arquitectura `Qwen3_5ForConditionalGeneration`, que según la plantilla Jinja embebida admite entradas de texto, imagen y vídeo. La licencia es Apache 2.0 y el repo ocupa 2,8 GB.

Es relevante porque ofrece una vía práctica de desplegar un modelo Qwen 3.5 de ~4B en hardware de consumo con cuantización no lineal `IQ*` y protección `Q8_0` en tensores de salida y embeddings, manteniendo la plantilla ChatML con soporte de tool calling y "thinking-ready".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, familia Qwen 3.5) |
| Parametros totales | 4,66B (metadatos Hub: 4.326.350.848) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (iMatrix); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento
El modelo es una cuantización del base Qwen/Qwen3.5-4B-Base, no un entrenamiento propio. La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, coherente con un transformer multimodal (texto, imagen y vídeo, según los tokens `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>` y `<|vision_end|>` presentes en la plantilla Jinja). No se indican detalles sobre número de capas, dimensión de atención, tipo de atención (lineal, GQA, etc.) ni innovaciones técnicas del modelo original.

La cuantización se ha realizado con llama.cpp mediante el método `IQ4_XS` con iMatrix, con protección `Q8_0` en tensores de salida y embeddings y un perfil de tensor `kaggle_27b_q8`. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, es decir, una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matemático y código. No se dispone de información sobre el entrenamiento original del modelo base (tokens, RLHF/DPO, dataset).

## Capacidades
- Generación de texto conversacional con plantilla ChatML (Qwen / Thinking-Ready).
- Soporte de tool calling / function calling mediante el formato `<tool_call>` con parámetros XML embebidos.
- Capacidad multimodal declarada en la plantilla: imágenes y vídeos (tokens de visión), aunque el pipeline del repo es `text-generation`.
- Conversaciones multi-turno con system prompt y mensajes estructurados.
- Modo "thinking-ready" en la plantilla, sin detalle sobre etiquetas específicas.
- Razonamiento matemático y generación de código, inferidos del corpus de calibración (GSM8K, instrucciones de Python) pero sin benchmarks que lo confirmen.
- Compatible con endpoints y con `--jinja` en llama.cpp.

## Casos de uso
- Asistente local en escritorio: ejecutar el GGUF con Ollama o LM Studio para un chatbot personal con plantilla ChatML y system prompt, aprovechando el tamaño de 2,8 GB para caber en GPU de consumo.
- Automatización de agentes con tool calling: integrar el modelo en un orquestador que envíe herramientas en formato `<tools>` y consuma respuestas `<tool_call>`, por ejemplo para consultar APIs internas o bases de datos.
- Generación de código asistida en IDE: usar el modelo como backend local de autocompletado o chat de código, aprovechando la calibración con instrucciones de Python y su bajo coste de despliegue.
- Procesamiento de documentos con imágenes: emplear la capacidad multimodal declarada en la plantilla para tareas de image-text-to-text (descripción, extracción de campos), aunque requiere un runtime que soporte visión en GGUF.
- Educación y resolución de problemas matemáticos: servir como tutor local para problemas tipo GSM8K, con la ventaja de no depender de la nube.
- Prototipado de pipelines de CI/CD: usar el modelo en tests de integración de agentes o evaluaciones de prompts antes de escalar a modelos mayores, gracias a su licencia Apache 2.0 y formato GGUF portable.
- Despliegue en entornos sin GPU dedicada: ejecutar en CPU con llama.cpp para demos, pruebas o entornos air-gapped.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repo ocupa 2,8 GB en disco; con `IQ4_XS` y overhead de contexto, se estima un uso de VRAM en torno a 3-4 GB para contextos moderados (estimación, no dato del autor).
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM para la variante `IQ4_XS`; RTX 3060/4060 o superiores son suficientes. Para contextos largos o mayor throughput, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en tarjetas de 4 GB o más (GTX 1650 4GB, RTX 3050 6GB, RTX 4060, etc.), siempre que el runtime soporte la arquitectura Qwen 3.5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo también declara compatibilidad con `transformers` y `endpoints_compatible`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-4B-Base-i1-GGUF | 4,66B | no disponible | apache-2.0 | GGUF (IQ4_XS) | Cuantización iMatrix con Q8_0 en salida/embeddings |
| ggufvault/Qwen3.5-4B-Base-GGUF | 4,66B | no disponible | apache-2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo autor |
| Qwen/Qwen3.5-4B-Base | 4,66B | no disponible | apache-2.0 | safetensors (presumible) | Modelo base original sin cuantizar |
| Otros GGUF de ~4B (p. ej. Llama 3.2 3B, Phi-3.5-mini) | ~3-4B | variable | variable | GGUF | Alternativas de tamaño similar; sin datos comparativos en esta ficha |

## Limitaciones y advertencias
- Es una cuantización, no un modelo afinado: hereda los sesgos y limitaciones del base Qwen3.5-4B-Base, que no se detallan en la información disponible.
- Riesgo de alucinación propio de modelos de ~4B; no hay benchmarks que cuantifiquen su fiabilidad.
- La cuantización `IQ4_XS` introduce pérdida de precisión frente al modelo original; para tareas sensibles conviene usar K-quants mayores (`Q5_K_M`, `Q6_K`, `Q8_0`) del repo hermano.
- Idiomas soportados no disponibles; no se garantiza calidad multilingüe más allá de lo que ofrezca el base.
- Longitud de contexto no disponible; el rendimiento con contextos largos no está verificado.
- La capacidad multimodal (imagen/vídeo) está en la plantilla, pero el pipeline declarado es `text-generation` y no se confirma soporte de visión en el runtime GGUF.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base Qwen3.5-4B-Base por si hubiera condiciones adicionales.
- El repo tiene 0 likes y ~1082 descargas; es una cuantización de terceros, no oficial de Qwen.

## Enlaces
- Repo Hugging Face: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repo hermano con K-quants: https://huggingface.co/ggufvault/Qwen3.5-4B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración (referencia): teknium/OpenHermes-2.5, openai/gsm8k, iamtarun/python_code_instructions_18k_alpaca (en Hugging Face)
