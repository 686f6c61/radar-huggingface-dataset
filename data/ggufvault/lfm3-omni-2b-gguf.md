# ggufvault/LFM3-Omni-2B-GGUF

## Resumen

LFM3-Omni-2B-GGUF es la version cuantizada en formato GGUF del modelo multimodal LiquidAI/LFM3-Omni-2B, publicada por el repositorio ggufvault. Se trata de un modelo de generacion de texto y modalidades "omni" (audio, vision y speech-to-speech) disenado por Liquid AI para despliegue en el borde (edge), con aproximadamente 2,17 mil millones de parametros totales y una arquitectura denominada `Lfm3OmniForConditionalGeneration` (`lfm3_omni`).

El modelo resuelve el problema de ejecutar un modelo multimodal de tamano contenido en hardware local o de borde, ofreciendo cuantizaciones estaticas K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp y compatibles con Ollama, LM Studio, Jan y Open WebUI. Su relevancia actual radica en que permite inferencia multimodal en ingles, arabe, chino, frances, aleman, italiano, japones y coreano sin depender de infraestructura en la nube.

La ficha cubre exclusivamente los datos disponibles en la informacion proporcionada; los aspectos no documentados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3OmniForConditionalGeneration (`lfm3_omni`) |
| Parametros totales | 1.728.801.600 (metadatos Hub) / 2,17B segun la model card |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants estaticos); variantes iMatrix iQuant (IQ4_NL, IQ4_XS, IQ3_M, etc.) en repositorio separado |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko |
| Licencia | other |
| Formato de pesos | GGUF (tambien transformadores; repo base en formato original) |

## Arquitectura y entrenamiento

La arquitectura es `Lfm3OmniForConditionalGeneration` (`lfm3_omni`), un modelo multimodal de Liquid AI orientado a tareas "omni": texto, vision, audio y speech-to-speech. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles. El modelo base es LiquidAI/LFM3-Omni-2B y esta version es una conversion cuantizada mediante llama.cpp con cuantizaciones estaticas K-quant.

La cuantizacion se realizo con un corpus de calibracion denominado `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y cadena de pensamiento), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parametros `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens de calibracion). La plantilla de chat es ChatML (Qwen / Thinking-Ready) copiada del modelo base, con tokens EOS `<|im_end|>` y `<|im_start|>`, y soporta etiquetas think para modo razonamiento.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de vision: la plantilla admite marcadores `<|vision_start|><|image|><|vision_end|>` y `<|video|>`.
- Procesamiento de audio: admite marcadores de entrada de audio y salida `<|audio_out|>`, lo que habilita speech-to-speech.
- Soporte de tool calling / function calling mediante el bloque `<tool_call>` y el campo `# Tools` en el prompt de sistema.
- Modo razonamiento (thinking) mediante las etiquetas think, activable con `enable_thinking`.
- Capacidades multilingues en ocho idiomas: ingles, arabe, chino, frances, aleman, italiano, japones y coreano.
- Orientado a despliegue en el borde (edge) por su tamano reducido y sus cuantizaciones.

## Casos de uso

- Asistentes de voz en dispositivos locales: al soportar audio de entrada y salida (speech-to-speech), el modelo puede gestionar conversaciones habladas en el dispositivo sin enviar datos a la nube.
- Atencion al cliente multilingue: con ocho idiomas soportados y plantilla ChatML, puede atender usuarios en ingles, arabe, chino, frances, aleman, italiano, japones o coreano desde una unica instancia.
- Agentes con function calling: el formato `<tool_call>` permite integrar el modelo en flujos de agentes que invocan APIs o herramientas externas.
- Analisis de imagenes en el borde: los marcadores de vision permiten describir o clasificar imagenes localmente en equipos con recursos limitados.
- Razonamiento asistido con modo thinking: la plantilla permite activar el modo de razonamiento para tareas que requieren pasos intermedios (matematicas, logica).
- Despliegue en estaciones de trabajo sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo con llama.cpp, Ollama o LM Studio en CPU o en GPU de consumo.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de GGUF en LM Studio y Jan facilita pruebas locales de prototipos de chat, vision y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes para el modelo cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el tamano del repositorio es de 5,8 GB, lo que da una referencia del almacenamiento total de cuantizaciones.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; el repo se promociona para despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiquidaAI/LFM3-Omni-2B (base) | ~2,17B | no disponible | texto, vision, audio, speech-to-speech | other | Hugging Face |
| ggufvault/LFM3-Omni-2B-GGUF (esta ficha) | ~1,73B (metadatos Hub) / 2,17B (model card) | no disponible | texto, vision, audio, speech-to-speech | other | Hugging Face |
| ggufvault/LFM3-Omni-2B-i1-GGUF | no disponible | no disponible | texto, vision, audio | other | Hugging Face |

No se dispone de datos de rendimiento comparativo ni de otros modelos de la misma categoria en la informacion proporcionada; la comparativa se limita a los repositorios relacionados citados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alulcinacion: no cuantificado en la informacion proporcionada; como modelo generativo de ~2B, debe validarse en produccion.
- Limitaciones de contexto: la longitud de contexto no se documenta en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- Restricciones de licencia: licencia "other", sin detalles de uso comercial en la informacion proporcionada; es necesario revisar los terminos de la licencia del modelo base LiquidAI/LFM3-Omni-2B antes de un uso comercial.
- Discrepancia de parametros: los metadatos del Hub indican 1.728.801.600 parametros mientras que la model card dice 2,17B; conviene verificar antes de dimensionar el despliegue.
- Dependencia de la plantilla ChatML (Qwen): el rendimiento puede degradarse si el cliente no respeta los tokens `<|im_start|>` y `<|im_end|>` o el formato `<tool_call>`.
- Cuantizacion: las cuantizaciones K-quant introducen perdida de precision frente al modelo base; las variantes Q4_K_M y Q5_K_M son las mas agresivas y pueden afectar a tareas multimodales sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/LFM3-Omni-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Repositorio de variantes iMatrix iQuant: https://huggingface.co/ggufvault/LFM3-Omni-2B-i1-GGUF
- Perfil del autor de la cuantizacion: https://huggingface.co/ggufvault
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
