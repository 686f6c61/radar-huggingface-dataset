# ggufvault/Bienenelfe-Mini-i1-GGUF

## Resumen

Bienenelfe-Mini-i1-GGUF es una colección de cuantizaciones GGUF del modelo Aleph-Alpha/Bienenelfe-Mini, publicada por el usuario ggufvault bajo el perfil de cuantización "i1" (basado en matrices de importancia, imatrix). El modelo base es un transformer de tipo causal LM con arquitectura Bienenelfe1ForCausalLM, 11.924.513.024 parámetros y una ventana de contexto de 262.144 tokens, orientado a generación de texto conversacional en alemán e inglés.

La relevancia de esta publicación radica en que permite ejecutar un modelo de casi 12.000 millones de parámetros en hardware local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con cuantizaciones compactas no lineales (IQ4_NL, IQ4_XS, IQ3_M) que reducen el peso manteniendo protección Q8_0 en tensores de salida y embeddings. El repositorio ocupa 22,8 GB e incluye plantilla de chat ChatML compatible con razonamiento y tool calling.

La licencia Apache 2.0 y la disponibilidad de pesos en formato GGUF hacen de este paquete una opción práctica para despliegue on-premise de un modelo conversacional multilingüe (de/en) con contexto muy largo, sin depender de APIs externas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM (transformer causal, etiquetado como MoE en los tags) |
| Parámetros totales | 11.924.513.024 (11,92B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (perfil i1 con protección Q8_0 en output/embedding) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo base Aleph-Alpha/Bienenelfe-Mini emplea una arquitectura transformer causal denominada Bienenelfe1ForCausalLM. Los metadatos de la publicación incluyen la etiqueta `moe`, aunque no se detalla en la información disponible el número de expertos ni los parámetros activos por token, por lo que no es posible confirmar la configuración exacta de mezcla de expertos ni su ratio de activación. La ventana de contexto alcanza 262.144 tokens, lo que sitúa al modelo en la categoría de contexto largo.

Esta publicación concreta no es un modelo entrenado desde cero, sino una cuantización del modelo base realizada por ggufvault con llama.cpp. El proceso de calibración emplea el corpus `bartowski_v6` (GGUFVault v6 Hybrid, que combina chat, tool calling, código y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. La calibración se ejecutó con `--chunks 40` y `--chunk 512`, es decir, unos 20.480 tokens de calibración. El perfil aplica protección de tensores `sota_protect` con Q8_0 en las capas de salida y embeddings. Los parámetros de muestreo por defecto del modelo base son `temperature=1.0`, `top_p=0.99`, `top_k=128` y `min_p=0.0`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML (compatible con Qwen y con razonamiento).
- Modo de razonamiento configurable mediante `reasoning_effort` (valores `none`, `minimal`, `low`, `medium`, `high`, `xhigh`, `max`) o el flag `enable_thinking`, que ajusta la instrucción de sistema para pensar más o menos antes de responder.
- Soporte de tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON, integrados en la plantilla Jinja2 del tokenizador.
- Capacidad de agentes y razonamiento multi-paso, gracias a la combinación de tool calling y modo de razonamiento.
- Multilingüismo limitado a alemán e inglés.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI) y con vLLM según los tags.

## Casos de uso

- Atención al cliente automatizada en alemán e inglés: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historial extenso y documentos de referencia en la misma ventana sin truncar.
- Asistentes con tool calling en producción: la plantilla ChatML incluye soporte nativo de bloques `<tool_call>` con JSON, lo que facilita integrar el modelo en pipelines que consultan APIs, bases de datos o servicios internos.
- Análisis de documentos largos: con 256K de contexto, el modelo puede resumir, extraer información o responder preguntas sobre contratos, informes o código extenso en una sola pasada.
- Despliegue on-premise con requisitos de privacidad: al distribuirse como GGUF bajo Apache 2.0, se puede ejecutar en servidores propios con llama.cpp u Ollama sin enviar datos a terceros.
- Generación de código asistida: la calibración incluye `python_code_instructions_18k_alpaca` y el modelo soporta razonamiento, lo que lo hace utilizable en asistentes de programación locales con modo de pensamiento activado.
- Razonamiento matemático con cadena de pensamiento: la calibración incorpora `gsm8k` y el modo `reasoning_effort` permite ajustar la profundidad del razonamiento según la tarea.
- Chatbots integrados en entornos de escritorio: compatible con LM Studio, Jan y Open WebUI, permite distribuir un asistente local a usuarios finales sin infraestructura de GPU dedicada.
- Evaluación comparativa de cuantizaciones: al ofrecer IQ4_NL, IQ4_XS e IQ3_M junto a los K-quants estándar en otro repositorio, sirve para medir el impacto de la cuantización en calidad y velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; como referencia, un modelo de 11,92B en GGUF IQ4 ronda los 6-7 GB de pesos, y en IQ3_M algo menos, a lo que hay que sumar la caché KV para contexto largo (que puede crecer notablemente con 256K tokens).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; por tamaño de pesos, las cuantizaciones IQ4 e IQ3 son candidatas a caber en GPUs de consumo con 8-12 GB de VRAM, pero el contexto largo puede exceder esa memoria.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; los tags también mencionan vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencia estructural, el propio repositorio enlaza una versión alternativa con K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) en ggufvault/Bienenelfe-Mini-GGUF, que comparte modelo base y licencia pero difiere en el método de cuantización.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Bienenelfe-Mini-i1-GGUF | 11,92B | 262.144 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| Bienenelfe-Mini-GGUF (K-quants) | 11,92B | 262.144 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Aleph-Alpha/Bienenelfe-Mini (base) | 11,92B | 262.144 | Apache 2.0 | Pesos originales (transformers) |

## Limitaciones y advertencias

- Idiomas limitados a alemán e inglés; no hay soporte declarado para español ni otros idiomas.
- Al ser una cuantización IQ3_M/IQ4, existe pérdida de calidad respecto al modelo base en tareas sensibles a precisión numérica o razonamiento complejo; conviene validar en el caso de uso concreto.
- La etiqueta `moe` sugiere mezcla de expertos, pero no se detalla la configuración de activación, lo que dificulta estimar coste real por token.
- Riesgo de alucinación inherente a modelos de lenguaje; no se documentan mecanismos específicos de mitigación en la información disponible.
- El contexto de 262.144 tokens es nominal; el rendimiento efectivo en ventanas muy largas no está verificado con benchmarks publicados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y esta cuantización deben citarse conforme a la licencia.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; la madurez y el soporte de la comunidad no están contrastados.
- La plantilla de chat usa etiquetas de razonamiento y bloques `<tool_call>`; los clientes deben respetar el formato ChatML y los tokens de parada `<|im_end|>` y `<|im_start|>`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Bienenelfe-Mini-i1-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Versión K-quants: https://huggingface.co/ggufvault/Bienenelfe-Mini-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
