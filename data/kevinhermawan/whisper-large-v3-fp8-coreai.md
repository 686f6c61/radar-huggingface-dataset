# kevinhermawan/whisper-large-v3-fp8-CoreAI

## Resumen

Whisper large-v3 fp8 Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper large-v3 de OpenAI al formato Core AI de Apple, optimizado para inferencia en dispositivo. El autor de la conversion es Kevin Hermawan, que publica el modelo en Hugging Face bajo licencia MIT. El objetivo es claro: llevar un modelo ASR de referencia (1.550 millones de parametros, entrenado sobre 680.000 horas de audio) a un entorno de ejecucion nativo de Apple con pesos cuantizados a float8 (formato E4M3), reduciendo el tamano del repositorio a 1,5 GB y permitiendo su uso local sin depender de servicios en la nube.

El modelo resuelve el problema de la transcripcion de voz multilingue con calidad cercana al estado del arte, pero con un enfoque de privacidad y latencia propios de la inferencia on-device. La arquitectura es la original de Whisper: un transformer encoder-decoder con atencion estandar, que procesa ventanas de 30 segundos de audio a 16 kHz y genera tokens de texto autoregresivamente. La innovacion de esta version no esta en la arquitectura, sino en el pipeline de conversion: el encoder y el decoder computan en float16 con pesos float8 y una escala float16 por canal de salida o fila de embedding, mientras que el modelo de features computa en float32.

La relevancia actual radica en la combinacion de un modelo ASR consolidado con un formato de despliegue eficiente para el ecosistema Apple. Frente a la version original en Transformers, esta conversion reduce el peso de los pesos y habilita la ejecucion en dispositivos con recursos limitados, manteniendo la fidelidad de la decodificacion greedy (los tokens coinciden con `generate` de Transformers en la grabacion de prueba `jfk.flac`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | 1.550 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (entrada); contexto de texto segun decodificacion |
| Tipos de cuantizacion | float8 (E4M3) en pesos, float16 en computo del encoder/decoder, float32 en features |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`): `features.aimodel`, `encoder.aimodel`, `decoder.aimodel`; mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atencion multi-cabeza estandar, sin mecanismos de atencion lineal ni decodificacion especulativa. El modelo base fue entrenado por OpenAI sobre 680.000 horas de audio debilmente supervisado, con una combinacion de tareas (transcripcion, traduccion al ingles, deteccion de idioma y alineacion temporal). large-v3 incorpora mejoras sobre large-v2, incluyendo un conjunto de datos de entrenamiento ampliado y una tokenizacion revisada que mejora el rendimiento en idiomas con escritura no latina.

En esta conversion concreta no se ha reentrenado ni ajustado el modelo: se trata de una cuantizacion del checkpoint original. El pipeline divide el modelo en tres artefactos Core AI. El modelo de features recibe 30 segundos de audio mono a 16 kHz y produce caracteristicas log-mel en float16 (computando en float32). El encoder recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder. El decoder recibe tokens y emite logits junto con las puntuaciones de atencion cruzada de las cabezas de alineacion. Los sesgos y las layer norms permanecen en float16. La cuantizacion usa float8 (E4M3) con una escala float16 por canal de salida o por fila de embedding, lo que preserva la precision numerica en la decodificacion greedy.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 99 idiomas, incluyendo espanol, ingles, frances, aleman, chino, japones y arabe.
- Transcripcion de audio de hasta 30 segundos por ventana, con procesamiento por segmentos para audio mas largo.
- Traduccion de voz a texto en ingles (capacidad heredada del modelo base).
- Deteccion automatica del idioma de entrada.
- Alineacion temporal a nivel de palabra mediante las cabezas de alineacion (el decoder emite sus puntuaciones de atencion cruzada).
- Manejo de audio con ruido de fondo y acentos diversos, gracias al entrenamiento masivo del modelo base.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: el modelo procesa ventanas de 30 segundos y puede encadenarse para audio mas largo, manteniendo el audio en el dispositivo y evitando enviar grabaciones a servidores externos.
- Subtitulado automatico de video: combinando la transcripcion con las puntuaciones de las cabezas de alineacion se obtienen marcas temporales por palabra, utiles para generar subtitulos sincronizados en aplicaciones de edicion.
- Asistentes de voz en apps de iOS y macOS: al ejecutarse en formato Core AI, se integra en el ecosistema Apple con latencia baja y sin coste por inferencia en la nube.
- Dictado multilingue en herramientas de productividad: el soporte de 99 idiomas permite transcribir notas en espanol, catalan, euskera, gallego o cualquier otro idioma soportado sin cambiar de modelo.
- Indexacion y busqueda de archivos de audio: transcripcion por lotes de grabaciones de llamadas o podcasts para generar texto buscable, con la ventaja de que el modelo cabe en 1,5 GB y puede ejecutarse en hardware de gama media.
- Accesibilidad: conversion de voz a texto para personas con discapacidad auditiva en tiempo real, aprovechando la inferencia on-device para reducir la dependencia de conectividad.
- Traduccion de voz a texto en ingles para contenido en otros idiomas, util en flujos de documentacion o analisis de contenido internacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente indica que, en la grabacion de prueba `jfk.flac` de OpenAI, los tokens de decodificacion greedy del modelo convertido coinciden con los de `generate` de Transformers, lo que valida la fidelidad de la conversion pero no aporta metricas de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 1,5 GB, por lo que la huella de pesos en float8 ronda ese orden de magnitud, con overhead adicional de activaciones y buffers en float16.
- GPU recomendadas: al ser un formato Core AI, el destino natural es hardware Apple (chips de la serie M y A con soporte Core AI); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU consumer: si, en el ecosistema Apple; para GPU NVIDIA no se proporcionan indicaciones.
- Opciones de despliegue: Core AI de Apple (formato nativo); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper large-v3 fp8 Core AI (este) | 1.550 M | 30 s por ventana | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-large-v3 (original) | 1.550 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| Whisper large-v3-turbo | 809 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |
| Whisper medium | 769 M | 30 s por ventana | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la misma familia, ya que no se dispone de datos de rendimiento (WER) para establecer comparaciones numericas con alternativas como Conformer o modelos ASR comerciales. La diferencia clave de esta version frente al original es el formato de despliegue (Core AI con pesos float8) y el menor tamano de repositorio (1,5 GB), no la calidad de transcripcion, que se mantiene fiel a la del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de entrenamiento de Whisper, que puede rendir peor en variedades dialectales, habla con acento marcado o audio de baja calidad.
- Riesgo de alucinacion: Whisper es conocido por generar texto plausible en segmentos de silencio o ruido, especialmente en audio de baja relacion senal-ruido; conviene validar las transcripciones en produccion.
- Limitaciones de contexto: la ventana de audio es de 30 segundos; audio mas largo requiere segmentacion y puede perder coherencia entre segmentos.
- Limitaciones de idioma: aunque soporta 99 idiomas, el rendimiento varia notablemente entre ellos; los idiomas con menos datos de entrenamiento presentan mayor tasa de error.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion a OpenAI; el aviso de copyright debe conservarse.
- Caveats de produccion: el formato Core AI esta ligado al ecosistema Apple; no es portable directamente a otros runtimes. La cuantizacion float8 puede introducir degradacion en casos limite no cubiertos por la prueba de fidelidad. El repositorio no esta afiliado ni respaldado por Apple u OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
