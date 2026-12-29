# LekhNayak/indic-whisper-small

## Resumen

indic-whisper-small es un ajuste fino (fine-tuning) de openai/whisper-small, el modelo de reconocimiento automático del habla de 244 millones de parámetros publicado por OpenAI, realizado por LekhNayak para transcribir audio en hindi, maratí y guyaratí. Resuelve un problema concreto: el rendimiento de Whisper original sobre estas tres lenguas indoarias es muy pobre, con una tasa de error de palabra (WER) media del 93,5 %.

El ajuste reduce esa cifra al 23,6 % medido sobre 3.333 clips no vistos de FLEURS e IndicVoices, lo que lo convierte en una alternativa ligera y desplegable en hardware modesto para transcripción en estas lenguas. Hereda la arquitectura encoder-decoder transformer de Whisper, con 30 segundos de ventana de audio por segmento y pesos distribuidos en formato safetensors bajo licencia Apache 2.0.

El modelo se publicó en el Hub el 28 de diciembre de 2026 y cuenta con 0 descargas y 1 «like» en el momento de redactar esta ficha, por lo que debe considerarse una publicación temprana y poco validada por la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), 80 log-mel features de entrada |
| Parámetros totales | 241.734.912 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | segmentos de audio de hasta 30 s; el pipeline admite `chunk_length_s` configurable (12 s recomendado para guyaratí) |
| Tipos de cuantización | no disponible en la model card; pesos en fp32/bf16 estándar de Whisper, compatible con cuantización posterior por algoritmo (p. ej. 8-bit) |
| Idiomas soportados | hindi (hi), maratí (mr), guyaratí (gu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 1,0 GB) |
| Modelo base | openai/whisper-small |
| Tamaño del repositorio | 1,0 GB |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small y conserva su arquitectura completa: un encoder que procesa espectrogramas log-mel de 80 canales y un decoder autoregresivo que genera tokens de texto, con soporte de tokens especiales de idioma y tarea. Al no haberse modificado la arquitectura, el tamaño exacto es el del checkpoint base (241.734.912 parámetros según los metadatos del Hub) y la inferencia se puede ejecutar con cualquier implementación compatible con Whisper.

El ajuste se realizó sobre tres corpus con licencia CC BY 4.0: google/fleurs, ai4bharat/IndicVoices y ai4bharat/Kathbath. La model card no detalla el número de tokens, la composición exacta del dataset, la duración del entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco menciona la tasa de aprendizaje, el número de épocas ni la estrategia de evaluación por lengua.

## Capacidades

- Transcripción de voz a texto en hindi, maratí y guyaratí.
- Traducción de discurso a texto inglés (la «task» de Whisper se conserva, aunque la model card solo documenta la tarea `transcribe`).
- Ejecución mediante el pipeline `automatic-speech-recognition` de transformers.
- Control de idioma mediante `generate_kwargs` (`language`, `task`).
- Procesado por segmentos largos mediante `chunk_length_s`, con valores recomendados distintos según la lengua (30 s por defecto, 12 s para guyaratí).
- No se documenta soporte de tool calling, agentes, visión, audio-to-audio ni razonamiento multi-paso.

## Casos de uso

- Subtitulado y transcripción de vídeos en hindi, maratí y guyaratí: el modelo procesa segmentos de 30 s y se puede integrar en pipelines de postproducción para generar subtítulos en formato SRT, con el ajuste de `chunk_length_s=12` para el guyaratí.
- Atención al cliente en lenguas indias: transcripción de grabaciones de llamadas o de mensajes de voz de usuarios, con bajo coste de inferencia al tratarse de un modelo de 242 M de parámetros que cabe en una única GPU de consumo.
- Accesibilidad en centros públicos: conversión de anuncios y avisos hablados en maratí o guyaratí a texto para personas con discapacidad auditiva, desplegable en infraestructura local.
- Generación de datos etiquetados para modelos de traducción: transcripción en masa de audio de IndicVoices o de archivos propios para construir corpora paralelos.
- Anotación de encuestas y entrevistas cualitativas: transcripción de entrevistas en las tres lenguas, con revisión humana posterior dado el WER del 23,6 %.
- Integración en aplicaciones móviles o de borde: el tamaño reducido del checkpoint permite cuantizar y ejecutar la transcripción en dispositivos de gama alta, o en servidores con una CPU potente mediante llama.cpp/whisper.cpp (compatibilidad no documentada por el autor).
- Filtrado de contenido en plataformas: transcripción rápida de audio subido por usuarios para moderación y búsqueda indexada.

