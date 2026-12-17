# ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo Mistral-7B-Instruct-v0.2, publicado por el usuario ggufvault. Se trata de una reedición cuantizada del modelo instructivo de 7.240 millones de parámetros de Mistral AI, orientada a despliegue local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI. La cuantización emplea el método i1-GGUF con calibración iMatrix y perfil de protección de tensores (`sota_protect`), ofreciendo variantes no lineales IQ4_NL e IQ4_XS con tensores de salida y embeddings protegidos en Q8_0.

El modelo base es un transformer decoder-only (`MistralForCausalLM`) con ventana de contexto de 32.768 tokens, licencia Apache 2.0 y plantilla de chat Mistral con soporte de tool calling. Esta ficha resulta relevante porque permite ejecutar un modelo instructivo de 7B con contexto de 32K en hardware de consumo, manteniendo una calidad de cuantización superior a los K-quants estándar gracias a la calibración multi-dominio (chat, herramientas, código y razonamiento).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 7.241.732.096 (7,24 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (i1-GGUF con iMatrix); K-quants estandar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en repositorio separado |
| Idiomas soportados | no disponibles (metadatos del Hub sin declarar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 8,3 GB); el modelo base original en PyTorch/safetensors |

## Arquitectura y entrenamiento

El modelo base, mistralai/Mistral-7B-Instruct-v0.2, es un transformer decoder-only de 7,24B parámetros con atención de ventana deslizante y contexto máximo de 32.768 tokens. La versión instructiva se obtuvo mediante fine-tuning supervisado y ajuste con preferencias sobre el modelo preentrenado de Mistral AI (los detalles exactos de tokens de entrenamiento y composición del dataset del base no están disponibles en la información proporcionada).

Esta reedición de ggufvault aplica cuantización i1-GGUF con iMatrix y un perfil de protección de tensores denominado `sota_protect`, que mantiene en Q8_0 los tensores de salida y de embeddings para reducir la degradación en las cuantizaciones de 4 bits. La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con los parámetros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibración). La plantilla de chat Mistral se copia del modelo base y está embebida en el tokenizer del GGUF, lista para `--jinja`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Mistral (`[INST]` / `[/INST]`).
- Razonamiento y matemáticas (el corpus de calibración incluye GSM8K, aunque el modelo base no dispone de modo thinking nativo).
- Generación de código (corpus de calibración con `python_code_instructions_18k_alpaca`).
- Soporte de tool calling / function calling mediante el formato `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` documentado en la model card.
- Capacidades de agente y razonamiento multi-paso por encadenamiento de llamadas a herramientas.
- Capacidades multilingües: no disponibles en los metadatos; el modelo base de Mistral soporta inglés y otros idiomas europeos, pero no hay declaración explícita en este repositorio.
- Sin capacidades de visión, audio ni modo thinking.

## Casos de uso

- Asistente conversacional local: desplegado en Ollama o LM Studio, el modelo gestiona conversaciones multi-turno con 32K tokens de contexto, adecuado para usuarios que necesitan privacidad sin depender de APIs externas.
- Atención al cliente automatizada: con la plantilla de chat y el soporte de tool calling, puede integrarse en flujos de soporte que consultan bases de conocimiento o sistemas de tickets mediante function calling.
- Generación de código asistida: el modelo puede completar y explicar código en entornos de desarrollo integrados que consuman GGUF vía llama.cpp, aprovechando la calibración con instrucciones de Python.
- Agentes con herramientas: la sintaxis `[AVAILABLE_TOOLS]` / `[TOOL_CALLS]` permite construir agentes que invocan APIs y encadenan pasos de razonamiento.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite resumir, extraer información o responder preguntas sobre contratos, informes o artículos extensos.
- Prototipado y evaluación de pipelines de IA: al ser un modelo de 7B con licencia Apache 2.0, es útil para validar arquitecturas RAG o agentes antes de escalar a modelos mayores.
- Educación y experimentación: ejecutable en GPU de consumo, sirve para aprender a desplegar modelos cuantizados con llama.cpp y comparar cuantizaciones IQ frente a K-quants.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibración, pero no incluye tablas numéricas de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: las variantes IQ4_NL e IQ4_XS de un modelo de 7,24B ocupan aproximadamente 4,0-4,5 GB de pesos; con overhead de contexto de 32K tokens, se recomienda entre 6 y 8 GB de VRAM para uso cómodo.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100. Cualquier GPU con 8 GB o más puede ejecutar las cuantizaciones de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores; en GPUs de 6-8 GB funciona con contexto reducido o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también compatible con endpoints Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24 B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Hugging Face (559 descargas) |
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24 B | 32.768 | Apache 2.0 | GGUF (K-quants estandar) | Hugging Face |
| mistralai/Mistral-7B-Instruct-v0.2 | 7,24 B | 32.768 | Apache 2.0 | PyTorch/safetensors | Hugging Face (modelo base oficial) |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32.768 | Apache 2.0 | PyTorch/safetensors, GGUF de terceros | Hugging Face (sucesor con vocabulario ampliado y tool calling nativo) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base de Mistral puede reflejar sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de 7B; no hay datos de evaluación específicos de esta cuantización.
- Limitaciones de contexto o idioma: el contexto máximo es de 32.768 tokens; los idiomas soportados no están declarados en los metadatos, por lo que conviene validar el rendimiento en castellano antes de usarlo en producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base original de Mistral AI debe cumplir su propia licencia Apache 2.0.
- Caveats para producción: las cuantizaciones de 4 bits introducen pérdida de precisión frente al modelo en fp16; la calidad puede variar según la tarea. El repositorio tiene 559 descargas y 0 likes, por lo que su adopción es limitada y conviene validar la reproducibilidad de las cuantizaciones. La plantilla de chat debe respetarse exactamente (`[INST]` / `[/INST]`, EOS `[/INST]` y `</s>`) para evitar degradación en las respuestas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Modelo base oficial: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio de K-quants estándar del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Python Code Instructions: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
