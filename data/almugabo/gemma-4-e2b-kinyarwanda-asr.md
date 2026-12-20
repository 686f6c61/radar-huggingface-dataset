# almugabo/gemma-4-E2B-kinyarwanda-asr

## Resumen

`almugabo/gemma-4-E2B-kinyarwanda-asr` es un modelo experimental de reconocimiento automático del habla (ASR) para kinyarwanda, desarrollado por el usuario almugabo a partir de Google Gemma 4 E2B instruction-tuned. El modelo reutiliza el decodificador de texto y el encoder de audio de Gemma 4, ambos ajustados de forma completa sobre 1.393 horas de audio en kinyarwanda procedentes del dataset `almugabo/kinyarwanda_asr_clean_v1`. Su rasgo diferencial es que no se limita a transcribir: genera texto con puntuación y mayúsculas correctas, algo poco habitual en modelos ASR para idiomas de bajos recursos.

El modelo tiene 5.104.297.539 parámetros en los pesos completos según los metadatos del Hub, aunque el autor describe un tamaño efectivo de aproximadamente 2 B, lo que sugiere una arquitectura con compartición o embeddings de gran tamaño. Acepta hasta 30 segundos de audio mono a 16 kHz y se distribuye bajo licencia Apache 2.0 en formato safetensors, con soporte para `transformers` 5.18 y cuantización 4-bit mediante Unsloth. Es relevante ahora porque demuestra que los modelos multimodales de última generación pueden adaptarse a tareas ASR de idiomas africanos con resultados competitivos (WER normalizado del 9,31 % en el test de Digital Umuganda).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (image-text-to-text / multimodal con encoder de audio y decodificador de texto) |
| Parametros totales | 5.104.297.539 (metadatos del Hub); ~2 B efectivos según el autor |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada de audio limitada a 30 s) |
| Tipos de cuantizacion | bf16; 4-bit mediante Unsloth (bitsandbytes estándar produce salida corrupta) |
| Idiomas soportados | kinyarwanda (rw) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 en la model card) |
| Formato de pesos | safetensors |
| Libreria | transformers (probado con 5.18) |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 10,2 GB |
| Modelo base | google/gemma-4-E2B-it |

## Arquitectura y entrenamiento

El modelo parte de Google Gemma 4 E2B instruction-tuned, una arquitectura multimodal que combina un encoder de audio con un decodificador de texto de tipo transformer. El ajuste fino se aplicó de forma completa tanto al decodificador de texto como al encoder de audio, sobre 1.393 horas de audio en kinyarwanda del dataset `almugabo/kinyarwanda_asr_clean_v1`. El modelo base ya incorpora capacidad de procesamiento de audio, lo que permite plantear la transcripción como una tarea de generación condicionada por audio más un prompt de texto.

La innovación principal es el formato de salida: el modelo produce transcripciones con puntuación y mayúsculas, entrenadas de forma explícita. El autor indica que se debe usar un prompt exacto ("Transcribe this Kinyarwanda audio with correct punctuation and capitalization.") porque es el único con el que se entrenó. La decodificación recomendada es greedy con `repetition_penalty` de 1.05, y se sugiere un límite de `max_new_tokens` de 32 + 8 por segundo de audio para evitar salidas desbocadas. No se especifica si hubo RLHF o DPO en el ajuste fino.

## Capacidades

