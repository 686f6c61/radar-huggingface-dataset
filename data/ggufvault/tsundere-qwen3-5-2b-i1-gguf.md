# ggufvault/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-i1-GGUF` es un repositorio de cuantizaciones GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un ajuste fino con personalidad "tsundere" orientado a chat y roleplay, derivado a su vez de `Qwen/Qwen3.5-2B`. El modelo base tiene 1,88 mil millones de parámetros, arquitectura `Qwen3_5ForCausalLM` (`qwen3_5_text`) y una ventana de contexto declarada de 262.144 tokens. La cuantización la realiza ggufvault con el método iMatrix (perfil `sota_protect`, corpus de calibración `bartowski_v6`), dirigida a despliegue local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El problema que resuelve es doble: por un lado, ofrecer un personaje conversacional especializado en un formato ligero que quepa en GPU de consumo; por otro, hacerlo compatible con los runtimes GGUF más habituales sin necesidad de infraestructura de servidor. El repositorio se publica bajo licencia Apache 2.0 y está etiquetado únicamente para inglés.

Su relevancia ahora es práctica: el modelo original (tinyopsec) y las variantes K-quant estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) se distribuyen por separado, y esta edición i1 cubre el tramo de cuantizaciones más agresivas (IQ4_NL, IQ4_XS, IQ3_M) para escenarios con VRAM muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (familia `qwen3_5_text`), transformer decoder-only |
| Parámetros totales | 1,88 B |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | IQ4_NL, IQ4_XS, IQ3_M (perfil iMatrix / `sota_protect`, protección de tensores de salida y embeddings con Q8_0) |
| Idiomas soportados | inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con plantilla Jinja2 ChatML embebida en `tokenizer.chat_template`) |

Otros datos del repositorio: tamaño del repo 4,0 GB; pipeline `text-generation`; librería `transformers`; 3.157 descargas; creado el 20 de diciembre de 2026 y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia Qwen 3.5: un transformer decoder-only con atención causal estándar, identificado en los metadatos como `Qwen3_5ForCausalLM` con variante `qwen3_5_text`. La plantilla de chat es ChatML compatible con razonamiento (`Thinking-Ready`), copiada del modelo base `tinyopsec`, con tokens de parada `<|im_end|>` y `<|im_start|>`, y soporte de `--jinja` en llama.cpp.

Sobre el entrenamiento del modelo base, la información disponible indica que es resultado de SFT y LoRA sobre `Qwen/Qwen3.5-2B`, con datasets orientados a personalidad y conversación: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se especifican número de tokens de entrenamiento, composición exacta de las muestras ni si se usaron técnicas posteriores como DPO o RLHF.

La innovación técnica de este repositorio es la cuantización iMatrix de ggufvault con perfil `sota_protect`: se protegen los tensores de salida y de embeddings en Q8_0 mientras el resto se comprime con formatos IQ no lineales. El corpus de calibración es `bartowski_v6` (mezcla híbrida de chat, tool calling, código y chain-of-thought: `calibration_datav5.txt` de Bartowski + `teknium/OpenHermes-2.5` + `openai/gsm8k` + `iamtarun/python_code_instructions_18k_alpaca`). No se han publicado métricas de perplejidad ni comparativas cuantitativas de esta cuantización frente a las K-quants estándar.

## Capacidades

- Generación de texto conversacional de turno múltiple en inglés.
- Adopción de una personalidad "tsundere" mediante SFT/LoRA sobre el modelo Qwen 3.5 2B.
- Soporte de chat template ChatML con tokens `<|im_start|>` y `<|im_end|>`.
- Soporte de function calling / tool calling mediante bloque `<tools>` y `<tool_call>` en la plantilla Jinja, tal como documenta la model card.
- Compatibilidad con el modo de razonamiento de Qwen 3.5 (plantilla etiquetada como "Thinking-Ready").
- La plantilla Jinja incluida contiene lógica de conteo de imágenes y vídeos (`image_pad`, `video_pad`), aunque el repositorio no declara capacidades multimodales en sus etiquetas; debe considerarse un resto de la plantilla heredada y no una funcionalidad confirmada.
- Licencia permisiva Apache 2.0 que permite uso comercial.

## Casos de uso

