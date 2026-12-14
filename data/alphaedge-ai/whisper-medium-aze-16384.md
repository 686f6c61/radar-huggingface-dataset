# alphaedge-ai/whisper-medium-aze-16384

## Resumen

`whisper-medium-aze-16384` es una variante podada (trimmed) de `openai/whisper-medium` desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en azerbaiyano. El modelo aplica la técnica de trimming sobre el vocabulario del tokenizador de Whisper: reduce el vocabulario de 51.865 a 16.384 tokens, lo que recorta el número de parámetros de 763.857.920 a 727.525.376 (una reducción del 4,76 %) y disminuye la huella de memoria del modelo.

La motivación es práctica: Whisper medium fue entrenado con un vocabulario multilingüe amplio que incluye tokens poco relevantes para un idioma concreto. Al eliminar los tokens no utilizados en azerbaiyano, se obtiene un modelo más ligero que debería mantener un rendimiento similar al original en ese idioma, a costa de degradar su capacidad en otros idiomas. Es relevante para despliegues de ASR en producción donde el azerbaiyano es el idioma objetivo y se busca reducir memoria y coste de inferencia.

El modelo se distribuye en formato safetensors para la librería transformers, con licencia Apache 2.0, y está pensado para su uso mediante el pipeline `automatic-speech-recognition`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 727.525.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | azerbaiyano (az) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper medium de OpenAI, presentada en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). Whisper procesa audio remuestreado a 16 kHz y genera transcripciones mediante un decoder autorregresivo con tokens especiales de idioma y tarea (`transcribe`).

La innovación respecto al modelo base es el trimming del vocabulario: se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en azerbaiyano y se eliminaron del vocabulario los no utilizados, reduciendo su tamaño un 68,41 % (de 51.865 a 16.384 tokens). Esto reduce el número de parámetros en 4,76 % y el tamaño del repositorio a 1,5 GB. No se indica en la información disponible si hubo reentrenamiento posterior al recorte ni detalles sobre RLHF o ajuste fino adicional.

## Capacidades

- Reconocimiento automático del habla (transcripción) en azerbaiyano.
- Procesamiento de audio a 16 kHz con ventana de 30 segundos propia de Whisper.
- Soporte de tarea `transcribe` mediante `generate_kwargs` con idioma y tarea.
- Integración nativa con el pipeline `automatic-speech-recognition` de transformers.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad multilingüe limitada: el recorte de vocabulario degrada el rendimiento en idiomas distintos del azerbaiyano.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de audio en azerbaiyano para subtitulado automático: el modelo convierte grabaciones de 30 s (o segmentadas) en texto, con un vocabulario optimizado para ese idioma que reduce el consumo de memoria frente a Whisper medium completo.
- Atención al cliente en azerbaiyano: transcripción de llamadas o mensajes de voz para alimentar sistemas de análisis de conversaciones, aprovechando la compatibilidad con transformers y el menor tamaño del modelo.
- Generación de actas y notas de reuniones en azerbaiyano: integración en pipelines de grabación y transcripción por lotes, donde el recorte de parámetros reduce el coste por hora de audio procesado.
- Archivado y búsqueda de contenido audiovisual: transcripción de archivos de vídeo o radio en azerbaiyano para indexar y buscar por texto, usando el pipeline de ASR en un servicio backend.
- Investigación en ASR de bajos recursos: el modelo sirve como punto de partida para experimentos de trimming y evaluación de vocabularios reducidos en idiomas con pocos datos, dado que el método y el dataset de minería están documentados.
- Despliegue en entornos con recursos limitados: al ser un 4,76 % más pequeño que Whisper medium, es adecuado para servidores con GPU modesta o para inferencia en CPU cuando el idioma objetivo es el azerbaiyano.
- Prototipado rápido de aplicaciones de voz: la compatibilidad con `endpoints_compatible` permite probar el modelo en la infraestructura gestionada de Hugging Face sin montar infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo tiene 727.525.376 parámetros y un repositorio de 1,5 GB en safetensors, por lo que en precisión completa rondaría los 3 GB de pesos, aunque no se confirma el dtype.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no disponible en la información proporcionada; por tamaño de parámetros es plausible en GPUs consumer con suficiente VRAM, pero no hay datos confirmados.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de transformers (documentado en la model card); endpoints de Hugging Face (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-aze-16384 | 727.525.376 | 16.384 | azerbaiyano | apache-2.0 | Hugging Face (alphaedge-ai) |
| openai/whisper-medium | 763.857.920 | 51.865 | multilingue | apache-2.0 | Hugging Face (openai) |
| openai/whisper-small | no disponible en la informacion proporcionada | no disponible | multilingue | apache-2.0 | Hugging Face (openai) |

El modelo comparado más directo es su base `openai/whisper-medium`: misma arquitectura y licencia, pero con vocabulario completo y 36.332.544 parámetros más. Frente a él, la variante trimmed sacrifica cobertura multilingüe a cambio de un 4,76 % menos de parámetros y un vocabulario un 68,41 % menor. No hay datos de benchmarks que permitan comparar rendimiento real.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en azerbaiyano, por lo que el rendimiento en otros idiomas puede degradarse notablemente; la model card lo advierte explícitamente.
- No hay resultados de benchmarks publicados que validen que el rendimiento en azerbaiyano sea equivalente al de Whisper medium original.
- Riesgo de alucinación y errores de transcripción propio de los modelos Whisper, especialmente con audio ruidoso o acentos no representados en el entrenamiento.
- La ventana de audio de Whisper es de 30 segundos; audios más largos requieren segmentación previa.
- Requiere audio remuestreado a 16 kHz (la model card usa `librosa.load(..., sr=16000)`).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de minería citados.
- El modelo tiene muy poca tracción en el Hub (26 descargas, 0 likes en el momento de la consulta), lo que reduce la evidencia comunitaria sobre su fiabilidad en producción.
- No se documentan cuantizaciones disponibles ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-aze-16384
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
