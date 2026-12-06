# bergetai/sten

## Resumen

Sten es un modelo de síntesis de voz (text-to-speech) desarrollado por Berget AI, una empresa sueca, a partir de un ajuste fino del modelo base openbmb/VoxCPM2 mediante un adaptador LoRA fusionado en los pesos originales. El modelo está entrenado sobre un audiolibro narrado profesionalmente en sueco por un único hablante, y su objetivo es producir habla natural en sueco, corrigiendo deficiencias del modelo base en aspectos como la erre alveolar, la prosodia sueca y el acento en palabras compuestas.

La relevancia de Sten radica en que el modelo base VoxCPM2, entrenado mayoritariamente con otros idiomas, no generaba habla sueca natural según la evaluación del autor frente a alternativas como Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper. Sten cubre ese hueco para una voz concreta, manteniendo la misma arquitectura y los mismos cargadores que el modelo original, por lo que funciona como reemplazo directo.

El modelo tiene 2.290.004.544 parámetros (aproximadamente 2,3 mil millones), se distribuye en formato safetensors con un tamaño de repositorio de 5,0 GB, y está publicado bajo licencia Apache 2.0. Está diseñado para su uso tanto local mediante la librería voxcpm como a través de la API alojada de Berget AI en la UE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VoxCPM2 (difusión autorregresiva sin tokenizador, según la model card del modelo base) |
| Parametros totales | 2.290.004.544 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) e inglés (en); otros idiomas no soportados oficialmente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sten hereda la arquitectura del modelo base openbmb/VoxCPM2, descrita en su model card como un modelo de difusión autorregresiva sin tokenizador (tokenizer-free diffusion AR) de 2B parámetros. El ajuste fino se realizó mediante un adaptador LoRA entrenado sobre un audiolibro narrado profesionalmente en sueco por un único hablante, y posteriormente fusionado en los pesos del modelo base. El resultado es un modelo con la misma arquitectura y los mismos cargadores que el original, lo que permite usarlo como reemplazo directo sin cambios en el código de carga.

La decodificación de audio se realiza mediante el decodificador AudioVAE V2, que produce salida mono a 48 kHz. Los detalles concretos del dataset de entrenamiento (número de tokens, composición exacta, duración del audiolibro) no están disponibles: la model card indica únicamente que los datos de entrenamiento son un audiolibro sueco narrado profesionalmente y que se mantienen privados. No se documenta el uso de RLHF ni DPO en la información proporcionada. El adaptador LoRA por separado está publicado en bergetai/ingmar-lora, donde se indican los detalles de entrenamiento y notas sobre ROCm.

## Capacidades

- Síntesis de voz (text-to-speech) en sueco e inglés con salida mono a 48 kHz.
- Producción de habla sueca natural: erre alveolar correcta, prosodia sueca y acento en palabras compuestas.
- Control de la calidad de generación mediante parámetros de inferencia como `cfg_value` e `inference_timesteps`.
- Manejo de pausas naturales a partir de saltos de línea a nivel de frase en el texto de entrada.
- Síntesis de textos largos mediante el aumento de `max_len` (por defecto 4096) o la síntesis frase a frase.
- Disponibilidad como API alojada en la UE (Suecia) con cumplimiento de GDPR y DPA.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni modo de razonamiento, ya que se trata de un modelo TTS.

## Casos de uso

- Audiolibros y narración: el modelo se entrenó sobre un audiolibro narrado profesionalmente, por lo que es adecuado para narrar textos largos en sueco con prosodia natural, dividiendo el texto en frases para obtener pausas correctas.
- Asistentes de voz en sueco: integración en sistemas de atención al cliente o asistentes conversacionales que requieran una voz sueca natural, usando la API alojada de Berget AI o la inferencia local con la librería voxcpm.
- Accesibilidad y lectura de contenido: conversión de artículos, documentos o interfaces a voz en sueco para usuarios con discapacidad visual, aprovechando la salida a 48 kHz y la naturalidad prosódica.
- Locución para contenido multimedia: generación de voces en off para vídeos, pódcast o material formativo en sueco, con la posibilidad de sintetizar por frases para controlar las pausas.
- Prototipado de productos de voz: uso del modelo local (2,3B parámetros, 5 GB en safetensors) para experimentar con TTS sueco antes de pasar a la API alojada, manteniendo la misma voz.
- Aplicaciones bilingües sueco-inglés: sistemas que alternen entre ambos idiomas, ya que el modelo está probado en calidad para los dos, aunque no se garantizan otros idiomas.
- Servicios con requisitos de soberanía de datos: despliegue mediante la API alojada en Suecia con GDPR y DPA, o inferencia local, para organizaciones que necesiten mantener los datos dentro de la UE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación cualitativa del modelo base frente a Zonos 3 Mini, KugelAudio, Qwen3-TTS y Piper en sueco, en la que ninguno producía habla sueca natural, pero no se proporcionan métricas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,29 mil millones de parámetros en safetensors y un repositorio de 5,0 GB, la inferencia en precisión completa requiere del orden de 5 GB o más de memoria, y menos si se aplican cuantizaciones (no documentadas).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño del modelo (unos 5 GB en safetensors) sugiere que podría caber en GPU de consumo con suficiente VRAM, pero no se aporta confirmación.
- Opciones de despliegue: librería voxcpm (`pip install voxcpm soundfile`, Python 3.12, torch ≥ 2.5) para inferencia local, y API alojada de Berget AI (`https://api.berget.ai/v1/audio/speech`). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sten (bergetai/sten) | 2,29B | sv, en | Apache 2.0 | Hugging Face y API Berget AI | Ajuste fino de VoxCPM2 para voz sueca |
| openbmb/VoxCPM2 | 2B (según model card) | no disponible | Apache 2.0 | Hugging Face | Modelo base; no produce habla sueca natural según la evaluación del autor |
| Zonos 3 Mini | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |
| KugelAudio | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |
| Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |
| Piper | no disponible | no disponible | no disponible | no disponible | Evaluado en sueco sin resultados naturales según la model card |

## Limitaciones y advertencias

- Los números deben escribirse con letras en el texto de entrada (por ejemplo, "fyrtiotre" en lugar de "43") para una síntesis correcta.
- Los saltos de línea a nivel de frase en el texto producen pausas naturales; un formato inadecuado puede afectar a la prosodia.
- Para textos largos es necesario aumentar `max_len` (por defecto 4096) o sintetizar frase a frase.
- Solo el sueco y el inglés están probados en calidad; otros idiomas no están soportados oficialmente.
- Riesgo de uso indebido para suplantar la voz del narrador: la model card prohíbe explícitamente el uso para suplantación de identidad, fraude o desinformación.
- El contenido generado por IA debe etiquetarse claramente; la API añade metadatos de procedencia (RIFF LIST/INFO y cabecera `X-Berget-AI-Generated: true`).
- No se documentan sesgos específicos ni tasas de alucinación (no aplica de la misma forma en un modelo TTS, pero no hay datos).
- Los datos de entrenamiento (audiolibro) son privados, lo que limita la reproducibilidad del ajuste fino.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones de la model card sobre suplantación y desinformación deben respetarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bergetai/sten
- Adaptador LoRA: https://huggingface.co/bergetai/ingmar-lora
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Blog de Berget AI con la evaluación completa: no disponible (la model card lo menciona sin enlace)
- API de Berget AI: https://api.berget.ai/v1/audio/speech
