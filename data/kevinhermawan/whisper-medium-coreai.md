# kevinhermawan/whisper-medium-CoreAI

## Resumen

Whisper medium para CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper medium de OpenAI al formato CoreAI de Apple, orientado a la inferencia en el dispositivo (on-device). El modelo original se presentó en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022) y se entrena con 680 000 horas de audio débilmente supervisado, lo que le confiere una robustez notable frente a acentos, ruido de fondo y vocabulario técnico. Esta variante no reentrena ni modifica los pesos, sino que los reempaqueta en tres artefactos ejecutables (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) para su uso dentro del ecosistema CoreAI de Apple.

La relevancia de esta conversión radica en que permite ejecutar un sistema ASR multilingüe de calidad en hardware de consumo Apple sin depender de servicios en la nube, lo que reduce la latencia y los problemas de privacidad asociados al envío de audio a servidores externos. El repositorio incluye además `tokens.json` y `manifest.json`, que contienen el vocabulario y las constantes de decodificación necesarias para reconstruir el pipeline completo.

El modelo conserva la licencia MIT del original de OpenAI y mantiene la cobertura de 99 idiomas de Whisper medium. Es una opción interesante para desarrolladores que construyen aplicaciones de dictado, subtitulado o transcripción en macOS, iOS o iPadOS y necesitan una alternativa local a las API de ASR comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium) |
| Parametros totales | 769 M (modelo original Whisper medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (entrada fija) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de features |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | CoreAI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper medium, con 769 millones de parámetros en el modelo original. La entrada es audio mono a 16 kHz, del que se extraen características log-mel en ventanas de 30 segundos; el encoder procesa esas características y el decoder genera tokens de texto de forma autorregresiva, con cabezas de atención de alineación para la temporización. En esta conversión, el modelo de features calcula en float32 y produce características en float16, mientras que encoder y decoder se almacenan en float16. Según la model card, en la grabación de prueba `jfk.flac` de OpenAI los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers, lo que sugiere una conversión fiel sin pérdida de calidad apreciable.

El entrenamiento original de Whisper medium se realizó sobre 680 000 horas de audio débilmente supervisado, sin fine-tuning específico por tarea ni RLHF. Esta variante CoreAI no añade entrenamiento adicional: es una conversión de formato que preserva los pesos y las constantes de decodificación. La innovación técnica relevante aquí no está en el modelo en sí, sino en el pipeline de conversión a CoreAI, que separa el cómputo de features, la codificación y la decodificación en tres artefactos independientes y expone las claves y valores de atención cruzada por capa, lo que facilita la implementación de decodificación especulativa o de atención con caché en el runtime de Apple.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, con detección automática del idioma de entrada.
- Transcripción de audio de hasta 30 segundos por ventana, con la posibilidad de encadenar ventanas para audio más largo.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados (capacidad nativa de Whisper).
- Generación de marcas de tiempo a nivel de palabra y de segmento mediante las cabezas de alineación incluidas en `manifest.json`.
- Robustez frente a ruido de fondo, acentos y vocabulario técnico, heredada del entrenamiento a gran escala de Whisper.
- Ejecución on-device en el ecosistema CoreAI de Apple, sin llamadas a red.
- No soporta tool calling ni function calling: es un modelo puramente ASR.
- No soporta razonamiento multi-paso ni modo thinking.
- No procesa visión ni audio más allá de la ventana de 30 segundos por inferencia.

## Casos de uso

- Dictado por voz en aplicaciones macOS e iOS: el modelo transcribe en local el audio del micrófono en ventanas de 30 segundos, lo que elimina la latencia de red y mantiene el audio en el dispositivo, algo crítico para aplicaciones de notas privadas o sanitarias.
- Subtitulado automático de vídeo: se pueden encadenar ventanas de 30 segundos y usar las cabezas de alineación para generar subtítulos con marcas de tiempo, útil en editores de vídeo o plataformas de formación interna.
- Transcripción de reuniones y llamadas: la cobertura de 99 idiomas permite transcribir reuniones multilingües sin cambiar de modelo, y el procesamiento local evita exponer conversaciones confidenciales a terceros.
- Accesibilidad: conversión de voz a texto en tiempo real para personas con discapacidad auditiva en aplicaciones de escritorio o móviles, con la ventaja de funcionar sin conexión.
- Indexación y búsqueda de archivos de audio: transcripción por lotes de podcasts, entrevistas o archivos de archivo histórico para alimentar motores de búsqueda o sistemas RAG, aprovechando que el modelo corre en hardware Apple sin GPU dedicada.
- Asistentes de voz embebidos: integración en apps de productividad que necesitan comandos de voz o dictado sin depender de servicios externos, con la licencia MIT que permite uso comercial sin restricciones adicionales.
- Traducción de voz a texto en inglés: para usuarios que consumen contenido en otros idiomas y necesitan una transcripción en inglés, la tarea de traducción de Whisper está disponible de forma nativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en la grabación `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers, lo que constituye una verificación de equivalencia funcional, no una evaluación de calidad ASR (WER) sobre un conjunto de test.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,5 GB, aproximadamente el tamaño de los pesos en float16 (769 M de parámetros). En la práctica, el modelo se ejecuta en el runtime CoreAI de Apple, que gestiona la memoria de forma unificada entre CPU y GPU.
- GPU recomendadas: hardware Apple con Neural Engine o GPU integrada (chips de la serie M y superiores). No está pensado para GPU NVIDIA.
- Cabe en hardware de consumo Apple: sí, en equipos con memoria unificada de 8 GB o más, dado el tamaño del modelo.
- Opciones de despliegue: runtime CoreAI de Apple; no se distribuye en formato GGUF, safetensors ni ONNX, por lo que no es directamente compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-medium-CoreAI | 769 M | 30 s de audio | 99 | MIT | CoreAI |
| openai/whisper-medium | 769 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | 244 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | 1550 M | 30 s de audio | 99 | MIT | safetensors / PyTorch |

La comparación con `whisper-small` y `whisper-large-v3` es relevante por el compromiso entre tamaño y calidad: `medium` ofrece un punto intermedio entre ambos, y esta conversión CoreAI añade la ventaja de la ejecución on-device en Apple. Frente al `whisper-medium` original, la diferencia está en el formato y en el pipeline de inferencia, no en los pesos.

## Limitaciones y advertencias

- Alucinaciones: como todo modelo ASR generativo, Whisper puede inventar texto en segmentos con silencio, ruido extremo o música, especialmente en idiomas de bajos recursos.
- Sesgos: el entrenamiento con datos débilmente supervisados puede infrarrepresentar variedades dialectales, habla con acento fuerte o jerga muy específica.
- Ventana fija de 30 segundos: el audio más largo requiere segmentación manual y puede perder contexto entre ventanas si no se solapan.
- Dependencia del runtime CoreAI: el formato `.aimodel` no es portable a otros ecosistemas, lo que limita su uso fuera de Apple.
- Sin benchmarks publicados: no hay datos de WER en la información disponible, por lo que conviene validar el modelo en el dominio concreto antes de producción.
- Licencia MIT: permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI incluido en `LICENSE`.
- El repositorio no está afiliado ni patrocinado por Apple u OpenAI, según indica la propia model card.

## Enlaces

- [Hugging Face: kevinhermawan/whisper-medium-CoreAI](https://huggingface.co/kevinhermawan/whisper-medium-CoreAI)
- [Modelo base: openai/whisper-medium](https://huggingface.co/openai/whisper-medium)
- [Paper: Robust Speech Recognition via Large-Scale Weak Supervision (arXiv:2212.04356)](https://arxiv.org/abs/2212.04356)
