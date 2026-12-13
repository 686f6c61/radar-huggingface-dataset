# ggufvault/whisper-large-v3-GGUF

## Resumen

whisper-large-v3-GGUF es una redistribución cuantizada del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3, publicada por el usuario ggufvault. El modelo original, desarrollado por OpenAI, es un transformer encoder-decoder de 1.540 millones de parámetros especializado en transcripción de audio y traducción de voz a texto. Esta versión empaqueta los pesos en formato GGUF/GGML para su ejecución local con whisper.cpp, llama.cpp, Ollama y LM Studio, lo que permite desplegar el modelo sin depender de PyTorch ni de infraestructura cloud.

La relevancia de esta ficha radica en que reduce la barrera de entrada para ASR de alta calidad en hardware de consumo: el cuantizado q4_0 ocupa 0,89 GB y requiere unos 1,5 GB de RAM/VRAM, frente a los aproximadamente 6 GB del modelo en precisión completa. Se ofrecen cuatro variantes (f16, q8_0, q5_0 y q4_0) con compromisos explícitos entre calidad y huella de memoria. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita el uso comercial.

Cabe señalar que esta es una publicación de cuantización, no un modelo nuevo: la arquitectura, los datos de entrenamiento y las capacidades son los de whisper-large-v3 original. El repositorio tiene 3,6 GB de tamaño total y, en el momento de la consulta, registra 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WhisperForConditionalGeneration (transformer encoder-decoder) |
| Parametros totales | 1,54 B (1.540 millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 segundos por segmento en Whisper) |
| Tipos de cuantizacion | f16, q8_0, q5_0, q4_0 |
| Idiomas soportados | en, zh, de, es, ru, ko, fr, ja (los declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF/GGML (archivos .bin); el modelo base está en safetensors/PyTorch |
| Tamano del repo | 3,6 GB |
| Runtime compatible | whisper.cpp, llama.cpp, Ollama, LM Studio, Jan, Open WebUI |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atención estándar, diseñado para tomar espectrogramas log-Mel de audio de 30 segundos y generar tokens de texto. El modelo base fue entrenado por OpenAI sobre una gran colección de audio débilmente supervisado (680.000 horas según la documentación pública de Whisper, aunque este dato no se detalla en la información proporcionada para esta ficha) y emplea un tokenizer multilingüe con tokens especiales para detección de idioma, transcripción y traducción.

Esta publicación concreta no aporta entrenamiento nuevo: es una conversión de pesos a GGUF realizada con llama.cpp y empaquetada como binarios de reconocimiento de voz para whisper.cpp. Las cuantizaciones disponibles son estáticas de tipo K-quant e I-quant (f16 como referencia maestra, q8_0 prácticamente indistinguible de BF16, q5_0 equilibrado y q4_0 heredado de 4 bits). No se documentan procesos de RLHF, DPO ni innovaciones técnicas adicionales más allá de la propia cuantización.

## Capacidades

- Transcripción de voz a texto en ocho idiomas declarados (inglés, chino, alemán, español, ruso, coreano, francés y japonés).
- Traducción de voz a texto al inglés (capacidad heredada del modelo base Whisper).
- Detección automática de idioma mediante tokens especiales.
- Segmentación y marcas de tiempo a nivel de segmento (timestamp tokens).
- Procesamiento de audio de hasta 30 segundos por ventana, con encadenamiento de segmentos para audios más largos.
- Ejecución local sin GPU obligatoria, gracias a las variantes cuantizadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones de audio en texto con marcas de tiempo, y la variante q8_0 (1,66 GB) mantiene una calidad prácticamente equivalente a la precisión completa en un portátil con 2,3 GB de RAM libre.
- Subtitulado automático de vídeo: se puede integrar en un pipeline que extrae el audio, lo segmenta en ventanas de 30 segundos y genera subtítulos SRT con los timestamps que produce el modelo.
- Asistentes de voz para atención al cliente: la transcripción en local permite procesar llamadas sin enviar audio a servicios externos, lo que reduce riesgos de privacidad y cumple con requisitos de residencia de datos.
- Dictado y accesibilidad: aplicaciones de escritorio que transcriben voz a texto en tiempo real para personas con movilidad reducida, ejecutándose en CPU con la variante q4_0 (0,89 GB).
- Análisis de contenido audiovisual a escala: procesamiento por lotes de archivos de audio en servidores sin GPU, usando whisper.cpp con q5_0 como compromiso entre velocidad y precisión.
- Investigación en lingüística computacional: generación de corpus transcritos multilingües en ocho idiomas para estudios comparativos, con la ventaja de que los pesos son reproducibles y de licencia Apache 2.0.
- Integración en aplicaciones de notas: transcripción de notas de voz en móviles o dispositivos edge mediante Ollama o llama.cpp, sin conexión a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de WER (word error rate), comparativas con el modelo base ni resultados del hf-asr-leaderboard, pese a que la etiqueta aparece en los tags del repositorio.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia según cuantización:
  - f16: no disponible en la tabla (el tamaño de archivo figura como "—"); en la práctica, el modelo en 16 bits ronda los 3 GB, pero este dato no está confirmado en la información proporcionada.
  - q8_0: 1,66 GB de archivo, ~2,3 GB mínimos de RAM/VRAM.
  - q5_0: 1,08 GB de archivo, ~1,7 GB mínimos.
  - q4_0: 0,89 GB de archivo, ~1,5 GB mínimos.
- GPU recomendadas: no se especifican modelos concretos en la información disponible. Cualquier GPU con al menos 2-3 GB de VRAM puede ejecutar las variantes cuantizadas; las GPU de consumo (GTX 1060 6 GB, RTX 3060, RTX 4090) son suficientes para todas las variantes.
- Cabe en GPU de consumo: sí, todas las variantes cuantizadas caben en GPU de gama media y baja, e incluso en CPU con suficiente RAM.
- Opciones de despliegue: whisper.cpp (whisper-cli), llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| whisper-large-v3-GGUF (esta ficha) | 1,54 B | 8 declarados | GGUF/GGML | Apache 2.0 | Cuantizado para ejecución local |
| openai/whisper-large-v3 (base) | 1,54 B | multilingüe (99 idiomas según documentación de OpenAI) | safetensors/PyTorch | Apache 2.0 | Referencia de calidad; requiere PyTorch |
| whisper-large-v2 | 1,55 B | multilingüe | safetensors/PyTorch | Apache 2.0 | Generación anterior; no disponible en esta búsqueda como GGUF de este autor |
| whisper-medium | 769 M | multilingüe | safetensors/PyTorch | Apache 2.0 | Menor tamaño y precisión; opción para hardware muy limitado |

No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: cualquier limitación del whisper-large-v3 original se hereda, incluida la posible degradación en acentos marcados, audio con ruido o solapamiento de hablantes.
- La model card declara solo ocho idiomas, mientras que el modelo base de OpenAI cubre un conjunto mucho más amplio; no se aclara si esta restricción es real o meramente declarativa.
- Riesgo de alucinación: Whisper puede generar texto plausible en segmentos de silencio o ruido, un comportamiento conocido del modelo base que no se corrige con la cuantización.
- La cuantización q4_0 puede degradar la precisión de transcripción frente a q8_0 o f16; para producción se recomienda q8_0 o superior.
- El repositorio registra 0 descargas y 0 likes, y fue creado en diciembre de 2026: no hay evidencia de validación comunitaria de esta conversión concreta.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base antes de un despliegue en producción.
- No se documentan procesos de evaluación ni métricas de calidad para las variantes cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/whisper-large-v3-GGUF
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Motor de cuantización (llama.cpp): https://github.com/ggml-org/llama.cpp
- Matriz de características de cuantización de llama.cpp: https://github.com/ggml-org/llama.cpp/wiki/Feature-matrix
- Análisis de cuantización GGUF de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Descarga directa q8_0: https://huggingface.co/ggufvault/whisper-large-v3-GGUF/resolve/main/whisper-large-v3-q8_0.bin
