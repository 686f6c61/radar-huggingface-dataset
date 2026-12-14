# cagataydev/nemotron-labs-unified-asr-0.6b-mlx-8bit

## Resumen

Nemotron Labs Unified ASR 0.6B en formato MLX de 8 bits es una conversión cuantizada del modelo de reconocimiento automático de voz (ASR) desarrollado por NVIDIA, publicada por el usuario cagataydev. El modelo original es un sistema de transcripción de voz a texto de aproximadamente 0.6 mil millones de parámetros, adaptado aquí para ejecutarse sobre el framework MLX de Apple, lo que permite su despliegue en hardware de Apple Silicon, incluidos dispositivos iOS.

La relevancia de esta versión radica en su empaquetado ligero: el repositorio ocupa 0.7 GB y la conversión a 8 bits mantiene una precisión prácticamente idéntica a la del modelo original. Según la model card, la tasa de error por palabra (WER) en inglés pasa del 4.3% en el modelo sin cuantizar al 4.4% en esta versión de 8 bits, una diferencia dentro del margen de error estadístico con 100 clips de evaluación.

Se trata de una ficha de un modelo derivado (relación `quantized` respecto al base de NVIDIA), orientada a desarrolladores que quieran integrar transcripción de voz en aplicaciones nativas de Apple sin depender de servicios en la nube. La información pública disponible es limitada: la model card del autor no detalla arquitectura interna, idiomas soportados ni datos de entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de reconocimiento automatico del habla; detalles no publicados en la informacion disponible) |
| Parametros totales | aproximadamente 0.6 mil millones (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (esta version); el modelo base admite otras segun el autor original, no detalladas aqui |
| Idiomas soportados | no disponible (la evaluacion publicada solo cubre ingles) |
| Licencia | OpenMDW-1.1 (heredada del modelo base de NVIDIA) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por el nombre y la etiqueta de pipeline (`automatic-speech-recognition`) se trata de un modelo de voz a texto, pero no se especifica si emplea un encoder convolucional, un transformer de audio, un esquema encoder-decoder ni la composicion de su dataset de entrenamiento. Tampoco se documentan procesos de ajuste fino, RLHF ni tecnicas de alineacion.

Lo unico documentado tecnicamente es el proceso de esta version derivada: conversion del modelo original de NVIDIA al formato MLX y cuantizacion a 8 bits, con un tamano resultante de 744 MB. La model card reporta que la cuantizacion apenas degrada la precision (WER del 4.3% al 4.4% en ingles). No se detallan innovaciones como decodificacion especulativa, atencion lineal ni mecanismos de streaming.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en audio de entrada.
- Deteccion automatica del idioma por parte del modelo (mencionada en la evaluacion de la model card).
- Salida de texto transcrito con puntuacion y mayusculas (la evaluacion ignora ambas, pero el modelo las genera).
- Ejecucion local sobre Apple Silicon mediante la libreria MLX y `mlx-audio`.
- Integracion en aplicaciones iOS, segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de notas de voz en aplicaciones iOS: el modelo se carga con `mlx_audio.stt.load` y transcribe archivos de audio localmente, sin enviar datos a servidores externos, lo que resulta adecuado para apps centradas en privacidad.
- Subtitulado de reuniones y entrevistas: al ejecutarse en un Mac con Apple Silicon, permite generar transcripciones de grabaciones sin coste por minuto de API y sin conexion a internet.
- Dictado por voz en herramientas de productividad: la latencia de un modelo de 0.6B cuantizado a 8 bits es compatible con entrada de voz casi en tiempo real en hardware de Apple reciente.
- Accesibilidad: transcripcion de audio para personas con discapacidad auditiva en aplicaciones nativas, aprovechando la deteccion automatica de idioma del modelo.
- Prototipado rapido de pipelines ASR: gracias a su tamano reducido (744 MB) y a su API de una sola llamada, sirve para validar productos de voz antes de invertir en infraestructura mayor.
- Procesamiento por lotes de archivos de audio en local: transcripcion de archivos historicos o corpus de investigacion en un Mac, sin depender de servicios en la nube ni de GPUs dedicadas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son de tasa de error por palabra (WER) en ingles, medidos con mlx-audio 0.6.10 sobre los primeros 100 clips de cada conjunto de test de FLEURS (audio limpio de frases leidas), ignorando mayusculas y puntuacion:

| Version | WER en ingles |
|---|---|
| Original sin cuantizar | 4.3% |
| 8 bits (esta version) | 4.4% |

El propio autor advierte que, con solo 100 clips, diferencias de aproximadamente un punto porcentual pueden deberse al azar. No se han publicado resultados de benchmarks en la informacion disponible para otras tareas (multilingue, audio con ruido) ni comparaciones con modelos alternativos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 0.7 GB y el peso cuantizado se indica en 744 MB; la memoria necesaria en tiempo de ejecucion sera algo superior por los estados intermedios, aunque no se publica una cifra oficial.
- Hardware objetivo: Apple Silicon (chips M1, M2, M3, M4 y posteriores) mediante MLX; tambien dispositivos iOS segun las etiquetas del repositorio.
- GPU NVIDIA (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y no esta pensado para CUDA; para esas GPUs habria que usar el modelo base de NVIDIA.
- Cabe en cualquier Mac con Apple Silicon y en iPhone/iPad compatibles con MLX, dado su tamano reducido.
- Opciones de despliegue: libreria `mlx` y `mlx-audio` (carga con `mlx_audio.stt.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria (ASR de tamano similar) ni sus especificaciones, por lo que no es posible elaborar una tabla comparativa fiable sin inventar datos.

## Limitaciones y advertencias

- La evaluacion publicada se limita al ingles y a audio limpio de frases leidas (FLEURS); el rendimiento en audio con ruido, acentos marcados o conversacion espontanea no esta documentado.
- La lista de idiomas soportados no se detalla; aunque el modelo detecta idioma, no hay evidencia publicada de su calidad fuera del ingles.
- La cuantizacion a 8 bits introduce una degradacion pequena pero medible (4.3% a 4.4% de WER), dentro del margen de error de la muestra de 100 clips.
- Riesgo de alucinacion y de errores en nombres propios, cifras y terminos tecnicos inherente a los sistemas ASR; no se documentan medidas de mitigacion.
- La licencia OpenMDW-1.1 impone terminos especificos; debe revisarse el texto completo en el enlace de licencia antes de un uso comercial.
- El formato MLX limita el despliegue a hardware de Apple; no es portable a GPUs NVIDIA ni a servidores x86 convencionales sin reconvertir el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes de calidad.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/cagataydev/nemotron-labs-unified-asr-0.6b-mlx-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
