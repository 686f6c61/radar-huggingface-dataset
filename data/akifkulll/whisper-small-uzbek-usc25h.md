# akifkulll/whisper-small-uzbek-usc25h

## Resumen

Whisper-small-uzbek-usc25h es un ajuste fino (fine-tuning) del modelo de reconocimiento automático del habla `openai/whisper-small` sobre 25 horas de audio en uzbeko. Lo publica el usuario akifkulll como proyecto de curso (COE025 Project 3) y su objetivo es dotar a un modelo Whisper de tamano pequeno de capacidad de transcripcion en uzbeko, un idioma con recursos limitados y escasa representacion en los corpus multilingues originales de Whisper.

El modelo parte de la arquitectura encoder-decoder transformer de Whisper-small, con 241.734.912 parametros totales, y se entrena sobre un subconjunto disjunto por hablante del Uzbek Speech Corpus (USC) en escritura latina. La ventana de contexto de audio de Whisper es de 30 segundos por clip, por lo que el modelo esta pensado para transcripcion de fragmentos cortos y no para audio largo sin segmentacion previa.

Su relevancia actual es doble: por un lado, amplia la cobertura de un idioma de bajos recursos como el uzbeko con una licencia permisiva (Apache 2.0); por otro, su tamano reducido (aproximadamente 1 GB de repo) permite desplegarlo en hardware modesto, incluso en GPU de consumo, lo que facilita su uso en prototipos y aplicaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por clip (ventana nativa de Whisper); contexto textual de 448 tokens de decodificacion |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors y transformers es compatible con cuantizacion estandar (fp16, int8, int4) mediante herramientas externas |
| Idiomas soportados | uzbeko (uz) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper-small estandar, es decir, un transformer encoder-decoder con atencion completa, disenado originalmente por OpenAI para ASR multitarea (transcripcion, traduccion, deteccion de idioma). El ajuste fino parte de la revision `973afd24965f72e36ca33b3055d56a652f456b4d` de `openai/whisper-small` y se entrena sobre 23,922 horas de audio (27144 clips) del split de train del Uzbek Speech Corpus, con hablantes disjuntos respecto a dev y test y semilla 42.

Los hiperparametros declarados son: learning rate 1e-05, warmup de 500 pasos, 4000 pasos maximos, batch efectivo de 32 (per_device 32, grad_accum 1), precision bf16, scheduler lineal, spec_augment desactivado y evaluacion cada 500 pasos. Se selecciona el checkpoint-3000 por mejor WER en dev. El entrenamiento se realizo en una Tesla T4. No se menciona en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; tampoco se detalla la composicion exacta del dataset mas alla del corpus USC en escritura latina.

## Capacidades

- Transcripcion de voz a texto en uzbeko (escritura latina) para clips de hasta 30 segundos.
- Deteccion de idioma y tarea heredadas de Whisper (aunque el ajuste esta orientado a uzbeko).
- Generacion de texto a partir de audio con normalizacion de texto evaluada (minusculas, sin puntuacion, apostrofes conservados).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al uzbeko en la practica; el resto de idiomas de Whisper-small no se han revalidado tras el ajuste.
- No se documentan modos especiales como thinking mode, vision ni audio adicional mas alla del ASR.

## Casos de uso

- Transcripcion de entrevistas y notas de voz en uzbeko: el modelo convierte clips cortos de audio en texto latino, adecuado para digitalizar material oral en investigacion linguistica o periodismo.
- Subtitulado de videos cortos: para fragmentos de menos de 30 segundos, se puede generar la transcripcion base y luego segmentar el audio en trozos para videos mas largos.
- Asistentes de voz locales: al caber en GPU de consumo, permite desplegar un pipeline ASR en uzbeko en un portatil o estacion de trabajo sin depender de la nube.
- Prototipado de aplicaciones de accesibilidad: transcripcion en tiempo casi real de conversaciones en uzbeko para personas con dificultades auditivas, con la salvedad de la ventana de 30 segundos.
- Investigacion en ASR de bajos recursos: sirve como linea base reproducible (codigo y splits publicos en GitHub) para comparar futuros ajustes en uzbeko.
- Preprocesado de corpus orales: convertir grabaciones del USC u otros corpus similares a texto para tareas posteriores de NLP (analisis de sentimiento, extraccion de entidades) en uzbeko.
- Evaluacion comparativa de modelos Whisper: al ser un fine-tuning documentado con WER y CER en test, es util como referencia en estudios de adaptacion de dominio.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los de validacion y test sobre el propio corpus USC, con texto normalizado (minusculas, sin puntuacion, apostrofes conservados):

| Conjunto | WER | CER |
|---|---|---|
| USC dev (durante entrenamiento) | 33,85% | no disponible |
| USC test | 35,56% | 9,91% |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos (MMLU, HumanEval, GSM8K u otros no aplican a una tarea ASR).

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 0,5 GB de pesos mas overhead de activaciones y cache; en la practica, menos de 2 GB para clips de 30 segundos. En int8 o int4, por debajo de 1 GB.
- GPU recomendadas: Tesla T4 (la usada en entrenamiento), RTX 3060, RTX 4090, A100 o H100; cualquier GPU con al menos 2-4 GB de VRAM es suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1650 en adelante) e incluso en CPU para uso no interactivo.
- Opciones de despliegue: transformers con pipeline de `automatic-speech-recognition`, vLLM no aplica de forma nativa a ASR, llama.cpp no soporta Whisper directamente, Ollama no esta orientado a ASR; alternativas habituales son faster-whisper, WhisperX o TGI con soporte de audio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud del audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | WER en uzbeko |
|---|---|---|---|---|---|
| akifkulll/whisper-small-uzbek-usc25h | 241,7 M | 30 s | uz | apache-2.0 | 35,56% (USC test) |
| openai/whisper-small (base) | 241,7 M | 30 s | multilingue | apache-2.0 | no disponible en la informacion |
| openai/whisper-medium | 769 M | 30 s | multilingue | apache-2.0 | no disponible en la informacion |
| openai/whisper-large-v3 | 1550 M | 30 s | multilingue | apache-2.0 | no disponible en la informacion |

La comparativa se limita a la familia Whisper porque no se han proporcionado datos de otros modelos ASR especificos para uzbeko. No se dispone de cifras de WER de los modelos base en USC test en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado solo sobre habla leida del USC; el rendimiento en habla espontanea, acentos regionales o ruido ambiental puede degradarse notablemente.
- Los clips de mas de 30 segundos no se usaron en entrenamiento; es necesario segmentar el audio antes de la inferencia.
- WER de 35,56% en test indica una tasa de error alta para produccion sin revision humana; el CER de 9,91% sugiere que los errores son principalmente a nivel de palabra.
- No se documentan sesgos especificos, pero al entrenar solo con un corpus y escritura latina, puede fallar con variantes en cirilico o con hablantes fuera de la distribucion del USC.
- Riesgo de alucinacion inherente a Whisper en segmentos con silencio o ruido; conviene aplicar umbrales de confianza y revision.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el corpus tienen sus propias condiciones que conviene verificar.
- Proyecto de curso con 43 descargas y sin likes; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akifkulll/whisper-small-uzbek-usc25h
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset: https://huggingface.co/datasets/issai/Uzbek_Speech_Corpus
- Codigo, splits y evaluacion: https://github.com/ata-sesli/nlp-project-3
