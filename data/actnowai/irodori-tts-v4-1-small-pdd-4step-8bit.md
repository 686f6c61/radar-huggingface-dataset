# actnowai/Irodori-TTS-v4.1-Small-PDD-4step-8bit

## Resumen

Irodori-TTS-v4.1-Small-PDD-4step-8bit es una conversion cuantizada a 8 bits en formato MLX del modelo de sintesis de voz (text-to-speech) dena-ai/Irodori-TTS-v4.1-Small-PDD-4step, publicado por el usuario actnowai. El modelo original, desarrollado por DeNA, es un sistema TTS en japones de tipo "PDD-4step" (arquitectura de difusion/flow matching con destilacion a 4 pasos), y esta version lo empaqueta para su ejecucion en Apple Silicon junto con un decodificador DACVAE destilado de 48 kHz y el encoder semantico original.

La relevancia de esta ficha radica en que permite ejecutar un TTS japones de alta calidad en hardware Apple (Mac con chip M-series) mediante MLX, reduciendo el peso del modelo a traves de cuantizacion afin de 8 bits en 312 capas lineales, manteniendo el decodificador de audio en FP32 para preservar la fidelidad de la sintesis. El repo ocupa 1,2 GB y se distribuye bajo licencia MIT, lo que facilita su integracion en aplicaciones comerciales y de investigacion.

Se trata de un modelo especializado exclusivamente en sintesis de voz en japones, no de un modelo de lenguaje general: no genera texto, codigo ni razonamiento. Su utilidad se centra en pipelines de audio, doblaje, asistentes de voz y generacion de contenido hablado en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS basado en difusion/flow matching con destilacion a 4 pasos (PDD-4step) y decodificador DACVAE semantico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | 8-bit affine, group_size=64 (312 capas lineales); decodificador DACVAE en FP32 |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo se basa en la familia Irodori-TTS de DeNA, que emplea un esquema de sintesis de voz por difusion con destilacion a 4 pasos de inferencia (PDD-4step), lo que reduce drasticamente el numero de evaluaciones del modelo por muestra frente a un sampler de difusion completo. La representacion acustica se apoya en un autoencoder variacional discreto semantico (Semantic-DACVAE) de 32 dimensiones entrenado para japones: el encoder proviene de Aratako/Semantic-DACVAE-Japanese-32dim y el decodificador es la version destilada de 48 kHz (w768-48k) de dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder.

La conversion realizada por actnowai aplica cuantizacion afin de 8 bits con group_size=64 a 312 capas lineales del modelo TTS, manteniendo el decodificador DACVAE en FP32. El objetivo es reducir el peso y la huella de memoria para ejecucion en Apple Silicon mediante MLX, orientado al proyecto AudioSmith. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card de esta conversion no los detalla.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en japones.
- Generacion de audio a 48 kHz gracias al decodificador DACVAE destilado w768-48k.
- Inferencia en 4 pasos de difusion (PDD-4step), lo que reduce la latencia frente a samplers de difusion estandar.
- Ejecucion en Apple Silicon mediante la libreria MLX.
- Cuantizacion de 8 bits que reduce el uso de memoria del modelo TTS (decodificador en FP32).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto o codigo.
- No soporta vision, audio de entrada ni modo "thinking".
- Capacidad multilingue limitada al japones.

## Casos de uso

- Doblaje y locucion automatizada en japones: el modelo convierte guiones de texto en audio de 48 kHz, adecuado para videos, audiolibros y contenido educativo en japones, ejecutandose localmente en un Mac.
- Asistentes de voz en japones: integracion en aplicaciones de escritorio o moviles que requieran respuestas habladas en japones sin depender de APIs en la nube, aprovechando la licencia MIT y la ejecucion local en Apple Silicon.
- Generacion de audiolibros y podcasts: sintesis por lotes de capitulos completos en japones, con la ventaja de que la cuantizacion 8-bit reduce el consumo de memoria y permite procesar en equipos consumer.
- Prototipado de interfaces conversacionales: desarrolladores que necesiten una voz japonesa de calidad para pruebas de UX o demos interactivas pueden desplegar el modelo en un Mac con MLX sin infraestructura GPU dedicada.
- Accesibilidad y lectura de texto: conversion de articulos, noticias o documentos en japones a audio para usuarios con discapacidad visual, ejecutandose de forma privada en el dispositivo.
- Investigacion en TTS y audio generativo: como punto de partida para experimentos de cuantizacion, destilacion o adaptacion de voces en japones, dado que el repo incluye tanto el modelo cuantizado como referencias al encoder y decodificador originales.
- Integracion en pipelines de AudioSmith: el modelo fue convertido especificamente para el proyecto AudioSmith, por lo que encaja en flujos de postproduccion de audio sobre Apple Silicon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible con precision; el repo ocupa 1,2 GB, por lo que la huella en memoria es del orden de unos pocos GB, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: chips Apple Silicon (M-series) con soporte MLX; no se especifican modelos concretos.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente para cargar el modelo y el decodificador en FP32 (no se da cifra exacta).
- Opciones de despliegue: libreria MLX (formato nativo del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles; la inferencia en 4 pasos (PDD-4step) sugiere baja latencia, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| actnowai/Irodori-TTS-v4.1-Small-PDD-4step-8bit | no disponible | no aplica (TTS) | no disponible | MIT | Hugging Face (MLX, 8-bit) |
| dena-ai/Irodori-TTS-v4.1-Small-PDD-4step | no disponible | no aplica (TTS) | no disponible | MIT | Hugging Face (modelo base) |
| Aratako/Semantic-DACVAE-Japanese-32dim | no disponible | no aplica (codec de audio) | no disponible | MIT | Hugging Face (encoder) |
| dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder | no disponible | no aplica (decodificador) | no disponible | MIT | Hugging Face (decodificador 48 kHz) |

No se dispone de datos de rendimiento ni de parametros para establecer una comparativa cuantitativa con alternativas TTS de otros autores.

## Limitaciones y advertencias

- Solo soporta japones; no hay soporte multilingue.
- Es un modelo TTS, no un modelo de lenguaje: no genera texto, codigo ni razonamiento.
- Riesgo de artefactos o alucinaciones acusticas en entradas de texto atipicas, aunque no se documenta en la informacion disponible.
- La cuantizacion a 8 bits puede introducir degradacion de calidad frente al modelo base en FP; no se aportan metricas comparativas.
- El decodificador DACVAE se mantiene en FP32, por lo que el ahorro de memoria de la cuantizacion no es total.
- Dependencia de MLX: el formato no es directamente compatible con vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue fuera de Apple Silicon.
- Licencia MIT: permite uso comercial, pero conviene revisar las licencias de los modelos base (tambien MIT segun la model card).
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Repo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de uso muy limitado, sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/actnowai/Irodori-TTS-v4.1-Small-PDD-4step-8bit
- Modelo base TTS: https://huggingface.co/dena-ai/Irodori-TTS-v4.1-Small-PDD-4step
- Decodificador destilado: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Encoder semantico: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Proyecto AudioSmith: https://github.com/hehehai/AudioSmith
