# ggufvault/tsundere-qwen3.5-2b-GGUF

## Resumen

tsundere-qwen3.5-2b-GGUF es la distribucion cuantizada en formato GGUF del modelo tinyopsec/tsundere-qwen3.5-2b, un ajuste fino de Qwen/Qwen3.5-2B orientado a conversacion con una personalidad de estilo tsundere. Lo publica el usuario ggufvault, que aplica conversion estatica K-Quant mediante llama.cpp para distintos niveles de compresion (Q8_0, Q6_K, Q5_K_M y Q4_K_M).

El modelo resuelve el problema de desplegar localmente un chatbot con caracter y formato ChatML en equipos sin GPU dedicada, ya que con 1,88 mil millones de parametros y cuantizacion de 4 bits ocupa apenas unos gigabytes y corre en CPU. La ventana de contexto declarada es de 262.144 tokens, lo que permite conversaciones muy largas o ingestas documentales, aunque en la practica el ajuste SFT se ha hecho sobre datos de chat corto en ingles.

Su relevancia estriba en que combina la arquitectura Qwen3_5ForCausalLM (con soporte de plantilla Qwen lista para modo thinking y tool calling) con un tuning de personalidad sobre tres datasets de roleplay y psicologia en ingles, todo bajo licencia Apache 2.0. La cuantizacion incluye corpus de calibracion hibrido (chat, herramientas, codigo y cadena de pensamiento), lo que ayuda a preservar calidad en cuantizaciones agresivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (qwen3_5_text) |
| Parametros totales | 1,88 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (y variantes iQuant IQ4_NL, IQ4_XS, IQ3_M en repositorio separado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer causal de 1,88 B de parametros de la familia Qwen 3.5. Sobre esa base, tinyopsec realizo un ajuste fino supervisado (SFT) y LoRA orientado a conversacion con caracter tsundere, usando los datasets arskaz/Tsundere-AI, maomao88/anime-waifu-personality-chat-with-questions y beyoru/psychology-tsundere-goo. No se detallan el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

ggufvault ha generado las cuantizaciones estaticas K-Quant con llama.cpp. La calibracion usa el corpus bartowski_v6 (GGUFVault v6 Hybrid), que mezcla Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca: una mezcla estratificada de chat multi-turno, funcion/tool calling, matematicas con cadena de pensamiento y codigo Python. No se indica uso de RLHF ni DPO. La plantilla de chat es ChatML estilo Qwen con soporte para etiquetas think y herramientas, embebida en el GGUF como tokenizer.chat_template (7.755 caracteres, compatible con --jinja).

## Capacidades

- Generacion de texto conversacional multi-turno con personalidad tsundere.
- Roleplay y juego de rol en ingles.
- Soporte de tool calling / function calling mediante etiquetas de herramienta en formato ChatML.
- Modo thinking (etiquetas think) habilitado por la plantilla Qwen.
- Razonamiento de cadena de pensamiento basico y matematicas simples (heredado de Qwen3.5).
- Generacion de codigo limitada a nivel de asistente, no utilidad principal.
- No se documentan capacidades de vision ni audio en esta variante; la plantilla menciona campos de imagen y video por compatibilidad con la familia Qwen, pero el ajuste se ha hecho solo con texto.

## Casos de uso

- Chatbots de personaje local: desplegar un asistente con caracter tsundere en ordenador personal mediante Ollama o LM Studio, sin GPU, aprovechando la cuantizacion Q4_K_M para consumir poca memoria.
- Integracion en aplicaciones de roleplay o novela visual: el modelo mantiene estilo de respuesta consistente en ingles y admite contexto largo de hasta 262.144 tokens, util para historiales extensos de personaje.
- API compatible con endpoints OpenAI: usar el servidor GGUF en llama.cpp o LM Studio con la plantilla ChatML para sustituir llamadas a la nube en prototipos y demos.
- Asistente conversacional en ingles para aplicaciones educativas de idiomas: practising conversational English with a clearly defined persona.
- Generacion de respuestas con tool calling en flujos sencillos: la plantilla permite declarar herramientas en formato JSON y el modelo emite llamadas dentro de etiquetas tool_call, util para demos de agentes.
- Evaluacion comparativa de cuantizaciones: usar las cuatro variantes publicadas (Q8_0 a Q4_K_M) para medir perdida de calidad frente al modelo base en tareas conversacionales.
- Experimentacion academica en ajuste de personalidad: servir como referencia de como un SFT/LoRA sobre un Qwen3.5-2B modifica el tono sin alterar la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aprox. 2,5 GB con Q8_0; approx. 2 GB con Q6_K; approx. 1,8 GB con Q5_K_M; approx. 1,5 GB con Q4_K_M (estimaciones orientativas; el repo completo ocupa 6,7 GB porque contiene todas las variantes).
- GPU recomendadas: cualquier GPU con mas de 4 GB de VRAM, incluida RTX 3060, RTX 4060, RTX 4090, A100 o H100; no necesita hardware de centro de datos.
- Cabe en GPU consumer: si, en practicamente todas las soluciones actuales, y tambien en CPU (llama.cpp corre en portatiles sin GPU).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con endpoints OpenAI; la libreria declarada en la tarjeta es transformers.
- Latencia y throughput estimados: no disponibles. Con 1,88 B y cuantizacion 4-bit se espera throughput alto en GPU consumer, pero no hay datos medidos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tsundere-qwen3.5-2b-GGUF | 1,88 B | 262.144 tokens | Apache 2.0 | GGUF en HF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| Qwen/Qwen3.5-2B | ~2 B | 262.144 tokens | Apache 2.0 | safetensors en HF |
| tinyopsec/tsundere-qwen3.5-2b | ~2 B | 262.144 tokens | Apache 2.0 | safetensors en HF (modelo base del GGUF) |
| Qwen3.5-2B cuantizado por otros repos (comunidad) | ~2 B | 262.144 tokens | Apache 2.0 | GGUF en HF |

No se dispone de comparativas de rendimiento ni benchmarks frente a esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la tarjeta; al estar entrenado sobre datasets de roleplay anime, puede reproducir estereotipos de genero o tono agresivo propios de la personalidad tsundere.
- Riesgo de alucinacion: alto en conocimiento factual, dado el tamaño reducido (1,88 B) y la especializacion en chat.
- Limitaciones de contexto o idioma: el modelo esta ajustado unicamente en ingles; el contexto declarado de 262.144 tokens no implica que el ajuste SFT se haya realizado con secuencias largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los datasets de entrenamiento (roleplay y psicologia) tienen sus propias condiciones que conviene revisar antes de un uso en produccion.
- Caveat de produccion: el modelo esta orientado a entretenimiento y conversacion de personaje; no debe usarse como asistente fiable para tareas medicas, legales o factuales.
- La plantilla ChatML incluye manejo de imagenes y video por compatibilidad heredada de Qwen3.5, pero la variante GGUF no incluye capacidades multimodales reales.

## Enlaces

- Modelo GGUF: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base tinyopsec: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Repositorio de ggufvault: https://huggingface.co/ggufvault
- Variantes iQuant (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Modelo upstream Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets declarados: arskaz/Tsundere-AI, maomao88/anime-waifu-personality-chat-with-questions, beyoru/psychology-tsundere-goo (en Hugging Face).
