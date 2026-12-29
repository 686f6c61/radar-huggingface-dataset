# ggufvault/tsundere-qwen3.5-2b-GGUF

## Resumen

`ggufvault/tsundere-qwen3.5-2b-GGUF` es la version cuantizada en formato GGUF del modelo `tinyopsec/tsundere-qwen3.5-2b`, un modelo de lenguaje de 1,88 mil millones de parametros afinado para conversacion con personalidad "tsundere" y roleplay. Lo publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante `llama.cpp`, sin modificar el entrenamiento. El linaje ascendente es `Qwen/Qwen3.5-2B`, de ahi la arquitectura `Qwen3_5ForCausalLM` y la plantilla de chat ChatML.

El modelo resuelve un caso muy concreto: desplegar localmente un asistente conversacional con un tono de personaje definido, en equipos modestos, aprovechando la ventana de contexto de 262.144 tokens que hereda de la familia Qwen3.5. La licencia Apache 2.0 y la disponibilidad en Q8_0, Q6_K, Q5_K_M y Q4_K_M lo hacen util para prototipos de personajes, bots de chat y pruebas de roleplay sin depender de APIs externas.

Su relevancia ahora es practica: permite ejecutar un modelo de 1,88 B parametros con contexto muy largo en CPU, GPU de consumo o incluso movil mediante Ollama, llama.cpp o LM Studio, con una huella de disco de 6,7 GB para el repositorio completo. No obstante, se trata de un afinado de nicho con datos de entrenamiento limitados a tres datasets de tematica anime/tsundere y solo idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (`qwen3_5_text`), transformer decoder-only |
| Parametros totales | 1,88 B (segun la model card del cuantizador) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF separado |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); compatible con transformers via libreria `transformers` y plantilla Jinja embebida |
| Tamano del repositorio | 6,7 GB |
| Plantilla de chat | ChatML (Qwen / Thinking-ready), 7.755 caracteres, compatible con `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen3.5 (`Qwen3_5ForCausalLM`), con 1,88 B de parametros y una ventana de contexto maxima de 262.144 tokens. La plantilla de chat es ChatML con soporte de bloque de herramientas y de contenido multimodal en la plantilla Jinja (imagen y video con tokens `<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`), aunque el modelo publicado solo declara texto y el pipeline es `text-generation`; no hay evidencia en la informacion disponible de que el afinado conserve capacidades de vision.

El proceso de entrenamiento del modelo original `tinyopsec/tsundere-qwen3.5-2b` se describe con las etiquetas `lora` y `sft` (supervised fine-tuning con LoRA) sobre tres datasets: `arskaz/Tsundere-AI`, `maomao88/anime-waifu-personality-chat-with-questions` y `beyoru/psychology-tsundere-goo`. No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si hubo fases de RLHF o DPO. Este repositorio es exclusivamente un paso de cuantizacion: la calibracion de las K-Quants usa el corpus `bartowski_v6` del cuantizador (mezcla de `calibration_datav5.txt` de Bartowski, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`), orientada a chat multiturno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional con personalidad "tsundere" y roleplay, entrenada mediante SFT con LoRA sobre datasets especificos de ese personaje.
- Chat multiturno con ventana de contexto de hasta 262.144 tokens, adecuada para conversaciones largas con historial extenso.
- Soporte de tool calling / function calling mediante bloque `<tools>` y `<tool_call>` en la plantilla ChatML (documentado en la model card).
- Encabezado "Thinking-ready": la plantilla de chat esta preparada para bloques de razonamiento de la familia Qwen, aunque la model card no documenta ejemplos especificos de modo thinking en este afinado.
- Generacion de codigo y matematicas basicas de forma incidental, heredada del modelo Qwen3.5-2B de base; no es una capacidad entrenada explicitamente en este afinado.
- Multilingue: no. La model card declara unicamente ingles.

## Casos de uso

