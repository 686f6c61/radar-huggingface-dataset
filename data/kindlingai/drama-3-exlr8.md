# kindlingai/drama-3-exlr8

## Resumen

Drama 3 EXLR8 es una versión cuantizada del modelo de síntesis de voz fishaudio/drama-3, publicada por kindlingai bajo el identificador `kindlingai/drama-3-exlr8`. Se trata de una conversión de pesos orientada a inferencia eficiente mediante el formato propietario EXLR8, que combina cuantización de expertos enrutados con trellis y matrices densas en K4, reduciendo el peso en disco desde un modelo base de 35.900 millones de parámetros totales (unos 3.000 millones activos por paso) hasta variantes de entre 12,7 y 20,8 GB descargables.

El modelo base, fishaudio/drama-3, es un transformer de mezcla de expertos (MoE) con torre de audio basada en codec modded_dac a 44,1 kHz y capacidad de generación de voz a partir de texto. La aportación de esta release no es arquitectónica sino de compresión: ofrece tres manifiestos de anchura (bit200, bit300 y bit400) que permiten elegir entre huella mínima y máxima fidelidad, con bit300 como opción por defecto al ser la variante más pequeña que supera los umbrales de calidad establecidos por el autor.

La relevancia actual reside en que demuestra que un modelo TTS de casi 36.000 millones de parámetros puede servirse en una única GPU con 13,31 GiB de VRAM manteniendo una tasa de error de palabra en inglés del 0,89 % y una similitud de hablante de 0,9306, prácticamente idénticas a la referencia en FP8/BF16. Está pensado para desarrolladores que necesitan desplegar TTS de alta calidad en hardware limitado sin renunciar a la paridad de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (FishOmniModel) con 40 capas, 256 expertos enrutados + 1 compartido por capa, torre de audio codec-MTP |
| Parametros totales | 35.900 millones (35,9B) |
| Parametros activos | ~3.000 millones por paso |
| Longitud de contexto | no disponible (la model card menciona CAP=4096 como capacidad de runtime, no como ventana de contexto del modelo) |
| Tipos de cuantizacion | EXLR8 pair-trellis `pmcgx` (K2/K3/K4 en expertos enrutados), `mcg` K4 trellis + int4 g32 en backbone denso, FP8_ROW en proyecciones no alineadas a 128 y vocab/LM head, BF16 en norms/convs/embeddings; codec en FP32 |
| Idiomas soportados | inglés y chino (evaluados en seedtts-en y seedtts-zh); otros idiomas no disponibles |
| Licencia | fish-audio-community-license |
| Formato de pesos | safetensors (219 archivos verificados con XXH64 y sidecars SHA-256); codec en `codec/exlr8-codec.safetensors` |

## Arquitectura y entrenamiento

El modelo base fishaudio/drama-3 es un transformer de mezcla de expertos con 40 capas, cada una con 256 expertos enrutados y 1 experto compartido, lo que da un total de 35,9B parámetros con solo ~3,0B activos por paso. La salida de audio se genera mediante una torre codec-MTP que alimenta un codec Fish Audio modded_dac a 44,1 kHz. Esta release no reentrena el modelo: aplica cuantización calibrada sobre los pesos originales (revisión fijada `78e5ab79e49aa9a25abe8799eff2c4d73a1c3216`).

La innovación técnica está en el esquema EXLR8: los expertos enrutados usan cuantización pair-trellis `pmcgx` con escalera multi-anchura (K2/K3/K4), el backbone denso usa trellis `mcg` K4 sobre 204 matrices más 4 matrices int4 g32 con sensibilidad controlada, y las proyecciones no alineadas a 128 junto con el vocab/LM head van en FP8_ROW. Los norms, convoluciones y embeddings se mantienen en BF16 verbatim. El codec se convierte a FP32 contiguo con normalización de pesos de PyTorch plegada y `quantizer.projected_codes` precalculado. Cada archivo safetensors lleva checksums XXH64 por bloque y sidecar SHA-256, con 219 archivos verificados.

## Capacidades

