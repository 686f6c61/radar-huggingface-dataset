# Mohamedzaki007/whisper-large-v3-turbo-arabic-dialectal

## Resumen

`whisper-large-v3-turbo-arabic-dialectal` es un ajuste fino completo de `openai/whisper-large-v3-turbo` (809M parámetros) especializado en reconocimiento automático de habla (ASR) de árabe multidialectal, con salida sin diacríticos (undiacritized). Lo publica el usuario de Hugging Face Mohamedzaki007 y cubre variedades como levantino (libanés/sirio), magrebí (marroquí/argelino/tunecino), egipcio, del Golfo/saudí, sudanés, iraquí y árabe estándar moderno (MSA).

El modelo parte de la arquitectura Whisper (encoder-decoder transformer con encoder de audio) y se ha entrenado sobre el conjunto `oddadmix/dialectal-arabic-lahgtna-v2-smaller-augmented` (privado), con aproximadamente 36.769 clips de entrenamiento y 932 de test tras filtrado, a 16 kHz mono. El autor declara una mejora sustancial frente al modelo base en su conjunto de test: WER de 0,590 a 0,344 y CER de 0,278 a 0,115.

Es relevante porque el árabe dialectal presenta una gran variabilidad fonética y léxica que los modelos ASR multilingües genéricos suelen transcribir mal; este ajuste fino demuestra que un modelo de 809M puede superar en su dominio a alternativas más grandes (como un modelo de 2,0B) cuando se entrena con datos dialectales limpios y aumentados. El autor lo etiqueta explícitamente como modelo interno/privado y recomienda evaluarlo con datos propios antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR), base `openai/whisper-large-v3-turbo` |
| Parametros totales | 808.878.080 (~809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (límite práctico de audio: clips de hasta 30 s, límite del encoder de Whisper) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; el autor indica que el entrenamiento fuerza carga en fp32) |
| Idiomas soportados | ar (árabe multidialectal: levantino, magrebí, egipcio, del Golfo/saudí, sudanés, iraquí y MSA) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (no LoRA) de `openai/whisper-large-v3-turbo`, un modelo encoder-decoder transformer de 809M parámetros para reconocimiento de voz. El entrenamiento usó batch efectivo de 32, learning rate de 1e-5 con warmup de 500 pasos y decaimiento coseno, 6000 pasos en total, con el mejor checkpoint en el paso 6000 y una duración aproximada de 200 minutos en una única GPU de 32 GB con autocast en bf16 (pesos y `generate()` en fp32). El autor señala que extender el entrenamiento a 12k pasos provocaba sobreajuste: el WER se estancaba alrededor de 0,35 y la eval_loss subía, por lo que 6k pasos es el punto óptimo en su configuración.

Los datos de entrenamiento provienen de `oddadmix/dialectal-arabic-lahgtna-v2-smaller-augmented` (privado), con ~40.000 clips de entrenamiento y 1.000 de test originales, 16 kHz mono y canal único. Cada clip limpio se expandió con variantes aumentadas (ruido, música, velocidad, voz, reverberación/códec) mediante una columna `augmentation`. El preprocesado de las transcripciones eliminó tashkil/harakat y tatweel, y retiró etiquetas no verbales (`[laughter]`, `[exhale]`, `[inhale]`, `[mumble]`, `[cough]`, marcas de tiempo, etc.), pero conservó las consonantes dialectales (گ ڨ چ پ ژ) y la puntuación. Se descartaron clips de más de 30 s (~10%) y algunas filas corruptas, quedando 36.769 clips de entrenamiento y 932 de test. Antes de la limpieza, aproximadamente el 62% de las filas tenían harakat y el 28% tenían etiquetas no verbales.

## Capacidades

