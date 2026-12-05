# medbridge-ai/mms-300m-ewe-waxal

## Resumen

medbridge-ai/mms-300m-ewe-waxal es un modelo de reconocimiento automático de voz (ASR) para el idioma ewé (código ISO 639-3: ee), desarrollado por la organización medbridge-ai. Se trata de una versión fine-tuned del modelo MMS-300M de Meta, una arquitectura wav2vec 2.0 preentrenada sobre más de mil lenguas, adaptada aquí al corpus Nuƒo WAXAL. El modelo resuelve un problema de baja disponibilidad tecnológica: el ewé, lengua hablada en Ghana, Togo y Benín, carece de sistemas de ASR maduros, por lo que este modelo cubre un hueco de idiomas de bajos recursos.

La relevancia del modelo reside en su transparencia: publica métricas de error de palabra (WER) tanto en bruto (50,78 %) como sin puntuación (46,81 %), evaluadas sobre un conjunto de test fijo de 1.443 locuciones dividido en hablantes vistos (37) y estrictamente disjuntos (18). Los parámetros totales, verificados en los pesos safetensors, son 315.534.045, con un repositorio de 1,3 GB. Con un WER aún elevado, es un punto de partida para investigación, no una solución de producción pulida, pero resulta valioso como base para continuar el ajuste fino con datos adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec 2.0 (fine-tuned de Meta MMS-300M) |
| Parametros totales | 315.534.045 |
| Parametros activos | no disponible (arquitectura densa, no MoE) |
| Longitud de contexto | no disponible (limitada por duración de audio; el original MMS trabaja típicamente con segmentos de decenas de segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ewé (ee) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de MMS (Massively Multilingual Speech), la familia de modelos de Meta que extiende wav2vec 2.0 con preentrenamiento auto-supervisado sobre más de 1.100 lenguas y ajuste fino para ASR en un subconjunto de ellas. La arquitectura base es un transformer convolucional-transformer híbrido: un extractor de características convolucional sobre la forma de onda cruda seguido de capas transformer, con una cabeza CTC para decodificar transcripciones sin necesidad de alineación por tramos.

El ajuste fino se realizó sobre el dataset medbridge-ai/Nufo, un corpus de habla en ewé asociado al proyecto WAXAL. No se ha publicado información sobre el número de horas de audio, la composición del corpus ni el protocolo de entrenamiento (épocas, tasa de aprendizaje, tipo de tokenizador). Las métricas reportadas (WER y CER) sugieren evaluación CTC estándar sobre el conjunto fijo `test_full` de 1.443 locuciones, con particiones `test_seen` (37 hablantes presentes en entrenamiento) y `test_unseen` (18 hablantes disjuntos), una práctica adecuada para medir la generalización a hablantes nuevos.

## Capacidades

- Transcripción de habla en ewé a texto mediante decodificación CTC, sin necesidad de alineación externa.
- Evaluación reproducible sobre un conjunto de test fijo y público del dataset Nuƒo, con particiones por hablante.
- Puntuación (punctuation) diferenciada en las métricas: WER con puntuación (50,78 %) y sin puntuación (46,81 %), lo que permite estimar el rendimiento del núcleo acústico-lingüístico.
- Base útil para transfer learning: al ser un MMS-300M fine-tuned, puede reajustarse con más datos de ewé o adaptarse a lenguas cercanas del área gbe.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de ASR puro.
- No incluye capacidades de traducción de habla, diarización de hablantes ni alineación por palabras según la información disponible.

## Casos de uso

- Transcripción de contenido audiovisual en ewé: adaptación de emisiones radiofónicas o podcasts en ewé para generar subtítulos o archivos de texto, aprovechando que el modelo está ajustado específicamente a este idioma.
- Investigación en ASR de lenguas de bajos recursos: punto de partida documentado con métricas públicas para experimentos de mejora, como fine-tuning adicional, adaptación de dominio o combinación con modelos de lenguaje para reducir el WER.
- Construcción de corpora anotados: uso del modelo para transcribir audio en ewé de forma semi-automática y posterior corrección humana, acelerando la creación de datos de entrenamiento para modelos futuros.
- Documentación y preservación lingüística: transcripción de grabaciones de campo, entrevistas o material etnográfico en ewé para archivo lingüístico.
- Sistemas de voz interactivos en fase experimental: prototipos de interfaces de voz para servicios locales en zonas de habla ewé, siempre con supervisión humana dada la tasa de error actual.
- Benchmarking de modelos multilingües de habla: el conjunto de test fijo de 1.443 locuciones con particiones de hablantes vistos y no vistos sirve como referencia comparativa para evaluar otros modelos ASR en ewé.

## Benchmarks y rendimiento

Resultados publicados en la model card, sobre el conjunto de test fijo WAXAL (`test_full`, 1.443 locuciones):

| Metrica | Valor |
|---|---|
| WER (raw, con puntuación) | 50,78 % |
| WER (no-punct, sin puntuación) | 46,81 % |
| CER | declarado como métrica en la configuración, valores no disponibles |

No se han publicado resultados en benchmarks estándar como MMLU o HumanEval (no aplicables a un modelo de ASR), ni comparativas directas con Whisper o MMS base en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315,5 millones de parámetros en precisión FP32, los pesos ocupan unos 1,3 GB; en inferencia con margen para activaciones se estima en torno a 2-3 GB de VRAM, accesible en GPUs de consumo.
- GPUs recomendadas: cualquier GPU moderna de gama media (RTX 3060 de 12 GB, RTX 4060 Ti, T4 en la nube) es suficiente; no se requiere A100 ni H100 para inferencia.
- Encaja sin problemas en GPUs de consumo: el tamaño del repositorio es de 1,3 GB, muy inferior a la VRAM de las GPUs de gama media actuales.
- Opciones de despliegue: transformers de Hugging Face con la clase Wav2Vec2ForCTC (pipeline `automatic-speech-recognition`); compatible con frameworks estándar de ASR basados en wav2vec 2.0. No hay evidencia de soporte directo en llama.cpp u Ollama (formato safetensors, no GGUF).
- Latencia y throughput: no disponibles; al ser un modelo CTC de 300M de parámetros, la inferencia es generalmente más rápida que en tiempo real en GPU para audios de longitud moderada, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma objetivo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medbridge-ai/mms-300m-ewe-waxal | 315,5 M | ewé (específico) | audio (no disponible) | no disponible | HF, safetensors |
| facebook/mms-1b-all (MMS base) | ~1.000 M | 1.100+ lenguas, incluido ewé vía adaptadores | audio hasta ~30 s por segmento | CC-BY-NC 4.0 | HF |
| openai/whisper-large-v3 | ~1.550 M | ~100 lenguas (ewé no soportado oficialmente) | audio de hasta 30 s por ventana | Apache 2.0 | HF |

La ventaja de este modelo frente a Whisper es la cobertura explícita del ewé y la publicación de métricas específicas para esa lengua; frente al MMS base de Meta, ofrece un fine-tuning ya realizado sobre datos de ewé (Nuƒo), aunque con un WER elevado que indica margen de mejora.

## Limitaciones y advertencias

- Tasa de error muy alta: un WER de 46,81-50,78 % significa que aproximadamente una de cada dos palabras se transcribe mal; el modelo no es apto para producción sin revisión humana o mejoras adicionales.
- Riesgo de alucinación típico de CTC: en silencios o ruido puede repetir tokens o vaciar la salida; conviene aplicar filtros de post-procesado.
- Generalización a hablantes nuevos incierta: la model card distingue hablantes vistos y no vistos, pero no publica métricas separadas por partición, por lo que no se puede cuantificar la degradación en `test_unseen`.
- Licencia no disponible: sin una licencia declarada, el uso comercial, la redistribución y los términos jurídicos del modelo quedan sin definir; es imprescindible verificarla antes de cualquier despliegue.
- Cobertura limitada a un solo idioma: no transcribe otras lenguas ni realiza traducción o diarización.
- Datos de entrenamiento escasamente documentados: no hay información sobre horas de audio, equilibrio demográfico del corpus ni sesgos por género, acento o registro, lo que dificulta evaluar sesgos sistemáticos.
- Cero descargas y likes en el momento de la ficha: modelo muy reciente y sin historial de uso comunitario que valide su fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medbridge-ai/mms-300m-ewe-waxal
- Dataset de evaluación Nuƒo: https://huggingface.co (enlace completo al dataset medbridge-ai/Nufo no disponible en la información proporcionada)