- Bots de personaje para comunidades de anime y roleplay: el afinado SFT sobre datasets de tsundere produce respuestas con el registro de personaje esperado; su tamano de 1,88 B permite ejecutarlo en un portatil con Ollama o LM Studio y responder con latencia baja en GPU de consumo.
- Asistentes conversacionales locales con contexto largo: gracias a la ventana de 262.144 tokens, el modelo puede mantener el historial de una sesion extensa sin truncar; es util en demos offline, prototipos educativos o entornos sin acceso a APIs en la nube.
- Integracion en Open WebUI o Jan como modelo personal de chat: el repositorio incluye plantilla Jinja compatible con `--jinja`, por lo que se puede cargar directamente como modelo GGUF con soporte de herramientas.
- Pruebas de tool calling en pipelines de agentes locales: la plantilla ChatML incluye bloque `<tools>` y formato `<tool_call>`, lo que permite experimentar con llamadas a funciones en llama.cpp o servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Evaluacion comparativa de tecnicas de cuantizacion: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M en el mismo repo, sirve para medir la perdida de calidad conversacional entre niveles de cuantizacion en un modelo de 1,88 B.
- Generacion de dialogos sinteticos para data augmentation en ingles: el modelo puede producir respuestas estilo personaje para construir datasets de entrenamiento o evaluacion de chatbots con tono controlado.
- Base para afinados secundarios: al estar bajo Apache 2.0, se puede usar como punto de partida para nuevos SFT o LoRA en otros personajes o dominios, partiendo del linaje Qwen3.5-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica el corpus de calibracion usado para generar las K-Quants y no aporta metricas (MMLU, HumanEval, GSM8K ni evaluaciones de chat/roleplay) del modelo afinado ni de sus cuantizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB para Q8_0, 1,6 GB para Q6_K, 1,4 GB para Q5_K_M y 1,2 GB para Q4_K_M (estimaciones a partir de 1,88 B parametros; la model card no publica cifras verificadas).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar Q4_K_M o Q5_K_M con holgura; RTX 3060 12 GB, RTX 4060, RTX 4070 y RTX 4090 son sobredimensionadas para este tamano y permitirian contextos muy largos en memoria.
- Cabe en GPU de consumo: si, incluidas integradas modestas (por ejemplo iGPU con memoria unificada) o incluso CPU en cuantizaciones Q4_K_M, gracias a los 1,88 B parametros.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidores compatibles con la API de OpenAI (tag `endpoints_compatible`). El repo tambien es compatible con la libreria `transformers` y `--jinja`.
- Latencia y throughput: no se han publicado mediciones en la informacion disponible. El contexto maximo de 262.144 tokens puede consumir memoria adicional significativa por la cache KV si se usa a tope; conviene limitar el contexto en produccion segun VRAM disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ggufvault/tsundere-qwen3.5-2b-GGUF` | 1,88 B | 262.144 | Roleplay tsundere en ingles | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) y variante IQ en repo i1-GGUF |
| `tinyopsec/tsundere-qwen3.5-2b` | 1,88 B (inherited) | 262.144 (inherited) | Mismo afinado en pesos originales | Apache 2.0 | Safetensors/transformers (probable, no detallado en la informacion) |
| `Qwen/Qwen3.5-2B` | 2 B (aprox., segun nombre) | 262.144 | Base generalista multilingue | Apache 2.0 (heredada; confirmar en model card del base) | Pesos oficiales Qwen |
| `ggufvault/tsundere-qwen3.5-2b-i1-GGUF` | 1,88 B | 262.144 | Mismo afinado en cuantizacion iMatrix/IQ | Apache 2.0 | GGUF con IQ4_NL, IQ4_XS, IQ3_M |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada. En terminos funcionales, este afinado prioriza personaje sobre capacidades generales; el modelo base Qwen3.5-2B ofrece mejor rendimiento multilingue y de tareas generales, pero carece del tono tsundere.

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente `en`. El modelo no esta adaptado para castellano ni para otros idiomas y puede degradar la calidad de forma notable fuera del ingles.
- Riesgo de alucinacion: al ser un afinado de roleplay sobre 1,88 B parametros, es previsible que invente datos y no sea fiable en tareas factuales, matematicas complejas o codigo de produccion sin validacion humana.
- Sesgos del dataset: los tres datasets de entrenamiento (`Tsundere-AI`, `anime-waifu-personality-chat-with-questions`, `psychology-tsundere-goo`) imponen un estilo de personaje marcado y puede reforzar estereotipos de genero o de personajes de anime; no es adecuado para asistentes profesionales sin un system prompt neutro o un re-ajuste.
- Contexto declarado de 262.144 tokens: aunque la arquitectura lo soporta, la calidad efectiva en prompts muy largos no esta evaluada en la model card; ademas, usar el contexto maximo dispara el consumo de VRAM por la cache KV.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las licencias de los datasets de entrenamiento de terceros (no detalladas) si se redistribuye el modelo.
- La model card indica compatibilidad con contenido multimodal en la plantilla Jinja, pero el pipeline declarado es `text-generation`; no asumir soporte real de imagen o video en este afinado.
- El recuento de parametros (1,88 B) procede de la model card del cuantizador y no ha sido verificado independientemente.
- El repositorio incluye cuatro niveles de cuantizacion; usar Q4_K_M o inferior puede afectar la coherencia del personaje en conversaciones largas.

## Enlaces

- Modelo GGUF principal: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-GGUF
- Modelo base afinado: https://huggingface.co/tinyopsec/tsundere-qwen3.5-2b
- Linaje Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante iMatrix/IQuants: https://huggingface.co/ggufvault/tsundere-qwen3.5-2b-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset `arskaz/Tsundere-AI`: https://huggingface.co/datasets/arskaz/Tsundere-AI
- Dataset `maomao88/anime-waifu-personality-chat-with-questions`: https://huggingface.co/datasets/maomao88/anime-waifu-personality-chat-with-questions
- Dataset `beyoru/psychology-tsundere-goo`: https://huggingface.co/datasets/beyoru/psychology-tsundere-goo
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Assets de marca del cuantizador: https://huggingface.co/datasets/ggufvault/brand-assets