- Transcripción de voz a texto en árabe multidialectal (levantino, magrebí, egipcio, del Golfo/saudí, sudanés, iraquí y MSA).
- Salida sin diacríticos (undiacritized), conservando consonantes dialectales y puntuación.
- Reconocimiento de habla sobre audio de 16 kHz mono, con clips de hasta 30 s (límite del encoder de Whisper).
- Pipeline `automatic-speech-recognition` compatible con `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de la tarea `transcribe` con especificación de idioma (`language="ar"`).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de ASR.

## Casos de uso

- Transcripción de llamadas de atención al cliente en árabe dialectal: el modelo puede convertir grabaciones de hasta 30 s por segmento en texto sin diacríticos, cubriendo variantes egipcia, del Golfo o levantina que los ASR genéricos transcriben con mayor error.
- Subtitulado y archivado de contenido audiovisual en árabe dialectal: útil para medios o plataformas que necesitan texto buscable de vídeos en dialectos magrebíes o levantinos, con la ventaja de conservar consonantes dialectales relevantes.
- Análisis de encuestas de voz y entrevistas de campo: permite procesar respuestas habladas en distintos dialectos y obtener transcripciones normalizadas para análisis cualitativo o cuantitativo.
- Sistemas de voz a texto para aplicaciones internas en países árabes: integrable vía `transformers` o endpoints de Hugging Face para dictado o formularios por voz en entornos con variedad dialectal.
- Generación de datos etiquetados para entrenar otros modelos: las transcripciones limpias y sin diacríticos sirven como referencia para pipelines de datos de audio en árabe.
- Evaluación comparativa de ASR en árabe: el modelo y su script `evaluate_model.py` permiten medir WER/CER con una normalización de texto compartida (`normalize.py`) frente a otros modelos en el mismo conjunto de test.
- Prototipado de búsqueda por voz en catálogos o archivos de audio en árabe: la salida sin diacríticos y con puntuación facilita indexación y búsqueda textual.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test `dialectal-arabic-lahgtna-v2` (932 clips retenidos):

| Metrica | Valor |
|---|---|
| WER | 0,344 |
| CER | 0,115 |

Comparativa declarada por el autor en el mismo conjunto de test y con la misma normalización (`clean_text`):

| Modelo | Parametros | WER zero-shot | WER fine-tuned | CER (mejor) |
|---|---|---|---|---|
| whisper-large-v3-turbo (este modelo) | 809M | 0,590 | 0,344 | 0,115 |
| cohere-transcribe-arabic | 2,0B | 0,457 | 0,357 | 0,137 |
| whisper-medium | 769M | 0,717 | 0,358 | 0,123 |
| nemotron-3.5-asr (streaming) | 638M | 0,592 | 0,422 | no disponible |
| whisper-small | 244M | ~0,77 | 0,428 | 0,151 |
| qwen3-asr-0.6b | 938M | 0,756 | 0,676 | 0,408 |
| qwen3-asr-1.7b | 1,7B | no disponible | en entrenamiento | no disponible |

El autor también indica que probó Parakeet-TDT-0.6b-v3 y lo descartó: su preentrenamiento es solo europeo y la transferencia cruzada al árabe convergía demasiado despacio (WER ~0,93 tras 3k pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 809M parámetros en fp16, el peso ronda los 1,6 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos ~4-6 GB de VRAM para fp16; el entrenamiento se realizó en una única GPU de 32 GB con autocast en bf16.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060/4060 o superiores, aunque el autor no publica medidas concretas.
- Opciones de despliegue: `transformers` (código de uso incluido en la model card), endpoints de Hugging Face (`endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-arabic-dialectal | 809M | clips hasta 30 s | 0,344 | apache-2.0 | Hugging Face (público) |
| openai/whisper-large-v3-turbo | 809M | clips hasta 30 s | 0,590 (zero-shot) | no disponible en la información | Hugging Face |
| cohere-transcribe-arabic | 2,0B | no disponible | 0,357 (fine-tuned) / 0,457 (zero-shot) | no disponible en la información | no disponible en la información |
| whisper-medium | 769M | clips hasta 30 s | 0,358 (fine-tuned) | no disponible en la información | Hugging Face |
| nemotron-3.5-asr (streaming) | 638M | streaming | 0,422 (fine-tuned) | no disponible en la información | no disponible en la información |

Según los datos del autor, este modelo obtiene el mejor WER fine-tuned (0,344) del conjunto comparado, seguido de cerca por `cohere-transcribe-arabic` (0,357), que a su vez es el mejor en zero-shot (0,457). Para streaming y baja latencia, el autor señala `nemotron-3.5-asr`.

## Limitaciones y advertencias

- El autor lo marca como modelo privado/interno y recomienda evaluarlo con datos propios antes de usarlo en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index).
- Riesgo de sobreajuste al conjunto de entrenamiento: el autor observó que 12k pasos empeoraban el WER y la eval_loss.
- Límite de audio de 30 s por clip (límite del encoder de Whisper); los clips más largos se descartaron durante el preprocesado.
- Salida sin diacríticos: no apta para tareas que requieran tashkil o vocalización explícita.
- Entrenado sobre un dataset privado, lo que dificulta la reproducibilidad exacta de los resultados.
- Riesgo de alucinación propio de los modelos Whisper en audio ruidoso o silencioso; no se documentan medidas específicas de mitigación.
- Sesgos dialectales: la cobertura depende de la composición del dataset privado; no se detallan proporciones por dialecto.
- Compatibilidad de pesos: algunos checkpoints de Whisper se distribuyen en fp16 y el autor advierte que `generate()` puede fallar en evaluación si no se fuerza fp32 en carga/entrenamiento.
- Licencia apache-2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mohamedzaki007/whisper-large-v3-turbo-arabic-dialectal
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/oddadmix/dialectal-arabic-lahgtna-v2-smaller-augmented
- Código de ajuste fino incluido en el repo: `train.py`, `normalize.py`, `evaluate_model.py`, `requirements.txt`, `FINETUNE.md`
