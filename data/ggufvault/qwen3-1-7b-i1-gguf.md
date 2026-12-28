# ggufvault/Qwen3-1.7B-i1-GGUF

## Resumen

Qwen3-1.7B-i1-GGUF es la versión cuantizada en formato GGUF del modelo Qwen/Qwen3-1.7B, publicada por el usuario ggufvault. Se trata de un modelo de generación de texto de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) con arquitectura Qwen3ForCausalLM y una ventana de contexto de 40.960 tokens. La cuantización emplea el método iMatrix (perfil tensor-protected con el corpus de calibración bartowski_v6) y produce ficheros en formato IQ4_XS, protegidos con tensores de salida y embeddings en Q8_0.

El modelo está pensado para despliegue local en runtimes compatibles con GGUF como llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Su relevancia radica en que permite ejecutar un modelo conversacional de la familia Qwen3 en hardware de consumo, manteniendo el chat template ChatML original (con soporte de modo pensamiento mediante etiquetas think) y soporte para function calling. La licencia es Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

El repositorio ocupa 1,4 GB, cuenta con 548 descargas y no registra likes en el momento de la consulta. Los idiomas soportados no están declarados en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con tensores de salida/embedding en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3 con arquitectura Qwen3ForCausalLM. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada. El chat template adjunto es ChatML, compatible con el modo pensamiento de Qwen3 (etiquetas think) y con tool calling mediante etiquetas XML `<tool_call>` y `<tools>`.

La cuantización se ha realizado con llama.cpp usando el método iMatrix, con un perfil tensor-protected identificado como `kaggle_27b_q8` y el corpus de calibración `bartowski_v6`. Este corpus híbrido combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, lo que aporta una mezcla estratificada de conversación multi-turno, function calling, razonamiento matemático con chain-of-thought y fragmentos de código. El autor indica que los cuantizados estándar Q8_0, Q6_K, Q5_K_M y Q4_K_M están disponibles por separado en el repositorio ggufvault/Qwen3-1.7B-GGUF.

## Capacidades

- Generación de texto conversacional multi-turno con el formato ChatML y ventana de 40.960 tokens.
- Modo pensamiento (thinking mode) mediante etiquetas think, según el chat template incluido.
- Soporte de tool calling / function calling mediante etiquetas `<tool_call>` y `<tools>` en JSON.
- Razonamiento matemático y chain-of-thought, reforzado en el corpus de calibración con GSM8K.
- Generación de código, reforzada en el corpus de calibración con instrucciones de código Python.
- Capacidades multilingües: no declaradas en los metadatos del Hub; no disponible.
- Compatibilidad con endpoints y runtimes que acepten GGUF: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar conversaciones multi-turno con una ventana de 40.960 tokens, lo que permite mantener contexto amplio en un dispositivo de consumo sin API externa.
- Automatización de agentes con tool calling: su chat template soporta function calling en JSON, adecuado para orquestar llamadas a APIs, consultas a bases de datos o ejecución de acciones en pipelines internos.
- Generación de código en entornos sin conexión: el corpus de calibración incluye instrucciones de código Python, por lo que puede usarse como asistente de código en IDE locales o scripts de CI/CD sin depender de servicios en la nube.
- Razonamiento matemático y resolución de problemas paso a paso: el modo pensamiento permite generar cadenas de razonamiento antes de la respuesta final, útil en tutores o asistentes educativos.
- Chatbots con privacidad de datos: al ejecutarse localmente vía Ollama o llama.cpp, los datos no salen del entorno, lo que encaja en escenarios con requisitos de confidencialidad.
- Prototipado rápido en Open WebUI o LM Studio: el formato GGUF y el chat template embebido permiten cargar el modelo directamente y probar flujos conversacionales sin configuración adicional.
- Evaluación de cuantizaciones iMatrix en investigación: el perfil tensor-protected con Q8_0 en salida y embeddings permite comparar la calidad de IQ4_XS frente a K-quants estándar en tareas de chat, código y matemáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia con IQ4_XS: aproximadamente 1,2-1,5 GB para los pesos, más overhead de contexto (KV cache) que crece con la longitud de contexto hasta 40.960 tokens.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; también puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en modelos con 4 GB o más de VRAM; en CPU funciona en la mayoría de equipos modernos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repositorio indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-i1-GGUF (este) | ~2,03B | 40.960 | Apache 2.0 | GGUF (IQ4_XS) | Hugging Face, 548 descargas |
| Qwen/Qwen3-1.7B (original) | ~2,03B | 40.960 | Apache 2.0 | Safetensors | Hugging Face |
| ggufvault/Qwen3-1.7B-GGUF (K-quants estándar) | ~2,03B | 40.960 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de 2B parámetros; no se han publicado evaluaciones específicas para esta cuantización.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados en el Hub; el contexto máximo es de 40.960 tokens, pero el rendimiento en contextos muy largos no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se han identificado restricciones adicionales.
- Caveat para producción: al ser una cuantización IQ4_XS, puede haber pérdida de calidad frente al modelo original en safetensors; el autor no publica métricas de degradación. Se recomienda validar en el caso de uso concreto antes de desplegar.
- El repositorio no declara el idioma ni benchmarks; la ausencia de datos de evaluación limita la comparación objetiva con otras cuantizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Qwen3-1.7B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/Qwen3-1.7B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibración OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
