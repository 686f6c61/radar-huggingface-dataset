# LekhNayak/indic-whisper-turbo

## Resumen

Indic-whisper-turbo es un ajuste fino de openai/whisper-large-v3-turbo orientado a reconocimiento automático del habla (ASR) en tres idiomas de la India: hindi (hi), maratí (mr) y guyaratí (gu). Lo publica el usuario LekhNayak en Hugging Face bajo licencia MIT, con fecha de creación el 28 de diciembre de 2026.

El modelo parte de los pesos de whisper-large-v3-turbo (808,9 millones de parámetros) y se especializa en transcripción de audio en esos tres idiomas, un caso con poca cobertura en los modelos multilingües genéricos. Según la model card, la tasa de error de palabras (WER) media sobre 3.333 clips no vistos de FLEURS e IndicVoices pasa del 63,6 % antes del ajuste al 22,1 % después, lo que supone una mejora sustancial en la precisión de transcripción para los idiomas objetivo.

Su relevancia radica en que ofrece una alternativa ligera (3,2 GB en el repositorio, sin necesidad de ejecutar un modelo de 1.550 millones de parámetros como whisper-large-v3) con resultados razonables en hindi, maratí y guyaratí, además de una licencia permisiva y un uso directo mediante la librería `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder, ajuste fino de openai/whisper-large-v3-turbo) |
| Parámetros totales | 808.878.080 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento en el pipeline; se recomienda chunk_length_s=30, y 12 para guyaratí) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | hindi (hi), maratí (mr), guyaratí (gu) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-large-v3-turbo`, que a su vez es una variante optimizada de Whisper large-v3 con un decodificador reducido (de 32 a 4 capas), lo que explica su tamaño de 808,9 millones de parámetros frente a los 1.550 millones de large-v3. La arquitectura es encoder-decoder transformer con atención estándar, pensada para transcripción de audio a texto con marcas de tiempo y detección de idioma.

El ajuste fino se realizó sobre tres conjuntos de datos: Google FLEURS, ai4bharat/IndicVoices y ai4bharat/Kathbath, todos ellos con licencia CC BY 4.0 según indica la model card. No se especifican en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La evaluación se realizó sobre 3.333 clips no vistos de FLEURS e IndicVoices, con una reducción del WER medio del 63,6 % al 22,1 %.

## Capacidades

- Reconocimiento automático del habla (transcripción) en hindi, maratí y guyaratí.
- Detección de idioma y especificación manual del idioma y la tarea (`transcribe`/`translate`) mediante argumentos en `generate_kwargs`.
- Segmentación automática de audios largos mediante `chunk_length_s` (30 s por defecto; 12 s recomendado para guyaratí).
- Compatibilidad directa con el pipeline `automatic-speech-recognition` de `transformers`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido (etiquetas think).
- Capacidades multilingües limitadas a los tres idiomas indicados; no consta soporte para otros idiomas del subcontinente indio.

## Casos de uso

- Transcripción de reuniones y entrevistas en hindi, maratí o guyaratí: el modelo procesa segmentos de 30 s con una WER media del 22,1 % en datos no vistos, lo que permite generar actas automáticas de conversaciones en entornos empresariales o legislativos de esas regiones.
- Subtitulado y accesibilidad de vídeo: integrado en un pipeline de post-procesado que divide el audio en tramos de 30 s (12 s para guyaratí), genera texto y lo sincroniza con el vídeo para crear subtítulos.
- Atención al cliente por voz en centros de llamadas regionales: la transcripción en tiempo casi real permite alimentar sistemas de análisis de sentimiento y categorización de consultas en los tres idiomas.
- Archivado y búsqueda de contenidos audiovisuales: transcripción masiva de archivos de radio, pódcast o retransmisiones para habilitar búsqueda por texto en bases de datos que antes solo tenían audio.
- Generación de minutos en entornos judiciales o administrativos de India: conversión de declaraciones o sesiones grabadas en texto indexable, con la ventaja de una licencia MIT que permite integrarlo en software propietario.
- Investigación lingüística y creación de corpus: transcripción de grabaciones de campo para proyectos de documentación lingüística en hindi, maratí y guyaratí, con la posibilidad de usar el modelo como base para posteriores ajustes finos.
- Sistemas de dictado en aplicaciones móviles: el tamaño compacto (808,9 millones de parámetros) y el formato safetensors permiten desplegarlo en entornos con recursos limitados frente a large-v3.