- Síntesis de voz a partir de texto (text-to-speech) de alta calidad con codec a 44,1 kHz.
- Clonación de voz y similitud de hablante: la evaluación usa similitud coseno contra el WAV de prompt con `microsoft/wavlm-base-plus-sv`, alcanzando 0,9306 en inglés y 0,9522 en chino.
- Generación multilingüe limitada a inglés y chino según los conjuntos de evaluación publicados.
- Control de locución mediante parámetros de muestreo (temperature 0,7, top_p 0,7, top_k 30 en la evaluación).
- Inferencia por lotes con SESS=8 y capacidad de runtime CAP=4096.
- Ejecución con grafos CUDA y paridad verificada entre CUDA graph y modo eager (15/15 PASS).
- Soporte de decodificación nativa con codec CUDA modded_dac (SNR de decodificación mínimo 60,07 dB, media 62,55 dB).
- Tool calling, agentes, visión y audio de entrada: no disponibles en la información proporcionada.

## Casos de uso

- **Atención al cliente automatizada con voz**: el modelo puede generar respuestas habladas naturales en inglés y chino con una tasa de error de palabra del 0,89 % en inglés, adecuada para interfaces telefónicas y asistentes virtuales donde la inteligibilidad es crítica.
- **Audiolibros y narración sintética**: con similitud de hablante de 0,93 y codec a 44,1 kHz, permite narrar textos largos manteniendo consistencia de timbre, y la variante bit200 reduce la huella a 9,56 GiB para servidores modestos.
- **Doblaje y localización de contenido**: la combinación de clonación de voz y soporte inglés/chino permite doblar vídeos manteniendo la identidad vocal del hablante original, con verificación de similitud mediante WavLM.
- **Sistemas de accesibilidad**: lectura de texto a voz para personas con discapacidad visual, con despliegue en una sola GPU consumer o servidor pequeño gracias a los 13,31 GiB de VRAM de la variante por defecto.
- **Generación de voces para videojuegos y contenido interactivo**: la baja latencia de carga en caliente (3,93 s con verificación activada) y el soporte de 8 sesiones concurrentes permiten generar diálogos dinámicos en tiempo de ejecución.
- **Prototipado de asistentes conversacionales**: integración en pipelines de agentes de voz donde se necesita TTS de calidad con licencia comunitaria, evaluando primero con la variante bit200 (12,7 GB de descarga) y escalando a bit400 si la calidad en chino es prioritaria.
- **Investigación en síntesis de voz**: la publicación de tres manifiestos con métricas detalladas de WER, CER, similitud y runaway facilita estudios de compromiso entre compresión y calidad en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Evaluación contra la referencia FP8/BF16 (`ref`, fishaudio/drama-3 @ 78e5ab79) con semillas idénticas, temperature 0,7, top_p 0,7, top_k 30 y max_new_tokens 1024:

| Variante | WER EN (seedtts-en) | ΔWER EN | CER ZH (seedtts-zh) | ΔCER ZH | SIM EN / ZH | ΔSIM mín | Runaway EN / ZH | Veredicto |
|---|---:|---:|---:|---:|---|---:|---|---|
| `ref` | 0,91 % | — | 6,18 % | — | 0,9332 / 0,9517 | — | 0,00 % / 0,00 % | Referencia |
| `bit400` | 0,90 % | -0,017 pp | 5,88 % | -0,306 pp | 0,9320 / 0,9518 | -0,0012 | 0,00 % / 0,00 % | PASS |
| `bit300` (por defecto) | 0,89 % | -0,025 pp | 6,30 % | +0,112 pp | 0,9306 / 0,9522 | -0,0026 | 0,00 % / 0,00 % | PASS |
| `bit200` | 0,88 % | -0,034 pp | 6,49 % | +0,306 pp | 0,9324 / 0,9511 | -0,0008 | 0,00 % / 0,20 % | Opción rápida 2-bit |

Comprobación cruzada en PyTorch con 100 ítems de seedtts-en: `ref` obtiene 0,55 % WER / 0,9252 SIM / 0,00 % runaway frente a `bit300` con 0,64 % WER / 0,9265 SIM / 0,00 % runaway (ΔWER +0,091 pp, ΔSIM +0,0013).

Paridad de motor y codec (gr8): coseno mínimo de capa del backbone 0,99998384 (bit200) / 0,99998635 (bit300) / 0,99998648 (bit400); coseno mínimo de operaciones de torre 0,99999961; paridad CUDA graph vs. eager 15/15 PASS. Codec nativo CUDA: SNR de decodificación mínimo 60,07 dB, media 62,55 dB, coincidencia exacta de codificación 1,0000, roundtrip 120,0 dB.

