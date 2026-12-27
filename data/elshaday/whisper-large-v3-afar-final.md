# Elshaday/whisper-large-v3-afar-final

## Resumen

Whisper large-v3-afar-final es un ajuste fino (fine-tuning) de `openai/whisper-large-v3` publicado por el usuario Elshaday en Hugging Face, orientado al reconocimiento automatico del habla (ASR) en afar (`aa`), una lengua cushitica hablada en Etiopia, Eritrea y Yibuti. El modelo se distribuye en formato `safetensors` con libreria `transformers` y esta etiquetado con el pipeline `automatic-speech-recognition`.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3, con 1.543.490.560 parametros (aproximadamente 1,5 mil millones) y un tamano de repositorio de 6,2 GB, coherente con pesos en precision de 32 bits. Su relevancia radica en que amplia la cobertura de Whisper a una lengua de bajos recursos que no esta entre los idiomas con rendimiento solido en el modelo original.

La model card publicada es minima: solo declara el idioma (`aa`), el modelo base y la etiqueta de pipeline. No incluye informacion sobre datos de entrenamiento, hiperparametros, evaluacion ni condiciones de licencia, por lo que muchos apartados de esta ficha deben indicarse como no disponibles. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper large-v3 trabaja con ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Afar (`aa`) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Libreria / pipeline | transformers / automatic-speech-recognition |
| Modelo base | openai/whisper-large-v3 |
| Tamano del repositorio | 6,2 GB |
| Compatibilidad con endpoints | Si (`endpoints_compatible`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `openai/whisper-large-v3`, un transformer encoder-decoder disenado para ASR. El encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera tokens de texto de forma autorregresiva. Whisper large-v3 emplea 128 canales Mel, ventanas de audio de 30 segundos y un vocabulario multilingue ampliado respecto a versiones anteriores.

No se dispone de informacion sobre el proceso de entrenamiento del ajuste fino: no se documentan horas de audio en afar, numero de pasos, tasa de aprendizaje, tecnica de congelacion de capas, ni si se aplicaron tecnicas de regularizacion o aumento de datos. Tampoco se indica si el ajuste fue completo o mediante LoRA/adaptadores. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento automatico del habla en afar a partir de audio.
- Transcripcion de audio a texto en ventanas de hasta 30 segundos por segmento (caracteristica heredada de Whisper large-v3).
- Compatible con la API de `transformers` y con el pipeline `automatic-speech-recognition`.
- Compatibilidad declarada con endpoints de Hugging Face.
- No se documentan capacidades de traduccion, deteccion de idioma, marcas de tiempo a nivel de palabra ni diarizacion especificas para este ajuste.

## Casos de uso

- Transcripcion de entrevistas y grabaciones de campo en afar: el modelo permite convertir audio de investigacion linguistica o etnografica en texto editable, algo que Whisper large-v3 original no cubre adecuadamente por falta de datos de afar.
- Subtitulado de contenido audiovisual en afar: util para medios locales, radios comunitarias y television regional que necesitan subtitulos en esta lengua.
- Documentacion de patrimonio oral: transcripcion de cuentos, canciones y tradiciones orales en afar para archivos culturales y proyectos academicos.
- Atencion ciudadana en servicios publicos: transcripcion de llamadas o mensajes de voz en afar en administraciones de Etiopia, Eritrea o Yibuti para posterior traduccion o clasificacion.
- Investigacion linguistica computacional: generacion de corpus escritos en afar a partir de audio para entrenar modelos de traduccion o analisis morfologico.
- Accesibilidad: conversion de audio en afar a texto para personas con discapacidad auditiva en comunidades donde el afar es lengua vehicular.
- Sistemas de reconocimiento de voz para aplicaciones moviles: integracion en apps de dictado o asistentes locales orientados a hablantes de afar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER (word error rate), CER ni comparaciones con Whisper large-v3 original u otros modelos de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ligeramente superior a 6 GB para los pesos, mas el estado de activaciones y la cache del decoder (estimar 7-9 GB en funcion de la longitud del audio).
- VRAM estimada en fp16/bf16: aproximadamente 3,5-4,5 GB incluyendo activaciones para ventanas de 30 segundos.
- GPU recomendadas para produccion: NVIDIA A10G, L4, A100 o H100 segun volumen de peticiones concurrentes.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 o RTX 4080 en fp16; en tarjetas de 8 GB puede requerir precision reducida o procesamiento por lotes de 1.
- Opciones de despliegue: `transformers` con `pipeline`, servidores de inferencia compatibles con endpoints de Hugging Face, y en general infraestructura que soporte el ecosistema Whisper.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elshaday/whisper-large-v3-afar-final | 1,54 B | Ventanas de 30 s (heredado) | Afar (`aa`) | No disponible | Hugging Face |
| openai/whisper-large-v3 | 1,54 B | Ventanas de 30 s | Multilingue (99 idiomas) | MIT (segun el modelo base) | Hugging Face, ampliamente desplegado |
| whisper-large-v3-turbo | ~0,81 B | Ventanas de 30 s | Multilingue | MIT (segun el modelo base) | Hugging Face |
| Modelos ASR especificos para lenguas etiopes | No disponible | No disponible | Diversos | No disponible | No disponible en la informacion proporcionada |

El valor diferencial del ajuste es la cobertura de afar; en cambio, carece de la documentacion, evaluacion y licencia explicita del modelo original y no se dispone de referencias directas a otros ajustes para lenguas cushiticas con los que comparar.

## Limitaciones y advertencias

- No hay licencia declarada en la informacion proporcionada, lo que impide confirmar si el uso comercial esta permitido; conviene consultar al autor antes de desplegarlo en produccion.
- Ausencia total de evaluacion publicada: no hay WER, CER ni comparativas que respalden la calidad real del ajuste en afar.
- La model card no describe el dataset de entrenamiento, por lo que no se puede evaluar el dominio cubierto (formal/informal, dialectos, ruido ambiental).
- Riesgo de alucinacion tipico de Whisper en segmentos con silencio, ruido o musica, especialmente cuando el ajuste fino limita la diversidad de datos.
- Sesgos desconocidos: no se documenta la composicion demografica ni dialectal del corpus de ajuste, lo que puede derivar en sesgos hacia un registro concreto del afar.
- El modelo solo esta declarado para `aa`; no se garantiza el comportamiento en otros idiomas, aunque el modelo base sea multilingue.
- Capacidad de procesamiento limitada a ventanas de 30 segundos sin estrategia de segmentacion adicional.
- Repositorio con 0 descargas y 0 likes: no existe evidencia comunitaria de uso, validacion ni mantenimiento.
- No se dispone de versiones cuantizadas oficiales (GGUF, ONNX), lo que puede complicar despliegues en CPU o entornos sin GPU.

## Enlaces

- Hugging Face: https://huggingface.co/Elshaday/whisper-large-v3-afar-final
- Modelo base: https://huggingface.co/openai/whisper-large-v3
