# kevinhermawan/whisper-large-v2-fp8-CoreAI

## Resumen

Whisper large-v2 fp8 Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper large-v2 de OpenAI al formato Core AI de Apple, optimizado para inferencia en dispositivo con pesos en float8 (E4M3). Lo desarrolla Kevin Hermawan como artefacto derivado del original de OpenAI, y su proposito es permitir transcripcion de audio multilingue directamente en hardware Apple sin depender de servidores externos.

El modelo resuelve el problema de ejecutar un ASR de gran tamano (aproximadamente 1.550 millones de parametros en el original) en un entorno local con requisitos de memoria reducidos, manteniendo la fidelidad de decodificacion del modelo base. La conversion divide el pipeline en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) mas ficheros auxiliares de tokens y manifiesto de decodificacion.

Es relevante para desarrolladores que necesitan privacidad de audio, latencia baja sin red y soporte de casi un centenar de idiomas en aplicaciones nativas de Apple. La licencia es MIT, heredada de OpenAI, y el repositorio ocupa 1,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2), convertido a Core AI |
| Parametros totales | no disponible (el modelo base Whisper large-v2 ronda los 1.550 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (16 kHz mono) |
| Tipos de cuantizacion | float8 E4M3 en pesos del encoder y decoder; float16 en activaciones, biases y layer norms; float32 en el modelo de features |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper large-v2 descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El encoder procesa features log-mel extraidas de ventanas de 30 segundos de audio mono a 16 kHz, y el decoder genera tokens de transcripcion de forma autorregresiva con atencion cruzada sobre las claves y valores del encoder.

La conversion a Core AI preserva el grafo de computo original pero reorganiza la inferencia en tres modelos separados: el modelo de features calcula log-mel en float32 y emite float16; el encoder recibe esas features y expone las claves y valores de atencion cruzada de cada capa del decoder; el decoder consume tokens y devuelve logits junto con las puntuaciones de atencion de las cabezas de alineacion. Los pesos del encoder y decoder se cuantizan a float8 E4M3 con una escala float16 por canal de salida o por fila de embedding; biases y layer norms se mantienen en float16.

No se detalla en la informacion disponible el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO), mas alla de que se hereda integramente del modelo base de OpenAI. La validacion reportada por el autor indica que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados en modo greedy coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 99 idiomas, incluyendo espanol, ingles, aleman, frances, chino, japones y arabe.
- Transcripcion de audio en ventanas de 30 segundos a 16 kHz mono.
- Traduccion de voz a texto hacia ingles (capacidad heredada de Whisper large-v2).
- Deteccion de idioma y decodificacion con tokens especiales definidos en `manifest.json`.
- Extraccion de puntuaciones de atencion de las cabezas de alineacion para marcas temporales a nivel de palabra.
- Inferencia en dispositivo (on-device) sin conexion de red.
- No incluye tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.
- No soporta vision ni audio multimodal mas alla de la entrada de voz.

## Casos de uso

- Transcripcion de reuniones en local: la ventana de 30 s y la inferencia on-device permiten procesar audio de reuniones en el propio Mac o dispositivo Apple sin enviar datos a la nube, cumpliendo requisitos de privacidad.
- Subtitulado de video en tiempo casi real: usando las puntuaciones de las cabezas de alineacion se pueden generar marcas temporales por palabra para subtitulos sincronizados en editores de video nativos.
- Dictado por voz en aplicaciones macOS/iOS: integrable como componente Core AI para convertir voz en texto en editores, notas o campos de formulario sin dependencia de servicios externos.
- Atencion al cliente con transcripcion de llamadas: el soporte de 99 idiomas permite transcribir conversaciones telefonicas en multiples idiomas y derivar el texto a un pipeline de analisis posterior.
- Archivado y busqueda de audio: transcripcion por lotes de grabaciones historicas para indexar contenido y habilitar busqueda full-text sobre archivos de audio.
- Accesibilidad: generacion de transcripciones para personas con discapacidad auditiva en dispositivos Apple, con latencia baja al ejecutarse en el propio hardware.
- Analisis de contenido en investigacion: transcripcion de corpus multilingues en local para estudios linguisticos o de ciencias sociales sin exponer datos sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta una comprobacion de equivalencia cualitativa: sobre `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: no disponible de forma explicita; el repositorio ocupa 1,5 GB, lo que da una cota superior del peso en disco de los tres artefactos. La inferencia en float8 reduce la huella frente al modelo original en float16.
- Hardware objetivo: dispositivos Apple compatibles con Core AI (Mac con Apple Silicon, iPad y iPhone recientes). No se especifican modelos concretos de chip en la informacion disponible.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato Core AI esta pensado para el stack de Apple, no para CUDA.
- Despliegue: mediante el runtime de Core AI de Apple; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v2-fp8-CoreAI | no disponible (~1.550 M en el base) | 30 s | 99 | MIT | Core AI (float8) |
| openai/whisper-large-v2 | ~1.550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | ~1.550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| whisper-large-v3-turbo | ~809 M | 30 s | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la familia Whisper porque la informacion disponible no incluye otros modelos ASR comparables. La diferencia principal de esta ficha frente al original es el formato Core AI con cuantizacion float8 y la orientacion a inferencia on-device en Apple.

## Limitaciones y advertencias

- El modelo hereda los sesgos de Whisper large-v2, incluida la tendencia documentada del modelo base a alucinar texto en silencios o audio con ruido.
- La ventana de 30 s obliga a segmentar audios largos; errores de segmentacion pueden degradar la transcripcion.
- El rendimiento por idioma es desigual: los idiomas con menos datos en el entrenamiento original presentan mayor tasa de error.
- La cuantizacion float8 puede introducir divergencias numericas respecto al modelo en float16, aunque el autor reporta coincidencia en el caso de prueba `jfk.flac`.
- El formato Core AI limita el uso a hardware y runtime de Apple; no es portable a CUDA ni a otros aceleradores sin reconversion.
- Aunque la licencia es MIT, conviene revisar los terminos del modelo base de OpenAI y las marcas de Apple y OpenAI, ya que el autor declara no estar afiliado a ninguna de las dos.
- No dispone de tool calling ni de gestion de contexto conversacional; es exclusivamente un modelo ASR.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v2-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Paper: https://arxiv.org/abs/2212.04356
