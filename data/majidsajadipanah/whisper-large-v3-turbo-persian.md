# majidsajadipanah/whisper-large-v3-turbo-persian

## Resumen

Whisper large-v3-turbo-persian es un ajuste fino completo del modelo openai/whisper-large-v3-turbo de OpenAI, especializado en reconocimiento automático del habla (ASR) en persa (farsi). Lo desarrolla majidsajadipanah y se distribuye bajo licencia CC-BY-4.0. El modelo parte de la arquitectura encoder-decoder transformer de Whisper, con 809 millones de parametros, y se ha entrenado sobre aproximadamente 260 horas de audio persa con licencia abierta: audio conversacional de YouTube con subtitulos creados por los propios creadores, mas habla leida formal.

Su propuesta diferencial es la transcripcion literal y consciente del registro coloquial: escribe lo que realmente se dijo (formas como «نمی‌دونم» o «میشه») en lugar de reescribir el habla hacia un persa escrito formal. Ademas, genera puntuacion (coma, punto, interrogacion) y marcas de tiempo a nivel de frase, lo que permite a decodificadores de audio largo como whisper.cpp cortar en finales de frase y no en mitad de palabra. La version v5 (diciembre de 2026) recupera la capacidad de predecir marcas de tiempo, que se habia perdido en las revisiones v3 y v4.

El modelo es relevante ahora porque cubre un hueco practico: el ASR en persa coloquial con marcas de tiempo fiables y bajo coste computacional (mismo tamano y velocidad que turbo). Incluye una version en formato GGML para whisper.cpp y para el filtro whisper de FFmpeg, lo que facilita su despliegue local. Segun las cifras declaradas por el autor, reduce el WER medio de los modelos comparables en torno a 10 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (Whisper); audio largo mediante decodificacion por piezas |
| Tipos de cuantizacion | safetensors en el repo; version GGML/whisper.cpp incluida (ggml-persian-v3-turbo.bin); cuantizaciones adicionales no disponibles |
| Idiomas soportados | persa (fa) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors, GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de openai/whisper-large-v3-turbo, que emplea la arquitectura encoder-decoder transformer de Whisper con atencion estandar y una ventana de audio de 30 segundos por segmento. El entrenamiento se realizo sobre aproximadamente 260 horas de audio persa con licencia abierta: audio conversacional de YouTube con subtitulos del creador y habla leida formal. Entre los conjuntos de datos citados figuran google/fleurs, espnet/yodas2, shekar-ai/Neyshekar, aliyzd95/common_voice_26_0_fa y MahtaFetrat/Mana-TTS. En la version v5 se anadieron el split de validacion de Common Voice (+13,4 h, 982 hablantes) y segmentos recuperados con puntuacion reanotada.

