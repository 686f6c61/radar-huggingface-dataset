# ggufvault/tsundere-qwen3.5-2b-i1-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-i1-GGUF` es un repositorio de cuantizaciones GGUF en formato IQ (no lineal, con protección de tensores de salida y embeddings en `Q8_0`) del modelo ajustado `tinyopsec/tsundere-qwen3.5-2b`, cuya línea base es `Qwen/Qwen3.5-2B`. El modelo está especializado en conversación con personalidad "tsundere": roleplay y chat conversacional en inglés, derivado de varios datasets de chat de personalidad y anime. La cuantización la realiza ggufvault con calibración iMatrix sobre un corpus híbrido (chat, herramientas, código y cadena de pensamiento).

El interés práctico está en su tamaño reducido: 1,88 mil millones de parámetros permiten ejecutar el modelo en portátiles, GPUs de consumo y entornos sin GPU mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI. Aunque el modelo base anuncia una ventana de contexto de 262.144 tokens y una plantilla ChatML con soporte de tool calling, la utilidad real del ajuste se centra en diálogo de personalidad en inglés.

La relevancia ahora es doble: por un lado, ofrece un caso de uso muy específico y de nicho (compañía conversacional y roleplay) a un coste de cómputo mínimo; por otro, el repositorio demuestra un flujo de cuantización reproducible con protección de tensores sensibles y calibración estratificada, útil como referencia para quien quiera cuantizar sus propios ajustes LoRA/SFT de modelos Qwen3.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, clase `Qwen3_5ForCausalLM` (`qwen3_5_text`) |
| Parametros totales | 1,88B (según model card del repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens según model card del repositorio (contexto efectivo no verificado) |
| Tipos de cuantizacion | GGUF IQ4_NL, IQ4_XS, IQ3_M (cuantizaciones no lineales iMatrix); los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en un repositorio aparte |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (consumible por llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |
| Tamano del repositorio | 4,0 GB |
| Plantilla de chat | ChatML estilo Qwen, compatible con modo "thinking" y con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Modelo base | `tinyopsec/tsundere-qwen3.5-2b` (relación: cuantizado); línea base `Qwen/Qwen3.5-2B` |
| Calibración | Corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool calling, código, CoT) |
| Datasets del ajuste | `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions`, `beyoru/psychology-tsundere-goo` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3.5 (clase `Qwen3_5ForCausalLM`, identificador de arquitectura `qwen3_5_text`) con 1,88 mil millones de parámetros. El ajuste hereda la plantilla ChatML de Qwen y su codificación de tokens especiales, incluyendo tokens de visión en la plantilla Jinja (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque el repositorio se etiqueta como text-only y no se documenta el entrenamiento multimodal. La model card declara una ventana máxima de 262.144 tokens.

El ajuste sobre el modelo base se realizó mediante SFT y LoRA (etiquetas `lora`, `sft`) usando tres datasets de persona: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se documenta número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO. La cuantización i1-GGUF emplea cuantizaciones no lineales IQ con imatrix calibrada sobre un corpus híbrido de chat multi-turno, tool calling, código Python y matemáticas CoT (Bartowski `calibration_datav5.txt`, OpenHermes-2.5, GSM8K y alpaca de código), con protección de tensores de salida y embeddings en `Q8_0`.

## Capacidades

- Generación de texto conversacional en inglés con personalidad "tsundere": tono brusco, respuestas cortas y expresiones afectivas indirectas.
- Roleplay y chat multi-turno, con instrucciones de sistema para fijar el personaje.
- Soporte de tool calling / function calling mediante el formato `<tools>...</tools>` y `<tool_call>{...}</tool_call>` de la plantilla ChatML.
- Compatibilidad con modo "thinking" (plantilla declarada "Thinking-Ready" y etiquetas think).
- Razonamiento básico y matemáticas elementales: la calibración incorpora CoT y GSM8K, aunque no hay benchmarks que confirmen el rendimiento.
- Generación de código en grado limitado; no orientada a tareas complejas de programación.
- Sin capacidades documentadas de visión, audio ni agentes autónomos multi-paso.

## Casos de uso

- Compañía conversacional y roleplay local: el modelo mantiene conversaciones con un personaje definido por prompt de sistema y funciona en portátiles con cuantización IQ3_M (~1,5-2 GB de peso), sin conexión a la nube.
- Chatbots de personaje en aplicaciones de ocio: integración mediante Ollama o LM Studio con la plantilla ChatML y `--jinja` para fijar la personalidad y la memoria de conversación.
- Asistentes con voz local: al ser un modelo de 1,88B, puede ejecutarse simultáneamente con un TTS ligero en la misma GPU de consumo, ofreciendo latencias bajas en respuestas cortas típicas de este estilo.
- Ajuste fino adicional y experimentación: el repositorio sirve de base cuantizada para probar LoRA nuevos sobre Qwen3.5-2B con recursos limitados, reutilizando la plantilla y los tokens especiales de Qwen.
- Evaluación de cuantizaciones IQ frente a K-quants: el par de repositorios (i1-GGUF frente a GGUF estándar) permite comparar calidad y tamaño con el mismo modelo base en pruebas automáticas.
- Prototipos de tool calling en entornos embebidos: la plantilla documenta un formato de herramientas para modelos de menos de 2B, útil para validar flujos de function calling en dispositivos con poca VRAM, con la cautela de que la fiabilidad de este modelo en esa tarea no está verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni evaluaciones de calidad conversacional para el modelo ajustado ni para las cuantizaciones IQ.

## Requisitos de hardware

- VRAM estimada para inferencia según el formato cuantizado y el contexto: aproximadamente 1,5-2,0 GB para IQ3_M, 1,8-2,3 GB para IQ4_XS y 2,0-2,5 GB para IQ4_NL, sin contar la caché KV, que crece con la longitud de la secuencia.
- Con contexto largo (hasta 262.144 tokens) la caché KV puede superar ampliamente el tamaño de los pesos; el contexto largo completo no cabe en GPUs de consumo y requiere offload de memoria o limitar la ventana a unos pocos miles de tokens.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (GTX 1660, RTX 3060, RTX 4090 para contextos largos o lotes); también funciona en CPU con llama.cpp.
- Cabe en GPUs de consumo: sí, en prácticamente todas las RTX con 4 GB o más, y en Apple Silicon con 8 GB unificados.
- Opciones de despliegue: llama.cpp (con `--jinja` para la plantilla), Ollama, LM Studio, Jan y Open WebUI, tal como indica la model card.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos comparativos verificados con alternativas en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Especialidad | Datos de rendimiento |
|---|---|---|---|---|---|
| ggufvault/tsundere-qwen3.5-2b-i1-GGUF | 1,88B | 262.144 (declarado) | Apache 2.0 | Chat/roleplay en inglés | No disponible |
| tinyopsec/tsundere-qwen3.5-2b | 1,88B | No disponible en esta búsqueda | Apache 2.0 (heredada) | Chat/roleplay en inglés | No disponible |
| Qwen/Qwen3.5-2B | 2B (línea base) | No disponible en esta búsqueda | Apache 2.0 (heredada) | Modelo generalista | No disponible |
| ggufvault/tsundere-qwen3.5-2b-GGUF (Q4_K_M, Q5_K_M...) | 1,88B | 262.144 (declarado) | Apache 2.0 | Cuantizaciones K estándar del mismo ajuste | No disponible |

## Limitaciones y advertencias

- Sesgos de personalidad: el ajuste SFT sobre datasets de anime y "tsundere" impone un estilo de respuesta brusco y afectivo que puede resultar inadecuado en contextos profesionales o de atención al cliente.
- Riesgo de alucinación: modelo pequeño (1,88B) ajustado con SFT; es probable que invente hechos, fechas y citas, especialmente fuera del dominio conversacional.
- Idioma: etiquetado únicamente como inglés (`en`); el castellano no está declarado como soportado y su rendimiento en español no está verificado.
- Contexto: aunque la model card anuncia 262.144 tokens, no hay evidencias publicadas de que el ajuste conserve calidad en ventanas largas; además, la VRAM necesita crecer con la caché KV.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de personalidad (anime-waifu, Tsundere-AI) que pueden imponer restricciones adicionales sobre contenido o reventa.
- Compatibilidad de visión en plantilla: la plantilla Jinja incluye tokens de imagen y vídeo heredados de Qwen, pero el repositorio es text-only; esas capacidades no deben asumirse operativas.
- Cuantización IQ3_M: las cuantizaciones de 3 bits introducen pérdida de calidad; para producción conviene validar IQ4_NL o usar los K-quants del repositorio estándar.
- Fiabilidad de tool calling: no está verificada para este modelo ajustado; la plantilla admite herramientas, pero el comportamiento real puede ser inestable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Modelo base del ajuste: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Línea base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de cuantizaciones K-quants estándar: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Datasets usados: https://huggingface.co/datasets/arskaz/Tsundere-AI , https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions , https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- llama.cpp: https://github.com/ggml-org/llama.cpp
