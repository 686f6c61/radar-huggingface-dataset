# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen

LFM3-Omni-2B-i1-GGUF es una cuantizacion en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, realizada por el usuario ggufvault con el metodo iMatrix de llama.cpp. El modelo base, desarrollado por Liquid AI, es un modelo de 2,17 mil millones de parametros con arquitectura `Lfm3OmniForConditionalGeneration` orientado a despliegue en el borde (edge) con capacidades de texto, vision y audio, incluyendo speech-to-speech.

Esta ficha cubre la version cuantizada en GGUF, pensada para ejecucion local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI. Incluye cuantizaciones no lineales compactas IQ4_NL, IQ4_XS e IQ3_M, con proteccion de tensores de salida y embeddings en Q8_0, calibradas sobre un corpus hibrido de chat, tool calling, codigo y chain-of-thought.

Es relevante ahora porque permite ejecutar un modelo omni (texto, vision y audio) de ~2B en hardware de consumo, algo poco habitual en modelos multimodales de este tamano, y con soporte multilingue en ocho idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3OmniForConditionalGeneration` (`lfm3_omni`), transformer multimodal |
| Parametros totales | 2,17B (1.728.801.600 segun metadatos del Hub; 2.17B segun la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF, iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M disponibles en repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `Lfm3OmniForConditionalGeneration` (`lfm3_omni`) de Liquid AI, disenada para procesar y generar texto, imagenes y audio, con soporte de speech-to-speech segun los tags del repositorio. La plantilla de chat es ChatML estilo Qwen, con soporte de modo thinking (etiquetas think) y de tool calling mediante bloques `<tool_call>`.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. Lo que si se documenta es el proceso de cuantizacion: se uso el metodo iMatrix de llama.cpp con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (~20.480 tokens de calibracion). Se aplico proteccion de tensores de salida y embeddings en Q8_0 (`sota_protect`).

## Capacidades

- Generacion de texto conversacional en ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano).
- Capacidades multimodales: vision (imagenes y video) y audio, incluyendo speech-to-speech.
- Soporte de tool calling / function calling mediante plantilla ChatML con bloques `<tool_call>`.
- Modo thinking opcional (etiquetas think), configurable en la plantilla Jinja2.
- Razonamiento multi-turno con plantilla de chat embebida en el GGUF (`--jinja`).
- Compatible con endpoints y runtimes de inferencia local (llama.cpp, Ollama, LM Studio, Jan, Open WebUI).
- Capacidad de generacion de audio de salida mediante el token `<|audio_out|>`.

## Casos de uso

- Asistente de voz en el borde: el modelo puede recibir audio y responder en audio (speech-to-speech) con ~2B de parametros, lo que permite integrarlo en dispositivos con recursos limitados para asistentes conversacionales offline.
- Atencion al cliente multimodal: gestion de conversaciones multi-turno con entrada de imagenes o audio (por ejemplo, capturas o mensajes de voz) gracias a los tokens de vision y audio de la plantilla.
- Traduccion y atencion multilingue: al cubrir ocho idiomas, es adecuado para chats de soporte o traduccion en entornos con usuarios de ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Agentes locales con tool calling: la plantilla soporta bloques `<tool_call>`, por lo que puede integrarse en flujos de agentes que invocan funciones o APIs en local sin depender de la nube.
- Prototipado de aplicaciones de vision en local: clasificacion o descripcion de imagenes y video en entornos de desarrollo con GPU de consumo, usando llama.cpp o LM Studio.
- Razonamiento asistido con modo thinking: activando `enable_thinking` en la plantilla, el modelo puede generar cadenas de razonamiento para tareas de matematicas o logica, util en entornos educativos o de analisis.
- Despliegue en CI/CD o entornos embebidos: al ser GGUF cuantizado (IQ3_M/IQ4), puede ejecutarse en contenedores o dispositivos con poca VRAM para tareas de generacion de texto y resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~2,17B de parametros, las cuantizaciones IQ4 (4 bits) ocupan del orden de 1,2-1,5 GB de pesos, e IQ3_M algo menos (~1 GB), mas el overhead de contexto y de los modulos de audio/vision.
- GPU recomendadas: no disponibles en la informacion; por tamano, cabe en GPU de consumo (por ejemplo, RTX 3060/4060 o superiores) segun el contexto y las modalidades activas.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4-8 GB de VRAM para cuantizaciones IQ4/IQ3, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo se posiciona en la categoria de modelos omni de ~2B con soporte de texto, vision y audio, pero no se han encontrado datos cuantitativos para comparar con alternativas concretas.

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-Omni-2B (este, GGUF) | 2,17B | no disponible | texto, vision, audio | other | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other`: no se especifican los terminos exactos en la informacion disponible; es necesario revisar la licencia del modelo base antes de uso comercial.
- La cuantizacion IQ3_M introduce perdida de precision frente al modelo base en safetensors; el rendimiento real de las versiones cuantizadas no esta documentado con benchmarks.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas para esta cuantizacion.
- La longitud de contexto no esta indicada, lo que limita la planificacion de despliegues con conversaciones largas.
- El soporte multimodal (audio y vision) depende de que el runtime de llama.cpp y la plantilla Jinja2 interpreten correctamente los tokens especiales; pueden existir diferencias entre runtimes.
- Los parametros reportados difieren ligeramente entre metadatos del Hub (1.728.801.600) y la model card (2.17B); conviene verificar el conteo real segun el archivo GGUF elegido.
- Uso en produccion: al ser una cuantizacion de terceros (ggufvault), no cuenta con el respaldo oficial de Liquid AI.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de cuantizaciones K-Quants: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
