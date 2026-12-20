# ggufvault/tsundere-qwen3.5-2b-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino de tipo roleplay y chat con personalidad "tsundere" derivado de la familia Qwen3.5. Lo publica el usuario `ggufvault`, que se limita a convertir el checkpoint original a formatos estáticos K-Quant mediante `llama.cpp` para su uso en entornos locales como Ollama, LM Studio, Jan o llama.cpp.

El modelo base tiene 1,88 mil millones de parámetros, arquitectura `Qwen3_5ForCausalLM` (variante `qwen3_5_text`) y una ventana de contexto declarada de 262.144 tokens. El ajuste se realizó presumiblemente mediante SFT/LoRA sobre tres datasets orientados a conversación con personaje (`arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`), según las etiquetas del repositorio.

Su relevancia es acotada: se trata de un modelo pequeño y especializado en conversación con personaje, distribuido bajo licencia Apache 2.0 y pensado para ejecutarse en hardware de consumo. No hay descargas ni "likes" registrados en el momento de la consulta, y el repositorio no publica resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (`qwen3_5_text`), transformer causal decoder-only |
| Parametros totales | 1,88 B (según la model card; el recuento de parámetros de la API no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estáticos); variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en repositorio separado |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (también disponible el checkpoint original en safetensors vía el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal decoder-only de la familia Qwen3.5 (`Qwen3_5ForCausalLM`, etiqueta `qwen3_5_text`), con 1,88 B de parámetros totales y sin mezcla de expertos. La plantilla de chat es ChatML con soporte de modo "thinking" (etiquetas think) y de llamada a herramientas, heredada del modelo base `tinyopsec/tsundere-qwen3.5-2b`; los tokens de parada son `<|im_end|>` y `<|im_start|>`. La plantilla Jinja2 embebida en el GGUF incluye además lógica para contenido multimodal (imagen y vídeo), aunque el modelo se distribuye con pipeline de generación de texto y no se documenta soporte efectivo de visión.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. Las etiquetas indican ajuste mediante SFT y LoRA sobre tres datasets conversacionales de temática "tsundere" y anime. La cuantización se realizó con `llama.cpp` usando un corpus de calibración híbrido denominado `bartowski_v6` (GGUFVault v6 Hybrid), que combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, orientado a chat multi-turno, tool calling, razonamiento matemático y código.

## Capacidades

- Generación de texto conversacional en inglés con personalidad "tsundere" (roleplay).
- Soporte de conversaciones multi-turno con plantilla ChatML.
- Soporte de tool calling / function calling mediante el bloque `<tools>` y `<tool_call>` de la plantilla.
- Modo "thinking" (etiquetas think) heredado de Qwen3.5, aunque su uso efectivo en este ajuste no está verificado.
- Ventana de contexto nominal de 256K tokens; el rendimiento real a contextos largos no está documentado.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta soporte de visión, audio ni agentes multi-paso más allá del tool calling básico.

## Casos de uso

- Chatbots de personaje para entretenimiento: el modelo está ajustado específicamente para conversación con personalidad tsundere, por lo que encaja en aplicaciones de roleplay o compañía virtual ejecutadas localmente en GPU de consumo.
- Asistentes conversacionales en local con privacidad: al ser un GGUF de 2B, puede desplegarse en portátiles o equipos sin GPU dedicada mediante Ollama o llama.cpp, manteniendo las conversaciones fuera de la nube.
- Prototipado rápido de interfaces de chat con personalidad: útil para desarrolladores que quieran integrar un personaje concreto en una app sin coste de API, usando los cuantizados Q5_K_M o Q4_K_M.
- Experimentación con fine-tuning y cuantización: sirve como caso de estudio de un pipeline LoRA/SFT sobre Qwen3.5 y posterior conversión a GGUF con calibración híbrida.
- Integración en LM Studio o Jan para pruebas de prompt engineering: la plantilla ChatML con soporte de herramientas permite probar flujos de function calling en un modelo pequeño.
- Evaluación comparativa de cuantizaciones: los distintos niveles (Q8_0, Q6_K, Q5_K_M, Q4_K_M) permiten medir la degradación de calidad frente al modelo original en tareas de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (1,88 B de parámetros, aproximada según cuantización): Q8_0 en torno a 2 GB de pesos; Q6_K en torno a 1,6 GB; Q5_K_M en torno a 1,4 GB; Q4_K_M en torno a 1,2 GB, más overhead de contexto KV.
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores funcionan sin problema. También es viable en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en equipos solo con CPU y 4-8 GB de RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la librería declarada es `transformers` para el checkpoint original.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ggufvault/tsundere-qwen3.5-2b-GGUF | 1,88 B | 256K | Apache 2.0 | Ajuste roleplay tsundere, solo inglés, GGUF K-Quant |
| tinyopsec/tsundere-qwen3.5-2b | 1,88 B | 256K | Apache 2.0 | Modelo base sin cuantizar del que deriva |
| Qwen/Qwen3.5-2B | ~2 B | 256K (según linaje declarado) | no disponible en la información | Modelo generalista de la misma familia |
| ggufvault/tsundere-qwen3.5-2b-i1-GGUF | 1,88 B | 256K | Apache 2.0 | Variante con cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M) |

## Limitaciones y advertencias

- Modelo especializado en un único estilo conversacional (tsundere/roleplay); su utilidad fuera de ese dominio es limitada.
- Solo soporta inglés según la model card; el rendimiento en castellano no está documentado.
- Riesgo de alucinación propio de un modelo de 1,88 B sin datos de benchmarks que lo acoten.
- El ajuste sobre datasets de personaje puede introducir sesgos de estilo y respuestas poco apropiadas para contextos profesionales.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de ajuste (no detalladas) antes de uso comercial.
- El recuento de parámetros de la API no está verificado; el dato de 1,88 B proviene de la model card del autor.
- No hay evidencia de que el modo thinking o el tool calling funcionen de forma fiable tras el ajuste de roleplay.
- Repositorio sin descargas ni "likes" en el momento de la consulta; no hay validación comunitaria del resultado de la cuantización.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Linaje upstream Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iMatrix: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset arskaz/Tsundere-AI: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset maomao88/anime-waifu-personality-chat-with-questions: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset beyoru/psychology-tsundere-goo: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
