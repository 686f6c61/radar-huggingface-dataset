# ggufvault/Kokoro-82M-GGUF

## Resumen

Kokoro-82M-GGUF es la versión cuantizada en formato GGUF del modelo Kokoro-82M, desarrollado originalmente por hexgrad y convertido por el usuario ggufvault. Se trata de un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros, diseñado para generar audio de habla natural a partir de texto con una huella computacional muy reducida. La versión GGUF permite ejecutarlo localmente mediante llama.cpp, Ollama, LM Studio y otras herramientas compatibles con este formato.

El modelo base sigue la estirpe de StyleTTS2-LJSpeech y está orientado a la generación de voz en inglés. Su relevancia radica en que ofrece una alternativa ligera y de código abierto (licencia Apache 2.0) para TTS local, con cuantizaciones que van desde Q8_0 hasta Q4_K_M, permitiendo su despliegue en hardware muy modesto, incluso en CPU o GPUs de consumo.

Cabe señalar que la model card de esta versión cuantizada presenta cierta ambigüedad: aunque los tags y la descripción apuntan a text-to-speech, el pipeline declarado en el Hub es "text-generation" y el tamaño de pesos reportado en metadatos (5.815.552 parámetros) no coincide con los 82M del nombre del modelo base. Estos datos se reflejan tal cual en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de StyleTTS2-LJSpeech, orientado a TTS) |
| Parametros totales | 82M (según nombre del modelo base); 5.815.552 según metadatos del Hub |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base Kokoro-82M no se detalla en la información disponible. La model card indica que la línea ascendente es StyleTTS2-LJSpeech, lo que sugiere una arquitectura de síntesis de voz basada en redes neuronales con componentes de estilo y prosodia. El proceso de cuantización se realizó mediante conversión estática K-Quant con llama.cpp, generando los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M.

La calibración de las cuantizaciones se realizó con un corpus denominado "audio_speech_probes" (Audio-LLM & Neural TTS Prosody Corpus), compuesto por "Speech Prosody + Codec Dialogue + Anchor", con parámetros de calibración de 40 chunks de 512 tokens (~20.480 tokens). No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset original ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés, según los tags y la descripción del repositorio.
- Generación de audio con prosodia natural, pausas y etiquetas de emoción, según el propósito declarado del corpus de calibración.
- Ejecución local mediante llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Compatibilidad con endpoints OpenAI (tag "endpoints_compatible").
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés.
- El pipeline declarado en el Hub es "text-generation", lo que introduce ambigüedad sobre si el modelo puede generar texto además de audio.

## Casos de uso

- Síntesis de voz local para asistentes personales: el modelo puede generar audio a partir de texto en inglés ejecutándose en hardware de consumo gracias a su tamaño reducido (82M parámetros) y a las cuantizaciones disponibles desde Q8_0 hasta Q4_K_M.
- Lectura de contenido en aplicaciones de accesibilidad: integrado en lectores de pantalla o aplicaciones que convierten texto a voz para usuarios con discapacidad visual, aprovechando su licencia Apache 2.0 para uso comercial.
- Generación de narraciones para vídeo y pódcast: producción de locuciones en inglés con control de prosodia y pausas, ejecutándose en local sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales: generación de respuestas habladas en asistentes de voz o chatbots de voz, con despliegue mediante Ollama o llama.cpp en entornos de desarrollo.
- Automatización de avisos y notificaciones habladas: conversión de mensajes de texto a audio en sistemas de alertas, integrado mediante la API compatible con OpenAI que ofrece llama-server.
- Investigación en TTS y prosodia: uso como modelo base ligero para experimentos de síntesis de voz, fine-tuning o evaluación de técnicas de cuantización, dado su reducido tamaño y su formato GGUF ampliamente soportado.
- Despliegue en dispositivos con recursos limitados: ejecución en CPU o GPUs de gama baja mediante llama.cpp con cuantizaciones Q4_K_M o Q5_K_M, con requisitos de memoria estimados en torno a 0,6 GB según la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~0,6 GB para Q8_0 y Q6_K según la model card; no se especifican cifras para Q5_K_M y Q4_K_M.
- Tamaño de archivo: 0,01 GB para Q8_0 y Q6_K según la model card; no disponible para Q5_K_M y Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona compatibilidad con Metal (Apple), CUDA (NVIDIA), Vulkan y AVX2/AVX512 en CPU.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado su reducido tamaño.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server, llama serve), Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles.
- Nota de la model card: seleccionar la cuantización más alta cuyo tamaño de archivo más 1-2 GB de headroom de KV-cache quepa en la VRAM disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card únicamente referencia el modelo base hexgrad/Kokoro-82M y su línea ascendente yl4579/StyleTTS2-LJSpeech, sin ofrecer datos comparativos de rendimiento, parámetros o contexto frente a alternativas.

## Limitaciones y advertencias

- El pipeline declarado en el Hub es "text-generation", mientras que los tags y la descripción indican text-to-speech; esta discrepancia debe verificarse antes de usar el modelo en producción.
- El número de parámetros reportado en metadatos del Hub (5.815.552) no coincide con los 82M del nombre del modelo base; se recomienda confirmar el tamaño real de los pesos.
- El modelo solo soporta inglés según el campo de idiomas; no hay evidencia de capacidades multilingües.
- No se dispone de información sobre sesgos, riesgo de alucinación ni calidad de la síntesis de voz.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar que el modelo base hexgrad/Kokoro-82M mantenga la misma licencia y condiciones.
- El repositorio tiene 0 likes y 423 descargas, lo que sugiere una validación comunitaria limitada.
- La cuantización puede degradar la calidad del audio generado; la model card recomienda Q8_0 para máxima fidelidad y Q4_K_M como equilibrio.
- No se dispone de información sobre el contexto máximo ni sobre el formato de entrada esperado (texto plano, etiquetas de prosodia, etc.).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Línea ascendente: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