- Reconocimiento automático del habla en kinyarwanda con entrada de hasta 30 segundos de audio mono a 16 kHz.
- Generación de transcripciones con puntuación y mayúsculas correctas.
- Procesamiento por lotes (batching) con `padding_side="left"` y `processor_kwargs={"padding": True}`.
- Soporte de cuantización 4-bit mediante Unsloth, manteniendo capas críticas en bf16.
- Ejecución en GPU o CPU (`device_map="cpu"`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión en la información disponible, aunque el modelo base es multimodal image-text-to-text.

## Casos de uso

- Transcripción de contenido audiovisual en kinyarwanda: el modelo convierte grabaciones de hasta 30 segundos en texto puntuado y con mayúsculas, adecuado para subtitulado de vídeos, podcasts o programas de radio. Para grabaciones más largas se recomienda segmentar con VAD (por ejemplo Silero VAD) en bloques de 15 a 28 segundos y transcribir por lotes.
- Atención al cliente en kinyarwanda: integrado en un pipeline de voz a texto, permite transcribir consultas telefónicas o mensajes de voz de usuarios y alimentar sistemas de respuesta o clasificación de tickets, gracias a su WER normalizado del 9,31 % en dominios equilibrados.
- Documentación de entrevistas y trabajo de campo: investigadores y ONG que recogen testimonios orales en kinyarwanda pueden transcribir entrevistas con puntuación automática, reduciendo el trabajo manual de revisión.
- Accesibilidad y subtitulado en tiempo casi real: el modelo puede desplegarse en GPU de consumo con cuantización 4-bit para generar subtítulos de vídeos educativos o institucionales en kinyarwanda.
- Archivado y búsqueda de audio histórico: transcripción masiva de archivos de radio o grabaciones institucionales para indexación y búsqueda por texto, segmentando previamente las grabaciones largas.
- Evaluación de calidad de audio y datasets: el modelo sirve como referencia para medir WER/CER en nuevos corpus de kinyarwanda, comparando contra los resultados publicados en Digital Umuganda y Common Voice.
- Prototipado de asistentes de voz para idiomas de bajos recursos: sirve como base para experimentos de ASR con puntuación en kinyarwanda, aunque su naturaleza exploratoria desaconseja uso en producción sin validación adicional.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de `almugabo/kinyarwanda_asr_clean_v1`, con hablantes y grabaciones no vistas en entrenamiento:

| Dataset de evaluacion | WER normalizado (%) | CER normalizado (%) | WER con puntuacion y mayusculas (%) |
|---|---|---|---|
| Digital Umuganda test (equilibrado por dominios) | 9,31 | 2,53 | 16,46 |
| Common Voice test (2.000 clips) | 24,05 | 9,37 | 28,32 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 10 a 12 GB para los 5,1 B parámetros completos más overhead de activaciones y audio.
- VRAM estimada en 4-bit con Unsloth: aproximadamente 4 a 6 GB, según el tamaño del lote y la longitud del audio.
- GPU recomendadas: A100, H100 o L40S para bf16 con batching; RTX 4090 o RTX 3090 para bf16 con clips individuales; RTX 4070 o superiores para 4-bit.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 en bf16 y en GPUs de 8 GB o más con cuantización 4-bit vía Unsloth.
- Opciones de despliegue: `transformers` 5.18 o superior con `AutoModelForMultimodalLM` y `AutoProcessor`; Unsloth para 4-bit; ejecución en CPU con `device_map="cpu"` (más lenta). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El autor solo indica que la cuantización 4-bit es "ligeramente menos precisa" y que el límite de `max_new_tokens` de 32 + 8 por segundo de audio detiene salidas desbocadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| almugabo/gemma-4-E2B-kinyarwanda-asr | 5,1 B totales (~2 B efectivos) | Audio hasta 30 s | WER 9,31 % (Digital Umuganda), 24,05 % (Common Voice) | Apache 2.0 | Hugging Face, safetensors |
| google/gemma-4-E2B-it (base) | 5,1 B totales | Multimodal | No disponible para ASR en kinyarwanda | Licencia Gemma 4 | Hugging Face |
| Otros modelos ASR para kinyarwanda | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo exploratorio: el propio autor lo califica como tal, por lo que no se recomienda su uso en producción sin validación exhaustiva.
- Prompt único: solo funciona correctamente con el prompt exacto de entrenamiento; otros prompts pueden degradar la calidad.
- Ventana de audio limitada a 30 segundos: grabaciones más largas deben segmentarse con VAD en bloques de 15 a 28 segundos; cortar a mitad de palabra o frase reduce la precisión en los bordes.
- Cuantización: bitsandbytes estándar (`load_in_4bit=True`) produce salida corrupta porque las embeddings por capa y algunas capas del decodificador deben permanecer en bf16; es obligatorio usar Unsloth.
- Riesgo de alucinación y salidas desbocadas: el autor recomienda limitar `max_new_tokens` a 32 + 8 por segundo de audio para detener salidas runaway.
- Diferencia notable entre dominios: el WER sube del 9,31 % en Digital Umuganda al 24,05 % en Common Voice, lo que indica sensibilidad a la variabilidad de hablantes y condiciones de grabación.
- Nombres propios: en el ejemplo de la model card, nombres de editorial, autor e ilustrador se escriben fonéticamente y en minúsculas, lo que puede requerir postprocesado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0, pero el enlace de licencia apunta a la licencia de Gemma 4, por lo que conviene revisar los términos de uso de Gemma 4 antes de un despliegue comercial.
- Idiomas: solo kinyarwanda; no se documenta soporte multilingüe.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/almugabo/gemma-4-E2B-kinyarwanda-asr
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/almugabo/kinyarwanda_asr_clean_v1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Silero VAD (segmentación de audio): https://github.com/snakers4/silero-vad
- Unsloth (cuantización 4-bit): https://github.com/unslothai/unsloth
