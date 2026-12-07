# kevinhermawan/whisper-large-v3-fp16-CoreAI

## Resumen

Whisper large-v3 en formato Core AI (float16) es una conversion del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-large-v3` al formato nativo de Apple Core AI, pensada para inferencia en el dispositivo (on-device) en el ecosistema de Apple. El modelo original lo desarrollo OpenAI y esta publicado bajo licencia MIT; la conversion la firma Kevin Hermawan y no esta afiliada ni respaldada por Apple ni por OpenAI.

El modelo resuelve el problema de transcribir audio a texto en 99 idiomas directamente en hardware Apple, sin depender de servicios en la nube. La conversion divide el pipeline en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que reproducen la arquitectura encoder-decoder transformer de Whisper, con el encoder y el decoder en float16 y el extractor de caracteristicas log-mel calculando en float32.

Es relevante porque permite ejecutar un modelo ASR de ~1.550 millones de parametros en local con una fidelidad verificada: en la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados en modo greedy coinciden con los de `generate` de Transformers. El repositorio ocupa 3,1 GB y esta orientado a aplicaciones de transcripcion privadas, de baja latencia y sin coste por peticion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3) |
| Parametros totales | ~1.550 millones (heredados de whisper-large-v3; no confirmado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (16 kHz mono); contexto textual no aplicable |
| Tipos de cuantizacion | float16 (encoder y decoder); float32 en el calculo del extractor de caracteristicas |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`); incluye `tokens.json` y `manifest.json` |
| Tamano del repositorio | 3,1 GB |
| Modelo base | openai/whisper-large-v3 (relacion: quantized) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v3: un transformer encoder-decoder con atencion por multiples cabezas, entrenado por OpenAI con supervision debil a gran escala (paper arXiv:2212.04356, "Robust Speech Recognition via Large-Scale Weak Supervision"). El modelo original procesa audio mono a 16 kHz y produce log-mel spectrograms de 80 canales como entrada. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; el paper original describe entrenamiento supervisado sobre datos debilmente etiquetados.

La conversion a Core AI no reentrena el modelo: descompone el grafo en tres modelos. `features.aimodel` recibe 30 segundos de muestras a 16 kHz mono y emite caracteristicas log-mel en float16 (calculando en float32). `encoder.aimodel` recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder. `decoder.aimodel` recibe tokens y emite logits junto con las puntuaciones de atencion cruzada de las cabezas de alineamiento. El `manifest.json` contiene las constantes de decodificacion (tokens especiales, idiomas y cabezas de alineamiento) y `tokens.json` mapea cada ID de token a sus bytes codificados en base64. La innovacion tecnica destacable es la fidelidad de la conversion: los tokens greedy coinciden con los de Transformers en la grabacion de prueba.

## Capacidades

- Reconocimiento automatico del habla (ASR) en 99 idiomas, con transcripcion de audio mono a 16 kHz.
- Deteccion de idioma y traduccion al ingles (capacidades heredadas de Whisper large-v3; no se detallan explicitamente en la model card de esta conversion).
- Alineamiento temporal mediante las cabezas de alineamiento expuestas en el decoder (puntuaciones de atencion cruzada).
- Decodificacion greedy verificada contra Transformers en `jfk.flac`.
- Ejecucion on-device en el ecosistema Apple Core AI, sin llamadas a red.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa ventanas de 30 s de audio y puede encadenarse para transcribir conversaciones completas en hardware Apple, manteniendo el audio en el dispositivo.
- Subtitulado de video con marcas temporales: las puntuaciones de las cabezas de alineamiento permiten derivar timestamps por palabra o segmento, util para generar subtitulos en 99 idiomas.
- Dictado por voz en aplicaciones macOS/iOS: al ejecutarse on-device con Core AI, evita el coste por peticion y la latencia de red en funciones de entrada por voz.
- Traduccion de audio a texto en ingles: Whisper large-v3 soporta la tarea de traduccion, util para transcribir contenido en otros idiomas a ingles.
- Analisis de llamadas de atencion al cliente: transcripcion privada de grabaciones para su posterior analisis sin enviar datos sensibles a terceros.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en tiempo real sobre dispositivos Apple.
- Investigacion en ASR: base cuantizada a float16 para experimentar con decodificacion, alineamiento y comparativas de fidelidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es que, en `jfk.flac`, los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,1 GB; en float16 el encoder y el decoder requieren del orden de varios GB de memoria, pero no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: no disponible; el formato Core AI esta orientado a hardware Apple (chips de la serie M y A con soporte Core AI), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; el objetivo es ejecucion on-device en Apple Silicon.
- Opciones de despliegue: Core AI de Apple con los tres artefactos `.aimodel`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-fp16-CoreAI | ~1.550 M (heredado) | 99 | Core AI (float16) | MIT | Conversion on-device para Apple |
| openai/whisper-large-v3 | ~1.550 M | 99 | safetensors/PyTorch | MIT | Modelo original de referencia |
| openai/whisper-large-v3-turbo | no disponible | 99 | safetensors/PyTorch | MIT | Variante optimizada para menor latencia (no confirmada en la informacion) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo nuevo: hereda los sesgos y limitaciones de Whisper large-v3, incluida la tendencia a alucinar texto en silencios o audio ruidoso.
- La ventana de audio es de 30 s por inferencia; audios mas largos requieren segmentacion y encadenamiento manual.
- Solo procesa audio mono a 16 kHz; no se documenta soporte de audio estereo ni de otras frecuencias sin preprocesado.
- El formato Core AI limita el despliegue al ecosistema Apple; no es portable a otros runtimes sin reconversion.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado ni respaldado por Apple ni OpenAI; los nombres de producto son marcas de sus propietarios.
- No se documentan en la informacion disponible evaluaciones de sesgo, robustez ni calidad por idioma para esta conversion concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper: https://arxiv.org/abs/2212.04356
