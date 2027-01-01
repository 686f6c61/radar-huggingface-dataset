# ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-GGUF es la version cuantizada en formato GGUF del modelo Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B, publicada por el usuario ggufvault el 29 de diciembre de 2026. Se trata de una destilacion multimodal (image-text-to-text) de 9.197.093.888 parametros construida sobre la arquitectura Qwen3_5ForConditionalGeneration, con linaje ascendente en unsloth/Qwen3.5-9B. El modelo combina capacidades de vision (proyeccion mmproj), razonamiento con etiquetas think, generacion de codigo y soporte de function calling, todo ello empaquetado para ejecutarse en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia radica en que permite desplegar localmente un modelo multimodal de casi 9.200 millones de parametros con licencia Apache 2.0, sin dependencias de API externas. La cuantizacion estatica (Q8_0, Q6_K, Q5_K_M, Q4_K_M) reduce el peso del repositorio a 32,3 GB en total, con variantes individuales ajustables a GPUs de consumo. El modelo esta orientado a conversacion multilingue (ingles, chino, coreano, japones, espanol y ruso), con una plantilla ChatML compatible con modo razonamiento y un template Jinja2 que admite imagenes y videos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision mmproj) |
| Parametros totales | 9.197.093.888 (aproximadamente 9,65B segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas); IQ4_NL, IQ4_XS, IQ3_M, etc. en el repo i1-GGUF |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con fichero mmproj para la torre de vision) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, un transformer autoregresivo con encoder de vision separado (mmproj) para tareas image-text-to-text. El linaje es una destilacion que parte de DeepSeek-V4-Pro sobre la base Qwen3.5-9B de unsloth, combinando tecnicas de distillation, SFT y RL con GSPO. La plantilla de chat es ChatML con soporte de thinking mode y de function calling, e incluye tokens especiales para imagenes y video (`<|vision_start|>`, `<|image_pad|>`, `<|vision_end|>`, `<|video_pad|>`).

La calibracion de las cuantizaciones estaticas emplea el corpus bartowski_v6 Hybrid (chat, tool, code y CoT), combinando Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratifica conversacion multi-turno, function calling, razonamiento matematico y fragmentos de codigo, lo que busca preservar precision en tareas heterogeneas tras la cuantizacion.

## Capacidades

- Generacion de texto multilingue en ingles, chino, coreano, japones, espanol y ruso.
- Razonamiento paso a paso mediante etiquetas think (modo thinking-ready en la plantilla ChatML).
- Vision: entrada de imagenes y video a traves del proyector mmproj y tokens especiales de vision.
- Tool calling y function calling con bloques `<tool_call>` y seccion `# Tools` en el prompt.
- Razonamiento multi-paso y uso como agente conversacional.
- Generacion de codigo en multiples lenguajes.
- Matemáticas y resolucion de problemas tipo GSM8K.
- Destilacion de capacidades de DeepSeek-V4-Pro sobre base Qwen3.5-9B.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML lista para produccion, soporta system prompts extensos y puede incorporar imagenes que envie el usuario (capturas de error, productos) gracias a la torre de vision.
- Analisis de imagenes en aplicaciones de accesibilidad: describir capturas o fotos enviadas por el usuario y generar respuestas textuales en castellano, coreano, japones o cualquier idioma de los seis soportados.
- Asistentes de codigo locales en IDE: el soporte de function calling y el bloque `<tool_call>` permiten integrarlo en herramientas tipo Continue o Aider que invoquen herramientas de compilacion o de ejecucion de tests en pipelines locales.
- Razonamiento matematico asistido: el modo thinking con etiquetas think y el entrenamiento con GSM8K lo hacen adecuado para tutoria paso a paso que muestre el razonamiento antes de la respuesta final.
- Chatbot de documentacion tecnica en espanol: con licencia Apache 2.0, un equipo puede desplegarlo en Ollama o LM Studio para consultas sobre manuales internos sin enviar datos a terceros.
- Generacion de codigo en CI/CD: integrado via llama.cpp con plantilla `--jinja`, puede producir parches sugeridos y describir cambios en revisiones automaticas, aunque conviene validar siempre el codigo generado.
- Prototipado de agentes con herramientas: la plantilla soporta listas de herramientas JSON y la respuesta estructurada en `<tool_call>`, lo que simplifica implementar agentes que consulten APIs internas.
- Transcripcion y descripcion de video: los tokens `<|video_pad|>` permiten alimentar clips cortos al modelo para generar resumenes en texto.

## Benchmarks y rendimiento

No se han publicado resultados numericos concretos de benchmarks en la informacion disponible. La model card remite a la figura `qwen3.5_small_size_score.png` del modelo base unsloth/Qwen3.5-9B, sin desglosar las cifras de MMLU, HumanEval, GSM8K u otras pruebas, por lo que no se pueden reproducir aqui de forma fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-11 GB con Q8_0, 7-8 GB con Q6_K, 6-7 GB con Q5_K_M y 5-6 GB con Q4_K_M; hay que anadir memoria para el contexto y, si se usa vision, el fichero mmproj.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S 48 GB para servido a produccion; RTX 4090 24 GB o RTX 5090 para cuantizaciones altas con contexto largo.
- Cabe en GPU de consumo: si, en GPUs con 8 GB o mas para Q4_K_M y Q5_K_M; 12 GB o mas para Q6_K; 16 GB o mas para Q8_0 con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y servidor compatible con la API de OpenAI (endpoints_compatible en los tags). No se indica soporte nativo de vLLM y TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad como GGUF |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B (esta ficha) | ~9,2B | no disponible | si (mmproj) | Apache 2.0 | si (varios quants) |
| unsloth/Qwen3.5-9B (modelo base) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B | ~9,2B | no disponible | si (segun pipeline image-text-to-text) | Apache 2.0 | origen de la cuantizacion |
| ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF | ~9,2B | no disponible | si | Apache 2.0 | quants i1 (IQ4_NL, IQ4_XS, IQ3_M, etc.) |

No se han aportado en la informacion disponible datos comparativos de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Puede alucinar contenido, especialmente en preguntas factuales de nicho; verificar siempre en aplicaciones criticas.
- Todas las cuantizaciones introducen perdida de precision frente al modelo en bf16, mayor en Q4_K_M que en Q8_0.
- La longitud de contexto exacta no esta documentada en la informacion disponible, por lo que no se puede planificar presupuesto de contexto con precision.
- No se han publicado evaluaciones especificas de sesgo; al estar entrenado sobre datos multilingues y destilado de DeepSeek-V4-Pro, puede heredar sesgos del profesor y de la base Qwen3.5.
- Aunque la licencia es Apache 2.0, conviene revisar tambien los terminos del modelo base Jackrong y de unsloth/Qwen3.5-9B antes de uso comercial, por si anaden restricciones adicionales.
- El soporte de video se limita a clips cortos por las propias limitaciones de contexto y del tokenizador `<|video_pad|>`.
- Para uso en produccion se recomienda evaluar con un conjunto propio antes de sustituir a un modelo greater, y usar variantes Q6_K o Q8_0 si la precision es critica.
- El modelo se publica el 29 de diciembre de 2026 y se actualiza el mismo dia; el numero de descargas es bajo (2.465) y la comunidad puede no haberlo validado exhaustivamente.

## Enlaces

- Hugging Face: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Jackrong/DeepSeek-V4-Pro-Qwen3.5-9B
- Linaje ascendente: https://huggingface.co/unsloth/Qwen3.5-9B
- Variante i1-GGUF: https://huggingface.co/ggufvault/DeepSeek-V4-Pro-Qwen3.5-9B-i1-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
