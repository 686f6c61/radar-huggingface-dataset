# givia/whisper-large-v3-turbo-persian

## Resumen

Whisper large-v3-turbo persian es un ajuste fino completo del modelo de reconocimiento de voz openai/whisper-large-v3-turbo, desarrollado por el usuario givia, especializado en transcripción de persa (farsi) hablado. El modelo parte de la arquitectura transformer encoder-decoder de Whisper, con 809 millones de parámetros, y se ha entrenado sobre aproximadamente 260 horas de audio persa con licencias abiertas: audio conversacional de YouTube con subtítulos creados por los propios creadores, además de habla leída formal.

Su principal aportación es la transcripción literal y coloquial: en lugar de reescribir el habla en persa formal escrito, reproduce lo que se dijo realmente, con puntuación y marcas de pausa. A partir de la versión 6, los segmentos de salida se alinean con límites de frase, lo que mejora la legibilidad de los subtítulos generados por decodificadores de audio largo como whisper.cpp.

El modelo es relevante porque cubre un hueco práctico en el ecosistema de ASR persa: ofrece un WER de 6,9 % en FLEURS fa_ir y un WER medio de 12,6 % en un conjunto de pruebas cortas, frente a valores de 22-30 % de alternativas comparables. Incluye además una versión GGML lista para whisper.cpp y el filtro whisper de FFmpeg.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 808.878.080 (809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por chunk, con decodificación de audio largo) |
| Tipos de cuantizacion | safetensors en bf16/fp16; version GGML incluida (ggml-persian-v3-turbo.bin) |
| Idiomas soportados | persa (fa) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors, GGML |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de openai/whisper-large-v3-turbo, que emplea la arquitectura transformer encoder-decoder característica de Whisper con atención estándar y una ventana de entrada de 30 segundos de audio. El ajuste se realizó sobre aproximadamente 260 horas de habla persa de licencia abierta, combinando audio conversacional de YouTube con subtítulos de creadores y habla leída formal. Los conjuntos de datos citados incluyen google/fleurs, espnet/yodas2, shekar-ai/Neyshekar, aliyzd95/common_voice_26_0_fa y MahtaFetrat/Mana-TTS.

La innovación técnica principal de la versión 6 es el re-corte de los ejemplos de entrenamiento con marcas temporales: cada ejemplo se alineó forzosamente palabra por palabra y se recortó en límites de frase, en las pausas entre frases. Esto hace que los segmentos de salida empiecen y terminen en fronteras de frase, algo crítico para decodificadores de audio largo. La versión 5 recuperó la capacidad de predecir marcas temporales, que se había perdido en versiones anteriores, entrenando con marcas temporales en la mitad de los ejemplos y con ventanas de 30 s cortadas en puntos arbitrarios. No se menciona el uso de RLHF ni DPO en la información disponible.

## Capacidades

- Reconocimiento automático de voz en persa con salida literal y coloquial, incluyendo formas como «نمی‌دونم», «میشه» o «داره».
- Salida con puntuación: coma persa («،»), punto («.») e interrogación («؟»).
- Marcas temporales a nivel de frase desde la versión 6: los segmentos comienzan y terminan en pausas entre frases.
- Comportamiento silencioso ante música y silencio en modo con marcas temporales: devuelve transcripción vacía en audio sin habla.
- Compatibilidad con whisper.cpp y el filtro whisper de FFmpeg mediante la versión GGML incluida.
- Velocidad comparable a turbo: un pódcast de 70 minutos se transcribe en unos 25 s en una RTX 4070 Ti.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Subtitulado automático de vídeo en persa: el modelo genera segmentos alineados con frases y marcas temporales, lo que permite producir subtítulos legibles en plataformas de vídeo sin cortar palabras ni frases a mitad.
- Transcripción de pódcasts y entrevistas largas: con decodificación de audio largo en whisper.cpp o FFmpeg, un episodio de 70 minutos se procesa en unos 25 s en una RTX 4070 Ti, adecuado para pipelines de publicación rápida.
- Actas y notas de reuniones en persa coloquial: la salida literal conserva el registro hablado real, útil para documentar conversaciones internas sin reescritura formal.
- Archivado y búsqueda de contenido audiovisual: la transcripción con puntuación y marcas temporales permite indexar y buscar fragmentos concretos en archivos de audio y vídeo.
- Generación de corpus para investigación lingüística: la salida coloquial y normalizada facilita estudios de habla espontánea y variación dialectal persa.
- Integración en aplicaciones de accesibilidad: transcripción en tiempo casi real de contenido hablado en persa para subtitulado en directo o diferido.
- Preprocesado para pipelines de NLP en persa: la transcripción sirve como entrada para resumen, traducción o análisis de sentimiento sobre audio.

## Benchmarks y rendimiento

Resultados declarados por el autor (WER en %, menor es mejor). Los conjuntos de prueba son subconjuntos fijos y se usaron los mismos clips para todos los modelos: 300 clips de FLEURS, 150 + 150 segmentos retenidos de YouTube/YODAS2 y 300 clips de Neyshekar. El texto se normaliza antes de puntuar.

