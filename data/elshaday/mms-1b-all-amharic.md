# Elshaday/mms-1b-all-amharic

## Resumen

Elshaday/mms-1b-all-amharic es un modelo de reconocimiento automático del habla (ASR) para amárico obtenido mediante fine-tuning completo de facebook/mms-1b-all, el modelo multilingüe de Meta AI basado en Wav2Vec2ForCTC. Lo publica el usuario Elshaday (autores: Elshaday Desalegn Asfaw, Martha Yifiru Tachbelie y Solomon Teferra Abate) y su objetivo es transcribir audio en amárico a texto en escritura etíope, un idioma de bajos recursos donde los sistemas ASR comerciales suelen tener coberturas limitadas.

El modelo opera a 16 kHz con un codificador de características congelado y un cabezal CTC ajustado sobre datos de habla amárica del corpus LacunaSpeech. El repositorio ocupa 3,9 GB y se distribuye en formato safetensors con la etiqueta de licencia "other", heredada del modelo base.

Su relevancia radica en que ofrece una alternativa abierta y específica para amárico con métricas publicadas (WER del 22,35 % y CER del 5,92 % en el conjunto de evaluación reservado), aunque el propio autor advierte de que el checkpoint debe verificarse antes de su despliegue y de que los adaptadores de otros idiomas incluidos no deben interpretarse como modelos ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC (familia MMS, modelo base facebook/mms-1b-all) |
| Parametros totales | no disponible (el modelo base se denomina "1b", pero no se detalla el recuento verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana de entrada dependiente de la duración del audio, sin dato publicado) |
| Tipos de cuantizacion | no disponible (solo se indica safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | am (amárico) como idioma objetivo de fine-tuning; etiquetas declaradas: am, ti, om, sid, so, aa, wal |
| Licencia | other |
| Formato de pesos | safetensors |
| Frecuencia de muestreo | 16.000 Hz |
| Tarea | Automatic Speech Recognition (CTC) |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2ForCTC de la familia MMS: un codificador convolucional de características (congelado durante el ajuste) seguido de un transformer de contexto y un cabezal CTC que produce la transcripción. El ajuste se realizó de forma completa (full fine-tuning) sobre datos de habla amárica del corpus LacunaSpeech, con transcripciones de entrenamiento en `AMH_ASR/data/train/text` y de evaluación en `AMH_ASR/data/eval/text`, y audio de origen `LAC_AMH`.

El pipeline de preparación de datos incluye conversión a mono a 16 kHz, normalización Unicode NFC, normalización a minúsculas, eliminación de puntuación y símbolos, filtrado de caracteres fuera del vocabulario del tokenizador amárico, exclusión de enunciados de evaluación de los registros de entrenamiento, filtrado de audios entre 0,5 y 20 segundos y selección aleatoria de 300 ejemplos para validación. La configuración de entrenamiento emplea una tasa de aprendizaje de 3e-5, hasta 15 épocas, batch de 4 con acumulación de gradientes de 4 (batch efectivo de 16), 100 pasos de warmup, evaluación y checkpoint cada 200 pasos, scheduler lineal, semilla 42, gradient checkpointing y precisión mixta FP16 cuando hay CUDA. El mejor checkpoint se selecciona por WER de validación con early stopping (paciencia 5, umbral 0,001).

## Capacidades

- Reconocimiento automático del habla en amárico con salida en escritura etíope.
- Transcripción CTC de audio mono a 16 kHz.
- Manejo de enunciados de entre 0,5 y 20 segundos según el filtrado aplicado en los datos de entrenamiento.
- Soporte multilingüe declarado en metadatos (am, ti, om, sid, so, aa, wal), aunque el ajuste efectivo es solo para amárico.
- Integración estándar con la librería Transformers mediante `AutoProcessor` y `Wav2Vec2ForCTC`, con selección de idioma objetivo mediante `target_lang="amh"`.
- No dispone de tool calling, modo de razonamiento, visión, audio generativo ni capacidades de agente; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de noticias y boletines en amárico: el modelo convierte grabaciones de radio o televisión a texto para archivos digitales y búsqueda posterior, aprovechando su ajuste específico al idioma y su WER publicado del 22,35 %.
- Subtitulado de vídeo en amárico: se puede integrar en un pipeline que extraiga audio a 16 kHz mono y genere subtítulos, con revisión humana dado el nivel de error.
- Atención ciudadana y servicios públicos: transcripción de llamadas o mensajes de voz en amárico para su clasificación y enrutado, usando el modelo como primer eslabón de un sistema de procesamiento de lenguaje.
- Documentación clínica o legal dictada: conversión de notas de voz a texto para revisión por profesionales, siempre con verificación humana por el riesgo de errores en nombres propios y cifras.
- Investigación lingüística y creación de corpus: generación de transcripciones preliminares de grabaciones de campo en amárico para acelerar la anotación manual.
- Accesibilidad: subtitulado en directo o diferido de contenidos en amárico para personas con discapacidad auditiva.
- Evaluación comparativa de ASR en lenguas de bajos recursos: el modelo sirve como referencia reproducible con métricas WER/CER publicadas sobre un conjunto de evaluación reservado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER | 22,35 % |
| CER | 5,92 % |

Las métricas se calcularon con `jiwer` tras normalización de texto sobre el conjunto de evaluación reservado de amárico. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,9 GB en safetensors, por lo que la carga en FP16 requiere del orden de varios GB de memoria, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible; el modelo base MMS-1B está pensado para ejecutarse en GPU con CUDA (el código de ejemplo usa `cuda` si está disponible) y también funciona en CPU.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con suficiente VRAM para cargar el checkpoint en FP16, pero no hay confirmación publicada.
- Opciones de despliegue: Transformers (`AutoProcessor` + `Wav2Vec2ForCTC`) con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elshaday/mms-1b-all-amharic | no disponible (base MMS-1B) | no disponible (audio) | WER 22,35 %, CER 5,92 % en amárico | other | Hugging Face |
| facebook/mms-1b-all | familia MMS-1B | no disponible (audio) | multilingüe, sin métrica específica de amárico en esta ficha | other (CC-BY-NC según el modelo base, no confirmado aquí) | Hugging Face |
| Otros ASR para amárico | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El rendimiento varía según la calidad de grabación, el ruido de fondo, las características del hablante y el estilo de habla.
- El modelo está diseñado para ASR en amárico y no se ha establecido como un modelo multilingüe de transcripción general.
- Los adaptadores de otros idiomas empaquetados no deben interpretarse como modelos ajustados para esos idiomas.
- Los resultados de evaluación se refieren únicamente al conjunto de evaluación reservado especificado.
- La licencia es "other": es necesario revisar los términos del modelo base facebook/mms-1b-all antes de cualquier uso comercial.
- El propio autor advierte de que el ejemplo de inferencia asume que el checkpoint se carga con la interfaz estándar de Transformers y recomienda verificar la carga de adaptadores y del cabezal CTC antes del despliegue.
- Riesgo de alucinación y errores en nombres propios, cifras y terminología especializada propio de los sistemas CTC; se recomienda revisión humana en aplicaciones sensibles.
- El modelo no incluye puntuación ni normalización de mayúsculas en la salida, ya que el entrenamiento eliminó puntuación y símbolos y normalizó a minúsculas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Elshaday/mms-1b-all-amharic
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Massively Multilingual Speech (MMS): https://huggingface.co/facebook/mms-1b-all
