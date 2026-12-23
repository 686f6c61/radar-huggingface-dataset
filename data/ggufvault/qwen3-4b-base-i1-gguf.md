# ggufvault/Qwen3-4B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Base-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo base Qwen3-4B-Base, publicado por el usuario ggufvault. No se trata de un modelo entrenado desde cero, sino de una conversión a formato GGUF mediante llama.cpp con cuantizaciones no lineales del tipo IQ (`IQ4_NL` e `IQ4_XS`) generadas con calibración iMatrix sobre un corpus híbrido de chat, tool calling, código y razonamiento matemático.

El modelo subyacente es Qwen3-4B-Base, un transformer causal de 4.022.468.096 parámetros (4,02B) con una ventana de contexto de 32.768 tokens y arquitectura `Qwen3ForCausalLM`. Al ser un modelo base (no instruct), está pensado como punto de partida para fine-tuning o para tareas de continuación de texto, aunque el repositorio incluye una plantilla de chat ChatML con soporte para etiquetas think y tool calling heredada del modelo original.

Su relevancia práctica radica en que permite ejecutar un modelo de 4B parámetros en hardware de consumo (GPU de 8-12 GB de VRAM o incluso CPU) con pérdidas de calidad reducidas gracias a las cuantizaciones IQ con protección de tensores de salida y embeddings en `Q8_0`. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (cuantizaciones no lineales iMatrix con proteccion de tensores Q8_0); las K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) estan en un repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible en transformers/safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Base emplea una arquitectura transformer causal decoder-only denominada `Qwen3ForCausalLM`, con 4,02B de parámetros y una ventana de contexto máxima de 32.768 tokens. La model card del repositorio cuantizado no detalla la composición del dataset de preentrenamiento del modelo original, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden a la documentación de Qwen/Qwen3-4B-Base y no están disponibles en la información proporcionada.

La innovación técnica de este repositorio concreto reside en el proceso de cuantización: se usan cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` generadas con llama.cpp y calibración iMatrix sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. El perfil de cuantización aplica protección de tensores (`sota_protect`) con tensores de salida y embeddings en `Q8_0`, lo que reduce la degradación de calidad típica de las cuantizaciones de 4 bits. La plantilla de chat ChatML (con soporte para etiquetas think y tool calling) está embebida en el GGUF como `tokenizer.chat_template` y es compatible con `--jinja`.

## Capacidades

- Generación de texto autoregresiva con ventana de contexto de 32.768 tokens.
- Razonamiento y matemáticas: el corpus de calibración incluye GSM8K, lo que sugiere soporte para problemas matemáticos de varios pasos, aunque al ser un modelo base la calidad depende del prompting.
- Generación de código: el corpus de calibración incluye instrucciones de Python, y el modelo base está entrenado para continuar código.
- Tool calling / function calling: la plantilla de chat embebida define el formato `<tool_call>` con JSON para invocar funciones, y soporta multi-step tool use mediante `<tool_response>`.
- Modo thinking: la plantilla de chat gestiona `reasoning_content` y etiquetas think, permitiendo separar el razonamiento de la respuesta final.
- Conversación multi-turno con formato ChatML (`<|im_start|>`, `<|im_end|>`).
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen3 tiene soporte multilingüe, pero no se detalla aquí).
- No se mencionan capacidades de visión, audio ni modalidades adicionales.

## Casos de uso

- Despliegue local en estación de trabajo: el modelo cuantizado a IQ4_NL o IQ4_XS ocupa aproximadamente 2,3-2,5 GB, por lo que puede ejecutarse en una GPU de consumo (RTX 3060 12 GB, RTX 4070, etc.) o incluso en CPU con llama.cpp, ideal para prototipado sin conexión.
- Fine-tuning y adaptación: al ser un modelo base, sirve como punto de partida para LoRA o fine-tuning completo en tareas específicas (clasificación, extracción de entidades, generación de código) antes de cuantizar de nuevo.
- Asistente de código en IDE: integrado vía Ollama o LM Studio con la plantilla ChatML y soporte de tool calling, puede completar código, explicar fragmentos y llamar a funciones definidas por el usuario.
- Automatización de agentes multi-paso: la plantilla de chat con `<tool_call>` y `<tool_response>` permite construir agentes que encadenan llamadas a herramientas (búsqueda, cálculo, APIs) en un bucle de razonamiento.
- Generación de documentación técnica: con 32K de contexto puede procesar archivos de código o documentación extensos y generar resúmenes o comentarios.
- Chatbot de atención al cliente en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite desplegar conversaciones multi-turno sin enviar datos a servicios externos.
- Evaluación comparativa de cuantizaciones: el repositorio permite comparar IQ4_NL frente a IQ4_XS y frente a las K-quants estándar del repositorio hermano para medir el impacto en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3-2,5 GB para IQ4_XS y 2,5-2,8 GB para IQ4_NL, más overhead de contexto KV (para 32K tokens el KV cache puede añadir varios GB según la implementación).
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100 (estas últimas sobredimensionadas para 4B).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y similares; también en GPUs de 4-6 GB con contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio incluye plantilla Jinja compatible con `--jinja`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Base-i1-GGUF | 4,02B | 32.768 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización iMatrix con protección Q8_0 |
| ggufvault/Qwen3-4B-Base-GGUF | 4,02B | 32.768 | apache-2.0 | GGUF (K-quants estándar) | Mismo modelo base, cuantizaciones Q8_0/Q6_K/Q5_K_M/Q4_K_M |
| Qwen/Qwen3-4B-Base | 4,02B | 32.768 | apache-2.0 | safetensors | Modelo original sin cuantizar |
| Otros modelos 4B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

## Limitaciones y advertencias

- Es un modelo base, no instruct: sin prompting adecuado o fine-tuning, las respuestas pueden ser incoherentes o poco alineadas con instrucciones.
- Riesgo de alucinación inherente a modelos de 4B parámetros; no se han publicado evaluaciones de fidelidad.
- La cuantización a 4 bits introduce pérdida de calidad respecto al modelo original en safetensors; el impacto exacto no está cuantificado en la información disponible.
- Idiomas soportados no documentados en este repositorio; el modelo base Qwen3 tiene cobertura multilingüe pero no se garantiza en la versión cuantizada.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el usuario debe verificar el cumplimiento de la licencia del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del proceso de cuantización.
- La ventana de contexto de 32K tokens puede consumir VRAM adicional significativa por el KV cache en GPUs de gama baja.
- No se proporcionan datos de latencia ni throughput, por lo que el rendimiento real debe medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Repositorio de K-quants estándar: https://huggingface.co/ggufvault/Qwen3-4B-Base-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
