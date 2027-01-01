# ggufvault/Qwen3-1.7B-Base-i1-GGUF

## Resumen

Qwen3-1.7B-Base-i1-GGUF es una recopilación de cuantizaciones GGUF del modelo Qwen/Qwen3-1.7B-Base, publicada por el usuario ggufvault. El modelo original es un transformer causal de 1.720.574.976 parámetros desarrollado por Qwen, diseñado para generación de texto en inglés y multilingüe, con una ventana de contexto de 32.768 tokens y arquitectura Qwen3ForCausalLM.

Esta edición concreta, denominada i1-GGUF, emplea cuantizaciones no lineales de tipo IQ (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp y calibradas con un corpus híbrido de chat, herramientas, código y razonamiento. Incluye protección de tensores de salida y embeddings en Q8_0, lo que reduce la degradación en modelos pequeños. Su relevancia radica en que permite ejecutar un modelo de 1,7B parámetros en hardware de consumo (portátiles, mini-PC, Raspberry Pi 5) con formatos compatibles con Ollama, llama.cpp y LM Studio, manteniendo la licencia Apache 2.0 del modelo base.

El repositorio tiene un tamaño de 3,3 GB, 2.711 descargas y fue creado el 23 de diciembre de 2026 y actualizado el 29 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parámetros totales | 1.720.574.976 (1,72B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (edición i1-GGUF); Q8_0, Q6_K, Q5_K_M, Q4_K_M en edición estática separada |
| Idiomas soportados | No disponible en la model card (el modelo base Qwen3 declara soporte multilingüe en su documentación original) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B-Base es un transformer causal decoder-only de 1,72B parámetros con atención completa y 32.768 tokens de contexto. Incluye plantilla de chat ChatML con soporte de "etiquetas think" para razonamiento paso a paso y bloque de herramientas para function calling, integrada en el tokenizer (campo `tokenizer.chat_template` de 4.116 caracteres, compatible con `--jinja`). Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

Las cuantizaciones de esta edición i1-GGUF se generaron con llama.cpp empleando cuantización no lineal IQ con protección de tensores (`sota_protect`) en salida y embeddings a Q8_0. La calibración se realizó con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat + tool + code + CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La model card no detalla el proceso de entrenamiento del modelo base (número de tokens, datos, RLHF/DPO), por lo que ese dato no está disponible en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva en conversaciones multirrondo con plantilla ChatML.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y `<tool_response>`.
- Razonamiento paso a paso (thinking mode con etiquetas think), heredado del template del modelo base.
- Capacidad multilingüe (declarada por Qwen3, aunque la model card de esta cuantización no especifica lista de idiomas).
- Generación de código y matemáticas básicas, reforzada por la calibración con GSM8K y Python code instructions.
- Compatibilidad con flujos de agentes multi-step mediante el template Jinja embebido en el GGUF.
- Inferencia local en CPU/GPU con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- **Atención al cliente y chat multirrondo**: el modelo gestiona conversaciones largas gracias a sus 32.768 tokens de contexto, con plantilla ChatML y tokens de parada bien definidos, lo que permite integrarlo en backends conversacionales locales sin depender de APIs externas.
- **Asistentes offline en portátiles y mini-PC**: el formato GGUF IQ3_M/IQ4_XS permite ejecutar el modelo en CPUs modernas o GPUs consumer con poca VRAM, útil para asistentes personales, resúmenes de documentos y extracción de información sin conexión.
- **Generación de código en entornos de desarrollo**: integrable en editores y CLIs mediante llama.cpp u Ollama; la calibración con instrucciones de código Python mejora la consistencia en prompts de programación.
- **Agentes con function calling en local**: el template Jinja incluye bloque de herramientas y formato JSON para llamadas a funciones, permitiendo construir agentes de consulta a APIs internas en entornos con restricciones de privacidad.
- **Prototipado de pipelines RAG**: con 32K de contexto y bajo coste de cómputo, sirve para validar pipelines de recuperación generación en desarrollo antes de escalar a modelos mayores.
- **Evaluación de técnicas de cuantización**: al estar calibrado con un corpus híbrido y ofrecer IQ3_M, IQ4_XS e IQ4_NL, es un banco de pruebas práctico para medir impacto de cuantización en razonamiento, código y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 1,0-1,1 GB para IQ3_M, 1,2-1,3 GB para IQ4_XS y 1,3-1,4 GB para IQ4_NL (más KV cache proporcional a contexto y batch). El repositorio completo ocupa 3,3 GB al incluir todas las cuantizaciones.
- **GPU recomendadas**: cualquier GPU con 2 GB o más de VRAM (GTX 1660, RTX 3050, RTX 4060, RTX 4090) y GPUs de centro de datos (A10, L4, A100, H100) para despliegues en servidor. En CPU funciona con AVX2/NEON.
- **Compatibilidad con GPU de consumo**: sí, cabe con holgura en RTX 3060, RTX 4070, RTX 4090 y en APUs Apple Silicon (M1 o superior) con Metal.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints GGUF (por ejemplo, vLLM con backend GGUF no está confirmado para este formato).
- **Latencia y throughput estimados**: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-1.7B-Base-i1-GGUF | 1,72B | 32.768 | GGUF IQ3_M/IQ4_XS/IQ4_NL | apache-2.0 | Hugging Face (2.711 descargas) |
| ggufvault/Qwen3-1.7B-Base-GGUF (edición estática) | 1,72B | 32.768 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | apache-2.0 | Hugging Face (repo separado) |
| Qwen/Qwen3-1.7B-Base (original) | 1,72B | 32.768 | safetensors | apache-2.0 | Hugging Face |
| Qwen3-1.7B (instruido) | 1,72B | 32.768 | safetensors y GGUF | apache-2.0 | Hugging Face (presencia más amplia) |

Los modelos comparables de otros autores (Llama 3.2 1B, Gemma 2 2B, Phi-3 mini) no aparecen en la información proporcionada, por lo que no se comparan.

## Limitaciones y advertencias

- **Sesgos**: al derivarse de Qwen3-1.7B-Base y calibrarse con datasets como OpenHermes-2.5 y GSM8K, puede heredar sesgos de esos corpus; no se documenta análisis de sesgo en la model card.
- **Riesgo de alucinación**: inherente a modelos de 1,7B parámetros; la cuantización IQ3_M puede incrementar la degradación en tareas de razonamiento largo.
- **Contexto e idioma**: aunque la ventana es de 32.768 tokens, la calidad en contextos muy largos no está validada en la model card; la lista de idiomas no se detalla y el rendimiento en castellano no es específicamente evaluado.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de uso del modelo base Qwen y de los datasets de calibración (OpenHermes-2.5 y Python code instructions tienen sus propias licencias).
- **Producción**: la model card advierte que las cuantizaciones IQ no lineales pueden producir artefactos en salidas de código o JSON; se recomienda validar el tool calling con la plantilla Jinja embebida y usar `--jinja` en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Edición estática de cuantizaciones K: https://huggingface.co/ggufvault/Qwen3-1.7B-Base-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/ggufvault
