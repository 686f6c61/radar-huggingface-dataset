# debdut/bhatiyali-fp16

## Resumen

Bhatiyali 120M (MLX FP16) es un modelo de reconocimiento automático del habla (ASR) basado en arquitectura Conformer con cabeza CTC, derivado del modelo upstream `kazalbrur/bangla-asr-conformer-120m-dialects`. Lo publica el usuario debdut en Hugging Face como conversión a formato MLX en precisión FP16, orientada a inferencia eficiente en hardware Apple Silicon. El modelo está especializado en bengalí (bangla) y sus variantes dialectales regionales.

Con 121,5 millones de parámetros, el modelo ocupa 243,1 MB en disco y requiere un pico de memoria de 647 MB durante la inferencia, lo que lo sitúa en la categoría de modelos ligeros desplegables en dispositivos de consumo. Su relevancia radica en ofrecer ASR dialectal de bengalí con marcas de tiempo opcionales y un rendimiento declarado de 15,13 % WER y 5,70 % CER, con un RTFx de 201,8 en el entorno de referencia del autor.

La ficha se basa únicamente en los metadatos del Hub y la model card pública; no hay información sobre el proceso de entrenamiento, la licencia ni los idiomas más allá del bengalí.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer con cabeza CTC (Conformer-CTC) |
| Parametros totales | 121.519.745 (aproximadamente 120M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; la ventana depende del audio de entrada) |
| Tipos de cuantizacion | FP16 (formato MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | Bengalí (bn) y dialectos regionales |
| Licencia | No disponible |
| Formato de pesos | MLX (FP16); el repositorio incluye safetensors |
| Tamano en disco | 243,1 MB |
| Pico de memoria en inferencia | 647,0 MB |
| Tiempo de carga | 0,01 s (entorno de referencia del autor) |
| RTFx | 201,8 |
| WER global | 15,13 % |
| CER global | 5,70 % |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer, que combina bloques de auto-atención con convoluciones para capturar dependencias locales y globales en la secuencia de audio, y una cabeza CTC (Connectionist Temporal Classification) para la decodificación de transcripciones sin necesidad de alineamientos explícitos. Esta combinación es habitual en ASR y permite emitir transcripciones con marcas de tiempo mediante la opción `--timestamps` del script de inferencia.

No se dispone de información sobre el número de tokens o horas de audio utilizadas en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en ASR). La model card indica que el modelo upstream es `kazalbrur/bangla-asr-conformer-120m-dialects`, por lo que el entrenamiento y la especialización dialectal corresponden a ese repositorio; esta publicación es una conversión a MLX FP16.

## Capacidades

- Transcripción de voz a texto en bengalí (bangla) y variantes dialectales regionales.
- Generación de marcas de tiempo por segmento mediante la opción `--timestamps`.
- Decodificación CTC, adecuada para audio continuo sin segmentación previa obligatoria.
- Inferencia optimizada para Apple Silicon mediante el formato MLX en FP16.
- No se documentan capacidades de traducción, diálogo, tool calling, agentes ni procesamiento multimodal más allá del audio de entrada.

## Casos de uso

- Transcripción de audio en bengalí en aplicaciones móviles o de escritorio sobre Mac con Apple Silicon: el modelo cabe en 647 MB de pico de memoria y carga en 0,01 s, lo que permite integrarlo en apps locales sin depender de la nube.
- Subtitulado y generación de transcripciones con marcas de tiempo: la opción `--timestamps` facilita la alineación temporal para vídeos, podcasts o grabaciones de reuniones en bengalí.
- Procesamiento por lotes de archivos de audio en pipelines de investigación lingüística: el RTFx de 201,8 indica que puede transcribir audio mucho más rápido que en tiempo real en el entorno de referencia, útil para corpus dialectales.
- Sistemas de atención al cliente en bengalí: transcripción de llamadas o mensajes de voz para su posterior análisis o enrutamiento, aprovechando el soporte de dialectos regionales.
- Archivado y búsqueda de contenido hablado: convertir grabaciones históricas o entrevistas en bengalí a texto indexable.
- Evaluación comparativa de ASR dialectal: el modelo sirve como referencia ligera para medir WER/CER en variantes del bengalí frente a otros sistemas.

## Benchmarks y rendimiento

Datos publicados en la model card del autor:

| Metrica | Valor |
|---|---|
| WER global | 15,13 % |
| CER global | 5,70 % |
| WER/CER para `bn` | 15,13 % / 5,70 % |
| RTFx | 201,8 |
| Tiempo de carga | 0,01 s |
| Pico de memoria | 647,0 MB |
| Tamano en disco | 243,1 MB |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparativas con modelos de referencia) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 647 MB de pico durante la inferencia en FP16, según la model card.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) al ser un modelo en formato MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no hay datos para GPUs NVIDIA o AMD.
- Opciones de despliegue: el autor proporciona un script de inferencia (`scripts/nemo_ctc_mlx_infer.py`) y descarga mediante `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 201,8 en el entorno de referencia del autor; no se especifican latencias absolutas por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bhatiyali 120M (MLX FP16) | 121,5M | No disponible | WER 15,13 % / CER 5,70 % (bn) | No disponible | Hugging Face (debdut/bhatiyali-fp16) |
| Upstream `kazalbrur/bangla-asr-conformer-120m-dialects` | Aproximadamente 120M | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otros modelos ASR en bengalí | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene consultar el repositorio upstream antes de desplegarlo en producción.
- Cobertura lingüística limitada al bengalí y sus dialectos; no está pensado para otros idiomas.
- El WER de 15,13 % implica un margen de error significativo en transcripciones, especialmente en audio con ruido, solapamiento de hablantes o dialectos poco representados.
- No se documenta el dominio ni la calidad del audio de entrenamiento, por lo que el rendimiento fuera de ese dominio es incierto.
- Formato MLX: la inferencia está orientada a Apple Silicon; usarlo en otros entornos requeriría conversión adicional.
- No hay información sobre sesgos, datos personales en el entrenamiento ni medidas de privacidad.
- Al ser una conversión de terceros (debdut) del modelo upstream, la trazabilidad y el mantenimiento dependen del autor de la conversión.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/debdut/bhatiyali-fp16
- Modelo upstream: `kazalbrur/bangla-asr-conformer-120m-dialects` (referenciado en la model card; no se proporciona URL directa en la información disponible)
