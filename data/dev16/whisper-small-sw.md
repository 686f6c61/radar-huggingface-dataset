# dev16/whisper-small-sw

## Resumen

Phōnē Whisper Small Swahili es un ajuste fino (fine-tuning) de `openai/whisper-small` para reconocimiento automático del habla (ASR) en suajili (sw). Lo publica el usuario `dev16` en Hugging Face y se ha entrenado sobre el conjunto de datos `google/fleurs`, en concreto sobre la configuración `sw_ke` (suajili de Kenia), según los metadatos de evaluación declarados.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper Small, con 241.734.912 parámetros, y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ofrece una alternativa especializada para transcripción en una lengua de bajos recursos como el suajili, con un WER declarado de 15,42 sobre el split de test de FLEURS.

Es un modelo de nicho, con muy poca tracción en el Hub (69 descargas y 1 like en el momento de la consulta), orientado a desarrolladores que necesiten transcripción de audio en suajili dentro de pipelines de `transformers` o endpoints compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | suajili (sw) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder diseñado para ASR, traducción de voz y detección de idioma, con 241,7 millones de parámetros. El ajuste fino se ha realizado sobre el dataset `google/fleurs` (configuración `sw_ke`) mediante la librería `transformers` y el flujo `generated_from_trainer`.

Los hiperparámetros declarados en la model card son: learning rate de 1e-05, batch de entrenamiento de 16, batch de evaluación de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 500 pasos de warmup, 5000 pasos de entrenamiento y precisión mixta nativa (AMP). La evolución registrada muestra una pérdida de entrenamiento que baja de 0,0207 en el paso 1000 a 0,0003 en el paso 5000, mientras que la pérdida de validación sube ligeramente de 0,3270 a 0,3716, lo que sugiere un cierto sobreajuste en las últimas etapas. El WER de validación mejora de 19,24 en el paso 1000 a 15,42 en el paso 5000.

No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens de audio procesados ni si se aplicaron técnicas de regularización o data augmentation adicionales.

## Capacidades

- Reconocimiento automático del habla (ASR) en suajili.
- Transcripción de audio de hasta 30 segundos por ventana, característica de la familia Whisper.
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al suajili; no se documenta soporte para otros idiomas pese a que el modelo base es multilingüe.

## Casos de uso

- Transcripción de reuniones y llamadas en suajili: el modelo puede procesar audio dividido en segmentos de 30 segundos y generar transcripciones para actas o búsqueda posterior, aprovechando su especialización en `sw_ke`.
- Subtitulado automático de vídeo en suajili: integrado en un pipeline de `transformers` que recibe audio extraído con `ffmpeg` y produce ficheros SRT.
- Atención al cliente en centros de contacto de África Oriental: transcripción de grabaciones para análisis de calidad y detección de temas, con el WER de 15,42 como referencia de precisión esperada.
- Indexación y búsqueda de archivos de audio: convertir grabaciones históricas en suajili a texto para alimentar motores de búsqueda o sistemas RAG.
- Accesibilidad: generación de subtítulos para contenido educativo o institucional en suajili dirigido a personas con discapacidad auditiva.
- Investigación lingüística y sociolingüística: obtención de corpus transcritos de suajili de Kenia para estudios de variación dialectal.
- Prototipado de asistentes de voz en suajili: combinado con un LLM y un TTS, puede formar la etapa ASR de un asistente conversacional.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Split | Metrica | Valor |
|---|---|---|---|---|
| Automatic Speech Recognition | FLEURS (`google/fleurs`, config `sw_ke`) | test | WER | 15,4201 |

Evolución durante el entrenamiento según la model card:

| Paso | Epoca | Validation loss | WER |
|---|---|---|---|
| 1000 | 6,49 | 0,3270 | 19,2393 |
| 2000 | 12,99 | 0,3416 | 16,2158 |
| 3000 | 19,48 | 0,3588 | 16,6454 |
| 4000 | 25,97 | 0,3672 | 16,1362 |
| 5000 | 32,47 | 0,3716 | 15,4201 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni benchmarks de ASR adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (241,7 M de parámetros × 4 bytes) más overhead de activaciones; en fp16/bf16, unos 500 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU con latencia aceptable para audio corto.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face, y en principio exportable a otros runtimes de Whisper (p. ej. `whisper.cpp` o `faster-whisper`) si se convierte el checkpoint, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER FLEURS sw_ke | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dev16/whisper-small-sw | 241,7 M | 30 s por ventana | 15,42 (declarado) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241,7 M | 30 s por ventana | no disponible en la informacion | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 769 M | 30 s por ventana | no disponible en la informacion | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de otros modelos ASR especializados en suajili. El modelo base `openai/whisper-small` es la referencia directa; los modelos medium y large ofrecen mayor capacidad pero también mayores requisitos de hardware.

## Limitaciones y advertencias

- El WER de 15,42 está declarado por el autor y marcado como no verificado (`verified: false`); conviene reproducirlo antes de usarlo en producción.
- El ajuste se ha hecho solo con la configuración `sw_ke` de FLEURS (suajili de Kenia); el rendimiento en otras variedades de suajili (Tanzania, Uganda, República Democrática del Congo) no está documentado.
- La pérdida de validación aumenta en las últimas etapas de entrenamiento (de 0,3270 a 0,3716), lo que sugiere sobreajuste; el checkpoint final puede no ser el óptimo para generalización.
- No se documentan sesgos específicos, pero al derivar de Whisper hereda los sesgos conocidos del modelo base en cuanto a acentos, ruido de fondo y calidad de grabación.
- Riesgo de alucinación en segmentos con silencio, ruido o audio de baja calidad, comportamiento típico de la familia Whisper.
- El modelo está etiquetado únicamente con el idioma `sw`; no se garantiza un comportamiento correcto si se le alimenta con audio en otros idiomas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia del modelo base.
- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"), por lo que faltan detalles sobre datos de entrenamiento, evaluación y usos previstos.
- El repo ocupa 4,8 GB, muy por encima de lo esperable para 241,7 M de parámetros en safetensors; probablemente incluye checkpoints intermedios del Trainer, lo que conviene tener en cuenta al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dev16/whisper-small-sw
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio de Transformers: https://github.com/huggingface/transformers
