# chanyeinthaw/Raj-0.6B-transcribe-cpp-GGUF

## Resumen

Raj 0.6B es un modelo de reconocimiento automatico del habla (ASR) especializado en birmano y en conversaciones bilingues birmano-ingles. Se trata de un ajuste fino de Qwen3-ASR 0.6B realizado por Aung Zay Thant, y esta publicacion concreta corresponde a la conversion de dichos pesos al formato GGUF para su uso con el motor transcribe.cpp. El modelo base cuenta con 782.452.240 parametros reales (etiquetado comercialmente como 0.6B) y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha reside en dos factores. Por un lado, el birmano es un idioma con escasa representacion en los sistemas ASR comerciales, de modo que un modelo afinado especificamente para este idioma cubre un nicho poco atendido. Por otro lado, la publicacion en GGUF con cuantizacion Q8_0 permite ejecutar el modelo en entornos de inferencia locales y ligeros mediante transcribe.cpp, sin depender de frameworks de aprendizaje profundo completos.

Esta version concreta no introduce cambios en los pesos respecto al modelo original: unicamente se han desconmutado los pesos MLX, convertido a GGUF y recuantizado a Q8_0. El repositorio ocupa 0.9 GB y el fichero GGUF principal pesa 850.422.144 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen3-ASR (modelo ASR basado en transformer; detalles internos no disponibles) |
| Parametros totales | 782.452.240 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (unica cuantizacion publicada en este repo) |
| Idiomas soportados | Birmano (my), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero Raj-0.6B-Q8_0.gguf) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen3-ASR 0.6B, un sistema de reconocimiento automatico del habla de la familia Qwen3. La model card no detalla la arquitectura interna del modelo base (numero de capas, dimensiones ocultas, mecanismo de atencion ni estrategia de codificacion de audio), por lo que estos datos deben consultarse en la ficha de Qwen3-ASR 0.6B. Tampoco se especifican el volumen de datos de entrenamiento, la composicion del corpus de audio utilizado en el ajuste fino ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion es de caracter practico: la conversion del formato MLX original al formato GGUF mediante el script `scripts/convert-raj.py` y el conversor Qwen3-ASR de transcribe.cpp (commit `762cd9f9`), seguida de una recuantizacion a Q8_0. El proceso implica desconmutar los pesos MLX, convertirlos a GGUF y volver a cuantizarlos, sin modificar los valores de los pesos mas alla de la perdida inherente a la cuantizacion.

## Capacidades

- Reconocimiento automatico del habla en birmano.
- Reconocimiento automatico del habla en ingles.
- Transcripcion de audio bilingue birmano-ingles (el modelo base se describe como ajuste fino de birmano y birmano-ingles).
- Inferencia mediante el motor transcribe.cpp en formato GGUF.
- Capacidades de tool calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio adicional: no disponible (el modelo procesa audio como entrada por su naturaleza ASR, pero no se documentan capacidades multimodales adicionales).

## Casos de uso

- Transcripcion de reuniones y entrevistas en birmano: el modelo convierte audio de conversaciones en texto, lo que resulta util para documentar reuniones en organizaciones birmanas o equipos que trabajan con este idioma.
- Subtitulado de contenido audiovisual birmano: integrado en un pipeline con transcribe.cpp, permite generar subtitulos para videos en birmano o en mezcla birmano-ingles.
- Atencion al cliente en centros de contacto birmanos: transcripcion de llamadas para su analisis posterior, control de calidad o generacion de actas, aprovechando el soporte del codigo de idioma my.
- Investigacion linguistica y creacion de corpus: generacion de transcripciones a gran escala de grabaciones en birmano para estudios sociolinguisticos o para construir datasets de texto.
- Accesibilidad para personas con discapacidad auditiva: conversion de audio birmano a texto en aplicaciones de accesibilidad ejecutadas localmente con transcribe.cpp.
- Procesamiento de audio en entornos con recursos limitados: al ser un modelo de 0.6B cuantizado a Q8_0 (850 MB), puede desplegarse en maquinas sin GPU dedicada o en dispositivos de borde para transcripcion offline.
- Traduccion asistida birmano-ingles: combinado con un modelo de traduccion, la transcripcion bilingue sirve como primer paso en pipelines de traduccion de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa aproximadamente 850 MB, por lo que la inferencia requiere del orden de 1 GB de memoria, dependiendo del buffer de audio y del contexto de decodificacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no se especifican modelos concretos (A100, H100, RTX 4090) en la documentacion disponible.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo moderna (por ejemplo, GTX 1650, RTX 3060 o superiores) e incluso en CPU.
- Opciones de despliegue: transcribe.cpp es el motor previsto para este formato. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI para este modelo ASR.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raj 0.6B (este repo) | 782.452.240 | my, en | GGUF Q8_0 | Apache 2.0 | Hugging Face |
| Qwen3-ASR 0.6B | No disponible | No disponible en la informacion | Pesos originales | No disponible en la informacion | Hugging Face |
| Raj 0.6B (original) | 782.452.240 | my, en | MLX | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos ASR comparables en la documentacion proporcionada, ni de datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo solo cubre birmano e ingles; no se documenta soporte para otros idiomas.
- No se han publicado evaluaciones de sesgo, robustez ante ruido o acentos, ni tasas de error (WER) en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos ASR: pueden generar texto plausible que no corresponde al audio, especialmente en segmentos ruidosos o con habla solapada.
- La cuantizacion Q8_0 introduce una perdida de precision respecto a los pesos originales, aunque el autor indica que los pesos por lo demas no se han modificado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE, NOTICE y UPSTREAM-LICENSE.txt incluidos en el repositorio.
- El repositorio no registra descargas ni likes, lo que sugiere que no ha sido validado por la comunidad.
- No se documenta la longitud de contexto ni las limitaciones de duracion de audio que puede procesar el modelo.
- La fecha de creacion indicada (2026-12-07) resulta anomala y podria deberse a un error en los metadatos de la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chanyeinthaw/Raj-0.6B-transcribe-cpp-GGUF
- Modelo base original: https://huggingface.co/aungzaythant/Raj-0.6B
- Modelo Qwen3-ASR 0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Motor transcribe.cpp: https://github.com/anomalyco/transcribe.cpp
