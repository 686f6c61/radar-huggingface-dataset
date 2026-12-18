# GarchenArchive/whisper-large-v3-turbo-rinpoche

## Resumen

`whisper-large-v3-turbo-rinpoche` es un modelo de reconocimiento automático de voz (ASR) especializado en tibetano hablado, concretamente en las enseñanzas de Dharma de Garchen Rinpoche. Lo desarrolla GarchenArchive como parte de su pipeline de transcripción del archivo de enseñanzas budistas, y se construye sobre `openai/whisper-large-v3-turbo` mediante dos etapas de ajuste fino: primero un modelo de tibetano general (`whisper-large-v3-turbo-tibetan`) y después uno de enseñanzas budistas (`whisper-large-v3-turbo-tibetan-buddhist`), del que este modelo es el ajuste final.

El modelo tiene 808.878.080 parámetros en precisión fp16, con arquitectura encoder-decoder propia de Whisper, y está orientado a grabaciones de un único hablante a 16 kHz en mono, troceadas en segmentos de menos de unos 9 segundos. Su relevancia radica en que el tibetano es un idioma con recursos ASR muy limitados y en que el modelo se publica con licencia Apache 2.0, lo que permite reutilizarlo en proyectos de digitalización de patrimonio oral.

En la partición de test de `GarchenArchive/stt-rinpoche-202609` (840 filas de la ronda 2) declara un CER de 0,184 y un SER de 0,253; fusionado con `wav2vec2-xls-r-300m-rinpoche` mediante un LLM, el CER baja a 0,164.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) |
| Parámetros totales | 808.878.080 (809 M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio recomendada: segmentos de menos de ~9 s; el decoder se detiene a 448 tokens) |
| Tipos de cuantización | fp16 (el modelo se distribuye y se usa en fp16); no se documentan otras cuantizaciones |
| Idiomas soportados | tibetano (`bo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder de 809 M de parámetros en el que el encoder procesa espectrogramas log-Mel de audio a 16 kHz y el decoder genera tokens de texto de forma autorregresiva. El ajuste se realizó en dos fases encadenadas: una primera etapa de tibetano general (`GarchenArchive/whisper-large-v3-turbo-tibetan`) y una segunda etapa sobre enseñanzas budistas (`GarchenArchive/whisper-large-v3-turbo-tibetan-buddhist`), de la que este checkpoint es el refinamiento final sobre datos de Garchen Rinpoche.

El conjunto de datos de evaluación y, presumiblemente, de ajuste es `GarchenArchive/stt-rinpoche-202609`, con 1.394 segmentos en la partición de test y 840 filas en la ronda 2. No se documentan en la información disponible el número de tokens de audio de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación práctica del modelo no es arquitectónica sino de dominio: el ajuste específico sobre un hablante y un registro (enseñanzas de Dharma) en un idioma de bajos recursos, más la fusión posterior con un modelo wav2vec2 para reducir el CER.

## Capacidades

- Transcripción de voz a texto en tibetano (`bo`) para grabaciones de un único hablante.
- Procesamiento de audio a 16 kHz en mono, con segmentos recomendados de menos de ~9 segundos (el decoder corta a 448 tokens y el tibetano consume unos 45 tokens por segundo, por lo que audio más largo se trunca sin aviso de error).
- Tarea `transcribe` y código de idioma `bo` preconfigurados en el procesador.
- Integración con la librería `transformers` mediante `WhisperForConditionalGeneration` y `WhisperProcessor`.
- Uso combinado con `wav2vec2-xls-r-300m-rinpoche` en un pipeline de fusión gestionado por un LLM para mejorar la precisión.
- No se documentan capacidades de traducción, diarización de hablantes, visión, audio distinto de voz ni tool calling.

## Casos de uso

- Digitalización de archivos de enseñanzas budistas: transcripción masiva de grabaciones de Garchen Rinpoche troceadas en segmentos de menos de 9 segundos, con el modelo como pieza principal del pipeline de Garchen Archive STT.
- Búsqueda y recuperación de contenido en enseñanzas orales: convertir horas de audio en texto indexable para permitir búsquedas por términos en tibetano dentro de un archivo de Dharma.
- Generación de subtítulos para vídeos de enseñanzas: el modelo produce transcripciones en tibetano que después pueden revisarse y alinearse temporalmente con el vídeo.
- Fusión con wav2vec2 para transcripción de mayor precisión: combinar las salidas de este Whisper y de `wav2vec2-xls-r-300m-rinpoche` mediante un LLM reduce el CER de 0,184 a 0,164 en las filas de la ronda 2, lo que lo hace adecuado cuando se prioriza la exactitud sobre la simplicidad del pipeline.
- Investigación en ASR de bajos recursos: servir como punto de partida o referencia para experimentos de ajuste fino en tibetano y otras lenguas con pocos datos, gracias a la licencia Apache 2.0.
- Preservación lingüística y documentación: transcripción de grabaciones de un hablante concreto para construir corpus escritos de tibetano hablado que alimenten estudios lingüísticos o futuros modelos.
- Evaluación comparativa de pipelines ASR: usar el modelo y su conjunto de test `stt-rinpoche-202609` como banco de pruebas reproducible para medir CER, WER y SER con `tibetan_wer` 2.0.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (partición de test de `GarchenArchive/stt-rinpoche-202609`, audio troceado en fragmentos de ≤ 9 s, decodificación greedy en fp16):

| Conjunto | CER | WER | SER |
|---|---|---|---|
| Filas de la ronda 2 (840) | 0,184 | — | 0,253 |
| Partición completa (1.394) | 0,193 | 0,327 | 0,256 |
| Fusión con wav2vec2 (ronda 2) | 0,164 | — | — |

El CER de 0,1837 en las filas de la ronda 2 aparece en el `model-index` con `verified: false`. WER y SER se calcularon con `tibetan_wer` 2.0. No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros modelos ASR en tibetano.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,6 GB solo para los pesos (809 M de parámetros a 2 bytes), más el overhead de activaciones y del procesador; en la práctica, un entorno de 2 a 4 GB de VRAM es suficiente para segmentos cortos.
- GPU recomendadas: cualquier GPU con al menos ~4 GB de VRAM; funciona en tarjetas de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100, H100 o L4 para procesamiento por lotes.
- Cabe en GPU de consumo: sí, con holgura, dado el tamaño de 809 M de parámetros en fp16.
- Opciones de despliegue: `transformers` (uso documentado en la model card), y por compatibilidad con el formato Whisper de `transformers`/safetensors, servidores de inferencia compatibles con la librería; no se documentan en la información disponible recetas específicas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La restricción práctica conocida es el límite de 448 tokens del decoder, que obliga a trocear el audio en segmentos de menos de ~9 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / audio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GarchenArchive/whisper-large-v3-turbo-rinpoche` | 809 M | segmentos < ~9 s | CER 0,184 (ronda 2), 0,193 (completo) | Apache 2.0 | Hugging Face |
| `GarchenArchive/whisper-large-v3-turbo-tibetan-buddhist` | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| `GarchenArchive/whisper-large-v3-turbo-tibetan` | no disponible | no disponible | no disponible | no disponible | Hugging Face (etapa previa) |
| `GarchenArchive/wav2vec2-xls-r-300m-rinpoche` | ~300 M (según nombre) | no disponible | se usa fusionado con este modelo (CER 0,164 conjunto) | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables ni de alternativas externas de ASR en tibetano, por lo que la comparación cuantitativa se limita a los datos del propio modelo.

## Limitaciones y advertencias

- El modelo está ajustado para un único hablante (Garchen Rinpoche): la precisión cae con otros hablantes y con tibetano general.
- El decoder se detiene a 448 tokens; como el tibetano consume unos 45 tokens por segundo, los segmentos de audio superiores a ~9,5 segundos se truncan sin producir ningún error, lo que puede generar transcripciones incompletas silenciosas.
- Riesgo de alucinación y de errores de transcripción en pasajes con ruido, cánticos o vocabulario técnico budista no visto en entrenamiento; el CER de 0,184 implica que aproximadamente uno de cada cinco caracteres puede ser incorrecto.
- Sesgos conocidos: no se documentan análisis de sesgo en la información disponible; al estar entrenado con un solo hablante y un registro concreto, el modelo no es representativo de la diversidad de acentos y dialectos tibetanos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y los checkpoints intermedios pueden tener condiciones propias que conviene verificar antes de redistribuir.
- Caveat de producción: las métricas declaradas en el `model-index` tienen `verified: false`; conviene reproducirlas en el propio dominio antes de desplegar. Además, el modelo se distribuye solo en fp16 y no se documentan cuantizaciones para entornos sin GPU.
- En la decodificación debe mantenerse `clean_up_tokenization_spaces=False` para no alterar la salida en tibetano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GarchenArchive/whisper-large-v3-turbo-rinpoche
- Modelo base (etapa budista): https://huggingface.co/GarchenArchive/whisper-large-v3-turbo-tibetan-buddhist
- Modelo de tibetano general (etapa previa): https://huggingface.co/GarchenArchive/whisper-large-v3-turbo-tibetan
- Modelo wav2vec2 para fusión: https://huggingface.co/GarchenArchive/wav2vec2-xls-r-300m-rinpoche
- Dataset de evaluación: https://huggingface.co/datasets/GarchenArchive/stt-rinpoche-202609
- Librería de métricas `tibetan_wer`: https://pypi.org/project/tibetan-wer/
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-large-v3-turbo
