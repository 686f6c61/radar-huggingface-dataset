# ggufvault/Kokoro-82M-GGUF

## Resumen

Kokoro-82M es un modelo de síntesis de voz (text-to-speech) desarrollado por hexgrad, con 82 millones de parámetros y entrenado con licencia Apache 2.0. Esta ficha corresponde a la cuantización GGUF publicada por ggufvault, que convierte los pesos originales a los formatos Q8_0, Q6_K, Q5_K_M y Q4_K_M para su uso en llama.cpp, Ollama y LM Studio. El modelo base deriva de la línea StyleTTS2-LJSpeech de yl4579.

Aunque el Hub etiqueta el pipeline como `text-generation`, el propósito real del modelo es la conversión de texto a voz en inglés. La cuantización permite ejecutar el modelo en hardware modesto, con un peso de archivo de aproximadamente 0,01 GB en los formatos Q8_0 y Q6_K, y un requisito de RAM/VRAM mínimo estimado de unos 0,6 GB.

La relevancia de esta versión reside en que facilita el despliegue local de un modelo TTS ligero bajo licencia permisiva, sin depender de APIs en la nube. El repositorio acumula 563 descargas desde su creación el 13 de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con componentes de StyleTTS2 (modelo base); cuantización GGUF estática K-Quant |
| Parámetros totales | 5.815.552 (metadatos del Hub para los pesos cuantizados); 82M declarados para el modelo base Kokoro-82M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base hexgrad/Kokoro-82M, que hereda la línea de StyleTTS2-LJSpeech. Se trata de un modelo TTS compacto de 82 millones de parámetros orientado a la síntesis de voz natural en inglés. Esta publicación no reentrena el modelo, sino que realiza una conversión estática K-Quant mediante llama.cpp sobre los pesos originales.

La calibración de la cuantización se realizó con el corpus `audio_speech_probes` (composición: Speech Prosody + Codec Dialogue + Anchor), con los parámetros `--chunks 40` y `--chunk 512`, lo que equivale a unos 20.480 tokens de calibración. No se dispone de información sobre el número total de tokens de entrenamiento del modelo original, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, propósito principal del modelo.
- Generación de audio con prosodia natural según la calibración declarada (puntuación, etiquetas de emoción, pausas y cadencias de diálogo).
- Ejecución local en entornos de inferencia compatibles con GGUF (llama.cpp, Ollama, LM Studio, Jan, KoboldCpp, Open WebUI).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- Soporte multilingüe limitado al inglés.

## Casos de uso

- Audiolibros y lectura por voz offline: el modelo sintetiza texto en inglés directamente en local, sin enviar contenido a servicios externos, gracias a su tamaño reducido y licencia permisiva.
- Asistentes de voz embebidos en dispositivos de baja capacidad: con un requisito de aproximadamente 0,6 GB de RAM/VRAM, puede ejecutarse en placas como Raspberry Pi o mini-PC sin GPU dedicada.
- Generación de locuciones para vídeos y prototipos: permite producir narraciones en inglés de forma reproducible mediante llama.cpp o Ollama en pipelines de producción de contenido.
- Sistemas de accesibilidad: conversión de texto a voz para aplicaciones de lectura de pantalla en inglés, aprovechando la licencia Apache 2.0 para integrarlo en software propietario o abierto.
- Pruebas de integración en CI/CD: al ser un archivo GGUF ligero (0,01 GB), se puede versionar y desplegar en contenedores para validar pipelines de audio de forma determinista.
- Investigación en TTS y prosodia: el corpus de calibración orientado a prosodia facilita experimentos sobre etiquetas de emoción y cadencias de diálogo en entornos controlados.
- Prototipado de interfaces conversacionales: generación de respuestas habladas en inglés dentro de demos de agentes de voz, combinando este modelo con un LLM para la parte textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM mínima estimada: ~0,6 GB para Q8_0 y Q6_K según la guía del autor; Q5_K_M y Q4_K_M no especifican valores, pero el patrón indica un requisito igual o inferior.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que los K-Quants funcionan en Metal (Apple), CUDA (NVIDIA), Vulkan y CPU con AVX2/AVX512.
- Cabe en GPU de consumo: sí, por el tamaño de archivo de 0,01 GB y el requisito de ~0,6 GB; cualquier GPU con más de 1 GB de VRAM es suficiente. También funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama serve`, `llama-cli`, `llama-server`), Ollama (`ollama run hf.co/ggufvault/Kokoro-82M-GGUF:Q4_K_M`), LM Studio, Jan, KoboldCpp y Open WebUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Kokoro-82M (hexgrad, original) | 82M | No disponible | Apache 2.0 | Safetensors | Hugging Face |
| Kokoro-82M-GGUF (esta ficha) | 82M (base); 5.815.552 en pesos cuantizados | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face |
| StyleTTS2-LJSpeech (yl4579) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos TTS comparables en la información proporcionada.

## Limitaciones y advertencias

- El pipeline declarado en el Hub es `text-generation`, lo que puede inducir a error: el modelo es TTS y no un generador de texto.
- Solo soporta inglés; no se documentan otros idiomas.
- No se han publicado benchmarks objetivos que permitan verificar la calidad de la síntesis tras la cuantización.
- El tamaño de parámetros declarado en los metadatos del Hub (5.815.552) no coincide con los 82M del modelo base; la model card remite a "See base model" para el recuento real.
- No se especifican restricciones adicionales de uso comercial más allá de la licencia Apache 2.0, pero conviene revisar la licencia del modelo base y de StyleTTS2-LJSpeech antes de uso en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Las cuantizaciones Q5_K_M y Q4_K_M no incluyen tamaños de archivo ni requisitos de memoria en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Kokoro-82M-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Línea upstream StyleTTS2-LJSpeech: https://huggingface.co/yl4579/StyleTTS2-LJSpeech
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
