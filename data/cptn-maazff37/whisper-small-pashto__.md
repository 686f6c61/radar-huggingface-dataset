# Cptn-maazff37/whisper-small-Pashto__

## Resumen

`whisper-small-Pashto__` es un ajuste fino de `openai/whisper-small` desarrollado por el usuario Cptn-maazff37 para reconocimiento automático del habla (ASR) en pastún (ps). El modelo parte de la arquitectura Whisper Small de OpenAI, un transformer encoder-decoder de 241.734.912 parámetros, y se ha entrenado sobre un dataset de audio en pastún creado y grabado por el propio autor y publicado en Hugging Face.

El objetivo declarado del proyecto es explorar y mejorar el ASR en pastún, un idioma con recursos limitados en el ecosistema open source. El modelo se distribuye bajo licencia Apache 2.0 y está integrado en la librería `transformers` con el pipeline `automatic-speech-recognition`, lo que facilita su uso en entornos estándar de Python.

Su relevancia actual es limitada pero concreta: cubre un hueco de baja disponibilidad para ASR en pastún y sirve como punto de partida reutilizable para desarrolladores que necesiten transcripción de audio en ese idioma o quieran continuar el ajuste fino con más datos. El WER reportado en validación (59,12) indica que el rendimiento es todavía experimental y no apto para producción sin mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | pastún (ps) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder diseñado para ASR, con entrada de audio a 16.000 Hz y procesamiento en ventanas de 30 segundos. El ajuste fino se realizó con la librería `transformers` (versión 4.42.3) sobre PyTorch 2.1.2 y `datasets` 2.20.0, entrenando en una NVIDIA Tesla P100 de 16 GB.

Los hiperparámetros de entrenamiento fueron: learning rate 1e-05, batch de entrenamiento de 12, batch de evaluación de 8, semilla 42, optimizador Adam (betas 0.9 y 0.999, epsilon 1e-08), scheduler lineal con 1000 pasos de warmup, 1000 pasos de entrenamiento totales y precisión mixta nativa (Native AMP). El dataset utilizado es `Cptn-maazff37/pushto-speech-to-text-dataset___`, creado y grabado por el autor; no se detalla su composición, número de horas ni número de tokens de audio. No se menciona el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en pastún (transcripción de audio a texto).
- Procesamiento de audio a 16.000 Hz mediante el pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al pastún según la etiqueta de idioma del modelo (`ps`); no se declara soporte para otros idiomas.

## Casos de uso

- Transcripción de grabaciones en pastún para archivo y documentación: el modelo convierte audio a 16 kHz en texto pastún, útil para digitalizar entrevistas, discursos o material oral en ese idioma.
- Subtitulado automático de vídeo en pastún: integrado en un pipeline de `transformers`, permite generar transcripciones que después se sincronizan como subtítulos.
- Prototipado de asistentes de voz en pastún: sirve como componente ASR en aplicaciones experimentales de dictado o búsqueda por voz en ese idioma.
- Investigación en ASR de bajos recursos: el modelo y su dataset asociado son un punto de partida reproducible para experimentos de ajuste fino y comparación de técnicas en pastún.
- Generación de datasets etiquetados: puede usarse para pre-etiquetar audio en pastún y acelerar la creación de corpus de entrenamiento revisados por humanos.
- Evaluación comparativa de modelos ASR: al estar en safetensors y `transformers`, se integra fácilmente en scripts de evaluación de WER frente a otros modelos multilingües.

## Benchmarks y rendimiento

Los metadatos del `model-index` no incluyen resultados declarados (`results: []`). La model card sí reporta los siguientes valores de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Training Loss | 0.0113 |
| Epoch | 31.25 |
| Step | 1000 |
| Validation Loss | 0.9493 |
| WER (validacion) | 59.1205 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparativas con otros modelos ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; un modelo de 241 millones de parámetros en fp32 ocupa aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB, más overhead de activaciones y audio.
- GPU de entrenamiento reportada por el autor: NVIDIA Tesla P100 de 16 GB.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no se han publicado mediciones concretas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Cptn-maazff37/whisper-small-Pashto__` | 241.734.912 | ventana de 30 s (Whisper) | WER 59,12 en validación (dato del autor) | Apache 2.0 | Hugging Face, 5 descargas |
| `openai/whisper-small` | 241.734.912 | ventana de 30 s (Whisper) | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otros ajustes de Whisper para pastún | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otros modelos ASR en pastún en la información proporcionada.

## Limitaciones y advertencias

- El WER de validación de 59,12 es alto y sugiere un rendimiento insuficiente para producción sin más entrenamiento o datos.
- El dataset de entrenamiento fue creado por el autor y no se documenta su tamaño, composición ni calidad, lo que dificulta evaluar la generalización.
- La model card indica "More information needed" en la sección de datos de entrenamiento y evaluación.
- El modelo está orientado exclusivamente al pastún; no se garantiza comportamiento correcto en otros idiomas.
- Riesgo de alucinación en transcripciones: como todo modelo Whisper, puede generar texto plausible no presente en el audio, especialmente con ruido o acentos no vistos en entrenamiento.
- Sesgos potenciales derivados del dataset grabado por una sola persona; no se documenta diversidad de hablantes, género o dialectos.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo base y los datos pueden tener condiciones adicionales que conviene revisar.
- Solo 5 descargas y 1 like en el Hub; el modelo no ha sido validado por la comunidad.
- No se documenta compatibilidad con cuantizaciones GGUF ni con motores de inferencia alternativos a `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cptn-maazff37/whisper-small-Pashto__
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/Cptn-maazff37/pushto-speech-to-text-dataset___
