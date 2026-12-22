# ggufvault/LFM3-Omni-2B-i1-GGUF

## Resumen

LFM3-Omni-2B-i1-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, preparada por el usuario ggufvault. El modelo original, desarrollado por LiquidAI, es un modelo omni de aproximadamente 2,17 mil millones de parametros que combina procesamiento de texto, vision y audio, incluyendo capacidad de speech-to-speech, disenado para despliegue en el borde (edge).

Esta ficha corresponde especificamente a los archivos GGUF con cuantizacion no lineal de tipo iMatrix (IQ4_NL, IQ4_XS e IQ3_M), generados con llama.cpp y protegidos con tensores Q8_0 en embeddings y salida. El objetivo de esta variante es permitir la ejecucion local del modelo multimodal en entornos con recursos limitados mediante Ollama, llama.cpp, LM Studio, Jan o Open WebUI.

Su relevancia actual radica en que ofrece un modelo omni (texto, vision y audio) de tamano compacto con soporte para ocho idiomas y un template de chat compatible con razonamiento y tool calling, lo que lo hace apto para prototipado rapido y despliegue en dispositivos de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (lfm3_omni) |
| Parametros totales | 2,17B (1.728.801.600 parametros de pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); los K-quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en un repo separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (tambien compatible con transformers) |

## Arquitectura y entrenamiento

La arquitectura declarada es Lfm3OmniForConditionalGeneration, identificada como lfm3_omni. El modelo es multimodal: el template de chat incluye tokens especiales para imagen, video, audio de entrada y audio de salida (audio_out), lo que confirma soporte de vision, audio y generacion de voz. No se dispone de informacion detallada sobre el numero de capas, atencion, mecanismo de fusion multimodal ni datos de entrenamiento del modelo base en la informacion proporcionada.

Respecto al proceso de cuantizacion, la model card indica que se empleo un corpus de calibracion denominado bartowski_v6 (GGUFVault v6 Hybrid, que mezcla chat, tool calling, codigo y chain-of-thought), compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se usaron los parametros --chunks 40 y --chunk 512, equivalentes a unos 20.480 tokens de calibracion. El perfil de cuantizacion es tensor-protected (sota_protect) con proteccion Q8_0 en tensores de salida y embeddings. Los valores por defecto de generacion del modelo base son temperature=0, top_k=1 y repetition_penalty=1.0.

## Capacidades

- Generacion de texto conversacional con template ChatML (Qwen / Thinking-Ready), con soporte de modo de razonamiento mediante etiquetas think y la variable enable_thinking del template.
- Procesamiento multimodal: entrada de imagen, video y audio, y salida de audio (speech-to-speech), segun los tokens especiales del template.
- Tool calling / function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Soporte multilingue en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Orientado a despliegue en el borde (edge) por su tamano compacto.
- Compatible con endpoints y con el ecosistema llama.cpp (Ollama, LM Studio, Jan, Open WebUI).

## Casos de uso

- Asistente de voz en el borde: el modelo puede recibir audio y generar audio de salida (speech-to-speech), lo que permite construir asistentes conversacionales locales en dispositivos con recursos limitados sin depender de la nube.
- Atencion al cliente automatizada: con el template ChatML y soporte multilingue en ocho idiomas, puede gestionar conversaciones multi-turno en varios idiomas; la longitud de contexto no esta disponible, por lo que habria que validarla antes de produccion.
- Descripcion de imagenes y video en local: los tokens de vision permiten integrar el modelo en pipelines de etiquetado o accesibilidad que procesen imagenes y video sin enviar datos a servicios externos.
- Agentes con tool calling: el formato `<tool_call>` con JSON permite conectar el modelo a funciones externas (APIs, busquedas, calculadoras) en flujos de varios pasos.
- Generacion de codigo asistida en IDE local: al estar cuantizado en GGUF y ser compatible con LM Studio y Ollama, puede ejecutarse en un portatil para autocompletado y explicacion de codigo.
- Prototipado de aplicaciones multimodales: gracias a la calibracion con mezcla de chat, tool calling, codigo y CoT, sirve para experimentar con agentes multimodales en entornos de desarrollo con GPU de consumo.
- Despliegue en dispositivos edge con poca VRAM: las variantes IQ3_M e IQ4_XS reducen el peso del modelo para ejecutarlo en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el corpus y los parametros de calibracion de la cuantizacion, no metricas de evaluacion del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia, un modelo de 2,17B en GGUF de 3 a 4 bits suele ocupar del orden de 1,5 a 2,5 GB, pero esta cifra no esta confirmada en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la informacion; el enfoque edge y las cuantizaciones IQ3_M/IQ4_XS sugieren viabilidad en GPU de consumo, pero sin datos oficiales.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, esta variante cuantizada se compara con el modelo base LiquidAI/LFM3-Omni-2B (mismos parametros, pesos sin cuantizar) y con la variante de K-quants estaticos ggufvault/LFM3-Omni-2B-GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M). No se han encontrado en la informacion otros modelos omni de tamano similar para comparar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/LFM3-Omni-2B-i1-GGUF | 2,17B | no disponible | IQ4_NL, IQ4_XS, IQ3_M | other | Hugging Face |
| LiquidAI/LFM3-Omni-2B | 2,17B | no disponible | pesos originales | other | Hugging Face |
| ggufvault/LFM3-Omni-2B-GGUF | 2,17B | no disponible | Q8_0, Q6_K, Q5_K_M, Q4_K_M | other | Hugging Face |

## Limitaciones y advertencias

- La licencia es "other": no se detallan los terminos en la informacion disponible, por lo que es necesario revisar la licencia del modelo base LiquidAI/LFM3-Omni-2B antes de cualquier uso comercial.
- Las cuantizaciones IQ3_M e IQ4_XS introducen perdida de precision respecto al modelo original; pueden degradar tareas sensibles como tool calling o razonamiento.
- No se ha publicado informacion sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto no esta disponible, lo que impide garantizar el rendimiento en conversaciones largas o documentos extensos.
- El soporte de audio y vision depende de que el runtime (llama.cpp/Ollama/LM Studio) implemente correctamente los tokens especiales del template; conviene validar la compatibilidad en la version concreta del runtime.
- El modelo esta orientado a edge y tiene 2,17B de parametros: su capacidad de razonamiento y conocimiento del mundo es limitada en comparacion con modelos de mayor tamano.
- Los valores por defecto de generacion (temperature=0, top_k=1) son deterministas; para tareas creativas habra que ajustarlos manualmente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variante de K-quants estaticos: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
