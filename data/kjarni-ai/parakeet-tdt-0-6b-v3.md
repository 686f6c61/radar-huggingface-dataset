# kjarni-ai/parakeet-tdt-0.6b-v3

## Resumen

Parakeet TDT 0.6B v3 es un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por NVIDIA y redistribuido en el Hub por kjarni-ai para su uso con la librería Kjarni. El modelo transcribe voz en 25 idiomas europeos con puntuación, mayúsculas y marcas temporales a nivel de palabra, lo que lo hace adecuado para tareas de transcripción y alineación temporal.

La arquitectura combina un encoder FastConformer con un decodificador Token-and-Duration Transducer (TDT). Con 627 millones de parámetros en pesos completos y un tamaño de repositorio de 2,5 GB en formato safetensors, es un modelo de tamaño medio que puede ejecutarse en GPUs de consumo. La versión de kjarni-ai mantiene los archivos originales de NVIDIA sin cambios y reproduce el comportamiento de `ParakeetForTDT` de transformers con una discrepancia de encoder de 3,3e-6.

Su relevancia radica en la cobertura multilingüe europea (25 idiomas, incluyendo español) con una licencia permisiva CC-BY-4.0, lo que facilita su integración en productos comerciales de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + Token-and-Duration Transducer (TDT) |
| Parametros totales | 627.057.286 (~0,6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | 25 idiomas europeos: en, es, fr, de, bg, hr, cs, da, nl, et, fi, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, sv, ru, uk |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

El modelo emplea un encoder FastConformer, una variante optimizada de Conformer con downsampling de secuencia para reducir el coste computacional, y un decodificador TDT (Token-and-Duration Transducer). El TDT predice conjuntamente el token de salida y su duración, lo que permite decodificación no autorregresiva por saltos y mejora la eficiencia frente a transducers clásicos.

Según la model card, los archivos son los originales de NVIDIA (revisión `541d1f99c6b0c3cd0b11a95167540bb8edefd82b`) sin modificar. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card remite a la ficha original de NVIDIA para datos de entrenamiento, evaluación y limitaciones.

## Capacidades

- Transcripción de voz a texto en 25 idiomas europeos.
- Generación de puntuación y mayúsculas en la salida.
- Marcas temporales a nivel de palabra (word-level timestamps).
- Reconocimiento de voz multilingüe con un único modelo.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se ha documentado soporte de visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y videollamadas: el modelo puede convertir audio en texto con puntuación y marcas temporales por palabra, lo que facilita la generación de actas y la sincronización con subtítulos.
- Subtitulado automático multilingüe: gracias a las marcas temporales por palabra y a la cobertura de 25 idiomas, se puede generar SRT/VTT con alineación precisa para vídeo en plataformas europeas.
- Atención al cliente con análisis de llamadas: permite transcribir grabaciones de call centers en varios idiomas para extraer métricas, palabras clave y cumplimiento.
- Indexación y búsqueda de archivos de audio: la transcripción con timestamps permite construir índices buscables sobre grabaciones largas (podcasts, entrevistas, archivos judiciales o médicos).
- Accesibilidad: generación de transcripciones en directo o diferido para personas con discapacidad auditiva en contenidos en español y otras lenguas europeas.
- Pipeline de datos para entrenamiento de modelos de voz: servir como etiquetador automático de audio para crear datasets de ASR o TTS con alineación temporal.
- Análisis de contenido en medios: transcripción masiva de archivos de radio y televisión para monitorización de medios y análisis de tendencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 627M parámetros en fp32 serían aproximadamente 2,5 GB de pesos, y en fp16/bf16 alrededor de 1,3 GB, más overhead de activaciones y buffers de audio.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, el modelo es compatible con GPUs de consumo como RTX 3090, RTX 4090 o superiores, así como con A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: la librería nativa es Kjarni (soporte en progreso según la model card); al ser archivos de transformers, es compatible con el pipeline `automatic-speech-recognition` de transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/parakeet-tdt-0.6b-v3 | 627M | 25 europeos | CC-BY-4.0 | Hugging Face (kjarni) |
| nvidia/parakeet-tdt-0.6b-v3 | 627M | 25 europeos | CC-BY-4.0 | Hugging Face (NVIDIA) |
| Whisper large-v3 (OpenAI) | ~1,55B | ~99 | MIT | Hugging Face / OpenAI |

La diferencia principal frente al modelo original de NVIDIA es únicamente el empaquetado para Kjarni; los pesos son idénticos. Frente a Whisper large-v3, Parakeet TDT 0.6B v3 es más pequeño (627M frente a ~1,55B), cubre 25 idiomas europeos frente a ~99, y usa una arquitectura TDT con timestamps por palabra nativos, mientras que Whisper es un encoder-decoder transformer con timestamps a nivel de segmento. No se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; la model card remite a la ficha original de NVIDIA.
- Riesgo de alucinación: no cuantificado; como todo modelo ASR, puede producir transcripciones plausibles pero incorrectas en audio con ruido, acentos no representados o solapamiento de hablantes.
- Limitaciones de contexto o idioma: cobertura limitada a 25 idiomas europeos; no se documenta soporte de otros idiomas ni de code-switching.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución obligatoria a NVIDIA y a kjarni-ai.
- Caveats para producción: el soporte en Kjarni está "en progreso" según la model card, por lo que los ejemplos de uso llegarán con la release que lo añada; no se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX) en el repositorio.
- El modelo es una redistribución sin cambios de los pesos de NVIDIA; cualquier limitación del original aplica igualmente.

## Enlaces

- Hugging Face (kjarni-ai): https://huggingface.co/kjarni-ai/parakeet-tdt-0.6b-v3
- Modelo original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Kjarni: https://kjarni.ai
