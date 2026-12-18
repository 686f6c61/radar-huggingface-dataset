# debdut/koyal-ml-120m-gguf-mixed_3_4

## Resumen

koyal-ml-120m-gguf-mixed_3_4 es una version cuantizada en formato GGUF del modelo de reconocimiento automatico del habla adalat-ai/koyal-ml-120m-1.0, publicada por el usuario debdut. Se trata de un modelo de transcripcion de voz (ASR) de 119,8 millones de parametros orientado al idioma malayalam, con arquitectura hibrida Conformer TDT-CTC de 17 capas y dimension de modelo de 512.

El modelo resuelve la transcripcion offline de audio de 16 kHz en mono a texto en escritura malayalam, incluyendo signos de puntuacion y numerales. Su relevancia practica radica en que su cuantizacion mixed_3_4 reduce el peso en disco a 87,6 MB, lo que permite ejecutar transcripcion de voz en entornos con recursos muy limitados mediante el runtime transcribe-cpp, que soporta la arquitectura parakeet de GGUF.

No es un modelo de lenguaje generativo sino un sistema ASR especializado: no debe evaluarse por capacidades de razonamiento, codigo o conversacion, sino por su precision de transcripcion y su eficiencia en despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer Hybrid TDT-CTC (17 capas, d_model=512) |
| Parametros totales | 119.807.110 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; entrada de audio de 16 kHz mono) |
| Tipos de cuantizacion | GGUF mixed_3_4 (mezcla de cuantizaciones de 3 y 4 bits) |
| Idiomas soportados | Malayalam (escritura malayalam) |
| Licencia | no disponible |
| Formato de pesos | GGUF (arquitectura parakeet) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer hibrida con cabezas de decodificacion TDT (Token-and-Duration Transducer) y CTC. El Conformer combina bloques de atencion y convolucion para capturar dependencias locales y globales en la secuencia de audio; el decodificador TDT predice conjuntamente tokens y duraciones (en el rango 0-4), lo que permite decodificacion greedy eficiente sin necesidad de alineamientos externos. La entrada se procesa con 80 filtros mel y un factor de stride x4.

Los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card solo indica que esta version se ha convertido y cuantizado a partir de adalat-ai/koyal-ml-120m-1.0, preservando las caracteristicas de decodificacion TDT greedy y la ortografia rica (puntuacion y numerales). La verificacion de estructura y metadatos de tensores se realizo con gguf.GGUFReader.

## Capacidades

- Reconocimiento automatico del habla offline en malayalam a partir de audio de 16 kHz en mono.
- Transcripcion con ortografia rica, incluyendo signos de puntuacion y numerales en escritura malayalam.
- Decodificacion TDT greedy, adecuada para inferencia de baja latencia.
- Soporte de la arquitectura parakeet en el runtime transcribe-cpp.
- No dispone de generacion de texto general, razonamiento, codigo, matematicas, vision, tool calling ni capacidades de agente.
- Capacidad multilingue limitada al malayalam; no se documentan otros idiomas.

## Casos de uso

- Transcripcion de audio en tiempo offline para aplicaciones en malayalam: el modelo procesa audio de 16 kHz mono y produce texto con puntuacion, util para archivar grabaciones de reuniones o entrevistas sin conexion.
- Subtitulado de contenido en malayalam: la decodificacion TDT greedy y el tamano reducido permiten generar subtitulos en lotes sobre CPU o GPU modestas.
- Integracion en dispositivos con recursos limitados: con 87,6 MB en disco en cuantizacion mixed_3_4, es viable en sistemas embebidos o portatiles sin GPU dedicada mediante transcribe-cpp.
- Procesamiento de voz para atencion al cliente en malayalam: transcripcion de llamadas para analisis posterior de calidad o generacion de registros textuales.
- Accesibilidad: conversion de notas de voz y contenido hablado en malayalam a texto para personas con discapacidad auditiva.
- Pipelines de datos para investigacion en ASR: generacion de transcripciones de referencia o aumento de corpus en malayalam con un modelo pequeno y desplegable localmente.
- Transcripcion de documentos orales o archivos historicos en malayalam, donde la ortografia rica (numerales y puntuacion) reduce la necesidad de postprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 119,8 millones de parametros y cuantizacion mixed_3_4 (3-4 bits), el peso en disco es de 87,6 MB, por lo que la huella en memoria es muy reducida (del orden de cientos de MB incluyendo buffers de runtime).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna es sobrada. No hay datos de rendimiento para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano del modelo.
- Opciones de despliegue: transcribe-cpp con soporte de arquitectura parakeet y runtime GGUF compatible; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo ASR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo original adalat-ai/koyal-ml-120m-1.0 comparte arquitectura y parametros (119,8 M), pero esta version GGUF anade la cuantizacion mixed_3_4 y el formato parakeet para transcribe-cpp.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| koyal-ml-120m-gguf-mixed_3_4 | 119,8 M | no disponible | no disponible | GGUF |
| adalat-ai/koyal-ml-120m-1.0 | 119,8 M | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en ASR en malayalam: no sirve para generacion de texto, razonamiento ni tareas generales de lenguaje.
- Solo soporta malayalam (escritura malayalam); no se documentan otros idiomas.
- La licencia no esta disponible: no se puede confirmar el uso comercial sin consultar el modelo original adalat-ai/koyal-ml-120m-1.0.
- La cuantizacion mixed_3_4 puede introducir perdida de precision respecto al modelo original; no se han publicado metricas comparativas (WER) que la cuantifiquen.
- El modelo esta pensado para audio offline de 16 kHz mono; otras frecuencias o canales requeriran remuestreo previo.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de validacion por la comunidad.
- Riesgo de errores de transcripcion en audio ruidoso, acentos no representados en el entrenamiento o vocabulario tecnico; no hay datos de WER disponibles.
- Depende de runtimes que soporten la arquitectura parakeet en GGUF (transcribe-cpp); la compatibilidad con otras herramientas GGUF no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/debdut/koyal-ml-120m-gguf-mixed_3_4
- Modelo original: https://huggingface.co/adalat-ai/koyal-ml-120m-1.0
