# aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-ios

## Resumen

Ultravox v0.5 Llama 3.2 1B — Core ML (iOS) es una conversión a Apple Core ML del modelo multimodal `fixie-ai/ultravox-v0_5-llama-3_2-1b`, publicada por el usuario aoiandroid y utilizada por la aplicación TranslateBlue para traducción de voz a texto y comprensión de audio en dispositivo. El modelo combina un codificador de audio Whisper Large v3 Turbo con un proyector multimodal y un decodificador Llama 3.2 1B Instruct, lo que permite alimentar audio directamente a un LLM de texto para tareas de ASR, traducción de voz y comprensión de audio.

La relevancia de esta conversión radica en que empaqueta todo el pipeline en artefactos Core ML optimizados para iOS (`.mlmodelc` y `.mlpackage`) con compresión de pesos de 8 bits y cableado de KV-cache con estado, de modo que la inferencia puede ejecutarse localmente en dispositivos Apple sin depender de la nube. El repositorio ocupa 5,8 GB e incluye el codificador de audio, el decodificador multimodal, el tokenizador y manifiestos de formas de entrada.

Se trata de un artefacto de despliegue derivado, no de un modelo entrenado desde cero: la arquitectura, los datos de entrenamiento y las capacidades heredan del modelo base de Fixie AI, mientras que esta versión aporta exclusivamente la exportación a Core ML y la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal audio-texto: codificador Whisper Large v3 Turbo + proyector + decodificador Llama 3.2 1B Instruct (transformer) |
| Parametros totales | No disponible (el decodificador es Llama 3.2 1B; el codificador de audio y el proyector no especifican recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresion de pesos w8 (8 bits, paletizada/cuantizada) en codificador y decodificador |
| Idiomas soportados | No disponible (el modelo base declara multilingue; el repositorio no lista idiomas) |
| Licencia | Llama 3.2 Community License Agreement (decodificador) + MIT (proyector Ultravox y Whisper) |
| Formato de pesos | Core ML: `.mlmodelc` (compilado iOS) y `.mlpackage`; tokenizer.json y manifiestos JSON |
| Tamano del repositorio | 5,8 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | fixie-ai/ultravox-v0_5-llama-3_2-1b |

## Arquitectura y entrenamiento

La arquitectura es un ensamblaje multimodal de tres piezas. El codificador de audio es Whisper Large v3 Turbo de OpenAI (licencia MIT), exportado como `AudioEncoder-ios.mlmodelc` con compresion w8 y MIL de texto. El proyector multimodal de Ultravox v0.5 (Fixie AI, MIT) transforma las representaciones de audio al espacio de embeddings del LLM. El decodificador es Llama 3.2 1B Instruct de Meta, exportado como `UltravoxLlamaKVCache.mlpackage` con KV-cache con estado y cuantizacion w8, lo que evita recalcular el contexto en cada paso de generacion.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO; esos datos corresponden a la model card de `fixie-ai/ultravox-v0_5-llama-3_2-1b`, no incluida en la informacion proporcionada. La innovacion tecnica de esta version es exclusivamente de despliegue: exportacion a Core ML con pesos de 8 bits, KV-cache con estado y manifiestos de formas dinamicas para ejecucion en iOS.

## Capacidades

- Reconocimiento automatico de voz (ASR) a partir de audio de entrada, segun el pipeline declarado.
- Traduccion de voz (speech-translation), etiqueta explicita del repositorio.
- Comprension de audio en formato audio-texto-a-texto (`audio-text-to-text`), es decir, preguntas y respuestas sobre contenido hablado.
- Generacion de texto y razonamiento heredados del decodificador Llama 3.2 1B Instruct.
- Inferencia en dispositivo en iOS mediante Core ML, sin conexion a red.
- Soporte de tool calling, agentes, vision, audio bidireccional o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Traduccion de voz en tiempo real en aplicaciones moviles: el pipeline recibe audio del microfono, lo codifica con Whisper Large v3 Turbo y genera la traduccion con el decodificador Llama 3.2 1B, todo en el dispositivo. Es el caso de uso declarado por TranslateBlue.
- Subtitulado y transcripcion offline: grabaciones de reuniones o notas de voz procesadas localmente en iPhone o iPad sin enviar audio a servidores, util en entornos con requisitos de privacidad.
- Asistentes de voz sin conexion: integracion en apps iOS que necesitan dictado, comandos por voz o resumenes de audio cuando no hay conectividad.
- Accesibilidad: transcripcion en directo de conversaciones para personas con dificultades auditivas, aprovechando la ejecucion local y la baja latencia de Core ML en Apple Silicon.
- Comprension de audio para busqueda: indexar contenido hablado (podcasts, clases) y responder preguntas sobre el mediante el formato audio-texto-a-texto.
- Prototipado de pipelines de voz en Apple: validar la cadena Whisper + proyector + LLM antes de escalar a un modelo mayor, usando el mismo formato de manifiestos y KV-cache.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio pesa 5,8 GB en disco; con pesos w8 el modelo esta disenado para ejecutarse en dispositivos Apple con Neural Engine y GPU integrada.
- GPU recomendadas: no disponible para CUDA; el artefacto es Core ML y no esta pensado para A100, H100 ni RTX 4090.
- Cabe en dispositivos iOS de gama alta con Apple Silicon (iPhone/iPad recientes); no se especifican modelos minimos ni RAM requerida.
- Opciones de despliegue: Core ML en iOS (`.mlmodelc`/`.mlpackage`). No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y el formato Core ML no es directamente compatible con esas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-ios | Llama 3.2 1B + Whisper Large v3 Turbo (total no disponible) | No disponible | Core ML (w8) | Llama 3.2 + MIT | Hugging Face, 5 descargas |
| fixie-ai/ultravox-v0_5-llama-3_2-1b | Llama 3.2 1B + Whisper (total no disponible) | No disponible | Safetensors (formato base no detallado) | Llama 3.2 + MIT | Hugging Face (modelo base) |
| openai/whisper-large-v3-turbo | No disponible | No disponible | Safetensors / Core ML en otras conversiones | MIT | Hugging Face |

La comparativa se limita a los componentes citados en la model card; no se dispone de datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Es una conversion de despliegue: cualquier limitacion del modelo base Ultravox v0.5 y de Llama 3.2 1B (alucinaciones, sesgos, errores en audio ruidoso) se hereda sin cambios.
- La licencia Llama 3.2 Community License Agreement impone restricciones de uso comercial y requiere cumplir la Acceptable Use Policy de Meta; el proyector y Whisper son MIT, pero el conjunto queda sujeto a la licencia mas restrictiva.
- La cuantizacion w8 puede degradar la precision respecto al modelo base en fp16/bf16; no se han publicado evaluaciones de esa perdida.
- No hay informacion sobre longitud de contexto, idiomas soportados ni latencia, lo que dificulta planificar produccion.
- El formato Core ML limita el despliegue a ecosistema Apple; no es portable a servidores Linux con GPU NVIDIA.
- El repositorio tiene solo 5 descargas y 0 likes, sin evidencia de validacion por parte de la comunidad.
- No se especifican requisitos minimos de dispositivo iOS ni de memoria, por lo que el comportamiento en modelos antiguos es desconocido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aoiandroid/ultravox-v0_5-llama-3_2-1b-coreml-ios
- Modelo base: https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_2-1b
- Codificador de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- Decodificador: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Notebook de ejemplo con Ollama en Colab (resultado de busqueda, no especifico de este modelo): https://colab.research.google.com/github/5aharsh/collama/blob/main/Ollama_Setup.ipynb
