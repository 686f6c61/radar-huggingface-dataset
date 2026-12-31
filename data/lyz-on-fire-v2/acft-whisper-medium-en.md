# lyz-on-fire-v2/acft-whisper-medium.en

## Resumen

acft-whisper-medium.en es un ajuste fino de openai/whisper-medium publicado por el usuario lyz-on-fire-v2, un modelo no oficial creado con el metodo ACFT de FUTO. El objetivo es que Whisper funcione correctamente con contextos de audio cortos, algo que whisper.cpp permite con la opcion `-ac` (`--audio-ctx`) y que acelera notablemente las grabaciones breves. El problema que resuelve es concreto: el modelo original de Whisper procesa siempre 30 segundos de audio aunque la grabacion dure cinco, y al recortar ese contexto tiende a repetir texto; este ajuste aprende a producir salidas equivalentes con el contexto completo.

La arquitectura es la de Whisper medium (transformer encoder-decoder para reconocimiento automatico del habla), con unos 769 millones de parametros y una ventana de audio fija de 30 segundos en el modelo base. Se distribuye en formato GGML/whisper.cpp con cuantizaciones q4_0 (444 MB) y q8_0 (823 MB), ademas de los pesos en 16 bits (1,53 GB). La licencia es Apache 2.0, igual que el modelo original, y el repositorio ocupa 3,3 GB.

