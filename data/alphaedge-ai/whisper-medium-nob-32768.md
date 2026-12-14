# alphaedge-ai/whisper-medium-nob-32768

## Resumen

`whisper-medium-nob-32768` es una variante podada (trimmed) de `openai/whisper-medium` desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) para noruego bokmål (`nb`). La poda consiste en reducir el vocabulario del tokenizador de 51.865 a 32.768 tokens eliminando los tokens poco relevantes para el idioma objetivo, lo que reduce el número de parámetros del modelo un 2,56 % (de 763.857.920 a 744.302.592) y disminuye la huella de memoria.

El modelo mantiene la arquitectura encoder-decoder de Whisper (transformer con encoder de audio y decoder de texto) y se distribuye en formato `safetensors` bajo licencia Apache 2.0, con un tamaño de repositorio de 1,5 GB. Es relevante para despliegues en producción de transcripción en noruego donde el ahorro de memoria y la reducción del vocabulario de salida simplifican la integración, a costa de perder cobertura multilingüe.

La poda se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, siguiendo la metodología de trimming publicada en el blog de Hugging Face. El modelo está etiquetado como `endpoints_compatible` y `region:eu`, lo que facilita su despliegue en infraestructura europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 744.302.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Noruego bokmål (`nb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder que procesa espectrogramas log-Mel de audio de 30 segundos y un decoder autorregresivo que genera tokens de texto. No se ha reentrenado el modelo; la modificación consiste exclusivamente en la reducción del vocabulario del tokenizador y el recorte de las filas correspondientes en la matriz de embeddings del decoder, lo que explica la reducción del 36,82 % en tamaño de vocabulario y del 2,56 % en parámetros totales.

La selección de tokens a conservar se realizó mediante minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, que identifica los tokens más frecuentes en noruego bokmål. El resultado es un modelo que, según el autor, debe rendir de forma similar al original en ese idioma con una huella de memoria menor, pero que puede degradarse en otros idiomas porque los tokens eliminados no están disponibles.

## Capacidades

- Transcripción de voz a texto (ASR) en noruego bokmål.
- Reconocimiento de audio con ventana de 30 segundos por segmento, estándar en Whisper.
- Soporte de la tarea `transcribe` mediante `generate_kwargs` con `language: "norwegian bokmål"`.
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con Hugging Face Endpoints (`endpoints_compatible`).
- No soporta otras tareas de Whisper como traducción o identificación de idioma de forma fiable, dado que el vocabulario se ha recortado para un único idioma.
- No dispone de tool calling, agentes ni modo de razonamiento (es un modelo ASR, no un LLM generativo de propósito general).

## Casos de uso

- Transcripción de reuniones y llamadas en noruego bokmål: el modelo convierte audio de 16 kHz en texto con el pipeline estándar de `transformers`, y su menor huella de memoria permite ejecutarlo en servidores modestos.
- Subtitulado automático de vídeo en noruego: se procesa el audio por segmentos de 30 segundos y se generan subtítulos, reduciendo el coste de almacenamiento frente al modelo original.
- Atención al cliente con análisis de llamadas: transcripción de grabaciones para extraer texto indexable y alimentar sistemas de búsqueda o análisis de calidad.
- Archivado y búsqueda de contenido oral: digitalización de grabaciones históricas o institucionales en noruego para hacerlas consultables por texto.
- Integración en pipelines de accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en entornos noruegos.
- Despliegue en el borde (edge) o en infraestructura europea: gracias a la etiqueta `region:eu` y al menor tamaño, es adecuado para entornos con requisitos de residencia de datos en la UE.
- Prototipado rápido de aplicaciones ASR en noruego: el modelo se carga con `AutoModelForSpeechSeq2Seq` y `AutoProcessor` sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3 GB (744 M de parámetros). En fp16/bf16, alrededor de 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas.
- Cabe en GPU de consumo: sí, en RTX 3060 o superiores; también en GPUs integradas con suficiente memoria compartida para inferencia en CPU.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Inference Endpoints, y servidores compatibles con la librería `transformers`. No se mencionan soportes específicos de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-nob-32768 | 744.302.592 | 30 s | nb | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | 30 s | Multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-small | 244 M (aprox.) | 30 s | Multilingüe | Apache 2.0 | Hugging Face |

Frente a `openai/whisper-medium`, esta variante reduce parámetros y vocabulario a cambio de perder cobertura multilingüe; el rendimiento en noruego bokmål debería ser comparable según el autor, pero no hay benchmarks publicados que lo confirmen. Frente a `whisper-small`, el modelo podado conserva la calidad de la familia medium con una huella menor, aunque sigue siendo más grande que small.

## Limitaciones y advertencias

- El vocabulario recortado elimina tokens de otros idiomas, por lo que el rendimiento fuera del noruego bokmål puede degradarse notablemente.
- No se han publicado benchmarks que validen la equivalencia de rendimiento con el modelo original; la afirmación del autor es cualitativa.
- Riesgo de alucinación inherente a los modelos Whisper en audio con ruido, silencios largos o habla no noruega.
- La ventana de audio está limitada a 30 segundos por segmento; audios más largos requieren segmentación manual.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia base de Whisper.
- El modelo tiene pocas descargas (25) y ningún like en el momento de la consulta, lo que indica poca validación comunitaria.
- No se especifican tipos de cuantización ni formatos alternativos (GGUF), lo que limita su uso en herramientas de inferencia fuera de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-nob-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
