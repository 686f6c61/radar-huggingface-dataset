# Jmica/Fish-Realtime1-Mini-Thinker-GGUF-audiocpp

## Resumen

Fish Realtime1-Mini Thinker para audio.cpp es una conversion comunitaria a GGUF del modelo `fishaudio/realtime1-mini-thinker`, un modelo de lenguaje de audio (audio-language model) desarrollado por Fish Audio. El modelo acepta entrada de voz y devuelve texto o una llamada a herramienta (tool call); la respuesta hablada se genera con un modelo TTS en streaming separado. Esta version, publicada por el usuario Jmica, empaqueta los pesos en formato GGUF para su ejecucion con la libreria audio.cpp, que requiere un build con los loaders de Fish Realtime.

La relevancia de esta conversion radica en que permite ejecutar un modelo de audio de gran tamano en entornos locales mediante cuantizacion selectiva: los expertos enrutados se cuantizan a Q4_K o Q3_K mientras el resto de componentes permanecen en Q8_0 o BF16, reduciendo el peso de 38,67 GB a 22,56 GB o 18,28 GB. El repositorio ocupa 79,5 GB en total y la licencia aplicable es la Fish Audio Community License v1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): 120 tensores de expertos enrutados, expertos compartidos, encoder de audio y embeddings |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (completo), Q8_0 con expertos enrutados en Q4_K, Q8_0 con expertos enrutados en Q3_K |
| Idiomas soportados | no disponible |
| Licencia | fish-audio-community-license-v1.1 |
| Formato de pesos | GGUF (tokenizer incluido) |

## Arquitectura y entrenamiento

La model card describe un modelo de arquitectura MoE con 120 tensores de expertos enrutados, expertos compartidos, un encoder de audio y embeddings. La conversion a GGUF divide cada proyeccion fusionada de expertos en matrices gate y up, y omite la cabeza opcional de prediccion multi-token. Las variantes reducidas cuantizan los 120 tensores de expertos enrutados directamente desde el checkpoint BF16, conservando los pesos de enrutamiento en BF16, los expertos compartidos en Q8_0, el encoder de audio y los embeddings.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo base fue entrenado por Fish Audio y esta conversion es un trabajo comunitario de cuantizacion, no un reentrenamiento.

## Capacidades

- Reconocimiento de voz (ASR): acepta audio de 16 kHz mono y devuelve texto transcrito.
- Generacion de llamadas a herramienta (tool calling) a partir de entrada de voz.
- Modo de razonamiento opcional controlable mediante la opcion `enable_thinking` (etiquetas think internas).
- Procesamiento de audio en tiempo real orientado a flujos conversacionales.
- No incluye sintesis de voz: la respuesta hablada requiere un modelo TTS en streaming separado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o agentes multi-paso: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente por voz: el modelo transcribe la intervencion del usuario y puede devolver una llamada a herramienta para consultar un CRM o un sistema de tickets, encadenando la respuesta con un modelo TTS en streaming.
- Asistentes de voz locales: integrado en audio.cpp con backend CUDA, permite construir asistentes que procesan audio de 16 kHz mono sin depender de servicios en la nube.
- Automatizacion de call centers: la capacidad de tool calling a partir de voz facilita la extraccion de intenciones y la ejecucion de acciones (transferencias, consultas de saldo) en pipelines de atencion telefonica.
- Transcripcion con razonamiento: el modo `enable_thinking` permite obtener transcripciones acompanadas de analisis o clasificacion de la conversacion.
- Sistemas de accesibilidad: conversion de voz a texto y a comandos de aplicacion para usuarios con movilidad reducida, ejecutando el modelo en hardware local.
- Prototipado de agentes de voz: al ser una conversion GGUF ejecutable con `audiocpp_cli`, sirve para validar flujos de voz-a-herramienta antes de desplegar el modelo base en produccion.
- Investigacion en modelos de audio: las tres variantes de cuantizacion permiten estudiar el impacto de la precision de los expertos enrutados en la calidad de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 38,67 GB para la variante Q8_0 completa; 22,56 GB para la variante con expertos en Q4_K; 18,28 GB para la variante con expertos en Q3_K (tamanos de archivo, la VRAM real depende del backend y del contexto).
- GPU recomendadas: A100 40/80 GB o H100 para la variante Q8_0; GPUs de 24 GB como la RTX 4090 pueden alojar las variantes Q4_K y Q3_K con margen limitado.
- No cabe en GPUs de consumo de 8-16 GB en ninguna de las variantes publicadas.
- Opciones de despliegue: audio.cpp (requiere un build con los loaders de Fish Realtime), con backend CUDA; ejemplo de invocacion: `audiocpp_cli --family fish_realtime --task asr --backend cuda --model Fish-Realtime1-Mini-Thinker-Q8_0.gguf --audio caller.wav --request-option enable_thinking=false`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fish Realtime1-Mini Thinker (GGUF, esta conversion) | no disponible (MoE, 120 tensores de expertos enrutados) | no disponible | no disponible | fish-audio-community-license-v1.1 | Hugging Face, audio.cpp |
| fishaudio/realtime1-mini-thinker (base) | no disponible | no disponible | no disponible | fish-audio-community-license-v1.1 | Hugging Face |
| Otros modelos de audio comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- La precision reducida de los expertos enrutados (Q4_K, Q3_K) puede alterar las respuestas respecto al modelo base en BF16.
- El modelo no genera voz: requiere un modelo TTS en streaming separado para respuestas habladas.
- La entrada debe ser audio de 16 kHz mono; otras frecuencias o canales requieren preprocesado.
- La licencia Fish Audio Community License v1.1 impone restricciones que deben revisarse antes de cualquier uso comercial; es obligatorio conservar el archivo NOTICE y la licencia junto con el modelo.
- Riesgo de alucinacion en transcripciones y llamadas a herramienta: no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- El repositorio tiene 0 descargas y 1 like, por lo que la validacion comunitaria es practicamente inexistente.
- La conversion omite la cabeza de prediccion multi-token, por lo que no se dispone de esa capacidad en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jmica/Fish-Realtime1-Mini-Thinker-GGUF-audiocpp
- Modelo base: https://huggingface.co/fishaudio/realtime1-mini-thinker/tree/ef956067ef3ec89fc59d9391719b5472854d8a59
- Documentacion de audio.cpp para Fish Realtime: https://github.com/0xShug0/audio.cpp/blob/main/docs/community_models/fish_realtime.md
- Licencia: archivo LICENSE en el repositorio de Hugging Face