La innovacion tecnica principal de la v5 es el entrenamiento con marcas de tiempo en la mitad de los ejemplos, junto con ventanas de 30 s cortadas en puntos arbitrarios de los videos de entrenamiento; en ellas, una frase truncada por el borde de la ventana se marca solo con su tiempo de inicio, replicando el esquema original de entrenamiento de Whisper. Esto restaura la prediccion de timestamps y reduce el WER de whisper.cpp en audio largo del 23,2 % al 13,2 % en los primeros 10 minutos del podcast de prueba. No se mencionan fases de RLHF ni DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en persa con salida literal y consciente del registro coloquial.
- Generacion de puntuacion en la transcripcion (coma, punto, signo de interrogacion).
- Marcas de tiempo a nivel de frase (desde v5), utiles para decodificadores de audio largo.
- Comportamiento silencioso ante musica y silencio en modo con marcas de tiempo: devuelve transcripcion vacia en audio sin habla.
- Transcripcion rapida: mismo tamano y velocidad que turbo (809 M parametros).
- Compatibilidad con whisper.cpp y con el filtro whisper de FFmpeg mediante la version GGML incluida.
- Soporte de audio largo mediante decodificacion por piezas basada en pausas, con o sin solapamiento de 2 s.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de podcasts y entrevistas largas: el modelo procesa audio largo mediante decodificacion por piezas y marcas de tiempo a nivel de frase; un episodio de 70 minutos se transcribe con WER del 11,2 % y CER del 2,7 % en el test declarado.
- Subtitulado de contenido de YouTube en persa coloquial: al transcribir literalmente formas habladas y anadir puntuacion, produce subtitulos mas fieles que los modelos que normalizan hacia el persa formal.
- Generacion de subtitulos con timestamps para pipelines de video: la salida con marcas de tiempo a nivel de frase permite cortes limpios en herramientas como whisper.cpp o FFmpeg.
- Procesamiento por lotes de archivos de audio en local: la version GGML y el filtro whisper de FFmpeg permiten integrar la transcripcion en flujos automatizados sin infraestructura de GPU dedicada.
- Investigacion en ASR para lenguas de bajos recursos: sirve como punto de partida o referencia para experimentos con persa coloquial y para comparativas de WER sobre FLEURS, YODAS2 y Neyshekar.
- Filtrado de audio sin habla en archivos de archivo: en modo con marcas de tiempo devuelve transcripcion vacia en el 97 % de los clips sin habla del test declarado, lo que ayuda a descartar musica, aplausos y silencio.
- Transcripcion rapida en estaciones de trabajo con GPU de consumo: en una RTX 4070 Ti, un podcast de 70 minutos se transcribe en unos 25 s segun el autor.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor). Los conjuntos de test son subconjuntos fijos y se usaron los mismos clips para todos los modelos: 300 clips de FLEURS, 150 + 150 segmentos retenidos de YouTube/YODAS2 y 300 clips de Neyshekar. El texto se normaliza antes de puntuar.

| Modelo | FLEURS | YouTube (canales no vistos) | YODAS2 | Neyshekar | Media |
|---|---|---|---|---|---|
| este modelo (v5) | 6,4 | 14,2 | 23,1 | 5,8* | 12,4 |
| este modelo, v4 | 6,7 | 14,4 | 22,6 | 5,9* | 12,4 |
| este modelo, v3 | 6,4 | 14,4 | 23,0 | 6,0* | 12,4 |
| MohammadKhosravi/whisper-large-v3-Persian | 11,9 | 30,8 | 34,8 | 12,9 | 22,6 |
| AmirMohseni/whisper-large-v3-persian-bf16 | 12,2 | 29,9 | 34,9 | 13,2 | 22,5 |
| sadrasa97/whisper-large-v3-turbo-fa | 14,4 | 34,5 | 41,2 | 16,6 | 26,7 |
| openai/whisper-large-v3 | 17,3 | 35,8 | 37,3 | 21,0 | 27,8 |
| openai/whisper-large-v3-turbo | 18,7 | 34,0 | 36,3 | 26,4 | 28,8 |
| nezamisafa/whisper-persian-v4 | 12,6 | 45,0 | 45,7 | 17,5 | 30,2 |
| vhdm/whisper-large-fa-v1 | 14,0 | 51,3 | 62,6 | 21,2 | 37,3 |

\* Entrenado con el split de train de Neyshekar, sin hablantes compartidos con el split de test, por lo que su puntuacion es in-domain; los demas modelos no han visto Neyshekar. Tambien se entreno con FLEURS-train y con subtitulos de YouTube del mismo estilo que las referencias, por lo que las columnas FLEURS y YouTube deben leerse con esa cautela.

Test de audio largo no visto: un episodio de 70 minutos de Bplus Podcast (fuera de todos los datos de entrenamiento, con subtitulos manuales). Se indica el mejor de dos metodos de audio largo (piezas por pausas, con o sin solapamiento de 2 s).

| Modelo | WER | CER |
|---|---|---|
| este modelo (v5) | 11,2 % | 2,7 % |
| este modelo, v4 | 11,3 % | 2,8 % |
| este modelo, v3 | 11,2 % | 2,7 % |
| openai/whisper-large-v3-turbo | 19,6 % | 5,5 % |
| nezamisafa/whisper-persian-v4 | 32,4 % | 10,8 % |

whisper.cpp en audio largo (whisper-cli, ajustes por defecto, primeros 10 minutos del mismo podcast):