## Benchmarks y rendimiento

La model card solo publica un dato agregado:

| Métrica | Antes (whisper-small) | Después (indic-whisper-small) |
|---|---|---|
| WER medio sobre 3.333 clips no vistos (FLEURS + IndicVoices) | 93,5 % | 23,6 % |

No se han publicado resultados desglosados por lengua, ni métricas tipo MMLU, HumanEval o GSM8K (no aplicables a una tarea de ASR), ni comparaciones con otros modelos de ASR. No hay datos de benchmarks desglosados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1–2 GB en fp32, alrededor de 0,5–1 GB en fp16/bf16 y por debajo de 1 GB con cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM, incluidas RTX 3060, RTX 4090, A100, H100 y T4.
- Cabe en GPU de consumo: sí, en todas las NVIDIA de gama media y alta desde la RTX 2060; también en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: `transformers` con `pipeline` (documentado por el autor en la model card). No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni whisper.cpp.
- Latencia y throughput: no disponible. Con 242 M de parámetros, la latencia esperada es baja (del orden de segundos por minuto de audio en GPU de gama media), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LekhNayak/indic-whisper-small | 241,7 M | 30 s por segmento | hi, mr, gu | Apache 2.0 | Hugging Face (repo inicial) |
| openai/whisper-small | 241,7 M | 30 s por segmento | multilingüe (incluye hi, mr, gu) | Apache 2.0 (según Whisper) | Hugging Face, ampliamente validado |
| openai/whisper-medium | 769 M | 30 s por segmento | multilingüe | Apache 2.0 | Hugging Face |
| AI4Bharat / IndicWhisper (modelos de la comunidad) | no disponible en esta búsqueda | no disponible | lenguas indias | no disponible | no disponible |

La ventaja de indic-whisper-small frente a whisper-small es el WER medio (23,6 % frente a 93,5 % en las mismas 3.333 muestras). Frente a modelos de mayor tamaño como whisper-medium o large-v3 no hay comparación publicada, aunque el mayor tamaño tiene capacidad multilingüe más amplia y suele ser más fiable en nombres propios y dominios ruidosos.

## Limitaciones y advertencias

- Con silencio o ruido de fondo, el modelo puede inventar unas cuantas palabras (alucinación), tal y como advierte el autor. No hay mecanismo publicado de detección de silencio.
- WER medio del 23,6 %: aunque es una mejora enorme sobre el 93,5 % de partida, sigue siendo alto para producción sin revisión humana, especialmente en hindi y guyaratí.
- No se publican resultados desglosados por lengua, por lo que no se puede saber qué lengua rinde peor.
- El autor recomienda `chunk_length_s=12` para el guyaratí, lo que sugiere problemas específicos con esa lengua y con segmentos largos.
- No se documenta cuantización oficial, ni evaluación en dominios ruidosos, ni verificación independiente; la model card solo cita la evaluación del propio autor.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia; los datasets utilizados (FLEURS, IndicVoices, Kathbath) son CC BY 4.0 y requieren atribución en sus condiciones.
- El repositorio tiene 0 descargas y 1 «like», por lo que no hay evidencia comunitaria de estabilidad ni de reproducibilidad.
- No hay información sobre sesgos, ni sobre el particionado por sexo, edad o acento, ni sobre el equilibrio del dataset de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/LekhNayak/indic-whisper-small
- Repositorio GitHub del autor (código, resultados y límites): https://github.com/LekhNayak/indic-whisper
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Kathbath: https://huggingface.co/datasets/ai4bharat/Kathbath
