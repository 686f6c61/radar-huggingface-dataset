# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el usuario ggufvault. El modelo base, desarrollado por LiquidAI, es un modelo omni de 2,17 mil millones de parametros que combina procesamiento de texto, audio, vision y speech-to-speech, disenado para despliegue en dispositivos edge. Esta version GGUF permite ejecutarlo localmente con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La relevancia de esta ficha radica en que ofrece una via practica para llevar un modelo omni de 2B a hardware de consumo mediante cuantizacion estatica K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El repositorio ocupa 5,8 GB e incluye el chat template ChatML de Qwen con soporte para razonamiento y tool calling, ademas de plantillas para entradas de imagen, video y audio.

El modelo soporta ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano) y esta pensado para casos de uso conversacionales con capacidad de function calling. Su licencia es "other", lo que exige revisar los terminos del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni), multimodal condicional |
| Parametros totales | 2,17B (1.728.801.600 segun metadatos del Hub) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes iMatrix en repositorio separado) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Lfm3OmniForConditionalGeneration, identificada como `lfm3_omni` y orientada a generacion condicional multimodal. La model card de esta version cuantizada no detalla la composicion interna del modelo base ni el numero de tokens de entrenamiento, por lo que no se dispone de esa informacion. Tampoco se indica si hubo etapas de RLHF o DPO.

El proceso de cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant. Para la calibracion se uso el corpus `bartowski_v6`, una mezcla hibrida de chat, tool calling, codigo y chain-of-thought compuesta por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). Los parametros de muestreo por defecto del modelo base son `temperature=0`, `top_k=1` y `repetition_penalty=1.0`.

## Capacidades

- Generacion de texto conversacional con chat template ChatML (Qwen / thinking-ready).
- Procesamiento multimodal: la plantilla admite marcadores para imagen, video y audio de entrada.
- Speech-to-speech y salida de audio mediante el marcador `<|audio_out|>`.
- Tool calling y function calling con el formato `<tool_call>` documentado en la model card.
- Modo de razonamiento opcional mediante `enable_thinking` y `preserve_thinking` en la plantilla Jinja2.
- Soporte multilingue en ocho idiomas.
- Compatibilidad con endpoints y despliegue local en runtimes basados en llama.cpp.

## Casos de uso

- Asistentes de voz en dispositivos edge: el modelo admite entrada de audio y salida speech-to-speech, lo que permite construir interfaces conversacionales en local sin depender de la nube.
- Atencion al cliente automatizada multilingue: con soporte para ocho idiomas y conversaciones multi-turno, puede gestionar interacciones en ingles, arabe, chino o europeos con un unico despliegue.
- Automatizacion de tareas con function calling: el formato `<tool_call>` permite integrar el modelo en agentes que invocan herramientas externas, APIs o bases de datos.
- Analisis de imagenes y video en local: los marcadores de vision permiten describir o resumir contenido visual en entornos con requisitos de privacidad.
- Razonamiento asistido con modo thinking: la plantilla permite activar cadenas de razonamiento para problemas de matematicas o logica antes de emitir la respuesta final.
- Prototipado en estaciones de trabajo: al caber en GPUs de consumo en cuantizacion Q4_K_M, es adecuado para desarrollo y pruebas de pipelines multimodales con Ollama o LM Studio.
- Integracion en Open WebUI o Jan: al estar disponible en GGUF, puede servir como backend local para interfaces de chat de codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el repositorio completo ocupa 5,8 GB. Como referencia orientativa, un modelo de 2,17B en Q8_0 suele requerir del orden de 2,5-3 GB de VRAM, y en Q4_K_M alrededor de 1,5-2 GB, aunque estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano del modelo y las cuantizaciones ofrecidas, es previsible que quepa en GPUs de consumo, pero el autor no publica requisitos minimos verificados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B-GGUF (este) | 2,17B | no disponible | audio, vision, speech-to-speech | other | GGUF, llama.cpp, Ollama, LM Studio |
| LFM3-Omni-2B (base) | 2,17B | no disponible | audio, vision, speech-to-speech | other | safetensors, transformers |
| ggufvault/LFM3-Omni-2B-i1-GGUF | 2,17B | no disponible | audio, vision, speech-to-speech | other | GGUF con iMatrix iQuants |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es "other"; es obligatorio revisar los terminos del modelo base LiquidAI/LFM3-Omni-2B antes de cualquier uso comercial.
- La model card no documenta sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad.
- No se indica la longitud de contexto del modelo, lo que limita el diseno de aplicaciones que requieran ventanas largas.
- El soporte multilingue se declara en ocho idiomas, pero no hay datos de calidad por idioma.
- La cuantizacion puede degradar el rendimiento respecto al modelo base en tareas sensibles, especialmente en modalidades de audio y vision.
- Los parametros de calibracion (unas 20.480 tokens) son limitados; conviene validar el comportamiento en el dominio concreto de uso.
- El repositorio de cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M, etc.) es un proyecto separado y no forma parte de este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de cuantizaciones iMatrix: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