Es relevante para desarrolladores que integran transcripcion local en aplicaciones donde la latencia importa, como dictado en Android con FUTO Keyboard o uso en CPU sin GPU, porque permite reducir el tiempo de proceso entre dos y tres veces en grabaciones cortas sin degradar la tasa de error de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper medium), ajuste fino con metodo ACFT |
| Parametros totales | No disponible en la informacion (whisper-medium ronda los 769 millones; el dato exacto no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de 30 segundos en el modelo base; con `-ac` se puede reducir el contexto de audio (unidades de 50 por segundo, margen de +32, entre 160 y 1500) |
| Tipos de cuantizacion | q4_0, q8_0 y pesos en 16 bits (ggml-model.bin) |
| Idiomas soportados | Ingles (entrenamiento) y multilingue heredado de whisper-medium; aleman verificado; resto no probado |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML/whisper.cpp (.bin); incompatible con Transformers |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-medium, un transformer encoder-decoder para transcripcion, y aplica el metodo ACFT: el modelo recibe un contexto de audio acortado y ligeramente variado y aprende, mediante error cuadratico medio, a reproducir los estados ocultos del decoder del modelo original congelado cuando este usa el contexto completo. No se busca mejorar la precision del original, solo que tolere contextos recortados.

Los datos de entrenamiento son 2.595 grabaciones de FLEURS `en_us` (split de entrenamiento) de hasta 29 segundos. Se realizaron 20.760 pasos con tamano de lote 1 (hasta 8 epocas), optimizador Adam y learning rate 1e-6. El entrenamiento se ejecuto en un AMD Ryzen 7 2700X con una Radeon RX 480 de 8 GB usando Vulkan. Respecto a la receta oficial de FUTO, hubo diferencias: el entrenamiento se interrumpio varias veces, algunas grabaciones se usaron mas que otras y el estado del optimizador se reinicio en varias ocasiones.

## Capacidades

- Reconocimiento automatico del habla con contextos de audio cortos, optimizado para la opcion `-ac` de whisper.cpp.
- Transcripcion multilingue heredada de whisper-medium (no parte de whisper-medium.en); el entrenamiento solo uso ingles.
- Funcionamiento en CPU mediante whisper.cpp, sin requerir GPU.
- Integracion con FUTO Keyboard en Android mediante importacion directa del archivo `.bin`.
- No soporta tool calling, agentes, vision ni otras modalidades: es un modelo exclusivo de ASR.
- No disponible soporte nativo en Hugging Face Transformers para estos archivos.

## Casos de uso

- Dictado por voz en Android con FUTO Keyboard: el modelo importa directamente el `.bin` y la aplicacion ajusta el contexto de audio automaticamente, reduciendo la latencia en frases cortas.
- Transcripcion de notas de voz breves en servicios locales: con `-ac` ajustado a la duracion real (por ejemplo `-ac 582` para 11 segundos) se obtiene mayor velocidad sin repeticiones de texto.
- Procesado por lotes en CPU de grabaciones de pocos segundos para sistemas de subtitulado o indexacion de audio en entornos sin GPU.
- Integracion en aplicaciones de escritorio o CLI basadas en whisper.cpp que necesiten transcripcion en ingles con baja latencia.
- Evaluacion comparativa de cuantizaciones: los archivos q4_0 y q8_0 permiten medir el compromiso entre tamano, velocidad y WER en el mismo pipeline.
- Creacion de cuantizaciones propias a partir de `ggml-model.bin` (16 bits) con las herramientas de whisper.cpp.

## Benchmarks y rendimiento

Resultados de tasa de error de palabra (WER) y repeticiones sobre 38 grabaciones en ingles y 24 en aleman del split de test de FLEURS, con whisper.cpp, decodificacion greedy, sin fallback de temperatura y con los normalizadores de texto de Whisper. "Contexto corto" significa `-ac` ajustado a la duracion de cada grabacion.

| Modelo | Contexto | Ingles (WER) | Aleman (WER) | Grabaciones con texto repetido |
|---|---|---|---|---|
| whisper-medium original, q8_0 | completo (30 s) | 8,0 % | 10,0 % | 0 de 62 |
| whisper-medium original, q8_0 | corto | 196,4 % | 97,8 % | 16 de 62 |
| Este modelo, q8_0 | corto | 8,4 % | 10,6 % | 0 de 62 |
| Este modelo, q4_0 | corto | 7,4 % | 11,5 % | 0 de 62 |

Velocidad para una grabacion de 11 segundos, incluyendo la carga del modelo, con 4 hilos de CPU, AVX2 y sin GPU:

| Archivo | Contexto completo | Contexto corto (`-ac 582`) |
|---|---|---|
| q4_0 | 7,4 s | 3,0 s |
| q8_0 | 10,3 s | 4,2 s |

El autor advierte de que la muestra es pequena y que diferencias de uno o dos puntos porcentuales pueden deberse al azar.

## Requisitos de hardware

- VRAM: no disponible (el modelo esta pensado para ejecutarse en CPU con whisper.cpp).
- GPU recomendadas: no disponibles en la informacion; el modelo se probo en CPU con AVX2 y el propio autor entrenó con una Radeon RX 480 de 8 GB, pero no hay datos de inferencia en GPU.
- Tamano aproximado en disco o memoria: 444 MB (q4_0), 823 MB (q8_0) y 1,53 GB (16 bits).
- Cabe en GPU de consumo, pero no hay mediciones publicadas al respecto.
- Opciones de despliegue: whisper.cpp (whisper-cli), aplicaciones basadas en whisper.cpp y FUTO Keyboard; no es compatible con Hugging Face Transformers.
- Latencia y throughput: en CPU con 4 hilos, AVX2 y sin GPU, 3,0 s (q4_0) o 4,2 s (q8_0) para 11 segundos de audio con contexto corto, incluyendo la carga del modelo. En telefono no se ha medido y el autor espera que medium sea lento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | WER ingles (contexto corto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| acft-whisper-medium.en | No disponible (base whisper-medium) | Reducible con `-ac` | 7,4 % (q4_0) / 8,4 % (q8_0) | Apache 2.0 | GGML/whisper.cpp |
| whisper-medium original | No disponible (base whisper-medium) | 30 s fijo; se degrada con `-ac` | 196,4 % (q8_0) en la prueba del autor | Apache 2.0 | Multiples formatos |
| Versiones ACFT oficiales de FUTO (tiny, base, small) | No disponibles | Reducible con `-ac` | No disponibles | No disponible | Repositorio de FUTO |

## Limitaciones y advertencias

- ACFT solo hace que el modelo tolere un contexto corto; no pretende mejorar la precision respecto al original.
- Como cualquier modelo Whisper, puede inventar texto, especialmente con silencio o ruido.
- Si `-ac` es demasiado bajo, se corta el audio que exceda el contexto.
- El modelo es multilingue heredado, pero el entrenamiento solo uso ingles; el aleman se verifico y el resto de idiomas no se ha probado.
- Las ganancias medidas proceden de una muestra pequena (62 grabaciones) y pueden contener variabilidad estadistica.
- Los archivos no funcionan con Hugging Face Transformers.
- El modelo no esta oficialmente respaldado por FUTO ni por OpenAI.
- En telefonos el autor recomienda tiny, base o small, y considera medium demasiado grande para la mayoria de dispositivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lyz-on-fire-v2/acft-whisper-medium.en
- Modelo base: https://huggingface.co/openai/whisper-medium
- Metodo ACFT de FUTO: https://github.com/futo-org/whisper-acft
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- FUTO Keyboard: https://keyboard.futo.org/
