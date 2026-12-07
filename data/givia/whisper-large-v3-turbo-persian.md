# givia/whisper-large-v3-turbo-persian

## Resumen

Whisper large-v3-turbo Persian es un ajuste fino completo de `openai/whisper-large-v3-turbo` especializado en reconocimiento automático de voz en persa (farsi). Lo desarrolla el usuario givia y se distribuye con licencia CC-BY-4.0. Resuelve un problema concreto: los modelos Whisper originales tienen un rendimiento pobre en persa (WER medio del 28,8 % en los conjuntos de prueba del autor), mientras que este ajuste baja esa cifra al 12,4 % de media y al 6,4 % en FLEURS. La relevancia actual radica en que combina una precisión muy superior a las alternativas públicas con el mismo coste computacional del modelo turbo original.

Arquitectura transformer encoder-decoder de tipo Whisper, con 809 millones de parámetros (808.878.080 según los pesos safetensors). Mantiene la ventana de contexto de audio nativa de Whisper: 30 segundos por segmento, con procesamiento de audio largo mediante segmentación. El modelo se entrenó sobre aproximadamente 260 horas de voz persa con licencia abierta, incluyendo audio conversacional de YouTube con subtítulos de creadores y habla leída formal.

La versión v5 (diciembre de 2026) reintroduce la predicción de timestamps, que se había perdido en las versiones v3 y v4, y reduce drásticamente el texto inventado en audio sin habla. Incluye además una conversión a GGML para whisper.cpp y para el filtro `whisper` de FFmpeg, lo que facilita su despliegue en entornos sin GPU o con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (nativa de Whisper) |
| Tipos de cuantizacion | GGML/GGUF para whisper.cpp; safetensors en fp32/fp16/bf16 segun el repo |
| Idiomas soportados | persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGML (`ggml-persian-v3-turbo.bin`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 809 M de parámetros y decodificador reducido respecto a large-v3. El ajuste fino es completo (no LoRA ni adaptadores) sobre aproximadamente 260 horas de voz persa: audio conversacional de YouTube con subtítulos creados por los propios creadores, habla leída formal, Common Voice (incluido el split de validación, +13,4 h y 982 hablantes), FLEURS-train, YODAS2, Neyshekar y Mana-TTS.

La innovación técnica principal de la v5 es el entrenamiento con timestamps en la mitad de los ejemplos, además de ventanas de 30 s cortadas en puntos arbitrarios de los vídeos. Cuando una frase queda partida por el borde de la ventana, solo se marca su tiempo de inicio, replicando el esquema de entrenamiento original de Whisper. Esto permite que decodificadores de audio largo como whisper.cpp corten en finales de frase en lugar de en mitad de palabra. El modelo produce salida literal y coloquial (por ejemplo «نمی‌دونم», «میشه», «داره») en lugar de reescribir el habla a persa formal escrito, e incluye puntuación (، . ؟). No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz en persa con salida literal y consciente del registro coloquial.
- Puntuación automática en la transcripción.
- Predicción de timestamps a nivel de frase (desde v5), con segmentación coherente en audio largo.
- Modo sin timestamps disponible, aunque con más riesgo de texto inventado en silencio.
- Salida vacía en audio sin habla cuando se usa el modo con timestamps (solo un 3 % de clips no hablados generan palabras).
- Conversión GGML incluida, compatible con whisper.cpp y con el filtro `whisper` de FFmpeg.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de pódcasts y entrevistas largas: con timestamps a nivel de frase y un WER del 11,2 % en un pódcast de 70 minutos no visto durante el entrenamiento, el modelo es adecuado para generar subtítulos y actas de episodios completos.
- Subtitulado de vídeo en YouTube: el modelo está entrenado con audio conversacional de creadores y escribe el habla tal como se pronuncia, lo que encaja con la generación de subtítulos cercanos al original.
- Archivo y búsqueda de contenido audiovisual: la salida con timestamps permite indexar segmentos por frase y construir buscadores sobre grabaciones en persa.
- Atención al cliente en persa: la transcripción de llamadas o mensajes de voz con puntuación y registro coloquial facilita el análisis posterior y la alimentación de sistemas de soporte.
- Despliegue en CPU o entornos sin GPU: la versión GGML funciona con whisper.cpp y con FFmpeg, lo que permite integrar la transcripción en pipelines de procesamiento por lotes sin hardware dedicado.
- Investigación lingüística y de ASR en persa: el modelo y sus revisiones (v3, v4, v5) ofrecen una referencia reproducible con conjuntos de evaluación fijos (FLEURS, YouTube, YODAS2, Neyshekar).
- Generación de datos para TTS y otros modelos: la transcripción literal y puntuada sirve como etiquetado de corpus de voz persa.

## Benchmarks y rendimiento

WER (%, menor es mejor) según los resultados declarados por el autor. Subconjuntos fijos: 300 clips de FLEURS, 150 + 150 segmentos retenidos de YouTube y YODAS2, y 300 clips de Neyshekar. Texto normalizado antes de puntuar.

| Modelo | FLEURS | YouTube (canales no vistos) | YODAS2 | Neyshekar | Media |
|---|---|---|---|---|---|
| **este modelo (v5)** | **6,4** | **14,2** | **23,1** | **5,8*** | **12,4** |
| este modelo, v4 | 6,7 | 14,4 | 22,6 | 5,9* | 12,4 |
| este modelo, v3 | 6,4 | 14,4 | 23,0 | 6,0* | 12,4 |
| MohammadKhosravi/whisper-large-v3-Persian | 11,9 | 30,8 | 34,8 | 12,9 | 22,6 |
| AmirMohseni/whisper-large-v3-persian-bf16 | 12,2 | 29,9 | 34,9 | 13,2 | 22,5 |
| sadrasa97/whisper-large-v3-turbo-fa | 14,4 | 34,5 | 41,2 | 16,6 | 26,7 |
| openai/whisper-large-v3 | 17,3 | 35,8 | 37,3 | 21,0 | 27,8 |
| openai/whisper-large-v3-turbo | 18,7 | 34,0 | 36,3 | 26,4 | 28,8 |
| nezamisafa/whisper-persian-v4 | 12,6 | 45,0 | 45,7 | 17,5 | 30,2 |
| vhdm/whisper-large-fa-v1 | 14,0 | 51,3 | 62,6 | 21,2 | 37,3 |

\* Entrenado con el split de train de Neyshekar, sin hablantes compartidos con el test; la puntuación en Neyshekar es in-domain. También entrenado con FLEURS-train y con subtítulos de YouTube del mismo estilo, por lo que las columnas FLEURS y YouTube deben leerse con esa cautela.

Prueba de audio largo no visto: episodio de 70 minutos de Bplus Podcast, con subtítulos manuales.

| Modelo | WER | CER |
|---|---|---|
| **este modelo (v5)** | **11,2 %** | **2,7 %** |
| este modelo, v4 | 11,3 % | 2,8 % |
| este modelo, v3 | 11,2 % | 2,7 % |
| openai/whisper-large-v3-turbo | 19,6 % | 5,5 % |
| nezamisafa/whisper-persian-v4 | 32,4 % | 10,8 % |

whisper.cpp en audio largo (`whisper-cli`, ajustes por defecto, primeros 10 minutos del mismo pódcast):

| Modelo | WER | Segmentos | Longitud mediana de segmento |
|---|---|---|---|
| **este modelo (v5)** | **13,2 %** | 50 | 11,8 s |
| este modelo, v4 | 23,2 % | 21 | 30,0 s |

Audio sin habla: 153 clips de música, aplausos, ruido de sala y silencio de vídeos retenidos (Silero VAD detecta menos del 5 % de habla en cada uno).

| Modelo | Clips con palabras | Palabras por clip |
|---|---|---|
| **este modelo (v5), modo timestamps** | **3 %** | **0,1** |
| este modelo (v5), sin timestamps | 60 % | 1,0 |
| este modelo, v4 | 16 % | 0,7 |
| este modelo, v3 | 100 % | 17,7 |
| openai/whisper-large-v3-turbo | – | 1,3 |

## Requisitos de hardware

- VRAM estimada: alrededor de 2-3 GB en fp16 para los 809 M de parámetros, más memoria para el procesamiento de audio; la inferencia en fp16 cabe holgadamente en GPUs de consumo.
- GPU recomendadas: RTX 4070 Ti o superior para transcripción rápida (el autor reporta unos 25 s para un pódcast de 70 minutos en una RTX 4070 Ti); A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 4-6 GB de VRAM en fp16; la versión GGML permite ejecución en CPU.
- Opciones de despliegue: transformers (PyTorch), whisper.cpp con el binario GGML incluido, filtro `whisper` de FFmpeg. No se documenta soporte explícito de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: el autor reporta aproximadamente 25 s para 70 minutos de audio en una RTX 4070 Ti; no se ofrecen más cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER medio (conjuntos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **este modelo (v5)** | 809 M | 30 s por segmento | 12,4 % | CC-BY-4.0 | Hugging Face, GGML |
| openai/whisper-large-v3-turbo | 809 M | 30 s por segmento | 28,8 % | MIT (según el modelo base) | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por segmento | 27,8 % | MIT (según el modelo base) | Hugging Face |
| MohammadKhosravi/whisper-large-v3-Persian | 1.550 M | 30 s por segmento | 22,6 % | no disponible en la información | Hugging Face |
| nezamisafa/whisper-persian-v4 | no disponible | 30 s por segmento | 30,2 % | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado únicamente para persa; no se debe esperar un rendimiento correcto en otros idiomas.
- Las puntuaciones de FLEURS y YouTube pueden estar infladas porque el modelo se entrenó con FLEURS-train y con subtítulos de YouTube del mismo estilo; la puntuación de Neyshekar es in-domain por haberse entrenado con su split de train.
- En modo sin timestamps, el modelo tiende a escribir palabras de relleno en silencio o música (60 % de clips con palabras); se recomienda usar el modo con timestamps.
- Riesgo de alucinación en audio ruidoso o con habla solapada, aunque la v5 lo reduce notablemente en audio sin habla.
- La salida es literal y coloquial, lo que puede no ser adecuado si se necesita una normalización formal del texto.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos y la licencia del modelo base.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (el campo `verified` es `false` en el model-index).
- No se documentan capacidades de diarización de hablantes ni de traducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Discusión sobre timestamps (v3/v4): https://huggingface.co/givia/whisper-large-v3-turbo-persian/discussions/2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26.0 (fa): https://huggingface.co/datasets/aliyzd95/common_voice_26_0_fa
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
