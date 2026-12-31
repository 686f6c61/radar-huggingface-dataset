# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicado por el usuario ggufvault. Se trata de un modelo de generacion de texto y modalidades omni (audio, vision y speech-to-speech) orientado a despliegue en el borde (edge), con aproximadamente 2.170 millones de parametros y una arquitectura condicional propia del ecosistema Liquid (`Lfm3OmniForConditionalGeneration`).

La relevancia de esta version radica en que permite ejecutar el modelo base en entornos locales sin GPU de gran escala, mediante cuantizaciones estaticas K-Quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) generadas con llama.cpp y compatibles con Ollama, LM Studio, Jan y Open WebUI. El repositorio ocupa 5,8 GB y fue creado el 14 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026.

El modelo base soporta ocho idiomas (ingles, arabe, chino, frances, aleman, italiano, japones y coreano), plantilla de chat tipo ChatML con soporte opcional de modo de razonamiento, y llamadas a herramientas mediante bloques `<tool_call>`. La licencia es `other`, por lo que las condiciones de uso comercial deben consultarse en el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3OmniForConditionalGeneration` (`lfm3_omni`), modelo condicional multimodal de la familia Liquid/LFM3 |
| Parametros totales | 2,17 B (1.728.801.600 parametros segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M` (K-Quant estaticas); existe un repositorio aparte con iQuants ponderados `IQ4_NL`, `IQ4_XS`, `IQ3_M` |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base `LiquidAI/LFM3-Omni-2B`) |

## Arquitectura y entrenamiento

El modelo pertenece a la arquitectura `Lfm3OmniForConditionalGeneration`, etiquetada como `lfm3_omni`, que integra capacidades de texto, vision, audio y speech-to-speech en un unico modelo condicional. La plantilla de chat incrustada en el GGUF define tokens especiales para imagenes (`<|vision_start|><|image|><|vision_end|>`), video (`<|video|>`), audio de entrada (`<|audio|>`) y audio de salida (`<|audio_out|>`), lo que confirma el soporte multimodal nativo. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

En cuanto al proceso de cuantizacion, ggufvault empleo llama.cpp con conversion K-Quant estatica y un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT). El dataset de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat ChatML (Qwen / Thinking-Ready) fue copiada del modelo base y mide 13.512 caracteres. El `generation_config.json` del modelo base establece `temperature=0`, `top_k=1` y `repetition_penalty=1.0` como valores por defecto.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Entrada multimodal: imagenes, video y audio mediante tokens especiales de vision y audio.
- Salida de audio (speech-to-speech) mediante el token `<|audio_out|>`.
- Llamadas a herramientas y funciones (`<tool_call>` con JSON de nombre y argumentos).
- Modo de razonamiento opcional (parametros `enable_thinking` y `preserve_thinking` en la plantilla Jinja).
- Soporte multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Compatibilidad con flujos de agentes y razonamiento multi-paso (etiquetas think presentes en la plantilla).
- Orientado a despliegue en el borde (edge) por su tamano reducido.

## Casos de uso

- Atencion al cliente automatizada con voz: el modelo puede gestionar conversaciones de speech-to-speech usando entrada de audio (`<|audio|>`) y salida de audio (`<|audio_out|>`), lo que permite integrar telefonos o asistentes de voz en local.
- Asistentes de voz en dispositivos de borde: al pesar aproximadamente 2 GB en Q4_K_M, puede ejecutarse en mini-PC, Raspberry Pi o portatiles sin GPU dedicada, habilitando dictado, comandos por voz o resumen de audio en tiempo real.
- Analisis de imagenes y video en local: mediante los tokens de vision y video, permite describir imagenes, extraer texto (OCR ligero) o resumir fotogramas en pipelines de catalogacion sin enviar datos a la nube.
- Agentes con tool calling: el soporte de `<tool_call>` con JSON permite conectar el modelo a APIs externas (calendario, busqueda, base de datos) en aplicaciones de agentes locales desplegadas con Ollama o llama.cpp.
- Razonamiento matematico asistido: el modo de razonamiento (`enable_thinking`) y la calibracion con `openai/gsm8k` lo hacen adecuado para tutoria o resolucion paso a paso de problemas en entornos educativos sin conexion.
- Generacion y asistencia de codigo: la calibracion incluye `python_code_instructions_18k_alpaca`, por lo que puede usarse como asistente de autocompletado o explicacion de codigo en editores integrados (por ejemplo, mediante LM Studio o Jan).
- Traduccion y atencion multilingue: con ocho idiomas soportados, sirve para traduccion de conversaciones o atencion a usuarios en ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Prototipado de agentes omni en investigacion: al combinar vision, audio y texto en un unico GGUF de ~2 GB, es util para experimentos academicos de modelos multimodales en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada segun el tamano del repo de 5,8 GB y el peso de 2,17 B en K-Quant):
  - `Q8_0`: en torno a 2,5-3,0 GB de VRAM.
  - `Q6_K`: en torno a 2,0-2,5 GB.
  - `Q5_K_M`: en torno a 1,8-2,2 GB.
  - `Q4_K_M`: en torno a 1,5-1,8 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (por ejemplo RTX 3060, RTX 4060, RTX 4090); tambien A100, H100 o L40S para despliegues de mayor concurrencia, aunque el modelo es pequeno y aprovecha mejor GPUs de consumo.
- Cabe en GPU de consumo: si, en tarjetas con 2-4 GB de VRAM para cuantizaciones `Q4_K_M` a `Q8_0`, y tambien en CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (segun los tags y la model card); el pipeline del Hub es `text-generation` y la libreria indicada es `transformers`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/LFM3-Omni-2B-GGUF | 2,17 B | no disponible | other | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, llama.cpp, Ollama, LM Studio |
| LiquidAI/LFM3-Omni-2B (base) | 2,17 B | no disponible | other | safetensors | Hugging Face, transformers |
| ggufvault/LFM3-Omni-2B-i1-GGUF | 2,17 B | no disponible | other | GGUF (IQ4_NL, IQ4_XS, IQ3_M, ...) | Hugging Face |
| Otros modelos omni de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al tratarse de un modelo multilingue de 2,17 B, es esperable un rendimiento desigual entre idiomas (ingles mejor cubierto que arabe, coreano o japones), aunque no hay datos que lo confirmen.
- Riesgo de alucinacion: no se proporcionan metricas de fidelidad; como todo modelo de 2 B, la probabilidad de alucinacion en tareas complejas es alta y debe verificarse en produccion.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada, por lo que no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Restricciones de licencia: la licencia es `other`; las condiciones de uso comercial dependen de la licencia de `LiquidAI/LFM3-Omni-2B`, que debe revisarse antes de su uso en productos.
- Caveats de produccion: la cuantizacion K-Quant puede degradar ligeramente la calidad respecto al modelo base en `Q4_K_M` y `Q5_K_M`; el modo de razonamiento (`enable_thinking`) y el tool calling requieren plantilla Jinja (`--jinja` en llama.cpp) para funcionar correctamente.
- Idoneidad multimodal: el GGUF conserva los tokens especiales de vision y audio, pero la inferencia real de audio y vision depende del soporte del runtime (llama.cpp, Ollama, LM Studio) para esas modalidades; no se detalla que runtimes las habilitan completamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de iQuants: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
