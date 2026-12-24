# hf-index-slots/asr-fine-tune-r9d19b242

## Resumen

El modelo `hf-index-slots/asr-fine-tune-r9d19b242` es un ajuste fino de `openai/whisper-large-v3-turbo` (809 millones de parametros) para reconocimiento automatico del habla (ASR) en conversaciones de soporte telefonico con mezcla de idiomas hindi-ingles (code-switching). Lo publica la cuenta `hf-index-slots` bajo licencia MIT y esta orientado a un caso de uso muy concreto: transcribir turnos de llamada de atencion al cliente en los que el hablante alterna hindi (escrito en Devanagari) e ingles (en alfabeto latino).

El ajuste se realizo sobre 3,8 horas de audio telefonico de 8 kHz degradado de forma deliberada para reproducir las condiciones de una linea real: ruido de 1 a 11 dB (trafico y voces de fondo), coloracion de codec de banda estrecha, perdida de tramas de 20 ms en rafagas, crosstalk de otro hablante en los primeros segundos de algunos turnos y recortes por volumen excesivo. La salida sigue un estilo de transcripcion interno: numeros como digitos y sin puntuacion.

Su relevancia es practica: Whisper large-v3-turbo no esta especializado en code-switching hindi-ingles ni en audio telefonico degradado, y este ajuste cubre ese hueco con un modelo pequeno (809M) y desplegable en hardware modesto. El repositorio incluye una `generation_config.json` que fija el idioma hindi, la tarea transcribe y una busqueda por haz de 4 haces, de modo que no hacen falta argumentos adicionales al invocar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder de Whisper (fine-tune de openai/whisper-large-v3-turbo) |
| Parametros totales | 808.878.080 (809M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio propia del feature extractor de Whisper large-v3-turbo, 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi) e ingles (en), en regimen de code-switching |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder con 809 millones de parametros ligeramente mayor que los 809M indicados en el tag del Hub. El ajuste fino se ha realizado sobre 3,8 horas de turnos de llamada de soporte con audio a 8 kHz, resampleado a 16 kHz por el feature extractor de Whisper. El corpus de entrenamiento aplica degradaciones sinteticas controladas para aproximar la linea telefonica real: ruido entre 1 y 11 dB, babble de otros hablantes, coloracion de codec de banda estrecha, perdida de tramas de 20 ms de duracion en rafagas, crosstalk al inicio de algunos turnos y clipping en hablantes con volumen alto.

No se detalla en la informacion disponible el numero total de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La salida se normaliza segun un estilo interno de transcripcion: hindi en Devanagari, ingles en caracteres latinos, numeros como digitos y ausencia de puntuacion. La `generation_config.json` del repositorio fija el token de idioma hindi, la tarea de transcripcion, prefijos forzados del decodificador y busqueda por haz con 4 haces.

## Capacidades

- Reconocimiento automatico del habla en audio de 8 kHz (telefonia) en hindi e ingles, con alternancia de idiomas dentro de un mismo turno.
- Transcripcion con normalizacion de salida: hindi en Devanagari, ingles en alfabeto latino, numeros como digitos y sin puntuacion.
- Robustez frente a ruido (1-11 dB), babble, crosstalk de otros hablantes, perdida de tramas y clipping, gracias al entrenamiento con degradaciones.
- Integracion directa con `transformers.pipeline("automatic-speech-recognition")`, por lotes (`batch_size=8` en el ejemplo del autor).
- Decodificacion con busqueda por haz configurada (4 haces) sin pasar argumentos adicionales.
- No se documentan capacidades de traduccion, timestamps, diarizacion, tool calling ni agentes.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en India: el modelo transcribe turnos en los que el cliente alterna hindi e ingles, con la mezcla frecuente de terminos tecnicos o bancarios en ingles; la salida Devanagari + latin es directamente procesable por sistemas de CRM.
- Analisis de calidad y compliance en call centers: pasaje por lotes de grabaciones de 8 kHz para generar transcripciones con numeros como digitos, que se auditan contra guiones o se usan en busqueda de palabras clave.
- Generacion de conjuntos de datos para entrenamiento: transcripciones normalizadas de llamadas reales como etiquetas para mejorar otros modelos ASR o sistemas de clasificacion de intenciones.
- Enrutado automatico de tickets: transcribir el motivo de la llamada y alimentar un clasificador downstream que decida el area (facturacion, soporte tecnico, retenciones).
- Subtitulado y actas de reuniones internas: el modelo tolera crosstalk y ruido de fondo, por lo que puede transcribir llamadas de apoyo interno con varios hablantes puntuales.
- Investigacion en code-switching: base reproducida y con licencia MIT para comparar tecnicas de normalizacion, aumentacion de ruido o ajuste con vocabularios hibridos hindi-ingles.
- Asistencia en tiempo casi real a agentes: transcripcion de turnos de 5-15 segundos para que un sistema de sugerencias muestre respuestas en funcion de lo dicho por el cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no reporta WER ni CER sobre conjuntos de evaluacion, y en el Hub el modelo tiene 0 descargas y 0 likes en el momento de consulta.

