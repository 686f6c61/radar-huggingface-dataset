# ggufvault/granite-4.0-micro-i1-GGUF

## Resumen

`ggufvault/granite-4.0-micro-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato iMatrix (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) del modelo base `ibm-granite/granite-4.0-micro` de IBM, generadas con llama.cpp por el usuario ggufvault. El modelo base es un transformer híbrido MoE de 3,40 mil millones de parámetros con una ventana de contexto de 131.072 tokens, orientado a generación de texto conversacional y despliegue local.

La relevancia de esta ficha radica en que permite ejecutar un modelo de IBM con contexto de 128K en hardware de consumo mediante cuantizaciones compactas no lineales, manteniendo tensores de salida y embeddings en `Q8_0` para preservar calidad. El repositorio incluye la plantilla Jinja2 de chat del modelo base con soporte para herramientas (`<tools>`) y documentos (`<documents>`), lista para usar con `--jinja` en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La licencia Apache 2.0 del modelo base facilita el uso comercial, y el perfil de cuantización `sota_protect` con corpus de calibración `bartowski_v6` (mezcla de chat, tool calling, código y razonamiento matemático) busca minimizar la degradación en tareas de agentes y programación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (transformer híbrido MoE) |
| Parametros totales | 3.402.836.480 (3,40B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0 en tensores de salida/embedding |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `GraniteMoeHybridForCausalLM`, una combinación híbrida de capas de mezcla de expertos (MoE) y mecanismos de atención, diseñada para equilibrar eficiencia computacional y capacidad de modelado a lo largo de contextos largos de hasta 131.072 tokens. El repositorio no detalla el número de parámetros activos por token ni la composición exacta de capas híbridas.

La información disponible sobre entrenamiento corresponde únicamente a la calibración de la cuantización, no al entrenamiento del modelo base. El corpus de calibración es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Este perfil estratificado cubre chat multi-turno, function/tool calling, razonamiento matemático (chain-of-thought) y fragmentos de código. La cuantización aplica protección `Q8_0` en tensores de salida y embeddings (`sota_protect`) para reducir la pérdida de calidad en las capas más sensibles.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla Jinja2 embebida en el GGUF.
- Soporte de tool calling / function calling mediante etiquetas XML `<tools>` y `<tool_call>`, con llamadas en formato JSON.
- Soporte de razonamiento aumentado con documentos: el template incluye un bloque `<documents>` para grounding sobre fuentes proporcionadas.
- Razonamiento matemático de cadena de pensamiento (el corpus de calibración incluye GSM8K).
- Generación de código (el corpus de calibración incluye Python).
- Contexto largo de 131.072 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecución en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Capacidades multimodales (visión, audio): no disponibles en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en estación de trabajo: el modelo cabe en GPUs de consumo con cuantización `IQ4_XS` y ofrece 128K de contexto para mantener historiales largos sin recortes agresivos.
- Agente con tool calling en pipelines internos: la plantilla Jinja2 incluida define el formato `<tool_call>` con nombre y argumentos JSON, lo que permite integrarlo con frameworks de agentes que esperan ese esquema.
- Generación de código asistida en IDE: el corpus de calibración incluye instrucciones de Python, y el modelo puede servir como backend local de autocompletado o chat de código sin depender de APIs externas.
- Resumen y análisis de documentos largos: el contexto de 131.072 tokens permite procesar contratos, informes o bases de código extensas en una sola pasada, usando el bloque `<documents>` para grounding.
- Atención al cliente automatizada: la plantilla de chat con mensajes de sistema profesional y soporte de herramientas permite gestionar conversaciones multi-turno con acceso a funciones de consulta (pedidos, tickets, etc.).
- Tutor de matemáticas paso a paso: el entrenamiento de calibración con GSM8K y la capacidad de cadena de pensamiento lo hacen adecuado para explicaciones estructuradas de problemas aritméticos.
- Despliegue en entornos sin GPU dedicada (CPU con llama.cpp): las cuantizaciones `IQ3_M` e `IQ4_XS` reducen el peso a un rango manejable en memoria RAM para prototipos y demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; el tamaño del repositorio es de 5,8 GB para el conjunto de cuantizaciones. Como referencia, un modelo de 3,40B en `IQ4_XS` ocupa aproximadamente 2 GB de pesos, y en `IQ3_M` algo menos; el consumo total depende de la longitud de contexto (la KV cache crece con 128K tokens).
- GPU recomendadas: no especificadas en la información. Por tamaño, el modelo es ejecutable en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también en A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, con cuantizaciones `IQ4_NL`, `IQ4_XS` o `IQ3_M`, siempre que se ajuste la longitud de contexto a la VRAM disponible.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (mencionados en la model card). vLLM y TGI no se mencionan para este repositorio GGUF.
- Latencia y throughput estimados: no disponibles en la información.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-4.0-micro-i1-GGUF (este) | 3,40B | 131.072 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) | Cuantización iMatrix con protección Q8_0 |
| ibm-granite/granite-4.0-micro | 3,40B | 131.072 | Apache 2.0 | Safetensors | Modelo base sin cuantizar |
| ggufvault/granite-4.0-micro-GGUF | 3,40B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Cuantizaciones K-quants estáticas del mismo autor |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la plantilla de documentos incluye una instrucción explícita para informar cuando la respuesta no está en las fuentes, pero no garantiza su cumplimiento.
- Limitaciones de contexto o idioma: el contexto máximo es de 131.072 tokens, pero el uso efectivo a esa longitud depende de la VRAM disponible para la KV cache; los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Las cuantizaciones `IQ3_M` e `IQ4_XS` introducen pérdida de precisión frente al modelo base; para tareas sensibles (código, matemáticas) se recomienda `IQ4_NL` o las K-quants estáticas del repositorio hermano.
- El repositorio es una cuantización de terceros (ggufvault), no una publicación oficial de IBM; la reproducibilidad y el soporte dependen del autor de la cuantización.
- La plantilla de chat debe cargarse con `--jinja` en llama.cpp para que el formato de herramientas y documentos funcione correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/granite-4.0-micro-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-micro
- Repositorio hermano (K-quants estáticas): https://huggingface.co/ggufvault/granite-4.0-micro-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
