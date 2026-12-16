# ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF

## Resumen

`ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, generadas por el usuario ggufvault con llama.cpp. No es un modelo nuevo: es una redistribución optimizada para inferencia local del checkpoint original de 4.022 millones de parámetros, con cuantizaciones no lineales de la familia IQ (IQ4_NL, IQ4_XS, IQ3_M) calibradas mediante matrices de importancia (imatrix) sobre un corpus híbrido de chat, tool calling, código y razonamiento matemático.

Su relevancia práctica está en que permite ejecutar un modelo de 4B con ventana de contexto de 262.144 tokens en hardware de consumo, manteniendo la plantilla ChatML y el soporte de function calling del modelo original. La licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (~4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (con proteccion de tensores de salida/embedding en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3 con 4,02B de parámetros y una ventana de contexto nativa de 262.144 tokens. La cuantización se ha realizado con llama.cpp usando cuantizaciones no lineales IQ y protección de tensores críticos (`sota_protect`) en Q8_0 para las capas de salida y embedding, lo que reduce la degradación típica de las cuantizaciones agresivas.

La calibración emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con 40 chunks de 512 tokens (~20.480 tokens de calibración). Esta mezcla estratificada busca preservar el rendimiento en chat multi-turno, tool calling, matemáticas y código. Los parámetros de muestreo por defecto del modelo fuente son `temperature=0.7`, `top_p=0.8`, `top_k=20`.

## Capacidades

- Generación de texto conversacional en formato ChatML.
- Razonamiento multi-paso y matemáticas (el corpus de calibración incluye GSM8K).
- Generación de código (Python, entre otros, según el dataset de calibración).
- Tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`.
- Soporte de agentes y flujos multi-turno con contexto largo (hasta 262.144 tokens).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada para esta variante Instruct-2507.

## Casos de uso

- Asistente local en estación de trabajo: ejecutar el modelo con Ollama o LM Studio para chat multi-turno con contexto largo (262K tokens) sin enviar datos a la nube, aprovechando la cuantización IQ4 para caber en GPUs de consumo.
- Automatización de agentes con tool calling: integrar el modelo en pipelines que requieran invocar funciones externas (APIs, bases de datos) mediante el formato `<tool_call>` embebido en la plantilla ChatML.
- Generación de código asistida en IDE: usar la variante IQ4_XS o IQ4_NL con llama.cpp para autocompletado y refactorización local, calibrada con `python_code_instructions_18k_alpaca`.
- Procesamiento de documentos largos: resumen y extracción de información sobre contratos, informes o logs de hasta 262.144 tokens en una sola pasada.
- Tutoría matemática: resolución paso a paso de problemas aritméticos y algebraicos, aprovechando la calibración con GSM8K.
- Chatbot de atención al cliente embebido: desplegar en un servidor con una RTX 4090 o incluso en CPU con IQ3_M para gestionar conversaciones multi-turno con presupuesto de memoria reducido.
- Evaluación y benchmarking local: el repositorio incluye la etiqueta `eval-results`, útil para comparar degradación entre cuantizaciones IQ4_NL, IQ4_XS e IQ3_M en tareas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para IQ4_NL/IQ4_XS (4B a ~4,5 bits por peso) y ~2 GB para IQ3_M, más overhead de contexto KV cache (que crece con la ventana de 262K tokens).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para contexto completo; A100/H100 solo si se necesita servir en paralelo.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM para contexto moderado; con contexto muy largo se requiere más memoria para la caché KV.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todos mencionados en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (IQ) | Cuantización imatrix IQ4_NL/IQ4_XS/IQ3_M |
| ggufvault/Qwen3-4B-Instruct-2507-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF (K-quants) | Q8_0, Q6_K, Q5_K_M, Q4_K_M estándar |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02B | 262.144 | Apache 2.0 | safetensors | Checkpoint original sin cuantizar |

## Limitaciones y advertencias

- La cuantización IQ3_M introduce pérdida de precisión apreciable frente al modelo original; para tareas sensibles conviene IQ4_NL o IQ4_XS.
- Riesgo de alucinación inherente a modelos de 4B, especialmente en contextos muy largos.
- Idiomas soportados no documentados en esta ficha; el modelo base Qwen3 suele cubrir múltiples idiomas, pero no se confirma aquí.
- La ventana de 262.144 tokens exige una caché KV considerable; en GPUs de consumo habrá que limitar el contexto efectivo.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero conviene revisar los términos del modelo base Qwen3-4B-Instruct-2507.
- El repositorio tiene 0 likes y 1.216 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de Qwen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones K-quants del mismo autor: https://huggingface.co/ggufvault/Qwen3-4B-Instruct-2507-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
