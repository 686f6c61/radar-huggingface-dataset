# akhtargharsheen/roman-urdu-asr-qwen3-1.7b

## Resumen

`akhtargharsheen/roman-urdu-asr-qwen3-1.7b` es un ajuste fino (fine-tuning) del modelo de reconocimiento automatico del habla `Qwen/Qwen3-ASR-1.7B`, publicado por el usuario akhtargharsheen en Hugging Face. Su objetivo es la transcripcion de habla en *roman urdu* (urdu escrito con alfabeto latino) y en escenarios de *code-switching* entre urdu e ingles, un caso frecuente en conversaciones informales, redes sociales y soporte tecnico en Pakistan.

El modelo se distribuye en formato `safetensors` para la libreria `transformers` y tambien en `gguf` para su uso con `llama.cpp`, lo que facilita tanto la inferencia en Python como el despliegue en entornos locales. El repositorio ocupa 11,1 GB y esta marcado como de acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Su relevancia radica en cubrir un nicho poco atendido por los modelos ASR generalistas: el urdu romanizado, que no sigue una ortografia estandarizada y presenta una gran variabilidad lexica y fonetica. Al estar construido sobre un modelo base de 1,7B parametros, ofrece un equilibrio razonable entre calidad y requisitos de computo para despliegues en produccion o en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-ASR (modelo base `Qwen/Qwen3-ASR-1.7B`); arquitectura interna detallada no disponible |
| Parametros totales | 1,7B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (disponible en el repo); otras cuantizaciones no disponibles |
| Idiomas soportados | Urdu (romanizado) e ingles (`ur`, `en`) |
| Licencia | `apache-2.0-with-additional-noncommercial-terms` (etiquetada como `other`) |
| Formato de pesos | safetensors, GGUF |
| Libreria | transformers (tambien compatible con llama.cpp) |
| Pipeline | automatic-speech-recognition |
| Tamano del repositorio | 11,1 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `Qwen/Qwen3-ASR-1.7B`, un modelo de reconocimiento automatico del habla de la familia Qwen3 con aproximadamente 1,7B parametros. La informacion disponible no detalla la arquitectura interna concreta (por ejemplo, si el encoder de audio es un Conformer, Whisper-like o un encoder propio de Qwen), ni el numero de tokens de audio utilizados en el entrenamiento.

Tampoco se especifican los datos de entrenamiento empleados en el ajuste fino: no hay informacion sobre el corpus de roman urdu, la composicion del dataset, el uso de tecnicas de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal. Los tags del repositorio indican que el modelo esta orientado a *code-switching* y a la transcripcion conversacional, lo que sugiere que el ajuste se realizo sobre datos de habla informal bilingue urdu-ingles, aunque esta inferencia no esta confirmada por la model card.

## Capacidades

- Reconocimiento automatico del habla (ASR) en roman urdu, es decir, urdu transcrito con caracteres latinos.
- Transcripcion de habla con *code-switching* entre urdu e ingles, un fenomeno habitual en conversaciones reales.
- Salida en formato conversacional (tag `conversational`), adecuada para transcripciones de dialogo.
- Soporte de dos idiomas declarados: urdu e ingles.
- Compatibilidad con `transformers` y con `llama.cpp` mediante pesos GGUF.
- No se documentan capacidades de traduccion, resumen, tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente en Pakistan: el modelo puede convertir grabaciones de conversaciones bilingues urdu-ingles en texto romanizado, facilitando el analisis posterior de calidad y la generacion de informes.
- Subtitulado de contenido en redes sociales: creadores de contenido pakistanies que hablan en roman urdu o mezclan urdu e ingles pueden generar subtitulos automaticos sin necesidad de un sistema de escritura urdu estandar.
- Analisis de encuestas y entrevistas: investigadores que recogen respuestas orales en urdu informal pueden transcribirlas a texto latino para su posterior procesamiento con herramientas de NLP que no manejan bien la escritura urdu.
- Sistemas de voz a texto para aplicaciones de mensajeria: integracion en apps de chat para dictar mensajes en roman urdu, un formato mas natural para el usuario que la escritura urdu tradicional.
- Generacion de datasets de ASR: el modelo puede usarse para pre-etiquetar audio en roman urdu y acelerar la creacion de corpus anotados.
- Moderacion de contenido en audio: transcripcion de audios en plataformas sociales para detectar contenido sensible en conversaciones urdu-ingles.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en comunidades que se comunican en roman urdu.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano del modelo base (1,7B parametros), la inferencia en precision completa (fp16/bf16) requeriria aproximadamente 3,5-4 GB de VRAM, y en cuantizacion GGUF de 4 bits alrededor de 1-1,5 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no especificadas. Por tamano, el modelo deberia caber en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores en cuantizacion; en GPUs de datacenter como A100, H100 o L40S funcionaria sin problemas.
- Cabe en GPU de consumo: previsiblemente si, en cuantizaciones GGUF, aunque no hay datos oficiales.
- Opciones de despliegue: `transformers` (Python), `llama.cpp` mediante los pesos GGUF incluidos; vLLM, Ollama o TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `akhtargharsheen/roman-urdu-asr-qwen3-1.7b` | 1,7B (segun nombre) | No disponible | ur, en | Apache 2.0 con terminos no comerciales adicionales | Fine-tune de Qwen3-ASR para roman urdu y code-switching |
| `Qwen/Qwen3-ASR-1.7B` (modelo base) | 1,7B | No disponible | Multilingue (no detallado) | No disponible en esta ficha | Modelo base generalista de ASR |
| Whisper large-v3 (OpenAI) | 1,55B | 30 s de audio por ventana | Multilingue (incluye urdu) | MIT | ASR generalista, no especializado en roman urdu |
| Whisper small (OpenAI) | 244M | 30 s de audio por ventana | Multilingue | MIT | Alternativa ligera, menor calidad en urdu |

La ventaja principal del modelo frente a Whisper es su especializacion en roman urdu y code-switching, un nicho que los modelos generalistas cubren de forma irregular. La desventaja es su licencia con terminos no comerciales adicionales, que restringe su uso en productos comerciales sin revisar las condiciones.

## Limitaciones y advertencias

- Licencia con terminos no comerciales adicionales: el uso comercial puede estar restringido; es necesario revisar las condiciones completas antes de desplegarlo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a la descarga automatizada.
- No hay benchmarks publicados que permitan verificar la calidad real del ajuste fino frente al modelo base o a alternativas como Whisper.
- No se documenta la longitud de contexto ni la duracion maxima de audio procesable.
- El modelo esta especializado en un dominio linguistico muy concreto (roman urdu y code-switching urdu-ingles); su rendimiento fuera de ese ambito no esta garantizado.
- Riesgo de alucinacion en transcripciones: como todo modelo ASR generativo, puede producir texto plausible pero incorrecto en audio ruidoso o con acentos poco representados.
- Al ser un ajuste fino con 0 descargas y 0 likes en el momento de la ficha, no existe evidencia comunitaria de uso ni validacion externa.
- El recuento de parametros no esta verificado y se infiere del nombre del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akhtargharsheen/roman-urdu-asr-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
