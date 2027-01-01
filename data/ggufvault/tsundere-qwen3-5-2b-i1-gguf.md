# ggufvault/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato i1 (generadas con iMatrix) del modelo afinado `tinyopsec/tsundere-qwen3.5-2b`, a su vez derivado de la familia `Qwen/Qwen3.5-2B`. Lo publica el usuario `ggufvault` y su propósito es facilitar el despliegue local del modelo en runtimes como llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con ficheros compactos de cuantización no lineal (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) y protección de tensores de salida y embeddings en `Q8_0`.

El modelo subyacente tiene 1,88 mil millones de parámetros, arquitectura `Qwen3_5ForCausalLM` (etiqueta `qwen3_5_text`) y una ventana de contexto máxima declarada de 262.144 tokens. Está orientado a conversación con personalidad "tsundere": se afinó sobre tres datasets de rol y chat (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`), con soporte de plantilla ChatML lista para modo de razonamiento y llamada a herramientas.

Es relevante ahora porque permite ejecutar un modelo conversacional de 2B con contexto muy largo en hardware de consumo, sin depender de APIs externas, bajo licencia Apache 2.0. El repositorio acumula 4.870 descargas y un tamaño de 4,0 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (familia Qwen 3.5, etiqueta `qwen3_5_text`), transformer causal |
| Parámetros totales | 1,88 mil millones (según la model card) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | `IQ4_NL`, `IQ4_XS`, `IQ3_M` (edición i1-GGUF con iMatrix y protección de tensores en `Q8_0`); las K-quants estáticas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se distribuyen en otro repositorio |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Qwen 3.5 (`Qwen3_5ForCausalLM`), con 1,88B de parámetros y una ventana de contexto declarada de 262.144 tokens. La plantilla de chat es ChatML de Qwen, "thinking-ready", copiada del modelo base `tinyopsec/tsundere-qwen3.5-2b` (7.755 caracteres, compatible con `--jinja`), con tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla incluye lógica para contenido multimodal (imagen y vídeo) en el formato de mensajes, aunque el repositorio se etiqueta como modelo de texto.

El ajuste fino del modelo base se realizó con SFT y LoRA (etiquetas `lora`, `sft`) sobre tres datasets de conversación con personalidad tsundere y psicología de rol. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicó RLHF o DPO. Las cuantizaciones de este repositorio se generaron con llama.cpp usando iMatrix y un corpus de calibración denominado `bartowski_v6` (mezcla híbrida de chat, herramientas, código y cadena de pensamiento: `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), con perfil de protección de tensores `sota_protect`.

## Capacidades

- Generación de texto conversacional en inglés con personalidad de rol (tsundere).
- Modo de razonamiento tipo "thinking" mediante la plantilla ChatML "Thinking-Ready" (etiquetas think).
- Llamada a herramientas y funciones (`tool_call` con JSON `{"name": ..., "arguments": ...}`) según la plantilla de chat incluida.
- Conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens declarados).
- Capacidad de razonamiento matemático y código derivada del corpus de calibración y del modelo base Qwen 3.5 (no se aportan métricas específicas).
- Compatibilidad con agentes y razonamiento multi-paso mediante tool calling y cadena de pensamiento.
- Soporte multilingüe limitado al inglés según la model card.
- No se declaran capacidades de visión, audio ni otras modalidades, pese a que la plantilla Jinja incluye manejo de imágenes y vídeo.

## Casos de uso

- Chatbots de personaje en local: el modelo puede mantener conversaciones multi-turno con una personalidad tsundere consistente, gracias a su ajuste fino sobre datasets de rol y a su ventana de 262.144 tokens.
- Asistentes conversacionales de escritorio con Ollama o LM Studio: al ser GGUF de 2B con cuantización IQ, cabe en equipos de consumo y permite respuestas rápidas sin conexión.
- Integración en Open WebUI o Jan como backend de chat: la plantilla ChatML compatible con `--jinja` permite usarlo como modelo de conversación en interfaces web locales.
- Prototipado de agentes con tool calling: la plantilla incluye formato de herramientas y `tool_call`, útil para experimentar con agentes multi-paso en entornos de desarrollo.
- Generación de diálogos para juegos o narrativa interactiva: el modelo puede producir respuestas de personaje en inglés con contexto largo para recordar la conversación previa.
- Evaluación de cuantizaciones IQ frente a K-quants: el repositorio permite comparar calidad y tamaño de `IQ4_NL`, `IQ4_XS` e `IQ3_M` frente a los ficheros `Q4_K_M` o `Q5_K_M` del repositorio hermano.
- Base para ajustes adicionales en local: al tener licencia Apache 2.0 y pesos GGUF, se puede usar como punto de partida para pruebas de fine-tuning o destilación en proyectos personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 1,88B en cuantizaciones IQ de 3 a 4 bits, el peso de los ficheros GGUF suele situarse en el rango de 1 a 2 GB, pero no se confirma en la información proporcionada; el tamaño total del repositorio es de 4,0 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño de modelo, es esperable que funcione en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090, pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo?: sí es probable por el tamaño de 2B, aunque no se aporta confirmación explícita ni lista de GPUs soportadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, según la model card; también compatible con `transformers` según la librería declarada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` | 1,88B | 262.144 | Apache 2.0 | Hugging Face, GGUF | Cuantización IQ i1 del modelo tsundere Qwen 3.5 2B |
| `tinyopsec/tsundere-qwen3.5-2b` | no disponible (hereda 1,88B del base) | 262.144 | Apache 2.0 | Hugging Face | Modelo base sin cuantizar del que deriva esta ficha |
| `Qwen/Qwen3.5-2B` | 2B (según nombre) | no disponible en la ficha | no disponible | Hugging Face | Modelo original de la familia Qwen 3.5 |
| `ggufvault/tsundere-qwen3.5-2b-GGUF` | 1,88B | 262.144 | Apache 2.0 | Hugging Face, GGUF | K-quants estáticas (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) del mismo modelo |

No se dispone de comparativas de rendimiento (benchmarks) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; los datasets de rol y anime pueden introducir sesgos de género, culturales o de estilo de personaje.
- Riesgo de alucinación: al ser un modelo de 2B ajustado para conversación de rol, es esperable un riesgo alto de alucinación en tareas factuales o técnicas; no hay evaluación publicada.
- Limitaciones de contexto e idioma: solo se declara inglés; el contexto de 262.144 tokens es la ventana máxima declarada, pero no se aportan pruebas de calidad en ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se recomienda revisar las obligaciones de la licencia en producción.
- Caveats para producción: los datos de parámetros aparecen como "recuento sin verificar" según la ficha de Hugging Face; las etiquetas de cuantización i1 e iMatrix son específicas de llama.cpp y pueden no ser compatibles con todos los runtimes.
- El contenido de la plantilla Jinja incluye manejo de imagen y vídeo, pero el modelo se distribuye como texto; no asumir capacidades de visión en producción.
- La model card cita un aviso de contenido: el modelo está orientado a roleplay y personalidad tsundere, por lo que puede generar respuestas con tono grosero o coqueto no aptas para todos los públicos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Modelo base: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Repositorio de K-quants: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `arskaz/Tsundere-AI`: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset `maomao88/anime-waifu-personality-chat-with-questions`: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset `beyoru/psychology-tsundere-goo`: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
