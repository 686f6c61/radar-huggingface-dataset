# lomasub/lomasub-open

## Resumen

Lomasub-open es un modelo de reconocimiento automático del habla (ASR) especializado en tailandés, desarrollado por el usuario lomasub y publicado bajo licencia Apache 2.0. Se trata de un fine-tuning por destilación de conocimiento (knowledge distillation) sobre openai/whisper-small, del que hereda la arquitectura transformer encoder-decoder característica de la familia Whisper, pero con un vocabulario ampliado mediante la incorporación de 4.000 palabras frecuentes del tailandés. El resultado es un checkpoint de 166 millones de parámetros que mantiene total compatibilidad con transformers y vLLM.

El modelo resuelve el problema de la transcripción de alta precisión en tailandés con un coste computacional muy reducido: con un tamaño nueve veces menor que Whisper large-v3, declara superar en precisión a modelos mucho mayores como Typhoon Whisper Large-v3 o Pathumma Whisper Large-v3 en los conjuntos TVSpeech y GigaSpeech2. Está pensado para despliegues ligeros, incluido hardware de CPU convencional, y ofrece una versión cuantizada a 4 bits para whisper.cpp de solo 103 MB.

Su relevancia actual radica en la combinación de precisión puntera en tailandés, eficiencia extrema y formatos de despliegue estándar (safetensors en bfloat16 y GGML q4_0), lo que lo hace adecuado tanto para investigación como para producción en entornos con recursos limitados. El modelo se publicó en noviembre de 2026 y acumula 337 descargas y 7 likes en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small, fine-tuning por destilación) |
| Parametros totales | 166.132.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de hasta 30 segundos por decodificación; audio largo mediante chunking |
| Tipos de cuantizacion | bfloat16 (safetensors) y q4_0 de 4 bits (GGML para whisper.cpp) |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (332 MB, bfloat16) y GGML bin (103 MB, q4_0) |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con atención estándar diseñado para tareas de ASR, traducción de voz y detección de idioma. Sobre esa base se aplicó un proceso de destilación de conocimiento desde un modelo profesor propietario denominado "Lomasub (teacher)" en la model card, cuyos resultados de CER en los conjuntos de evaluación son notablemente mejores (2,65% en TVSpeech, 3,52% en GigaSpeech2 y 1,20% en FLEURS). El entrenamiento se realizó sobre el dataset lomasub/thai_asr_corrected, que contiene referencias corregidas y verificadas de audio para tailandés.

La innovación técnica más destacable es la ampliación del vocabulario de Whisper con 4.000 palabras frecuentes del tailandés, lo que reduce en aproximadamente un 65% el número de tokens decodificados. Esta modificación del tokenizador mejora la eficiencia de la decodificación sin alterar la arquitectura subyacente, y el checkpoint resultante sigue cargándose sin cambios en transformers y vLLM. No se especifican en la información disponible el número exacto de tokens de entrenamiento ni la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en tailandés con alta precisión (CER declarado de 3,60% en TVSpeech, 6,00% en GigaSpeech2 y 2,51% en FLEURS).
- Transcripción de audio de hasta 30 segundos por ventana; el modelo gestiona audio largo mediante chunking automático sin necesidad de cortar manualmente, y se detiene al final de cada ventana sin entrar en bucles.
- Compatibilidad nativa con el pipeline `automatic-speech-recognition` de transformers (requiere transformers 5, probado con 5.17).
- Soporte de decodificación con whisper.cpp mediante el archivo GGML q4_0, sin necesidad de Python ni parches.
- Entrada de audio a 16 kHz; lectura de WAV, MP3 y FLAC en whisper-cli.
- No se declaran capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas en tailandés: el modelo procesa audio largo mediante ventanas de 30 segundos y decodifica cada una de forma independiente, lo que permite transcribir grabaciones extensas sin segmentación manual previa y con un CER bajo en habla espontánea.
- Subtitulado automático de contenido audiovisual: con un CER del 3,60% en TVSpeech (dominio de televisión), es adecuado para generar subtítulos en tailandés para vídeos, programas o material formativo, con la ventaja de que la versión q4_0 de 103 MB puede ejecutarse en servidores sin GPU.
- Atención al cliente por voz en tailandés: al ejecutarse a 8,3 veces tiempo real en cuatro núcleos de CPU con transformers y a 10,0 veces con whisper.cpp, puede integrarse en sistemas de respuesta interactiva por voz (IVR) o en transcripción de llamadas en tiempo casi real sin infraestructura GPU.
- Despliegue en dispositivos edge o entornos sin Python: el archivo GGML q4_0 funciona en whisper.cpp estándar, lo que permite transcribir audio en tailandés en equipos modestos, contenedores ligeros o sistemas embebidos con CPU.
- Investigación en ASR de bajos recursos: al ser un fine-tuning por destilación sobre Whisper small con vocabulario ampliado, sirve como punto de partida reproducible para experimentos de destilación, adaptación de tokenizador o evaluación de modelos ligeros en tailandés.
- Pipeline de transcripción por lotes en CPU: gracias a su reducido tamaño (332 MB en bfloat16) y a su velocidad en CPU, puede procesar grandes volúmenes de audio en servidores sin GPU, con menor coste energético que modelos de 1.500 millones de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor (CER en %, menor es mejor; puntuación dual-reference sobre las referencias corregidas de lomasub/thai_asr_corrected):

