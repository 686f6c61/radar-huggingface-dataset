# Hassan2008s/persian

## Resumen

BuzzASR — Persian es un modelo de reconocimiento automático del habla (ASR) monolingüe para persa, obtenido mediante ajuste fino completo de `openai/whisper-large-v3`. Lo desarrolla el equipo BuzzASR (Lemn Lab), dentro de una suite de 102 modelos ASR especializados por idioma presentada en el paper arXiv:2609.09554 (Findings of EMNLP 2026). El repositorio de Hugging Face está publicado bajo la cuenta `Hassan2008s` con el identificador `Hassan2008s/persian`.

El modelo resuelve el problema de la transcripción de voz en persa con una precisión muy superior a la del Whisper base en modo zero-shot: reduce el CER combinado de FLEURS y Common Voice de 11,98 % a 4,71 %, es decir, aproximadamente 2,5 veces menos errores. La receta de ajuste incluye reemplazo nativo del tokenizador por idioma y ajuste fino multitarea de texto, lo que adapta el decodificador al alfabeto y a las particularidades ortográficas del persa.

Con 1.545.548.800 parámetros y un repositorio de 3,1 GB en safetensors, el modelo se integra directamente en el ecosistema `transformers` y es compatible con endpoints de inferencia. Su relevancia actual radica en que ofrece una alternativa open source (licencia MIT) con rendimiento estado del arte en persa frente a sistemas propietarios o multilingües genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con ajuste fino completo |
| Parametros totales | 1.545.548.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la model card; admite fp16 y cuantizacion estándar de transformers |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3`, un transformer encoder-decoder con 1.545 millones de parámetros diseñado para ASR y traducción de voz. Sobre esa base se aplica ajuste fino completo, no LoRA ni adaptadores: se sustituye el tokenizador nativo por uno específico para persa y se realiza ajuste fino multitarea de texto, de modo que el prompt de idioma y tarea queda fijado en la configuración de generación y no es necesario pasar `language=` en la llamada.

Los datos de entrenamiento combinan audio de FLEURS y Common Voice Corpus 25.0 (Mozilla, marzo de 2025), con límites de muestras por conjunto según el paper, más datos solo de texto del corpus Goldfish (Chang et al., 2026). La evaluación se realiza sobre las particiones de test de FLEURS y Common Voice con métricas CER y WER normalizados. No se detalla en la información disponible el número total de horas de audio ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en persa (monolingüe) con salida en alfabeto persa.
- Reconocimiento automático del habla sobre audio mono a 16 kHz, con ventana estándar de 30 segundos de Whisper.
- Prompt de idioma y tarea integrado en la configuración de generación, sin necesidad de argumentos adicionales.
- Decodificación con parámetros configurables (`num_beams`, `no_repeat_ngram_size`, `repetition_penalty`).
- Integración nativa con `transformers` mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- Compatibilidad con endpoints de inferencia del Hub.
- No dispone de soporte de tool calling, agentes, visión ni audio más allá de la transcripción ASR.

## Casos de uso

- Subtitulado y transcripción de contenido audiovisual en persa: el modelo convierte audio de 16 kHz en texto con un CER del 4,71 % en el conjunto combinado, adecuado para generar subtítulos automáticos con revisión humana ligera.
- Atención al cliente por voz en persa: integrado en un pipeline de telefonía o VoIP, transcribe las llamadas en tiempo casi real y alimenta un sistema de tickets o un chatbot posterior; su licencia MIT permite uso comercial sin restricciones.
- Archivado y búsqueda de grabaciones: transcripción masiva de entrevistas, reuniones o archivos históricos en persa para indexación y búsqueda por texto.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en contenidos en persa, con una precisión notablemente superior a la del Whisper base zero-shot.
- Investigación lingüística y ASR comparativo: el modelo sirve como referencia open source en persa para estudios de CER/WER y para comparar con sistemas multilingües como Omnilingual o MMS.
- Pipelines de datos para entrenamiento: transcripción de corpus de audio en persa para construir datasets de texto o de diálogo, aprovechando el bajo CER en Common Voice.
- Evaluación de calidad de audio y locución: detección de errores de pronunciación o de contenido comparando la transcripción del modelo con un guion de referencia.

## Benchmarks y rendimiento

Resultados publicados en la model card (CER / WER normalizados, en %):

| Conjunto de test | CER | WER | CER de Whisper-large-v3 zero-shot |
|---|---|---|---|
| FLEURS | 5,13 | 15,66 | 7,18 |
| Common Voice 25 | 4,05 | 12,68 | 14,0 |
| Combinado | 4,71 | 14,45 | 11,98 |

La model card afirma que, en el conjunto combinado de FLEURS y Common Voice, el modelo obtiene el CER más bajo entre los sistemas open source comparados: Whisper-large-v3, Omnilingual 1B/7B, MMS, Qwen3-ASR y Cohere Transcribe. No se incluyen en la información disponible las cifras concretas de esos competidores ni resultados de otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,1 GB en fp16 para los pesos (1.545 millones de parámetros); con overhead de activaciones y decodificación, entre 4 y 6 GB en GPU.
- GPU recomendadas: A100, H100 o L40S para producción de alto throughput; RTX 4090 o RTX 3090 para inferencia local con margen amplio.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16; con cuantización a 8 bits o 4 bits podría ejecutarse en GPUs de 4-6 GB, aunque la model card no documenta configuraciones cuantizadas.
- Opciones de despliegue: `transformers` (referencia de la model card), endpoints de inferencia del Hub, y servidores compatibles con Whisper como vLLM, TGI o whisper.cpp/llama.cpp si se convierten los pesos; la model card solo documenta el uso con `transformers`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER combinado (persa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BuzzASR — Persian (este modelo) | 1.545 M | ventana Whisper de 30 s | 4,71 | MIT | Hugging Face (`Hassan2008s/persian`) |
| Whisper-large-v3 (zero-shot) | 1.545 M | ventana Whisper de 30 s | 11,98 | MIT | Hugging Face (`openai/whisper-large-v3`) |
| Omnilingual 1B / 7B | 1 B / 7 B | no disponible | no disponible (la model card lo cita como comparado) | no disponible | no disponible |
| MMS | no disponible | no disponible | no disponible (citado como comparado) | no disponible | no disponible |
| Qwen3-ASR | no disponible | no disponible | no disponible (citado como comparado) | no disponible | no disponible |
| Cohere Transcribe | no disponible | no disponible | no disponible (citado como comparado) | no disponible | no disponible |

La única comparación con cifras concretas en la información disponible es frente a Whisper-large-v3 zero-shot, con una reducción de CER de 11,98 % a 4,71 % en el conjunto combinado.

## Limitaciones y advertencias

- Modelo monolingüe: solo reconoce persa; el audio en otros idiomas no está soportado.
- Evaluación limitada a FLEURS y Common Voice; el rendimiento en otros dominios (ruido de fondo, acentos regionales, dialectos, audio telefónico) puede degradarse y no está documentado.
- Riesgo de alucinación típico de Whisper en segmentos de silencio o audio de baja calidad; la model card recomienda `no_repeat_ngram_size=3` y `repetition_penalty=1.2` para mitigar repeticiones.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y está publicado bajo una cuenta personal (`Hassan2008s`) en lugar de la organización BuzzASR citada en la model card; conviene verificar la procedencia de los pesos antes de usarlos en producción.
- El identificador del modelo en la model card (`BuzzASR/persian`) no coincide con el ID del repositorio consultado (`Hassan2008s/persian`), lo que puede afectar a la reproducibilidad de los ejemplos de código.
- No se documentan configuraciones de cuantización ni requisitos de hardware oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Hassan2008s/persian
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2609.09554
- Página del proyecto: https://lemn-lab.github.io/buzz-asr/
- Organización BuzzASR: https://huggingface.co/BuzzASR
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Common Voice: https://commonvoice.mozilla.org/en/datasets
