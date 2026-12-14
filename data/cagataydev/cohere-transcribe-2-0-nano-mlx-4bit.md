# cagataydev/cohere-transcribe-2.0-nano-mlx-4bit

## Resumen

Cohere Transcribe 2.0 Nano en formato MLX de 4 bits es una versión cuantizada del modelo de reconocimiento automático de voz (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere Labs. Esta conversión, publicada por el usuario cagataydev, adapta los pesos al framework MLX de Apple para permitir la inferencia en hardware de la compañía (chips de la serie M y dispositivos iOS), reduciendo el tamaño del repositorio hasta aproximadamente 365 MB.

El modelo resuelve la transcripción de audio a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino) mediante la arquitectura propietaria cohere_asr_v2, integrada en la librería mlx-audio. Su relevancia radica en que acerca un sistema ASR multilingue a entornos locales y dispositivos Apple sin depender de servicios en la nube, manteniendo una precisión prácticamente identica a la del modelo original segun las mediciones del autor.

La cuantizacion a 4 bits no solo reduce el peso, sino que segun la model card mantiene e incluso mejora ligeramente la tasa de error de palabras (WER) en ingles respecto al modelo sin cuantizar (4,0 % frente a 4,1 %). El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en aplicaciones de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | cohere_asr_v2 (modelo ASR de Cohere Labs) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); existe variante de 8 bits (565 MB) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base CohereLabs/cohere-transcribe-2.0-nano, identificado en los metadatos como cohere_asr_v2, un sistema de reconocimiento automatico de voz disenado para transcripcion multilingue. Esta version concreta no aporta cambios arquitectonicos: se trata de una conversion de los pesos originales al formato MLX de Apple seguida de una cuantizacion a 4 bits, tal como indica la relacion `base_model_relation: quantized` y la propia model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base empleo tecnicas de RLHF o ajuste supervisado especifico para ASR. La model card del autor de la conversion se limita a documentar el proceso de cuantizacion y a reportar metricas de precision comparativas entre las versiones sin cuantizar, de 8 bits y de 4 bits.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 14 idiomas.
- Deteccion automatica del idioma del audio mediante el parametro `language="auto"`.
- Soporte de audio limpio y frases leidas, segun la evaluacion realizada sobre FLEURS.
- Integracion con la libreria mlx-audio (version 0.6.10 en las pruebas reportadas) para carga y generacion.
- Orientado a ejecucion local en hardware Apple, incluidos dispositivos iOS segun las etiquetas del repositorio.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: al ejecutarse sobre MLX en un Mac con chip de la serie M, permite transcribir audio sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado multilingue de contenido audiovisual: el soporte de 14 idiomas y la deteccion automatica de lengua facilitan generar subtitulos para videos en distintos idiomas desde un unico modelo.
- Aplicaciones iOS de dictado: el tamano reducido (365 MB en 4 bits) y el soporte de MLX lo hacen viable en apps moviles que necesiten transcripcion en el dispositivo.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en tiempo casi real, aprovechando la inferencia local.
- Procesamiento por lotes de archivos de audio: transcripcion de archivos preexistentes (entrevistas, podcasts, llamadas) mediante la API de mlx-audio.
- Investigacion en ASR multilingue: servir como referencia cuantizada para comparar el impacto de la cuantizacion en la calidad de transcripcion entre distintas lenguas.

## Benchmarks y rendimiento

La model card reporta unicamente la tasa de error de palabras (WER) en ingles, medida sobre los primeros 100 clips de cada conjunto de test FLEURS (frases leidas, audio limpio) con mlx-audio 0.6.10, ignorando mayusculas y puntuacion:

| Version | WER ingles |
|---|---|
| Original sin cuantizar | 4,1 % |
| 8 bits | 4,1 % |
| 4 bits (esta version) | 4,0 % |

El autor advierte que, con 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado resultados de benchmarks para el resto de idiomas ni comparaciones con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM/unificacion de memoria estimada: el repositorio ocupa 0,4 GB y la model card indica 365 MB para la version de 4 bits; se requiere memoria unificada suficiente para cargar el modelo y procesar el audio.
- GPU recomendadas: hardware Apple con soporte MLX (chips M1, M2, M3, M4 y posteriores); no esta pensado para GPU NVIDIA.
- Cabe en hardware de consumo: si, en equipos Apple Silicon y potencialmente en dispositivos iOS por su tamano reducido.
- Opciones de despliegue: libreria mlx-audio (carga mediante `mlx_audio.stt.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-nano-mlx-4bit (este) | no disponible | no disponible | 14 | Apache 2.0 | MLX safetensors 4 bits |
| cohere-transcribe-2.0-nano-mlx-8bit | no disponible | no disponible | 14 | Apache 2.0 | MLX safetensors 8 bits |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | 14 | Apache 2.0 | safetensors sin cuantizar |

No se dispone de datos de rendimiento comparativo con otros modelos ASR de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de precision se limita al ingles y a audio limpio de frases leidas (FLEURS); el rendimiento en audio ruidoso, conversacional o en otros idiomas no esta documentado.
- Con solo 100 clips por conjunto, las diferencias de WER de aproximadamente un punto pueden no ser estadisticamente significativas.
- La cuantizacion a 4 bits puede degradar la calidad en condiciones distintas a las evaluadas, aunque en la prueba reportada no se observo.
- No se documentan sesgos especificos del modelo ni del proceso de cuantizacion.
- Al ser un modelo ASR, puede producir transcripciones erroneas (sustituciones, omisiones) que en produccion conviene validar o revisar.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base original de Cohere Labs.
- Dependencia del ecosistema MLX y hardware Apple; no es portable directamente a otros frameworks sin reconversion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/cohere-transcribe-2.0-nano-mlx-4bit
- Variante de 8 bits: https://huggingface.co/cagataydev/cohere-transcribe-2.0-nano-mlx-8bit
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
