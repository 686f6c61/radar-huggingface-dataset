# csikasote/omniASR-CTC-1B-v2-Zulu-All

## Resumen

omniASR-CTC-1B-v2-Zulu-All es un modelo de reconocimiento automatico del habla (ASR) especializado en isiZulu, una de las lenguas oficiales de Sudafrica. Se trata de un ajuste fino del modelo multilingue facebook/omniASR-CTC-1B, desarrollado por Meta dentro del proyecto OmniLingual ASR, y ha sido adaptado por el autor csikasote sobre el conjunto completo de datos de entrenamiento ASR en isiZulu de su mezcla.

El modelo emplea una arquitectura Wav2Vec2 con cabezal CTC (Connectionist Temporal Classification) y una salida sobre un vocabulario SentencePiece de 10.288 tokens. Con 975 millones de parametros y 48 capas de encoder, se posiciona en la gama de ASR de tamano medio-grande, orientado a transcripcion de alta calidad en un idioma de bajos recursos.

Su relevancia radica en la escasez de modelos ASR abiertos para lenguas sudafricanas y en su licencia Apache 2.0, que permite uso comercial. No obstante, la model card advierte de que la verificacion de paridad entre el checkpoint original de fairseq2 y la conversion a transformers fallo, por lo que debe emplearse con cautela en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 con cabezal CTC (transformer encoder) |
| Parametros totales | 975.676.336 (~976 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada; sin limite publicado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica de PyTorch) |
| Idiomas soportados | isiZulu (zu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Clase HF | Wav2Vec2ForCTC |
| Capas del encoder | 48 |
| Tamano oculto | 1280 |
| Cabezas de atencion | 20 |
| FFN intermedio | 5120 |
| Vocabulario | 10.288 (SentencePiece) |
| Framework origen | fairseq2 (checkpoint omniASR_CTC_1B_v2) |
| Frecuencia de muestreo | 16 kHz |
| Verificacion de paridad | fallida (segun model card) |
| Tamano del repo | 3,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Wav2Vec2, un encoder transformer que procesa directamente la forma de onda de audio (o features convolucionales) y produce representaciones contextuales, sobre las que se aplica un cabezal lineal CTC. El encoder consta de 48 capas con hidden size de 1280, 20 cabezas de atencion y FFN de 5120, lo que da lugar a los aproximadamente 976 millones de parametros. La salida CTC se decodifica sobre un vocabulario SentencePiece de 10.288 unidades.

El entrenamiento parte del checkpoint multilingue omniASR_CTC_1B_v2 de Meta (proyecto OmniLingual ASR, en fairseq2) y se ajusta finamente sobre la totalidad de los datos ASR en isiZulu disponibles en la mezcla del autor. Posteriormente, los pesos se convierten al formato transformers. No se detalla en la informacion disponible el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumentacion o regularizacion. La model card indica que la comprobacion de paridad entre el checkpoint original y la conversion fallo, lo que constituye una advertencia tecnica relevante sobre la fidelidad de los pesos convertidos.

## Capacidades

- Reconocimiento automatico del habla en isiZulu a partir de audio a 16 kHz.
- Salida de logits CTC por frame temporal, decodificables con el procesador SentencePiece.
- Transcripcion de audio continuo sin necesidad de segmentacion manual previa (el modelo gestiona secuencias de duracion variable).
- Procesamiento batch mediante la API estandar de transformers.
- No soporta tool calling ni function calling (es un modelo puramente acustico).
- No dispone de modo de razonamiento, vision, audio generativo ni capacidades de agente.
- Capacidad multilingue limitada al isiZulu; el modelo base es multilingue, pero este ajuste esta especializado.

## Casos de uso

- Transcripcion de reuniones y actas en isiZulu: el modelo convierte grabaciones de voz en texto para documentacion administrativa o institucional en Sudafrica, donde el isiZulu es una de las lenguas mas habladas.
- Subtitulado automatico de contenido audiovisual: integrable en pipelines de postproduccion para generar subtitulos en isiZulu, con revision humana posterior dado el riesgo de errores.
- Atencion al cliente en centros de contacto: transcripcion de llamadas para analitica de calidad y busqueda en grabaciones, aprovechando la licencia Apache 2.0 para uso comercial.
- Investigacion linguistica y corpus orales: generacion de transcripciones a gran escala para estudios foneticos y sociolinguisticos sobre isiZulu.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en entornos donde se habla isiZulu.
- Digitalizacion de archivos sonoros: transcripcion de material de archivo (entrevistas, radio) para su indexacion y busqueda textual.
- Sistemas de dictado y asistentes de voz locales: integracion en aplicaciones de productividad que requieran entrada por voz en isiZulu, con despliegue en servidores propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 3,9 GB solo para pesos, mas activaciones; se recomienda al menos 6-8 GB.
- En fp16/bf16: aproximadamente 2 GB para pesos, con margen para activaciones; cabe en GPUs consumer de 8 GB o mas.
- Cuantizacion dinamica INT8: reduce el uso a ~1 GB, viable en GPUs de 4-6 GB y en CPU para inferencia por lotes pequenos.
- GPUs recomendadas: NVIDIA RTX 3060/4060 (8 GB) o superiores para uso individual; A100/H100 para procesamiento por lotes a gran escala.
- Cabe en GPUs consumer: si, en RTX 3060 8 GB, RTX 4060 Ti, RTX 4090 y similares.
- Opciones de despliegue: transformers (PyTorch), TGI no confirmado para Wav2Vec2, ONNX Runtime, torch.compile; vLLM y llama.cpp no aplican a esta arquitectura ASR.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Contexto/entrada | Notas |
|---|---|---|---|---|---|
| omniASR-CTC-1B-v2-Zulu-All | ~976 M | isiZulu | Apache 2.0 | audio 16 kHz | Ajuste fino especifico; paridad fallida |
| facebook/omniASR-CTC-1B | ~1 B (no confirmado) | Multilingue | no disponible en la informacion | audio 16 kHz | Modelo base multilingue del que deriva |
| Wav2Vec2-XLS-R-300M | ~300 M | Multilingue (128 idiomas) | Apache 2.0 | audio 16 kHz | Alternativa mas ligera, menor precision potencial en isiZulu |
| Whisper large-v3 | ~1,55 B | Multilingue (99 idiomas) | MIT | audio 30 s por ventana | Mayor cobertura, pero rendimiento en isiZulu no verificado aqui |

La comparacion se basa en caracteristicas publicas de los modelos citados; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- La verificacion de paridad entre el checkpoint original fairseq2 y la conversion a transformers fallo segun la model card; los pesos pueden presentar discrepancias respecto al modelo de origen.
- Especializado exclusivamente en isiZulu; no debe esperarse buen rendimiento en otras lenguas, incluidos otros idiomas sudafricanos.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, acentos no representados en el entrenamiento, habla superpuesta o dominio muy distinto al de los datos.
- No se documentan sesgos especificos, pero al entrenarse sobre una mezcla de datos no detallada, puede reflejar sesgos de genero, edad o variante dialectal presentes en el corpus.
- No se especifican las condiciones de audio (duracion maxima, calidad minima) ni el rendimiento en audio telefónico de 8 kHz.
- Aunque la licencia Apache 2.0 permite uso comercial, la advertencia de paridad fallida desaconseja su uso en produccion sin validacion previa contra el checkpoint original.
- Numero de descargas muy bajo (14) y ausencia de likes, lo que sugiere escasa validacion por parte de la comunidad.
- No se dispone de informacion sobre el proceso de entrenamiento (horas de audio, composicion del dataset, hiperparametros), lo que dificulta evaluar su robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csikasote/omniASR-CTC-1B-v2-Zulu-All
- Modelo base: https://huggingface.co/facebook/omniASR-CTC-1B
- Repositorio OmniLingual ASR: https://github.com/facebookresearch/omnilingual-asr
