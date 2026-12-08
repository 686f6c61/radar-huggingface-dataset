# kevinhermawan/whisper-large-fp8-CoreAI

## Resumen

Whisper large for Core AI (float8) es una conversion del modelo de reconocimiento automatico del habla OpenAI Whisper large al formato Core AI de Apple, pensada para ejecucion en dispositivo (on-device). Lo desarrolla Kevin Hermawan a partir de los pesos originales de OpenAI y mantiene la licencia MIT del modelo base. El repositorio ocupa 1,5 GB y esta publicado con el pipeline `automatic-speech-recognition`.

El modelo resuelve transcripcion de audio multilingue en local, sin depender de servicios en la nube: recibe 30 segundos de audio mono a 16 kHz y devuelve tokens de texto. La conversion separa el modelo en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que se ejecutan en la cadena de inferencia de Core AI, con pesos en float8 (E4M3) y computo en float16 para encoder y decoder, y float32 para el extractor de caracteristicas log-mel.

Es relevante para quienes necesitan ASR privado y de baja latencia en hardware Apple, ya que reduce el peso del modelo frente a los pesos originales en float32 y permite integrar transcripcion en aplicaciones nativas sin enviar audio a terceros. No es un modelo nuevo entrenado desde cero: es una reimplementacion cuantizada del Whisper large original (arquitectura transformer encoder-decoder de OpenAI, publicada en 2022).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large original) |
| Parametros totales | no disponible (el modelo base Whisper large tiene aproximadamente 1.550 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por inferencia (16 kHz mono); contexto de texto no aplicable |
| Tipos de cuantizacion | float8 (E4M3) en pesos, float16 en encoder/decoder, float32 en features; una escala float16 por canal de salida o fila de embedding |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large de OpenAI: un transformer encoder-decoder entrenado con supervision debil a gran escala sobre pares audio-transcripcion, descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). El modelo original convierte audio en caracteristicas log-mel y genera texto de forma autoregresiva, con deteccion de idioma y marcas de tiempo. Esta ficha no dispone de datos sobre el numero exacto de tokens de entrenamiento ni sobre la composicion del dataset, que corresponden al modelo original de OpenAI y no se detallan en la informacion proporcionada.

La innovacion de esta version es la conversion a Core AI: el pipeline se divide en un modelo de caracteristicas que produce log-mel en float16 (computo en float32), un encoder que emite las claves y valores de cross-attention de cada capa del decoder, y un decoder que recibe tokens y devuelve logits y las puntuaciones de cross-attention de las cabezas de alineamiento. Los pesos se cuantizan a float8 (E4M3) con una escala float16 por canal de salida o fila de embedding, mientras que sesgos y layer norms permanecen en float16. Segun el autor, en la grabacion de prueba `jfk.flac` de OpenAI los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) multilingue en 99 idiomas.
- Deteccion automatica del idioma y traduccion de voz a texto en ingles (capacidades heredadas de Whisper large; no se detallan explicitamente en la model card de esta conversion).
- Generacion de marcas de tiempo mediante las cabezas de alineamiento incluidas en el decoder.
- Inferencia on-device en el ecosistema Core AI de Apple, sin conexion a servicios externos.
- Entrada de audio de 30 s mono a 16 kHz por ventana; el procesamiento de audio mas largo requiere concatenacion de ventanas por parte de la aplicacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de ASR.
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones macOS/iOS: el modelo procesa ventanas de 30 s y permite transcribir en local, manteniendo el audio en el dispositivo y evitando enviar conversaciones a la nube.
- Subtitulado de video en produccion: la salida de marcas de tiempo (cabezas de alineamiento) permite generar subtitulos sincronizados para contenido en cualquiera de los 99 idiomas soportados.
- Dictado por voz en editores de texto: la latencia on-device y el tamano reducido en float8 (repo de 1,5 GB) lo hacen adecuado para dictado interactivo en hardware Apple.
- Atencion al cliente con transcripcion de llamadas: integrado en un pipeline local, transcribe grabaciones de soporte para analisis de calidad sin exponer datos personales a terceros.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en eventos presenciales, ejecutando el modelo en un portatil Apple.
- Investigacion en lingüistica de corpus: transcripcion masiva de grabaciones en idiomas de bajos recursos (por ejemplo, `haw`, `mi`, `bo`) con un unico modelo multilingue y licencia permisiva.
- Archivado y busqueda de audio: transcripcion de bibliotecas de podcasts o entrevistas para indexar y buscar por texto, aprovechando la cobertura de 99 idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion mencionada es cualitativa: en `jfk.flac` los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 1,5 GB, lo que da una idea del peso en disco de los pesos float8, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: el modelo esta pensado para el runtime Core AI de Apple (hardware Apple Silicon); no se indican GPU de NVIDIA ni AMD.
- Cabe en consumer GPU: no aplica en el sentido habitual; esta orientado a dispositivos Apple, no a GPU discretas de consumo.
- Opciones de despliegue: runtime Core AI de Apple con los tres artefactos `.aimodel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| kevinhermawan/whisper-large-fp8-CoreAI | no disponible (base Whisper large) | 30 s | 99 | MIT | Core AI (float8) | Hugging Face |
| openai/whisper-large | no disponible (aprox. 1.550 M) | 30 s | 99 | MIT | PyTorch/safetensors | Hugging Face |
| openai/whisper-large-v3 | no disponible (aprox. 1.550 M) | 30 s | 99 | MIT | PyTorch/safetensors | Hugging Face |

La diferencia principal frente a los originales de OpenAI es el formato y la cuantizacion: esta version esta empaquetada para Core AI con pesos float8, mientras que los modelos de OpenAI se distribuyen en formato PyTorch. No se dispone de datos de rendimiento comparado (WER) en la informacion proporcionada.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible; en produccion conviene aplicar deteccion de silencios y filtros de repeticion.
- Sesgos: hereda los sesgos del dataset de supervision debil de OpenAI; el rendimiento varia notablemente entre idiomas y acentos, con peor calidad en idiomas de bajos recursos.
- Ventana fija de 30 s: audios mas largos requieren segmentacion y concatenacion externas, con riesgo de errores en las fronteras.
- Ambito limitado a ASR: no soporta tool calling, agentes ni razonamiento; no debe emplearse como modelo de proposito general.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- Dependencia del runtime Core AI de Apple: no es portable a otros entornos sin reconversion; el autor declara no estar afiliado a Apple ni a OpenAI.
- Sin datos publicados de WER ni de latencia: la validacion se limita a una grabacion de prueba, por lo que la calidad en produccion debe evaluarse con un conjunto propio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large
- Paper de Whisper: https://arxiv.org/abs/2212.04356