- Chat de rol y entretenimiento en local: el modelo está afinado específicamente con datasets de personalidad tsundere, por lo que resulta adecuado para bots de conversación con personaje consistente ejecutados en un portátil con GPU de consumo mediante Ollama o LM Studio.
- Asistente personal con despliegue en dispositivo: gracias a los formatos IQ3_M e IQ4_XS (los más compactos del repo), puede ejecutarse en GPUs con 2-4 GB de VRAM ocupando poco espacio en disco, útil para apps de escritorio que corren el modelo junto al usuario.
- Integración en front-ends tipo Open WebUI o Jan: el GGUF incluye la plantilla Jinja embebida y tokens de parada definidos, por lo que funciona directamente en estas interfaces sin configuración adicional.
- Desarrollo de agentes ligeros con tool calling: la plantilla ChatML con bloque `<tools>` permite invocar funciones y encadenar llamadas en pipelines sencillos, ideal para prototipos de automatización donde no se necesita capacidad de razonamiento de modelos mayores.
- Investigación sobre personalidades y fine-tuning: sirve como material de referencia para reproducir pipelines SFT/LoRA sobre Qwen 3.5 2B y evaluar cómo afecta la cuantización IQ a un modelo de personaje.
- Servicio de chat de bajo coste en inglés: con 1,88 B de parámetros, es posible atender un volumen alto de peticiones por GPU (vLLM o llama.cpp server) en un solo nodo, a costa de la calidad general del modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente documenta el corpus de calibración y la metodología (iMatrix, `sota_protect`, Q8_0 en embeddings/salida), pero no ofrece valores de MMLU, HumanEval, GSM8K ni perplejidad para comparar las variantes IQ4_NL, IQ4_XS e IQ3_M.

## Requisitos de hardware

- VRAM estimada: no se indica explícitamente, pero al ser un modelo de 1,88 B parámetros, las cuantizaciones IQ4_XS/IQ4_NL ocupan aproximadamente 1,0-1,2 GB de pesos y la IQ3_M alrededor de 0,8-0,9 GB. La VRAM total necesaria depende de la longitud de contexto; con ventanas largas (hasta 262.144 tokens) el KV cache puede dominar el consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM para las variantes IQ4 con contextos moderados (RTX 3050, RTX 4050, RTX 4060). Para ventanas extensas se recomienda RTX 4090 o superior.
- Cabe en GPU de consumo: sí, todas las cuantizaciones del repo caben en GPUs de 4-8 GB (RTX 3050/3060/4060, Apple Silicon M1 o superior con memoria unificada).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; también es posible cargarlo con el motor `transformers` de Qwen si se convierte de vuelta, aunque el formato distribuido es GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` | 1,88 B | 262.144 | inglés | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M) |
| `ggufvault/tsundere-qwen3.5-2b-GGUF` (K-quants estándar) | 1,88 B | 262.144 | inglés | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) |
| `tinyopsec/tsundere-qwen3.5-2b` (modelo base) | 1,88 B | 262.144 | inglés | Apache 2.0 | safetensors (usado con transformers) |
| `Qwen/Qwen3.5-2B` (modelo original) | no disponible en la información | no disponible en la información | no disponible en la información | Apache 2.0 (según origen de la cadena) | safetensors |

La comparativa de rendimiento entre estas variantes no está disponible en la información proporcionada; las diferencias conocidas se limitan al formato de archivo y al rango de cuantización.

## Limitaciones y advertencias

- Riesgo de alucinación: al tratarse de un modelo de 1,88 B afinado para roleplay, no debe usarse como fuente fidedigna de información factual ni en tareas de razonamiento complejo.
- Sesgos: el dataset de entrenamiento (personajes tsundere, chats de "anime waifu") introduce de forma deliberada comportamientos estereotipados y una personalidad peculiar que puede resultar inadecuada en contextos profesionales.
- Idioma: solo se declara inglés. El rendimiento en castellano no está validado y probablemente será pobre, especialmente en un modelo afinado sobre datasets en inglés.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de SFT/LoRA (no declaradas en la ficha) y del modelo base Qwen para productos que distribuyan pesos derivados.
- La plantilla Jinja incluye lógica de imagen y vídeo heredada de la familia Qwen que probablemente no se ejecuta en esta variante; no debe asumirse capacidad multimodal.
- Las cuantizaciones IQ3_M reducen apreciablemente la calidad en modelos pequeños; en este tamaño los modelos de 2B son más sensibles a la compresión que los de 7B o más.
- Longitud real de contexto: aunque se declara 262.144 tokens, no hay evidencia en la información de que el modelo mantenga calidad en ventanas tan largas; en la práctica conviene limitarlo a longitudes mucho más cortas.
- No se ha verificado el recuento de parámetros según la política de la plataforma; las cifras (1,88 B) proceden del autor del repositorio.

## Enlaces

- Repositorio principal: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Modelo base: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Modelo original Qwen 3.5 2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variantes K-quants estándar: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `arskaz/Tsundere-AI`: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset `maomao88/anime-waifu-personality-chat-with-questions`: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset `beyoru/psychology-tsundere-goo`: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Dataset `teknium/OpenHermes-2.5`: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset `openai/gsm8k`: https://huggingface.co/datasets/openai/gsm8k
- Dataset `iamtarun/python_code_instructions_18k_alpaca`: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
