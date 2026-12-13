# Hebrish/Jachnun-ONNX

## Resumen

Jachnun-ONNX es la exportación al formato ONNX del modelo de reconocimiento automático del habla Hebrish/Jachnun, desarrollado por el usuario Hebrish. Se trata de un modelo basado en la arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), una variante de los transducers que predice conjuntamente tokens y duraciones, lo que acelera la decodificación frente a los transducers clásicos. El modelo está especializado en reconocimiento de voz con code-switching entre hebreo e inglés, un escenario habitual en comunidades bilingües y en contenido audiovisual israelí.

La relevancia de esta ficha radica en que se distribuye en formato ONNX, lo que facilita su despliegue en entornos de producción heterogéneos (CPU, GPU, edge) sin depender del ecosistema NeMo original. El repositorio ocupa 15,7 GB y el acceso está restringido: es necesario aceptar las condiciones en Hugging Face antes de descargarlo. La licencia es CC-BY-4.0, lo que permite uso comercial con atribución.

No se dispone de información pública sobre el número de parámetros, la longitud de contexto de audio ni los datos exactos de entrenamiento en la información proporcionada, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventana de audio no especificada) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el repo base puede incluir variantes) |
| Idiomas soportados | ingles (en), hebreo (he), con code-switching entre ambos |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es un Conformer, es decir, un transformer que combina bloques de autoatención con convoluciones depthwise para capturar dependencias locales y globales en la señal de audio. Sobre el encoder Conformer se añade un decoder TDT, que predice simultáneamente el siguiente token y su duración, permitiendo saltos en la secuencia de salida y reduciendo el número de pasos de decodificación frente a un RNN-T estándar. Esta combinación es la empleada por NVIDIA NeMo en sus modelos Parakeet y es habitual en ASR de producción por su equilibrio entre precisión y latencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste fino supervisado específico. El modelo está etiquetado como especializado en code-switching hebreo-inglés, lo que sugiere un corpus de entrenamiento con mezcla de ambos idiomas, pero no se detalla su tamaño ni procedencia. La exportación a ONNX se ha realizado presumiblemente desde el modelo base Hebrish/Jachnun, y el tag "voxtype" sugiere integración con esa herramienta de dictado.

## Capacidades

- Reconocimiento automático del habla (ASR) en hebreo e inglés.
- Manejo de code-switching: transcribe utterances que alternan hebreo e inglés dentro de la misma frase.
- Decodificación TDT, que aporta menor latencia que un RNN-T clásico.
- Ejecución mediante runtime ONNX (onnxruntime), sin dependencia de NeMo en inferencia.
- Adecuado para transcripción por lotes y para dictado en tiempo real (voxtype).
- No se documentan capacidades de diarización, traducción, puntuación explícita ni timestamps a nivel de palabra en la información disponible.

## Casos de uso

- Transcripción de reuniones bilingües hebreo-inglés: el modelo gestiona utterances que mezclan ambos idiomas sin necesidad de conmutar entre dos modelos separados, lo que simplifica el pipeline.
- Subtitulado de contenido audiovisual israelí: series, podcasts y vídeos donde los hablantes alternan hebreo e inglés de forma natural.
- Dictado por voz en herramientas de productividad: integración vía ONNX en aplicaciones de escritorio o web (por ejemplo, voxtype) para escribir texto en hebreo o inglés.
- Atención al cliente en centros de contacto: transcripción de llamadas de soporte en Israel, donde es frecuente la mezcla de idiomas, para su posterior análisis o indexación.
- Generación de actas y notas de reuniones: transcripción por lotes de grabaciones con onnxruntime en servidores CPU, sin necesidad de GPU dedicada.
- Investigación en ASR code-switching: modelo de referencia para experimentos sobre mezcla de idiomas en la familia semítica, comparable con otros modelos NeMo.
- Indexación y búsqueda de archivos de audio: transcripción masiva de archivos para construir índices de búsqueda textual en hebreo e inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 15,7 GB, lo que sugiere pesos en precisión alta (posiblemente fp32 o fp16) y un modelo de tamaño medio-grande. La inferencia ONNX puede ejecutarse en CPU con onnxruntime, aunque con mayor latencia.
- GPU recomendadas: no especificadas. Por el tamaño del repo, cabría esperar GPUs con al menos 16-24 GB de VRAM para cargar los pesos completos en fp32/fp16; no confirmado.
- GPU de consumo: no confirmado. Un modelo de este tamaño podría requerir cuantización a int8 para caber en GPUs de 8-12 GB, pero no se documentan variantes cuantizadas en la información disponible.
- Opciones de despliegue: onnxruntime (CPU/GPU), integración con voxtype; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hebrish/Jachnun-ONNX | Conformer TDT | he, en (code-switching) | ONNX | CC-BY-4.0 | Gated en HF |
| NVIDIA Parakeet (familia) | Conformer TDT | principalmente en | NeMo / ONNX | CC-BY-4.0 (según variante) | Público |
| Whisper (OpenAI) | Transformer encoder-decoder | multilingüe (incluye he, en) | safetensors, GGUF, etc. | MIT | Público |
| ivrit-ai/whisper (variantes) | Whisper fine-tuned | he | safetensors | según variante | Público |

La comparación con Whisper es la más directa para hebreo: Whisper es multilingüe y de licencia permisiva, pero no está especializado en code-switching hebreo-inglés ni emplea decodificación TDT. Los modelos NeMo Parakeet comparten arquitectura pero están orientados principalmente al inglés. No se dispone de datos de rendimiento comparativo para Jachnun-ONNX.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face; no es descargable de forma anónima.
- No se han publicado métricas (WER, latencia) en la información disponible, por lo que no puede evaluarse su calidad frente a alternativas.
- Especializado en hebreo e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes, habitual en ASR.
- No se documentan sesgos específicos, pero al estar entrenado en un dominio bilingüe concreto puede tener peor rendimiento fuera de ese registro.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar los términos exactos del acceso gated.
- El tamaño del repo (15,7 GB) implica requisitos de almacenamiento y memoria considerables para producción.
- No se documentan variantes cuantizadas, lo que puede limitar el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hebrish/Jachnun-ONNX
- Modelo base: https://huggingface.co/Hebrish/Jachnun
- DOI: https://doi.org/10.57967/hf/11113
- NVIDIA NeMo (framework de origen de la arquitectura): https://github.com/NVIDIA/NeMo
- onnxruntime: https://github.com/microsoft/onnxruntime
