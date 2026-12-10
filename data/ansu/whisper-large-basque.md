# Ansu/whisper-large-basque

## Resumen

Whisper large basque es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large`, publicado por el usuario Ansu bajo licencia Apache 2.0. El modelo esta especializado en la transcripcion de audio en euskera (codigo de idioma `eu`) y se ha entrenado sobre un dataset compuesto denominado `composite_eu`, junto con los conjuntos Faktoria y Dialektoak. Su relevancia radica en que el euskera es una lengua de bajos recursos con escasa representacion en los corpus multilingues de ASR, por lo que un ajuste especifico sobre Whisper large puede reducir sustancialmente la tasa de error de palabra (WER) respecto al modelo base.

El modelo conserva la arquitectura transformer encoder-decoder original de Whisper large, con aproximadamente 1.610 millones de parametros (1,6 B) y pesos en formato safetensors. La model card reporta un WER de 10,9775 sobre el conjunto de evaluacion, obtenido tras 5.000 pasos de entrenamiento con un batch total de 512 y una tasa de aprendizaje de 2e-5. No se documentan detalles adicionales sobre la composicion exacta del dataset ni sobre el proceso de evaluacion.

Se trata de un modelo de nicho, con un volumen de descargas muy bajo (19 descargas y 0 likes en el momento de la consulta) y una model card generada automaticamente por el Trainer de Hugging Face, lo que implica que buena parte de la documentacion (descripcion, usos previstos, limitaciones) queda pendiente de completar por el autor. Aun asi, los hiperparametros y la curva de entrenamiento si estan disponibles, lo que permite reproducir el proceso con relativa facilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large) |
| Parametros totales | 1.609.692.160 (aprox. 1,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper large trabaja con ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | euskera (`eu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-large`, un transformer encoder-decoder disenado para ASR y traduccion de voz, y se ajusta mediante fine-tuning supervisado sobre un corpus de audio en euskera. La model card no especifica el numero total de tokens de audio ni la composicion detallada del dataset `composite_eu`, Faktoria y Dialektoak; tampoco indica si se aplicaron tecnicas de RLHF, DPO o aumentacion de datos. El entrenamiento se realizo con Transformers 4.38.0, PyTorch 2.1.1+cu121, Datasets 2.8.0 y Tokenizers 0.15.2.

Los hiperparametros reportados son: learning rate de 2e-5, batch de entrenamiento total de 512 (256 por dispositivo en 2 GPUs), batch de evaluacion de 64, optimizador Adam con betas (0,9; 0,999) y epsilon 1e-8, scheduler lineal con 500 pasos de warmup, 5.000 pasos totales, semilla 42 y precision mixta nativa (Native AMP). La curva de validacion muestra una perdida que desciende hasta 0,2164 en el paso 3.000 y un WER minimo de 10,9713 en el paso 4.500, con un ligero repunte posterior (11,2525 en el paso 5.000), lo que sugiere un posible inicio de sobreajuste en las ultimas etapas.

## Capacidades

- Transcripcion de voz a texto en euskera, incluyendo variedades dialectales segun el nombre del dataset (`Dialektoak`).
- Reconocimiento de habla sobre ventanas de audio de hasta 30 segundos, herencia directa de la arquitectura Whisper.
- Capacidad multilingue limitada al euskera en la practica: el ajuste fino sobreescribe el comportamiento multilingue original de Whisper large.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso; es un modelo puramente ASR.
- No se documentan capacidades de vision, audio generativo ni modo de razonamiento explicito.
- No se documenta deteccion automatica de idioma ni traduccion de voz a texto.

## Casos de uso

- Transcripcion de reuniones y actas en euskera: el modelo puede convertir grabaciones de audio de hasta 30 segundos por segmento en texto, adecuado para digitalizar reuniones de administraciones publicas vascas donde el euskera es lengua oficial.
- Subtitulado automatico de contenido audiovisual en euskera: integrado en pipelines de postproduccion, permite generar subtitulos para television, radio o plataformas de streaming en euskera con un WER de referencia cercano al 11 %.
- Atencion al ciudadano en euskera: transcripcion de llamadas o mensajes de voz en servicios publicos, aprovechando que el modelo esta ajustado especificamente sobre euskera y no depende del comportamiento multilingue generico de Whisper.
- Investigacion linguistica y dialectologia: el entrenamiento sobre el conjunto `Dialektoak` lo hace util para estudiar variacion dialectal del euskera y para construir corpus anotados a partir de grabaciones de campo.
- Accesibilidad para personas con discapacidad auditiva: generacion de transcripciones en directo de clases, charlas o eventos celebrados en euskera, con la ventaja de una licencia Apache 2.0 que permite uso comercial y modificacion.
- Documentacion clinica o juridica dictada: transcripcion de notas de voz en euskera en entornos donde se requiere procesamiento local por motivos de privacidad, siempre que se despliegue en infraestructura propia.
- Creacion de datasets de ASR en euskera: el modelo puede emplearse como etiquetador automatico para preanotar grandes volumenes de audio y reducir el esfuerzo humano de transcripcion.

## Benchmarks y rendimiento

La model card declara un unico resultado sobre el conjunto de evaluacion: WER de 10,9775 y perdida de 0,2164. No se han publicado resultados comparativos con otros modelos en la informacion disponible.

| Metrica | Valor |
|---|---|
| WER (evaluacion) | 10,9775 |
| Loss (evaluacion) | 0,2164 |
| WER minimo durante entrenamiento (paso 4.500) | 10,9713 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 3,2-4 GB, coherente con los 1,6 B de parametros y el tamano del repositorio (3,2 GB en safetensors).
- VRAM estimada en FP32: aproximadamente 6,5-7 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegues de alto throughput; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 3070 en adelante) usando FP16.
- Opciones de despliegue: `transformers` con pipeline de ASR, `faster-whisper` (CTranslate2) para mayor velocidad, `whisper.cpp` para CPU, y servidores como vLLM o TGI si se adapta el modelo al formato correspondiente (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER euskera | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ansu/whisper-large-basque | 1,6 B | 30 s por ventana | 10,9775 (evaluacion propia) | Apache 2.0 | Hugging Face |
| openai/whisper-large | 1,55 B | 30 s por ventana | no disponible (multilingue generico) | Apache 2.0 | Hugging Face, OpenAI |
| openai/whisper-large-v3 | 1,55 B | 30 s por ventana | no disponible | Apache 2.0 | Hugging Face, OpenAI |
| whisper-small | 244 M | 30 s por ventana | no disponible | Apache 2.0 | Hugging Face, OpenAI |

No se dispone de resultados de WER en euskera para los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa directa no es posible. La ventaja principal de este ajuste es la especializacion en euskera y en variedades dialectales; su desventaja es la falta de documentacion y el bajo nivel de validacion externa.

## Limitaciones y advertencias

- Model card generada automaticamente: las secciones de descripcion, usos previstos y limitaciones no estan completadas por el autor, lo que dificulta evaluar el alcance real del ajuste.
- Dataset de entrenamiento no documentado: se desconoce el volumen de horas de audio, la procedencia, la calidad y la distribucion de hablantes, generos y acentos del corpus `composite_eu`, Faktoria y Dialektoak.
- Riesgo de sobreajuste: la curva de validacion muestra un repunte del WER y de la perdida en los ultimos pasos (4.000-5.000), por lo que el checkpoint final puede no ser el optimo.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no es posible evaluar sesgos de genero, edad, origen o variedad dialectal.
- Riesgo de alucinacion en ASR: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio de baja calidad, especialmente en pasos con poca senal.
- Limitacion de contexto: la ventana de audio es de 30 segundos por segmento; audios mas largos requieren segmentacion previa.
- Cobertura limitada al euskera: el ajuste fino puede degradar el rendimiento en otros idiomas respecto al Whisper large original.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero exige conservar el aviso de licencia y no ofrece garantias.
- Bajo nivel de adopcion: 19 descargas y 0 likes, sin evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ansu/whisper-large-basque
- Modelo base: https://huggingface.co/openai/whisper-large
- Repositorio de Whisper en OpenAI: https://github.com/openai/whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Documentacion de Transformers para Whisper: https://huggingface.co/docs/transformers/model_doc/whisper
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
