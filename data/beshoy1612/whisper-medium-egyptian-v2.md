# beshoy1612/whisper-medium-egyptian-v2

## Resumen

`whisper-medium-egyptian-v2` es un modelo de reconocimiento automático del habla (ASR) publicado por el usuario `beshoy1612` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint `beshoy1612/whisper-medium-egyptian`, que a su vez deriva de la arquitectura Whisper medium de OpenAI, con aproximadamente 764 millones de parámetros. El objetivo declarado por el autor, deducible del nombre del modelo, es la transcripción de árabe egipcio.

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la librería `transformers` y con los endpoints de inferencia del Hub. La model card es una plantilla autogenerada por el `Trainer` de Hugging Face, por lo que la mayor parte de la documentación (descripción, datos de entrenamiento, usos previstos) está marcada como "More information needed".

Su relevancia es limitada: el repositorio acumula 2 descargas y 0 likes, no declara idiomas soportados en los metadatos y el único resultado reportado es un WER de 32,17 sobre un conjunto de evaluación no especificado. Es un modelo experimental de un autor individual, no un lanzamiento de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR), según el checkpoint base |
| Parametros totales | 763.857.920 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper medium usa ventanas de audio de 30 segundos, dato no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | No disponible en metadatos; el nombre sugiere árabe egipcio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 12,2 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper medium, un modelo encoder-decoder basado en transformers diseñado para transcripción y traducción de voz, con 763.857.920 parámetros. El modelo parte de `beshoy1612/whisper-medium-egyptian` y se ha ajustado de nuevo con el `Trainer` de Hugging Face.

Los hiperparámetros registrados son: learning rate de 5e-06, batch de entrenamiento de 8 con 4 pasos de acumulación de gradiente (batch total de 32), optimizador AdamW de bitsandbytes (`ADAMW_BNB`) con betas (0,9 / 0,999) y epsilon 1e-08, scheduler lineal, precisión mixta nativa AMP, semilla 42 y un total declarado de 1.000.000 pasos de entrenamiento. El conjunto de datos de entrenamiento no se identifica ("unknown dataset"). El registro de resultados muestra 10 puntos de evaluación entre los pasos 97 y 832, con pérdida de validación descendente de 0,3179 a 0,2965 y un WER que oscila entre 24,76 y 34,15, sin una tendencia clara de mejora. No se documenta uso de RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`).
- Transcripción de audio orientada, según el nombre del modelo, al árabe egipcio.
- Compatible con la librería `transformers` y con los endpoints de inferencia del Hub.
- No se documentan capacidades de traducción, diarización, timestamps, tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.
- El soporte multilingüe real no está verificado: los metadatos no declaran idiomas y la model card no lo especifica.

## Casos de uso

- Transcripción de reuniones y llamadas en árabe egipcio: el modelo puede convertir audio en texto mediante el pipeline de ASR de `transformers`, aunque el WER reportado (32,17) implica una tasa de error alta que exigiría revisión humana.
- Subtitulado de contenido audiovisual en dialecto egipcio: útil como primer paso de un pipeline de postproducción, con corrección posterior por el elevado WER.
- Análisis exploratorio de corpus de voz: investigadores que necesiten una línea base ajustada a árabe egipcio pueden usarlo como punto de partida y comparar con Whisper medium original.
- Prototipado de asistentes de voz: integración en demos con `transformers` o endpoints del Hub para validar flujos de extremo a extremo antes de invertir en un modelo mayor.
- Investigación académica sobre fine-tuning de ASR: los hiperparámetros y la curva de entrenamiento publicados sirven como referencia reproducible para experimentos similares.
- Preprocesado de datos para entrenamiento de otros modelos: transcripción masiva de audio en dialecto egipcio como paso previo a anotación o filtrado, asumiendo la necesidad de control de calidad por el WER.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en la model card (conjunto de evaluación no identificado):

| Metrica | Valor |
|---|---|
| Loss (evaluación final, paso 832) | 0,2965 |
| WER (evaluación final, paso 832) | 32,1745 |
| Mejor WER registrado (paso 177) | 24,7561 |
| Loss (primer registro, paso 97) | 0,3179 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El `model-index` del repositorio está vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,5 GB de pesos (764 M de parámetros); en fp32, unos 3 GB. Con overhead de activaciones y buffers de audio, se puede estimar un rango de 2 a 4 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060 o superiores funcionan sin problema. Para procesamiento por lotes de audio, se recomiendan RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia del Hub. No se documentan conversiones a GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-medium-egyptian-v2 | 764 M | No disponible | 32,17 (eval. del autor) | Apache 2.0 | Hugging Face |
| Whisper medium (OpenAI) | 769 M | Ventanas de 30 s | No disponible en esta ficha | MIT | Hugging Face / OpenAI |
| whisper-medium-egyptian (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa rigurosa: el modelo base y el checkpoint original no publican WER en la información disponible, y no se han identificado alternativas específicas de ASR para árabe egipcio en los datos proporcionados.

## Limitaciones y advertencias

- WER de 32,17 en evaluación: una tasa de error elevada para uso en producción sin revisión humana.
- El conjunto de evaluación no está identificado, por lo que el WER no es verificable ni comparable.
- La model card es una plantilla autogenerada: faltan descripción, datos de entrenamiento, usos previstos y limitaciones declaradas por el autor.
- Los metadatos no declaran idiomas soportados; el supuesto de árabe egipcio proviene únicamente del nombre del modelo.
- Riesgo de alucinación en transcripción: Whisper tiende a generar texto plausible en segmentos de silencio o ruido, riesgo no evaluado en esta ficha.
- Sesgos: no documentados; al ser un fine-tuning sobre un dataset desconocido, no hay garantía de cobertura de acentos, géneros o registros del dialecto egipcio.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base de OpenAI (Whisper) tiene licencia MIT, compatible.
- El registro de entrenamiento muestra un WER errático (entre 24,76 y 34,15) sin convergencia clara; el checkpoint final no es necesariamente el mejor.
- Repositorio con 2 descargas y 0 likes: sin validación comunitaria ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/beshoy1612/whisper-medium-egyptian-v2
- Modelo base (checkpoint previo): https://huggingface.co/beshoy1612/whisper-medium-egyptian
- Repositorio Whisper de OpenAI (arquitectura original): https://github.com/openai/whisper
- Documentación de Whisper en `transformers`: https://huggingface.co/docs/transformers/model_doc/whisper