Rendimiento de servicio en 1× NVIDIA DGX Spark GB10 (128 GB LPDDR5X unificada, ARM64) con gr8 v1.7.0, TP=1, SESS=8: bit200 alcanza 12,59 aud-s/s@8; tiempos de carga en caliente de 3,19 s (bit200), 3,93 s (bit300) y 4,81 s (bit400).

## Requisitos de hardware

- **VRAM de inferencia (gr8, TP=1)**: 9,56 GiB (bit200), 13,31 GiB (bit300), 17,06 GiB (bit400). Añadir 1,96 GiB del denso + vocab en memoria GPU y 1,12 GiB de estado de runtime (SESS=8, CAP=4096, KV FP8 + estado GDN BF16).
- **Descarga en disco**: ~12,7 GB (bit200), ~16,8 GB (bit300), ~20,8 GB (bit400); el repositorio completo multi-anchura ocupa ~39 GiB.
- **GPU recomendadas**: NVIDIA DGX Spark GB10 (probado), A100, H100 para despliegues de mayor concurrencia; la variante bit200 cabe en GPUs consumer de 16 GB, y bit300 en GPUs de 24 GB como la RTX 4090.
- **Cabe en GPU consumer**: sí, bit200 en 16 GB y bit300 en 24 GB, siempre que el runtime EXLR8/gr8 esté disponible.
- **Opciones de despliegue**: runtime propietario `gr8` (g6tts + g6front-rs); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput**: carga en caliente de 3,19–4,81 s con verificación activada; throughput de 12,59 aud-s/s@8 en bit200 sobre DGX Spark GB10; soporte de 8 sesiones concurrentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama 3 EXLR8 (bit300) | 35,9B totales / ~3,0B activos | no disponible | WER EN 0,89 %, CER ZH 6,30 %, SIM 0,9306/0,9522 | fish-audio-community-license | Hugging Face, runtime gr8 |
| fishaudio/drama-3 (referencia) | 35,9B totales / ~3,0B activos | no disponible | WER EN 0,91 %, CER ZH 6,18 %, SIM 0,9332/0,9517 | fish-audio-community-license | Hugging Face |
| Otras variantes EXLR8 del mismo modelo (bit200, bit400) | 35,9B totales / ~3,0B activos | no disponible | WER EN 0,88–0,90 %, CER ZH 5,88–6,49 % | fish-audio-community-license | Hugging Face |

No se dispone de datos de modelos competidores de otros autores (por ejemplo, otros TTS MoE de gran tamaño) en la información proporcionada.

## Limitaciones y advertencias

- **Licencia**: fish-audio-community-license, que puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- **Idiomas**: solo se han publicado evaluaciones en inglés y chino; el rendimiento en otros idiomas no está documentado.
- **Alucinación y runaway**: aunque las tasas de runaway son 0,00 % en bit300 y bit400, la variante bit200 registra 0,20 % en chino; en producción conviene monitorizar la generación de audio anómalo.
- **Dependencia de runtime propietario**: el formato EXLR8 requiere el runtime `gr8`, lo que limita la portabilidad frente a GGUF o safetensors estándar.
- **Sesgos**: no se documentan sesgos específicos en la información disponible; al ser un modelo de voz, puede heredar sesgos de los datos de entrenamiento del modelo base.
- **Contexto**: la ventana de contexto del modelo no está publicada; CAP=4096 es una capacidad de runtime, no una especificación del modelo.
- **Variante bit200**: supera el umbral de calidad en CER chino en +0,006 pp, por lo que no cumple estrictamente los criterios de Gate Q; solo debe elegirse si se prioriza la huella mínima.
- **Integridad**: la verificación de checksums (XXH64 + SHA-256) es necesaria al desplegar, dado el gran número de archivos safetensors (219).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/drama-3-exlr8
- Modelo base: https://huggingface.co/fishaudio/drama-3
- Licencia: LICENSE (incluida en el repositorio)
- Repositorio de runtime gr8, paper, blog o demo: no disponibles en la información proporcionada.
