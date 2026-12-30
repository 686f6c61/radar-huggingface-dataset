# Elshaday/mms-1b-all-oromo

## Resumen

Elshaday/mms-1b-all-oromo es un ajuste fino (*fine-tuning* completo) de facebook/mms-1b-all, el modelo masivo y multilingue de reconocimiento automatico del habla (ASR) de Meta, especializado en oromo (Afaan Oromoo), una lengua de baja disponibilidad de recursos. Lo publica el usuario Elshaday en Hugging Face bajo licencia Apache 2.0 y esta orientado a la transcripcion de audio en oromo mediante Wav2Vec2 con cabeza CTC.

El modelo parte de la base de 1.000 millones de parametros de MMS-1B-All, que Meta entrenó para cubrir mas de 1.100 idiomas, y la adapta al oromo mediante un ajuste completo sobre audios de 16 kHz. Su relevancia es practica: el oromo tiene millones de hablantes, pero apenas existen modelos ASR especificos, de modo que una adaptacion de un modelo multilingue grande ofrece una alternativa abierta y ligera para aplicaciones de transcripcion.

En el repositorio se observa un tamano de 3,9 GB y etiquetas propias de Transformers con pesos en safetensors. El pipeline declarado es `automatic-speech-recognition` y el codigo de idioma es `om`/`orm`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con CTC (según la model card) |
| Parametros totales | 1.000 millones en el modelo base (no se especifica el conteo exacto tras el ajuste) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; frecuencia de muestreo 16 kHz) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repositorio) |
| Idiomas soportados | Oromo (Afaan Oromoo), codigo `om`/`orm` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Wav2Vec2 con una cabeza de clasificacion CTC y se ha obtenido mediante un ajuste completo de facebook/mms-1b-all, un modelo de reconocimiento del habla de 1.000 millones de parametros entrenado por Meta para cubrir mas de mil idiomas. Wav2Vec2 es un transformer especializado en audio que procesa representaciones de la forma de onda a 16 kHz y predice la secuencia de tokens de texto mediante CTC, sin necesidad de un decodificador autoregresivo.

La model card indica solo que se realizo un ajuste completo para oromo con codigo de idioma `orm` y que el framework es Hugging Face Transformers. No se detallan el volumen de datos de entrenamiento, la composicion del corpus, la duracion total de audio ni el uso de tecnicas como RLHF/DPO, por lo que esos datos quedan como no disponibles. Tampoco se describen innovaciones tecnicas adicionales mas alla del propio ajuste del modelo base.

## Capacidades

- Transcripcion automatica del habla en oromo (Afaan Oromoo) a partir de audio de 16 kHz en mono.
- Salida de texto basada en CTC con decoding greedy (`torch.argmax` y `processor.batch_decode`).
- Diseñado para inferencia con la API de Transformers (`AutoProcessor` y `Wav2Vec2ForCTC`).
- No se documenta soporte de tool calling, agentes, vision, audio generativo ni razonamiento conversacional.
- No se documenta capacidad multilingue adicional: el modelo esta ajustado especificamente a oromo aunque parta de una base multilingue.

## Casos de uso

- Transcripcion de entrevistas y testimonios en oromo: el modelo convierte grabaciones de 16 kHz a texto para archivos orales o proyectos de documentacion linguistica; su base MMS-1B ofrece cobertura del idioma de la que carecen modelos genericos como Whisper.
- Subtitulado de videos comunitarios y educativos: se puede integrar en un pipeline que extrae audio, lo remuestrea a 16 kHz y genera transcripciones para contenidos en oromo.
- Atencion ciudadana y servicios publicos regionales: permite transcribir llamadas o mensajes de voz en oromo para su posterior clasificacion o busqueda en un CRM.
- Investigacion linguistica y preservacion de lenguas de baja disponibilidad: facilita crear corpus escritos en oromo a partir de audio para estudios foneticos, lexicos o de corregimiento de modelos.
- Generacion de subtitulos para radios y podcasts comunitarios: el modelo puede procesar clips de audio cortos para producir transcripciones que luego se revisan manualmente.
- Evaluacion de modelos ASR para lenguas africanas: sirve como base ajustada de referencia en experimentos comparativos dentro de MMS-1B, permitiendo medir mejoras con nuevos datos.
- Asistentes de voz en aplicaciones locales: al ser un modelo de 1.000 millones de parametros con licencia Apache 2.0, puede desplegarse en infraestructura propia para prototipos de dictado o busqueda por voz en oromo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No constan metricas de WER (word error rate), CER ni evaluaciones comparativas en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- Inferencia en Precision completa (FP32): un modelo de 1.000 millones de parametros requiere aproximadamente 4 GB de memoria para los pesos, mas overhead de activaciones; con FP16/BF16 cabe en torno a 2-3 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM puede ejecutar el modelo en FP16, incluidas RTX 3060, RTX 4070, RTX 4090, A100, H100 o L4.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-6 GB de VRAM usando FP16 o cuantizacion; en CPU es posible pero lento.
- Opciones de despliegue: Hugging Face Transformers con `Wav2Vec2ForCTC` (unica via documentada). No se indica soporte probado de vLLM, llama.cpp, Ollama o TGI, aunque el formato safetensors es compatible con frameworks que carguen Transformers.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.
- El repositorio ocupa 3,9 GB, coherente con pesos en precision completa mas ficheros auxiliares.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Elshaday/mms-1b-all-oromo | 1.000 M (base) | 16 kHz, contexto no disponible | Oromo | Apache 2.0 | No disponible |
| facebook/mms-1b-all | 1.000 M | 16 kHz, multilingue | Mas de 1.100 idiomas | Apache 2.0 | Resultados publicados por Meta en su blog/paper (no incluidos aqui) |
| whisper-large-v3 | 1.550 M | Ventana de 30 s | ~99 idiomas | MIT | No comparable en oromo sin datos especificos |

La comparativa mas directa es con el propio facebook/mms-1b-all, del que este modelo es un ajuste especifico para oromo. No se dispone de datos de rendimiento para establecer si la especializacion mejora el WER en oromo frente al modelo base.

## Limitaciones y advertencias

- La model card no documenta datasets de entrenamiento, duracion de audio ni metodo de evaluacion, lo que impide validar la calidad del ajuste.
- Riesgo de alucinacion y errores de transcripcion: en ASR de lenguas de bajos recursos es frecuente que la salida contenga palabras mal segmentadas o inexistentes; conviene revisar manualmente.
- Ambito limitado a oromo: no debe esperarse buen rendimiento en otros idiomas, pese a que el modelo base sea multilingue.
- Sin cuantizaciones oficiales: no hay GGUF ni versiones cuantizadas publicadas en el repositorio.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene conservar el aviso de licencia y la atribucion.
- El proceso de ajuste fue completo, lo que hace el modelo pesado para despliegues en movil o CPU sin cuantizacion.
- No se indica si el repositorio incluye tokenizer o processor propios; el codigo de usa `AutoProcessor.from_pretrained(..., target_lang="orm")`, lo que implica depender de la configuracion del idioma.
- El recuento de parametros no esta verificado en el repositorio; el estado de descargas y likes es bajo (50 descargas, 0 likes), lo que reduce la evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Elshaday/mms-1b-all-oromo
- Modelo base: https://huggingface.co/facebook/mms-1b-all
- Paper de MMS: https://arxiv.org/abs/2305.15425 (referencia de MMS publicada por Meta)
- Blog de Meta sobre MMS: https://ai.meta.com/blog/multilingual-model-speech-recognition/