| Modelo | WER | Segmentos | Longitud mediana de segmento |
|---|---|---|---|
| este modelo (v5) | 13,2 % | 50 | 11,8 s |
| este modelo, v4 | 23,2 % | 21 | 30,0 s |

Audio sin habla: 153 clips de musica, aplausos, ruido de sala y silencio de videos retenidos (Silero VAD detecta menos del 5 % de habla en cada uno). La tabla muestra en cuantos clips el modelo escribio alguna palabra.

| Modelo | Clips con palabras | Palabras por clip |
|---|---|---|
| este modelo (v5), modo con marcas de tiempo | 3 % | 0,1 |
| este modelo (v5), sin marcas de tiempo | 60 % | 1,0 |
| este modelo, v4 | 16 % | 0,7 |
| este modelo, v3 | 100 % | 17,7 |
| openai/whisper-large-v3-turbo | no disponible | 1,3 |

Los resultados estan declarados por el autor en la model card y no estan verificados de forma independiente (verified: false).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 809 M parametros; en precision fp16 los pesos ocupan aproximadamente 1,6 GB, por lo que con overhead de activaciones y buffers de audio se puede ejecutar en torno a 2-3 GB de VRAM. En cuantizacion GGML de 8 bits, menos de 1 GB.
- GPU recomendadas: el autor cita una RTX 4070 Ti para la medicion de velocidad (podcast de 70 minutos en unos 25 s). Cualquier GPU consumer con 4 GB o mas de VRAM deberia poder ejecutarlo; A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 4 GB de VRAM; tambien es viable en CPU mediante whisper.cpp/GGML.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), whisper.cpp con el binario GGML incluido, filtro whisper de FFmpeg. No se documentan integraciones especificas con vLLM, TGI u Ollama.
- Latencia y throughput: un podcast de 70 minutos en aproximadamente 25 s en RTX 4070 Ti segun el autor; no se proporcionan mas cifras de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER medio (test declarado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-persian (v5) | 809 M | ventana de 30 s, audio largo por piezas | 12,4 | CC-BY-4.0 | Hugging Face, GGML |
| MohammadKhosravi/whisper-large-v3-Persian | large-v3 (1550 M) | ventana de 30 s | 22,6 | no disponible | Hugging Face |
| sadrasa97/whisper-large-v3-turbo-fa | 809 M | ventana de 30 s | 26,7 | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | ventana de 30 s | 28,8 | MIT (modelo base) | Hugging Face |

La comparativa se basa en los resultados declarados por el autor del modelo sobre los mismos subconjuntos de test; los datos de parametros y licencia de los modelos alternativos no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan declarados por el autor y no han sido verificados de forma independiente.
- Riesgo de sobreajuste a los dominios de entrenamiento: el modelo se entreno con FLEURS-train, subtitulos de YouTube del mismo estilo que las referencias y el split de train de Neyshekar, por lo que las puntuaciones en FLEURS, YouTube y Neyshekar pueden estar infladas respecto a datos completamente nuevos.
- Riesgo de alucinacion en audio sin habla: sin marcas de tiempo, la v5 escribe a menudo una palabra de relleno en silencio (60 % de los clips); se recomienda usar el modo con marcas de tiempo, que baja al 3 %.
- Limitacion de idioma: solo soporta persa (fa); no se garantiza un comportamiento correcto en otros idiomas.
- Limitacion de contexto de audio: ventana de 30 s por segmento; el audio mas largo requiere decodificacion por piezas, y la calidad depende del metodo de troceado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y mantener el aviso de licencia.
- No se documentan sesgos especificos del modelo; al entrenarse con audio de YouTube y habla leida, puede tener un sesgo hacia determinados registros y acentos.
- No se documentan capacidades de tool calling, agentes ni vision; es exclusivamente un modelo de ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/majidsajadipanah/whisper-large-v3-turbo-persian
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Discusion sobre marcas de tiempo (referenciada en la model card): https://huggingface.co/givia/whisper-large-v3-turbo-persian/discussions/2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26.0 (fa): https://huggingface.co/datasets/aliyzd95/common_voice_26_0_fa
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
