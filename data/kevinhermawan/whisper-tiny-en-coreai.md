# kevinhermawan/whisper-tiny.en-CoreAI

## Resumen

Whisper tiny.en es el modelo de reconocimiento automatico del habla (ASR) de OpenAI en su variante mas pequena, entrenado exclusivamente para ingles. Este repositorio concreto, publicado por Kevin Hermawan, no contiene los pesos originales en formato PyTorch, sino una conversion al formato CoreAI de Apple para ejecucion en dispositivo (on-device). El modelo base se describe en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022, arXiv:2212.04356).

La relevancia de esta ficha es practica: permite desplegar transcripcion de audio en ingles directamente en hardware Apple sin depender de un servicio en la nube, con un peso de repositorio de 0,1 GB. El modelo sigue la arquitectura encoder-decoder transformer caracteristica de la familia Whisper, con una ventana de audio de 30 segundos y espectrogramas log-mel de 16 kHz como entrada.

La conversion divide el modelo en tres artefactos (`features.aimodel`, `encoder.aimodel` y `decoder.aimodel`) mas ficheros de metadatos (`tokens.json` y `manifest.json`). El encoder y el decoder se almacenan en float16, mientras que el modulo de caracteristicas calcula en float32. La licencia es MIT, heredada de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) convertido a formato CoreAI |
| Parametros totales | no disponible (variante "tiny" de Whisper; el repositorio no declara el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio fija de 30 segundos a 16 kHz mono |
| Tipos de cuantizacion | float16 (encoder y decoder), float32 (calculo del modulo de caracteristicas) |
| Idiomas soportados | en (solo ingles) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | CoreAI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Whisper original: un encoder transformer que procesa espectrogramas log-mel de 30 segundos de audio mono a 16 kHz, y un decoder transformer autorregresivo que genera tokens de transcripcion. En esta conversion, el encoder produce las claves y valores de cross-attention de cada capa del decoder, y el decoder emite logits junto con las puntuaciones de cross-attention de las cabezas de alineacion. El modulo de caracteristicas convierte las muestras de audio en caracteristicas log-mel en float16 de salida, calculando internamente en float32.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El paper de referencia de OpenAI (arXiv:2212.04356) documenta el entrenamiento con supervision debil a gran escala, pero este repositorio no reproduce esos datos. La innovacion tecnica destacable de esta publicacion es la conversion a CoreAI con fidelidad verificada: segun la model card, en la grabacion de prueba `jfk.flac` de OpenAI los tokens generados con decodificacion greedy coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles sobre audio de hasta 30 segundos por ventana.
- Transcripcion con decodificacion greedy, con soporte de tokens especiales y constantes de decodificacion definidas en `manifest.json`.
- Salida de puntuaciones de cross-attention de las cabezas de alineacion, utiles para alineacion temporal palabra-audio.
- Ejecucion on-device en el ecosistema CoreAI de Apple.
- No soporta tool calling ni function calling (no disponible en la informacion).
- No soporta agentes ni razonamiento multi-paso (no disponible en la informacion).
- Capacidades multilingues limitadas al ingles.
- No dispone de modo thinking, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de notas de voz en ingles en aplicaciones iOS y macOS: el modelo se ejecuta on-device mediante CoreAI, sin enviar audio a la nube, lo que reduce latencia y preserva la privacidad del usuario.
- Subtitulado de clips cortos en ingles: con ventanas de 30 segundos y salida de alineacion por cabezas de cross-attention, permite generar subtitulos sincronizados en herramientas de edicion.
- Dictado por voz en entornos sin conectividad: al no requerir red, es adecuado para aplicaciones de campo, aviacion o zonas con cobertura limitada.
- Preprocesado de audio en pipelines de datos: transcripcion rapida de grandes volumenes de audio en ingles para indexacion o busqueda, dado el reducido tamano del modelo (0,1 GB de repositorio).
- Asistentes de accesibilidad: conversion de voz a texto en tiempo real en dispositivos Apple para personas con discapacidad auditiva o motriz.
- Prototipado de comandos de voz: integracion en aplicaciones que necesitan reconocer ordenes cortas en ingles con un coste computacional minimo.
- Verificacion de pipelines ASR: uso como referencia ligera para comparar transcripciones frente a modelos mayores en pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la coincidencia de tokens greedy con Transformers en `jfk.flac`, sin cifras de WER, MMLU ni otras metricas.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,1 GB y el encoder y decoder estan en float16, por lo que la huella en memoria es reducida.
- GPU recomendadas: no aplica en el sentido tradicional; el formato CoreAI esta orientado a hardware Apple (chips de la serie M y A con Neural Engine).
- Cabe en GPU consumer: si, por tamano; no obstante, el formato CoreAI no esta pensado para GPUs NVIDIA o AMD, sino para el ecosistema Apple.
- Opciones de despliegue: CoreAI de Apple; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-tiny.en-CoreAI | no disponible (variante tiny) | 30 s de audio | en | MIT | CoreAI |
| openai/whisper-tiny.en | no disponible (variante tiny) | 30 s de audio | en | MIT | PyTorch / safetensors |
| openai/whisper-tiny | no disponible (variante tiny) | 30 s de audio | multilingue | MIT | PyTorch / safetensors |

La comparativa se limita a variantes de la misma familia Whisper; no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el audio en otros idiomas no se transcribira correctamente.
- Ventana de audio fija de 30 segundos; audios mas largos requieren segmentacion manual.
- Riesgo de alucinacion en segmentos con silencio, ruido o habla no inglesa, comportamiento conocido en la familia Whisper.
- Sesgos derivados del dataset de entrenamiento original de OpenAI, no documentados en este repositorio.
- El formato CoreAI limita el despliegue a hardware y toolchain de Apple; no es portable a otros entornos sin reconversion.
- No se documentan cifras de WER ni evaluaciones de robustez en esta publicacion.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no esta afiliado ni respaldado por Apple ni por OpenAI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny.en-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny.en
- Paper de referencia: https://arxiv.org/abs/2212.04356
