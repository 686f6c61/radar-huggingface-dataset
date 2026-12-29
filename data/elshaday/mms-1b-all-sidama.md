# Elshaday/mms-1b-all-sidama

## Resumen

MMS-1B-All Sidama es un modelo de reconocimiento automático del habla (ASR) para el idioma sidama, desarrollado por el usuario Elshaday como un ajuste fino de facebook/mms-1b-all. El modelo parte de un checkpoint previamente adaptado a amhárico, tigriña y oromo, y restaura el adaptador y la cabeza CTC específicos del sidama antes de entrenar con datos de habla sidama. La arquitectura es Wav2Vec2 con CTC y procesa audio mono a 16 kHz.

El modelo resuelve el problema de la transcripción de voz en una lengua de bajos recursos hablada en Etiopía, un escenario con escasez de modelos ASR específicos. Es relevante porque demuestra el ajuste fino de un modelo multilingüe masivo (MMS) para una lengua africana concreta, reempaquetando además adaptadores de otros idiomas etíopes y somalí. El checkpoint reporta un WER del 23,71 % y un CER del 5,69 % en un conjunto de test sidama reservado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio; ventana de audio de 0,5 a 20 s en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sid (sidama); adaptadores empaquetados para amh, tir, orm, som, wal-script_ethiopic y wal-script_latin |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en Wav2Vec2 con una cabeza de clasificación CTC, inicializado desde facebook/mms-1b-all. El ajuste fino parte de un checkpoint previamente adaptado a amhárico, tigriña y oromo; antes del entrenamiento se restauran el adaptador sidama original y la cabeza CTC para conservar el vocabulario y las dimensiones de salida correctas. Durante el ajuste se congela el codificador de características y se optimizan el resto de componentes entrenables con datos de habla sidama. El checkpoint final empaqueta además adaptadores de otros idiomas: amh, tir y orm con los pesos previamente ajustados, y som, wal-script_ethiopic y wal-script_latin tomados del checkpoint original de MMS. Afar no está incluido porque MMS no dispone de adaptador dedicado.

Los datos de entrenamiento proceden del corpus de audio LAC_SID, en formato mono a 16 kHz, con utterances de entre 0,5 y 20 segundos. El script excluye las utterances cuyo ID aparece en el conjunto de evaluación reservado y selecciona aleatoriamente hasta 300 utterances para validación. El preprocesado de texto aplica normalización Unicode NFC, conversión a minúsculas, sustitución de puntuación y símbolos por espacios, eliminación de caracteres fuera del vocabulario sidama de MMS y normalización de espacios consecutivos. La configuración de entrenamiento usa learning rate 3e-5, 15 épocas, batch size por dispositivo de 4 con acumulación de gradientes de 4 (batch efectivo de 16 en una sola GPU), 100 pasos de warmup, evaluación cada 200 pasos, early stopping con paciencia 5 y umbral 0,001, scheduler lineal, gradient checkpointing activado, precisión FP16 cuando hay CUDA y semilla 42. El mejor checkpoint se selecciona según el WER de validación.

## Capacidades

- Reconocimiento automático del habla en sidama a partir de audio mono a 16 kHz.
- Transcripción con CTC y tokenizador sidama original de MMS.
- Soporte multilingüe mediante adaptadores empaquetados para amhárico, tigriña, oromo, somalí y wolaytta (en escritura etiópica y latina).
- Entrada de audio en formatos WAV, FLAC, MP3, OGG y M4A (según la model card).
- No se documenta soporte de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción de grabaciones de voz en sidama: el modelo convierte audio de 16 kHz en texto para archivos de investigación o corpus lingüísticos, aprovechando el ajuste específico sobre el adaptador sidama.
- Desarrollo de tecnología del habla para lenguas etíopes: sirve como base para construir sistemas de subtitulado, dictado o búsqueda por voz en sidama y, mediante los adaptadores empaquetados, en amhárico, tigriña, oromo y somalí.
- Evaluación de enfoques ASR multilingües y de bajos recursos: el checkpoint permite reproducir experimentos de ajuste fino sobre MMS con métricas WER y CER calculadas con jiwer.
- Investigación en reconocimiento de voz para lenguas africanas: útil como punto de partida para comparar estrategias de congelación del codificador de características y selección de adaptadores.
- Preprocesado de corpus de audio: el modelo puede transcribir utterances de entre 0,5 y 20 segundos para generar transcripciones preliminares que luego se revisan manualmente.
- Integración en pipelines de transformers: la API de AutoProcessor y Wav2Vec2ForCTC permite cargar el modelo con target_lang="sid" y ejecutar inferencia en GPU o CPU.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| WER | 23,71 % |
| CER | 5,69 % |
| Utterances de test | pendiente de añadir según la model card |

Los resultados corresponden a un conjunto de test sidama reservado, calculados con jiwer tras normalización de texto. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 3,9 GB, pero no se detalla el desglose de pesos).
- GPU recomendadas: no disponible; el modelo usa FP16 cuando hay CUDA disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers con AutoProcessor y Wav2Vec2ForCTC; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMS-1B-All Sidama (este modelo) | no disponible | no aplica (audio 0,5-20 s) | WER 23,71 %, CER 5,69 % en test sidama | MIT | Hugging Face |
| facebook/mms-1b-all | no disponible | no aplica | no disponible en la información | no disponible | Hugging Face |
| Alternativas ASR para lenguas etíopes | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- La calidad del reconocimiento puede variar según el hablante, el acento, las condiciones de grabación y el estilo de habla.
- El rendimiento en habla espontánea puede diferir del obtenido en los datos de entrenamiento y evaluación.
- El modelo está optimizado para sidama y no debe asumirse su rendimiento en otros idiomas sin verificar el adaptador correspondiente.
- La model card advierte de que el ejemplo de inferencia asume que la configuración por defecto carga el adaptador sidama; conviene verificar la carga del adaptador y la selección de idioma contra el checkpoint subido.
- El número de utterances de test no está documentado ("to be added").
- La licencia MIT permite uso comercial, pero no se documentan restricciones adicionales sobre los datos de entrenamiento (LAC_SID).
- No se documentan sesgos específicos ni tasas de alucinación; en ASR, los errores de transcripción pueden aparecer en condiciones de audio adversas.

## Enlaces

- Hugging Face: https://huggingface.co/Elshaday/mms-1b-all-sidama
- Modelo base: https://huggingface.co/facebook/mms-1b-all
