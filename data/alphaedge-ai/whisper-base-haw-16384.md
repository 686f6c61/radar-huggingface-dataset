# alphaedge-ai/whisper-base-haw-16384

## Resumen

`alphaedge-ai/whisper-base-haw-16384` es una variante podada (trimmed) de `openai/whisper-base` especializada en hawaiano (`haw`). El autor, alphaedge-ai, aplica la técnica de trimming descrita por Hugging Face para reducir el vocabulario del tokenizador de 51.865 a 16.384 tokens, lo que elimina los tokens poco relevantes para el idioma objetivo y reduce el número total de parámetros del modelo un 25,02 % (de 72.593.920 a 54.427.648 parámetros).

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (modelo base, unos 74 M de parámetros en su versión completa) y se distribuye en formato safetensors con licencia Apache 2.0. Su interés radica en que permite desplegar reconocimiento automático de voz en hawaiano con una huella de memoria notablemente menor que el modelo original, manteniendo un rendimiento esperado similar para ese idioma concreto.

Al estar basado en `whisper-base` (no en versiones large), está pensado para entornos con recursos limitados, inferencia en CPU o GPU de gama media, y aplicaciones de transcripción de audio de 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 54.427.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, estándar de Whisper) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; cuantización GGUF/ONNX no publicada) |
| Idiomas soportados | hawaiano (`haw`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales del repositorio: tamaño del repo 0,1 GB, librería `transformers`, pipeline `automatic-speech-recognition`, modelo base `openai/whisper-base` (relación: quantized/trimmed), dataset de minería `lbourdois/fineweb-2-trimming`, 71.087 textos usados para la minería de vocabulario.

## Arquitectura y entrenamiento

El modelo conserva la arquitectura Whisper original: un encoder y un decoder transformer con atención, entrenado originalmente por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). Sobre esa base, alphaedge-ai aplica trimming: se seleccionan los 16.384 tokens más relevantes para el hawaiano a partir de 71.087 textos del dataset `lbourdois/fineweb-2-trimming`, se recorta la matriz de embeddings y la capa de salida del decoder a ese tamaño de vocabulario y se preservan los pesos restantes del modelo original.

La reducción de vocabulario (68,41 % menos tokens) se traduce en una reducción del 25,02 % de parámetros totales. No se indica en la información disponible si hubo reentrenamiento adicional o ajuste fino tras el recorte, ni detalles sobre datos de entrenamiento propios del hawaiano más allá del dataset de minería de vocabulario. Tampoco se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento automático de voz (ASR) en hawaiano, con entrada de audio muestreado a 16 kHz.
- Transcripción de audio de hasta 30 segundos por ventana, estándar de la familia Whisper.
- Soporte de la tarea `transcribe` mediante `generate_kwargs` con `language: "hawaiian"`.
- Integración directa con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible` en los tags).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de archivos de audio en hawaiano en aplicaciones de archivo y preservación lingüística: el modelo puede procesar grabaciones de 16 kHz y generar texto en hawaiano con una huella de memoria reducida, adecuado para servidores modestos.
- Subtitulado automático de contenido audiovisual en hawaiano: al ser un modelo base de 54 M de parámetros, permite generar subtítulos en tiempo casi real en GPU de gama media o CPU con latencia aceptable.
- Integración en pipelines de `transformers` para investigación lingüística: facilita experimentos de ASR en hawaiano sin necesidad de cargar el modelo completo de 72 M de parámetros.
- Despliegue en dispositivos con recursos limitados (edge): la reducción del 25 % en parámetros y del 68 % en vocabulario disminuye el uso de memoria, lo que permite ejecutar el modelo en entornos con poca VRAM o en CPU.
- Prototipado de asistentes de voz en hawaiano: el modelo sirve como componente ASR en sistemas de dictado o búsqueda por voz para ese idioma.
- Evaluación comparativa de técnicas de trimming: útil como referencia para medir el impacto de la reducción de vocabulario en el rendimiento ASR de un idioma de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 54 M de parámetros en precisión fp32, los pesos ocupan aproximadamente 218 MB; en fp16 unos 109 MB. La memoria total necesaria incluye activaciones y buffers de audio, pero no se han publicado cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) e incluso en CPU.
- Opciones de despliegue: pipeline de `transformers` (documentado en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-haw-16384 | 54.427.648 | no disponible (ventana 30 s) | hawaiano | apache-2.0 | Hugging Face |
| openai/whisper-base | 72.593.920 | no disponible (ventana 30 s) | multilingüe | apache-2.0 | Hugging Face |
| openai/whisper-small | no disponible en la información | no disponible (ventana 30 s) | multilingüe | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de otros modelos ASR específicos para hawaiano. El modelo trimmed ofrece un 25,02 % menos de parámetros que `whisper-base` a costa de perder cobertura multilingüe.

## Limitaciones y advertencias

- El modelo está optimizado únicamente para hawaiano; el autor advierte explícitamente de que puede no funcionar bien en otros idiomas porque se eliminaron tokens del vocabulario.
- Riesgo de alucinación en ASR: como cualquier modelo Whisper, puede generar transcripciones plausibles pero incorrectas en audio ruidoso o con acentos no vistos.
- No se han publicado benchmarks que confirmen que el rendimiento en hawaiano sea equivalente al del modelo original; la afirmación del autor es una expectativa, no un dato verificado.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribución correspondiente.
- El modelo tiene muy pocas descargas (10) y ningún like, lo que indica una validación comunitaria mínima.
- No se documentan cuantizaciones GGUF/ONNX ni soporte en herramientas de despliegue alternativas a `transformers`.
- La ventana de audio estándar de Whisper es de 30 segundos; audios más largos requieren segmentación previa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-haw-16384
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