| Modelo | FLEURS | YouTube (canales no vistos) | YODAS2 | Neyshekar | Media |
|---|---|---|---|---|---|
| Este modelo (v6) | 6,9 | 14,0 | 23,0 | 6,3* | 12,6 |
| Este modelo, v5 | 6,4 | 14,2 | 23,1 | 5,8* | 12,4 |
| Este modelo, v4 | 6,7 | 14,4 | 22,6 | 5,9* | 12,4 |
| Este modelo, v3 | 6,4 | 14,4 | 23,0 | 6,0* | 12,4 |
| MohammadKhosravi/whisper-large-v3-Persian | 11,9 | 30,8 | 34,8 | 12,9 | 22,6 |
| AmirMohseni/whisper-large-v3-persian-bf16 | 12,2 | 29,9 | 34,9 | 13,2 | 22,5 |
| sadrasa97/whisper-large-v3-turbo-fa | 14,4 | 34,5 | 41,2 | 16,6 | 26,7 |
| openai/whisper-large-v3 | 17,3 | 35,8 | 37,3 | 21,0 | 27,8 |
| openai/whisper-large-v3-turbo | 18,7 | 34,0 | 36,3 | 26,4 | 28,8 |
| nezamisafa/whisper-persian-v4 | 12,6 | 45,0 | 45,7 | 17,5 | 30,2 |
| vhdm/whisper-large-fa-v1 | 14,0 | 51,3 | 62,6 | 21,2 | 37,3 |

\* El modelo se entrenó con el split de entrenamiento de Neyshekar, que no comparte hablantes con el split de prueba, por lo que su puntuación en Neyshekar es en dominio. También se entrenó con FLEURS-train y con subtítulos de YouTube del mismo estilo que las referencias, por lo que las columnas FLEURS y YouTube deben interpretarse con esa cautela. En la prueba de audio largo no vista (episodio de 70 minutos del Bplus Podcast, con subtítulos manuales), el autor reporta un WER de 12,1 % para la versión 6 con whisper.cpp en los primeros 10 minutos, frente a 13,3 % de la versión 5.

## Requisitos de hardware

- VRAM estimada para inferencia: con 809 M parámetros, en fp16 requiere aproximadamente 1,6 GB de pesos más memoria de activaciones; en la práctica cabe en GPUs consumer de 8 GB o menos según el backend y el tamaño de lote.
- GPU recomendadas: RTX 4070 Ti (referencia del autor para 70 minutos de audio en unos 25 s), así como A100, H100 o RTX 4090 para mayor throughput en producción.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más; la versión GGML permite ejecución en CPU con whisper.cpp.
- Opciones de despliegue: transformers (WhisperForConditionalGeneration), whisper.cpp con el archivo ggml-persian-v3-turbo.bin, filtro whisper de FFmpeg; no se documentan vLLM, Ollama ni TGI para este modelo.
- Latencia y throughput: aproximadamente 25 s para 70 minutos de audio en RTX 4070 Ti según el autor; no se proporcionan más cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de audio | WER medio (conjuntos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| givia/whisper-large-v3-turbo-persian (v6) | 809 M | ventana de 30 s con decodificación de audio largo | 12,6 | cc-by-4.0 | Hugging Face, GGML |
| MohammadKhosravi/whisper-large-v3-Persian | no disponible (base large-v3) | ventana de 30 s | 22,6 | no disponible | Hugging Face |
| AmirMohseni/whisper-large-v3-persian-bf16 | no disponible (base large-v3) | ventana de 30 s | 22,5 | no disponible | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | ventana de 30 s | 28,8 | MIT (según OpenAI) | Hugging Face |

La comparativa se basa en los resultados declarados por el autor en su model card; no se dispone de evaluaciones independientes.

## Limitaciones y advertencias

- El modelo está especializado únicamente en persa (fa); no se documenta soporte multilingüe.
- Riesgo de alucinación: en modo sin marcas temporales todavía escribe a menudo una palabra de relleno en audio de silencio; en modo con marcas temporales la tasa de clips sin habla con texto inventado es del 1 %.
- Las puntuaciones de Neyshekar, FLEURS y YouTube son en dominio o de estilo similar al entrenamiento, por lo que pueden sobreestimar el rendimiento en dominios nuevos.
- El rendimiento en canales de YouTube no vistos (14,0 % WER) y en YODAS2 (23,0 % WER) es notablemente peor que en FLEURS, lo que indica sensibilidad a la variación de dominio y de calidad de audio.
- La licencia cc-by-4.0 permite uso comercial con atribución, pero exige cumplir sus condiciones de atribución.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento (YouTube, Common Voice, FLEURS, Neyshekar, Mana-TTS).
- El tamaño del repositorio es de 19,4 GB, lo que puede complicar el despliegue en entornos con almacenamiento limitado.
- No se dispone de datos sobre tool calling, agentes ni otras capacidades más allá de la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/givia/whisper-large-v3-turbo-persian
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Discusión sobre marcas temporales: https://huggingface.co/givia/whisper-large-v3-turbo-persian/discussions/2
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset YODAS2: https://huggingface.co/datasets/espnet/yodas2
- Dataset Neyshekar: https://huggingface.co/datasets/shekar-ai/Neyshekar
- Dataset Common Voice 26.0 fa: https://huggingface.co/datasets/aliyzd95/common_voice_26_0_fa
- Dataset Mana-TTS: https://huggingface.co/datasets/MahtaFetrat/Mana-TTS
