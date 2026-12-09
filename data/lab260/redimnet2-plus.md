# lab260/redimnet2-plus

## Resumen

ReDimNet2+ es un modelo de verificación automática de hablante (ASV, *Automatic Speaker Verification*) publicado por lab260. Se trata de una adaptación orientada a robustez del backbone compacto ReDimNet2-B6, reentrenada para mantener el rendimiento frente a desajustes de canal y códec (compresión, códecs de telefonía, ruido y reverberación). El modelo procesa espectrogramas Mel y produce embeddings de hablante de 192 dimensiones que se comparan mediante similitud coseno tras normalización L2.

El problema que resuelve es concreto: los sistemas ASV suelen degradarse cuando el audio de enrolamiento y el de prueba proceden de canales distintos (por ejemplo, micrófono de estudio frente a llamada telefónica comprimida). ReDimNet2+ aborda este escenario mediante un entrenamiento por etapas con aumentación agresiva de códecs y canales, y reporta mejoras sustanciales en pruebas de estrés de 26 condiciones de códec y forma de onda.

Es relevante ahora porque combina un tamaño reducido (unos 100 MB de pesos, backbone B6) con resultados que superan a alternativas más pesadas como WeSpeaker CAM++ en los benchmarks publicados por el autor. Su licencia Apache 2.0 y su integración con PyTorch lo hacen directamente desplegable en pipelines de biometría de voz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ReDimNet2-B6 (red convolucional con pooling ASTP) |
| Parametros totales | no disponible (repo de ~0,2 GB, checkpoint de ~100 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventanas de evaluación de 4 s y fine-tuning de 6 s |
| Tipos de cuantizacion | no disponible (solo se documenta checkpoint PyTorch en BFloat16/FP) |
| Idiomas soportados | entrenado con corpus multilingües (inglés, chino y otros), etiquetado como `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `state_dict` binario (`pytorch_model_fsdp.bin`) |

Especificaciones adicionales: entrada de espectrograma log-Mel de 64 bandas con hop de 10 ms, frecuencia de muestreo de 16 kHz, embedding de 192 dimensiones, normalización L2, framework PyTorch 2.11+ y prefijo de claves `_orig_mod.` que debe eliminarse al cargar.

## Arquitectura y entrenamiento

El modelo emplea el backbone ReDimNet2-B6 sin cambios estructurales, inicializado desde un checkpoint público de ReDimNet2. La entrada es un espectrograma log-Mel de 64 bandas (n_fft 512, hop 160), procesado por el encoder convolucional con pooling ASTP (*Attentive Statistics Aware Pooling*) y una cabeza que proyecta a 192 dimensiones. La configuración del encoder fija `out_channels: 224` y `return_2d_output: False`, con un bridge y un clasificador de identidad que dejan el modelo como extractor puro de embeddings.

El entrenamiento se realizó sobre 7 corpus (VoxBlink2, VoxCeleb2, 3D-Speaker, CN-Celeb/CN-Celeb2, TidyVoice y KeSpeech), con aproximadamente 63.900 hablantes, 4,6 millones de utterances y unas 8.675 horas de audio. La aumentación incluye filtros, ruido aditivo (coloreado, MUSAN y estilo RawBoost), RIRs simuladas, perturbación de velocidad y simulación de códecs (MP3, Opus, AAC, FLAC, Vorbis, G.723.1, IMA ADPCM, G.722, A-law, μ-law, Speex y AMR-NB a 8 y 16 kHz), además de SpecAugment y CutMix. Se usó la función de pérdida SphereFace2 (uno-contra-todos), optimizador AdamW en BFloat16 con Accelerate y FSDP sobre 6 GPU y recorte de gradiente en 20. La receta combina adaptación multi-corpus por etapas y un ajuste fino final de margen grande (LMFT, margen 0,3) sobre ventanas de 6 segundos.

## Capacidades

- Extracción de embeddings de hablante de 192 dimensiones a partir de audio de 16 kHz.
- Verificación de hablante (1:1) mediante similitud coseno con umbral configurable (el ejemplo de la model card usa 0,79).
- Identificación de hablante (1:N) mediante comparación contra una galería de embeddings.
- Robustez a compresión y códecs de telefonía, ruido aditivo y reverberación.
- Procesamiento de audio mono o multicanal (conversión a mono documentada).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No incluye capacidades de visión, audio generativo ni transcripción (ASR).

## Casos de uso

- Verificación biométrica en acceso telefónico: el modelo mantiene el EER bajo en condiciones de códec (EER<sub>ph</sub> de 1,991 en la prueba de estrés), por lo que es adecuado para autenticar usuarios que llaman desde redes móviles comprimidas.
- Control de acceso físico o lógico: comparar el embedding de una frase de verificación con el perfil enrolado del usuario, usando el umbral calibrado para el dominio.
- Deduplicación de hablantes en archivos de audio: agrupar utterances de un corpus por similitud coseno para consolidar identidades en bases de datos de medios.
- Diarización asistida: usar los embeddings como componente de agrupamiento (clustering) para separar hablantes en reuniones o grabaciones de centros de llamadas.
- Detección de fraude y suplantación: marcar discrepancias entre la voz declarada y la voz presentada en un canal, apoyándose en la robustez del modelo frente a cambios de canal.
- Indexación y búsqueda por voz en archivos de investigación: generar embeddings para un corpus y recuperar fragmentos del mismo hablante mediante búsqueda vectorial.
- Validación de calidad en pipelines de datos de voz: filtrar grabaciones donde el hablante no coincide con la etiqueta declarada antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados reportados por el autor en VoxCeleb1 (EER %, ventanas aleatorias de 4 s, similitud coseno sobre embeddings normalizados L2). EER<sub>p</sub> agrupa O/E/H; EER<sub>ph</sub> es una prueba de estrés de 26 condiciones de códec y forma de onda.

| Sistema | EER<sub>o</sub> | EER<sub>e</sub> | EER<sub>h</sub> | EER<sub>p</sub> | EER<sub>ph</sub> |
|---|---:|---:|---:|---:|---:|
| ReDimNet2 baseline (checkpoint público) | 1,601 | 1,725 | 3,039 | 2,420 | 7,214 |
| WeSpeaker CAM++ (mejor checkpoint evaluado) | 0,787 | 0,928 | 1,824 | — | — |
| ReDimNet2+ LMFT (este checkpoint) | 0,351 | 0,523 | 1,055 | 0,824 | 1,991 |

No se han publicado en la información disponible resultados de benchmarks de tipo MMLU, HumanEval o GSM8K, que no aplican a este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para lotes pequeños; el checkpoint ocupa unos 100 MB y la entrada es un espectrograma de dimensiones reducidas.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB; el modelo no requiere A100 ni H100, aunque estas ofrecen mayor throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también funciona en CPU para volúmenes moderados.
- Opciones de despliegue: PyTorch nativo (código de la model card), TorchScript/ONNX si se exporta, y servicio propio con FastAPI o Triton. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware y de la duración del audio (la evaluación usa ventanas de 4 s).

## Comparativa con modelos similares

| Modelo | Backbone / tamaño | Embedding | Contexto de audio | EER<sub>o</sub> (VoxCeleb1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ReDimNet2+ (este) | ReDimNet2-B6, ~100 MB | 192 | ventanas de 4-6 s | 0,351 | Apache 2.0 | Hugging Face |
| ReDimNet2 baseline | ReDimNet2-B6 | 192 | ventanas de 4 s | 1,601 | según checkpoint público | Hugging Face |
| WeSpeaker CAM++ | CAM++ | no disponible | no disponible | 0,787 | según checkpoint | WeSpeaker |

La comparación se limita a los sistemas evaluados en el paper del autor; no se dispone de datos de otras alternativas como ECAPA-TDNN en esta información.

## Limitaciones y advertencias

- El modelo está entrenado principalmente para inglés y corpus multilingües, pero su etiqueta de idioma es `en`; el rendimiento en otras lenguas no está cuantificado en la información disponible.
- El umbral de verificación (0,79 en el ejemplo) es orientativo; debe recalibrarse por dominio y canal antes de usarlo en producción.
- Riesgo de sesgo por composición del corpus: predominio de VoxCeleb y corpus chinos, lo que puede degradar el rendimiento en hablantes de otras lenguas o acentos poco representados.
- No es un modelo generativo; no debe usarse para transcripción, diálogo ni tareas de lenguaje.
- La carga requiere eliminar los prefijos `_orig_mod.` y `module.` del `state_dict`; un error en este paso provoca fallos de carga.
- La licencia Apache 2.0 permite uso comercial, pero el uso biométrico está sujeto a normativa de protección de datos (RGPD); se requiere consentimiento y base legal para tratar datos de voz.
- El checkpoint se distribuye como binario PyTorch, no como safetensors; conviene auditar el archivo antes de cargarlo en entornos sensibles.
- No se documentan tasas de alucinación ni métricas de calibración más allá del EER.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lab260/redimnet2-plus
- Código (entrenamiento, evaluación, pipeline Docker): https://github.com/lab260ai/redimnet2-plus
- Paper: *ReDimNet2+ for Robust Speaker Verification under Channel and Codec Shift* (manuscrito enviado a ICASSP 2027; sin enlace directo en la información disponible)
- WeSpeaker (sistema comparado): https://github.com/wenet-e2e/wespeaker
- VoxCeleb (conjunto de evaluación): https://www.robots.ox.ac.uk/~vgg/data/voxceleb/