## Requisitos de hardware

- Parametros: 808.878.080 (809M) y repositorio de 1,6 GB en safetensors, lo que corresponde a pesos en precision fp32 o bf16 sin sharding.
- VRAM estimada: el rango habitual para Whisper large-v3-turbo en bf16 es de aproximadamente 1,6-2,5 GB de pesos, con un consumo total en inferencia de 3-5 GB segun el tamano de lote y la duracion del audio.
- GPU recomendadas para produccion: NVIDIA A10, L4, T4 (16 GB) o superiores (A100, H100) para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas como RTX 3060, RTX 4060 Ti u RTX 4090; con cuantizacion a int8 es posible en tarjetas de 4-6 GB.
- Opciones de despliegue: `transformers` (pipeline de ASR), vLLM con Whisper, Text Generation Inference en modo ASR, y conversiones a CTranslate2 / faster-whisper, Ollama o llama.cpp si se dispone de GGUF; el repositorio solo publica safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. El ejemplo del autor usa `batch_size=8` sin cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| hf-index-slots/asr-fine-tune-r9d19b242 | 809M | 8 kHz en entrenamiento, resample a 16 kHz | hi, en (code-switching) | MIT | 0 descargas, 0 likes |
| openai/whisper-large-v3-turbo | 809M | 16 kHz | multilingue (Whisper) | MIT (openai) | Modelo base ampliamente usado |
| openai/whisper-large-v3 | ~1.55B | 16 kHz | multilingue (Whisper) | MIT (openai) | Modelo base mayor, mas lento |
| Modelos ASR especificos hindi-ingles de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

El punto diferencial frente al base es el dominio telefonico de 8 kHz con ruido y code-switching, y frente a whisper-large-v3 un tamano la mitad menor con el mismo encoder-decoder turbo. No se dispone de WER comparativo.

## Limitaciones y advertencias

- Entrenado con solo 3,8 horas de audio: el modelo puede sobreajustarse al dominio de llamadas de soporte y degradar en habla coloquial fuera de ese registro.
- Salida sin puntuacion y con numeros como digitos: cualquier downstream que espere formato natural debera postprocesar.
- No se documenta soporte de timestamps por segmento ni diarizacion de hablantes; el crosstalk se trato como perturbacion, no como senal a separar.
- Idioma fijado a hindi en la `generation_config.json`: transcripciones en ingles puro pueden no funcionar con los valores por defecto y requerir cambiar el token de idioma.
- Audio de entrada de 8 kHz resampleado a 16 kHz: frecuencias por encima de 4 kHz no estan presentes, por lo que las voces con alta carga de fricativas pueden transcribirse peor.
- Riesgo de alucinacion: Whisper puede insertar texto repetido o inventado en segmentos con ruido extremo o silencio; usar VAD o duracion maxima recomendada por segmento.
- Licencia MIT: permite uso comercial y modificacion con atribucion del aviso de copyright; verificar las obligaciones de la licencia del modelo base `openai/whisper-large-v3-turbo`, tambien MIT.
- Estado experimental: 0 descargas y 0 likes, creado el 2026-12-24 y actualizado 20 segundos despues, sin evaluaciones publicadas; no recomendado como unico modelo en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/asr-fine-tune-r9d19b242
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- No se encontraron otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