## Benchmarks y rendimiento

| Métrica | Antes del ajuste | Después del ajuste |
|---|---|---|
| WER medio en 3.333 clips no vistos (FLEURS + IndicVoices) | 63,6 % | 22,1 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR) en la información disponible. El repositorio del autor enlazado en la model card incluye resultados completos y limitaciones, pero no se han detallado en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,7-2 GB para los pesos más memoria intermedia y activaciones; en cuantización de 8 bits, alrededor de 1 GB; en 4 bits, por debajo de 600 MB. No se dispone de cifras oficiales del autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente en FP16; una RTX 3090 o RTX 4090 ofrece margen amplio para procesado por lotes y audios largos; para despliegue en servidor, A10G, L4 o A100 son adecuadas.
- Cabe en GPU de consumo: sí, en gamas medias como RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso tarjetas de 4-6 GB en cuantización.
- Opciones de despliegue: `transformers` con el pipeline `automatic-speech-recognition`, vLLM (soporte experimental para Whisper), TGI si se habilita soporte ASR, y servidores basados en ONNX Runtime o CTranslate2 para mayor eficiencia. No consta que existan versiones GGUF o soporte directo en Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LekhNayak/indic-whisper-turbo | 808,9 M | Segmentos de 30 s (12 s recomendado para guyaratí) | hi, mr, gu | MIT | Hugging Face |
| openai/whisper-large-v3-turbo | 808,9 M | Segmentos de 30 s | ~99 idiomas (incluye hi, mr, gu) | MIT | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | Segmentos de 30 s | ~99 idiomas | MIT | Hugging Face |
| ai4bharat/indicwav2vec | no disponible | no disponible | 40 idiomas indios | no disponible | Hugging Face / GitHub |

Frente a whisper-large-v3-turbo, indic-whisper-turbo reduce el WER medio en hindi, maratí y guyaratí del 63,6 % al 22,1 %, a costa de perder cobertura multilingüe general. Frente a whisper-large-v3, ofrece un tamaño casi la mitad y un rendimiento comparable en los tres idiomas objetivo. Frente a alternativas especializadas como IndicWav2Vec de AI4Bharat, no hay datos comparativos disponibles en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al tratarse de un ajuste fino sobre tres idiomas de la India, es probable que herede los sesgos de género, acento y dialecto presentes en Whisper large-v3 y en los datasets FLEURS e IndicVoices.
- Riesgo de alucinación: la model card advierte explícitamente de que, ante silencio o ruido, el modelo puede inventar algunas palabras. En producción conviene aplicar detección de voz (VAD) para filtrar segmentos sin habla.
- Limitaciones de contexto e idioma: solo cubre hindi, maratí y guyaratí; para otros idiomas hay que recurrir al modelo base. Los audios se procesan en segmentos de 30 s (12 s recomendados para guyaratí), lo que puede perder contexto entre segmentos en grabaciones largas.
- Restricciones de licencia: la licencia MIT permite uso comercial sin restricciones, siempre que se mantenga el aviso de copyright. Los datos de entrenamiento (FLEURS, IndicVoices, Kathbath) son CC BY 4.0, por lo que su uso en investigación y producción es compatible con fines comerciales con atribución.
- Caveats para producción: el modelo tiene muy pocas descargas e interacciones en el Hub (0 descargas y 1 like en la fecha de consulta), lo que sugiere que está recién publicado y sin validación comunitaria extensa. Conviene evaluarlo en el propio dominio antes de sustituir a large-v3 en producción. No se documentan métricas de latencia, throughput ni robustez ante ruido de fondo, acentos regionales específicos o audio telefónico de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LekhNayak/indic-whisper-turbo
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Código, resultados completos y limitaciones: https://github.com/LekhNayak/indic-whisper
- Dataset FLEURS (Google): https://huggingface.co/datasets/google/fleurs
- Dataset IndicVoices (AI4Bharat): https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath (AI4Bharat): https://huggingface.co/datasets/ai4bharat/Kathbath
