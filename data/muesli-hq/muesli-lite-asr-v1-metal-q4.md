# Muesli-HQ/muesli-lite-asr-v1-metal-q4

## Resumen

Muesli Lite ASR v1 Metal 4 q4 es un paquete de pesos en formato nativo Metal 4 del modelo Muesli Lite ASR v1, un sistema de reconocimiento automatico del habla (ASR) para dictado en ingles derivado de un ajuste fino de LFM3-Audio-2B. Lo desarrolla Muesli-HQ y esta orientado especificamente a la ejecucion en Apple Silicon bajo macOS 26 o superior, aprovechando la API Metal 4 para aceleracion por GPU.

El modelo original parte de una arquitectura de audio de 2B parametros (LFM3-Audio-2B) y se ha especializado en transcripcion de dictado y limpieza de texto (cleanup) en ingles. Esta variante concreta no es un modelo nuevo, sino un reempaquetado de cuantizacion: aplica un repack `q4_g64` descrito por el autor como sin perdida sobre los pesos de `Muesli-HQ/muesli-lite-asr-v1-mlx-4bit`, con un fichero `weights.bin` alineado a pagina para permitir ejecucion GPU con `mmap` de copia cero.

Su relevancia es acotada pero practica: ofrece un artefacto listo para desplegar ASR local en Macs con Apple Silicon sin depender de la nube, con un encoder de audio emparejado en Core ML (`FluidInference/lfm3-audio-2b-coreml`). La licencia es LFM Open License v1.0, y el repo ocupa 1.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LFM3-Audio-2B, ajustado para ASR; encoder de audio Core ML emparejado) |
| Parametros totales | 2B (heredados de LFM3-Audio-2B; no confirmado para el bundle) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `q4_g64` (repack descrito como sin perdida sobre MLX 4-bit) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | `weights.bin` (bundle Metal 4, alineado a pagina); encoder `AudioEncoder-fp16.mlmodelc` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base, salvo que se trata de LFM3-Audio-2B ajustado para dictado en ingles y tareas de limpieza de transcripcion. El bundle Metal incluye unicamente los pesos del decodificador/lenguaje en formato `weights.bin` cuantizado a `q4_g64`, mientras que el encoder de audio se distribuye por separado como modelo Core ML en fp16 (`AudioEncoder-fp16.mlmodelc`, variante `n96`) bajo el repositorio `FluidInference/lfm3-audio-2b-coreml`.

No se han publicado en la informacion disponible datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si hubo fases de RLHF o DPO. La innovacion tecnica destacable de este artefacto es el empaquetado: un repack `q4_g64` presentado como sin perdida respecto a los pesos MLX 4-bit, con alineacion a pagina para permitir `mmap` de copia cero y ejecucion directa en GPU mediante Metal 4 en macOS 26+.

## Capacidades

- Reconocimiento automatico del habla en ingles (transcripcion de audio a texto).
- Dictado: conversion de voz a texto pensada para entrada por voz en aplicaciones.
- Limpieza de transcripcion (cleanup): normalizacion y correccion del texto dictado.
- Ejecucion local en Apple Silicon con aceleracion Metal 4 y encoder Core ML.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision ni audio mas alla de la tarea ASR.
- Cobertura multilingue: solo ingles.

## Casos de uso

- Dictado en aplicaciones de escritorio en macOS: el bundle Metal permite transcribir voz a texto en local dentro de apps nativas de Apple Silicon, sin enviar audio a servidores externos.
- Notas de voz y reunion transcritas en el dispositivo: adecuado para flujos de productividad donde la privacidad del audio es critica y se prefiere procesamiento local.
- Accesibilidad: entrada por voz para usuarios con movilidad reducida en Macs, con latencia baja al ejecutarse en GPU integrada.
- Subtitulado y transcripcion de contenido en ingles: util para generar borradores de subtitulos o actas de grabaciones en ingles que luego se revisan manualmente.
- Limpieza de texto dictado: el ajuste especifico para cleanup permite integrar el modelo en pipelines que normalizan puntuacion y formato del texto dictado antes de almacenarlo.
- Prototipado de asistentes de voz locales: sirve como componente ASR en prototipos de asistentes que corren integramente en el Mac, combinado con otros modelos ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataforma obligatoria: macOS 26 o superior sobre Apple Silicon (requiere Metal 4).
- VRAM/memoria unificada estimada: no disponible con precision; el repo pesa 1.0 GB en cuantizacion q4, mas el encoder Core ML fp16 aparte.
- GPU recomendadas: no disponibles datos oficiales; por plataforma, chips Apple Silicon (series M) con soporte Metal 4.
- No esta pensado para GPUs de consumo NVIDIA ni para CPU x86.
- Opciones de despliegue: ejecucion nativa via Metal 4 con `mmap` del `weights.bin` y encoder Core ML; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta ingles; no hay cobertura multilingue documentada.
- Dependencia estricta de macOS 26+ y Apple Silicon con Metal 4: no es portable a otras plataformas.
- El encoder de audio se distribuye en un repositorio separado (`FluidInference/lfm3-audio-2b-coreml`); el bundle no es autosuficiente sin el.
- Licencia LFM Open License v1.0: es necesario revisar los terminos del fichero `LICENSE` antes de uso comercial, ya que no es una licencia permisiva estandar.
- No se han publicado benchmarks ni evaluaciones de calidad; el riesgo de errores de transcripcion y alucinacion en texto no esta cuantificado.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes en el momento de la consulta): artefacto sin rodaje en produccion.
- No se documentan sesgos especificos; al ser un modelo entrenado para ingles, cabe esperar peor rendimiento con acentos no nativos o audio ruidoso, aunque no hay datos que lo confirmen.

## Enlaces

- Hugging Face: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-metal-q4
- Repositorio de pesos MLX de origen: https://huggingface.co/Muesli-HQ/muesli-lite-asr-v1-mlx-4bit
- Encoder de audio Core ML: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