| Modelo | Parametros | TVSpeech | GigaSpeech2 | FLEURS |
|---|---:|---:|---:|---:|
| Lomasub-open (este modelo) | 166M | 3,60 | 6,00 | 2,51 |
| Typhoon Whisper Large-v3 | 1.543M | 4,21 | 6,29 | 2,38 |
| Typhoon Whisper Turbo | 809M | 4,65 | 7,32 | 2,95 |
| Pathumma Whisper Large-v3 | 1.543M | 5,55 | 8,36 | 2,83 |
| Qwen3-ASR-1.7B | 2.349M | 6,34 | 8,19 | 3,04 |
| Typhoon ASR Real-time | 115M | 6,50 | 9,67 | 4,57 |
| Thonburian Whisper Medium | 764M | 8,35 | 10,74 | 3,14 |
| iApp OpenThai2.0-ASR-Streaming | 640M | 8,49 | 11,05 | 4,37 |
| Qwen3-ASR-0.6B | 938M | 8,82 | 11,67 | 5,08 |
| Whisper large-v3 | 1.543M | 10,48 | 12,89 | 4,69 |
| Whisper large-v3-turbo | 809M | 15,40 | 20,02 | 9,79 |
| Whisper small | 242M | 30,43 | 32,71 | 20,74 |

Velocidad en CPU (cuatro núcleos): 8,3 veces tiempo real con transformers en float32 y 10,0 veces con el archivo q4_0 de whisper.cpp. El autor indica que en TVSpeech comete un 14% menos de errores que Typhoon Whisper Large-v3, un 23% menos que Typhoon Whisper Turbo y un 35% menos que Pathumma Whisper Large-v3. Los conjuntos de evaluación constan de 570 clips (TVSpeech), 500 segmentos de test tailandeses (GigaSpeech2) y 495 clips de test (FLEURS).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 332 MB, por lo que cabe holgadamente en cualquier GPU con 1-2 GB de VRAM; la versión q4_0 ocupa 103 MB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o similar ofrece un enorme margen, pero el modelo está optimizado para CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con al menos 1 GB de VRAM, e incluso en iGPU.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`, requiere transformers 5), vLLM (checkpoint estándar), whisper.cpp (archivo GGML q4_0, sin parches).
- Latencia y throughput: 8,3 veces tiempo real en cuatro núcleos de CPU con transformers en float32 y 10,0 veces con whisper.cpp q4_0; el autor no publica cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER TVSpeech | CER GigaSpeech2 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Lomasub-open | 166M | 30 s por ventana | 3,60 | 6,00 | Apache 2.0 | Hugging Face, safetensors y GGML |
| Typhoon Whisper Large-v3 | 1.543M | 30 s por ventana | 4,21 | 6,29 | no disponible en la información | Hugging Face |
| Typhoon ASR Real-time | 115M | no disponible | 6,50 | 9,67 | no disponible en la información | Hugging Face |
| Whisper small (base) | 242M | 30 s por ventana | 30,43 | 32,71 | MIT (modelo original de OpenAI) | Hugging Face |

Lomasub-open ofrece el mejor CER en TVSpeech y GigaSpeech2 de entre los modelos abiertos comparados, con un tamaño entre 5 y 9 veces menor que los modelos grandes de Typhoon y Pathumma, y una licencia Apache 2.0 permisiva para uso comercial. En FLEURS queda ligeramente por detrás de Typhoon Whisper Large-v3 (2,51 frente a 2,38).

## Limitaciones y advertencias

- El modelo solo soporta tailandés; no se declaran capacidades multilingües más allá del idioma de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- El CER se mide sobre referencias corregidas del propio autor (lomasub/thai_asr_corrected), lo que puede introducir sesgo respecto a evaluaciones sobre etiquetas originales; el autor indica que las puntuaciones sobre etiquetas originales están en el paper, no en la model card.
- Riesgo de alucinación y de bucles en audio largo: aunque el autor afirma que el modelo se detiene al final de cada ventana sin entrar en bucles, la decodificación por ventanas de 30 segundos puede perder contexto entre segmentos.
- Requiere transformers 5 (probado con 5.17); versiones anteriores pueden no cargar el modelo correctamente.
- El audio de entrada debe ser de 16 kHz; no se especifican mecanismos de remuestreo internos.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que limita la evaluación de riesgos de dominio y de equidad.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base openai/whisper-small y del dataset utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lomasub/lomasub-open
- Dataset de evaluación y entrenamiento: https://huggingface.co/datasets/lomasub/thai_asr_corrected
- Archivo cuantizado q4_0 para whisper.cpp: https://huggingface.co/lomasub/lomasub-open/resolve/main/ggml-lomasub-open-q4_0.bin
- Repositorio whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Modelo base: https://huggingface.co/openai/whisper-small
