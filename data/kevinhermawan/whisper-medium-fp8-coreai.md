# kevinhermawan/whisper-medium-fp8-CoreAI

## Resumen

Whisper medium para Core AI es una conversión del modelo de reconocimiento automático de voz Whisper medium de OpenAI al formato Core AI de Apple, pensada para inferencia en dispositivo (on-device). El autor de la conversión es Kevin Hermawan, mientras que el modelo original es obra de OpenAI. La relevancia de esta ficha radica en que permite ejecutar un ASR multilingüe de tamaño medio dentro del ecosistema de Apple sin depender de servicios en la nube.

El modelo resuelve el problema de transcribir audio en 99 idiomas con una ventana de 30 segundos por segmento, manteniendo el pipeline clásico de Whisper (features log-mel, encoder y decoder autorregresivo). La conversión cuantiza los pesos del encoder y el decoder a float8 (E4M3) con escalas float16 por canal, mientras que el modelo de features se mantiene en float32.

Arquitectura transformer encoder-decoder, 769 millones de parámetros en su versión original, licencia MIT y distribución en formato `.aimodel` específico de Core AI. No se trata de un modelo nuevo, sino de un artefacto de despliegue derivado de `openai/whisper-medium`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 769 M (modelo base Whisper medium) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (ventana de entrada) |
| Tipos de cuantizacion | float8 E4M3 en pesos de encoder y decoder, con escalas float16 por canal o fila de embedding; biases y layer norms en float16; modelo de features en float32 |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI): `features.aimodel`, `encoder.aimodel`, `decoder.aimodel`, más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). El modelo original se entrenó con supervisión débil a gran escala sobre 680 000 horas de audio multilingüe y multitarea, lo que le permite realizar transcripción, traducción al inglés y detección de idioma con un único modelo. La conversión a Core AI no reentrena el modelo: únicamente cambia el formato y la precisión numérica.

La conversión divide el pipeline en tres artefactos: `features.aimodel` (30 s de audio mono a 16 kHz, salida log-mel en float16, cómputo en float32), `encoder.aimodel` (log-mel a claves y valores de cross-attention por capa) y `decoder.aimodel` (tokens a logits y puntuaciones de cross-attention de las cabezas de alineación). El autor indica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con `generate` de Transformers. No se documentan innovaciones de entrenamiento adicionales ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Reconocimiento automático de voz (ASR) en 99 idiomas, incluyendo español.
- Transcripción de segmentos de audio de hasta 30 segundos por ventana.
- Detección de idioma y traducción al inglés (capacidades heredadas de Whisper medium).
- Salida de logits y puntuaciones de cross-attention de las cabezas de alineación, lo que permite marcas temporales (timestamps) a nivel de palabra.
- Ejecución on-device en el ecosistema Core AI de Apple.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de ASR.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Transcripción de reuniones en local: el modelo procesa audio en segmentos de 30 s y permite transcribir conversaciones sin enviar datos a la nube, algo crítico para entornos corporativos con requisitos de privacidad.
- Subtitulado automático de vídeo: gracias a las puntuaciones de cross-attention de las cabezas de alineación se pueden derivar marcas temporales y generar subtítulos sincronizados en 99 idiomas.
- Dictado por voz en aplicaciones iOS/macOS: al estar en formato Core AI, se integra en apps nativas de Apple para entrada de texto por voz sin latencia de red.
- Traducción de audio a inglés: Whisper medium soporta la tarea de traducción, útil para transcribir y traducir contenido en idiomas distintos del inglés en un solo paso.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones para construir índices de texto buscables, aprovechando el soporte multilingüe.
- Atención al cliente con grabaciones: transcripción de llamadas para análisis de calidad y cumplimiento normativo, ejecutándose en el propio dispositivo para minimizar la exposición de datos personales.
- Accesibilidad: generación de transcripciones en tiempo casi real para personas con discapacidad auditiva en aplicaciones locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta que los tokens greedy del modelo convertido coinciden con `generate` de Transformers sobre el archivo `jfk.flac`, lo que constituye una verificación de equivalencia funcional, no una evaluación de precisión (WER) ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con pesos float8, el encoder y el decoder de Whisper medium ocupan aproximadamente 0,8 GB en total (769 M de parámetros a 1 byte por peso), más las escalas float16 y las activaciones.
- GPU recomendadas: no disponible. El formato Core AI está orientado a hardware Apple (chips de la serie M y A con Neural Engine/GPU), no a GPU NVIDIA.
- Cabe en hardware de consumo Apple: sí, por el tamaño reducido tras la cuantización float8, aunque el autor no publica cifras de memoria pico ni latencia.
- Opciones de despliegue: exclusivamente el runtime de Core AI de Apple (artefactos `.aimodel`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-medium-fp8-CoreAI (esta ficha) | 769 M | 30 s por segmento | 99 | MIT | `.aimodel` (Core AI) |
| openai/whisper-medium | 769 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | 244 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | 1550 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |

La comparación con `whisper-small` y `whisper-large-v3` es pertinente por categoría (ASR multilingüe de OpenAI), pero no se dispone de datos de WER comparativos en la información proporcionada. La diferencia clave de esta variante es el formato Core AI y la cuantización float8, no el rendimiento bruto del modelo.

## Limitaciones y advertencias

- Es un artefacto de conversión, no un modelo nuevo: hereda todos los sesgos y limitaciones de Whisper medium, incluidos los sesgos de transcripción documentados en el modelo original.
- Riesgo de alucinación: Whisper puede generar texto plausible en silencios, ruido o segmentos de baja calidad; el modelo original es conocido por este comportamiento.
- Ventana fija de 30 segundos: audios más largos requieren segmentación y gestión manual del contexto entre segmentos.
- Compatibilidad restringida: solo funciona con el runtime Core AI de Apple; no es desplegable en infraestructura Linux/NVIDIA estándar.
- Sin benchmarks publicados: no hay datos de WER ni de latencia que permitan validar la calidad de la cuantización float8 más allá de la prueba de equivalencia de tokens greedy.
- Licencia MIT: permite uso comercial, pero el aviso de copyright de OpenAI debe conservarse según los términos de la licencia.
- El repositorio no está afiliado ni respaldado por Apple ni por OpenAI, según declara el propio autor.
- Idiomas de bajos recursos: aunque se listan 99 idiomas, el rendimiento en lenguas con poca representación en los datos de entrenamiento de Whisper es sustancialmente inferior al de inglés y lenguas mayoritarias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium-fp8-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium
- Paper de Whisper: https://arxiv.org/abs/2212.04356
