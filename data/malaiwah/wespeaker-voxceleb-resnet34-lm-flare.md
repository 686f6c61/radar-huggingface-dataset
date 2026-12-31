# malaiwah/wespeaker-voxceleb-resnet34-LM-FLARE

## Resumen

WeSpeaker VoxCeleb ResNet34-LM FLARE es una conversión a "Hyperflare Runtime Cores" del modelo de embeddings de hablante `pyannote/wespeaker-voxceleb-resnet34-LM` (6,64 M de parámetros), publicado por el usuario malaiwah. El modelo original es una red ResNet34 entrenada sobre VoxCeleb que produce vectores de 256 dimensiones (d-vectors) normalizados, usados en verificación de hablante y diarización. Esta versión empaqueta el pipeline completo —extracción de filtros mel Kaldi de 80 bandas, ResNet34 con BatchNorm plegado y pooling estadístico temporal (TSTP)— en núcleos firmados y sin estado ejecutados dentro de grafos CUDA capturados sobre la arquitectura SM120 de NVIDIA (Blackwell), con cero Python en el bucle de servicio.

La relevancia de esta ficha es de infraestructura más que de investigación: no cambia el modelo base, sino que lo optimiza para despliegue en GPUs Blackwell (RTX PRO 6000 y RTX 5090) sirviendo `POST /v1/embeddings` sobre Hyperflare `v0.8.1`. Ofrece dos ramas: `gb202` (BF16, hasta 16 peticiones concurrentes, fidelidad de coseno 0.999865 frente al modelo oficial FP32) y `gb202-compact` (MXFP8 con bloques escalados, 8 concurrentes, 0.996839 de coseno medio). La licencia es CC-BY-4.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 (CNN de extracción de embeddings de hablante) con pooling estadístico temporal (TSTP) y extracción Kaldi fbank de 80 bandas mel |
| Parametros totales | 6,64 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Audio de hasta 16,0 s (256.000 muestras a 16 kHz); sin contexto textual |
| Tipos de cuantizacion | BF16 (rama `gb202`), MXFP8 blockscaled `b12x` en `seg_1` y convoluciones 3x3 de `layer3`/`layer4` + BF16 en el stem (rama `gb202-compact`) |
| Idiomas soportados | no disponible (modelo de audio independiente del idioma; la model card incluye pruebas con muestras en inglés y mandarín) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Núcleos runtime Hyperflare firmados (payloads de 17,40 MiB y 54,91 MiB); no se distribuyen pesos en safetensors ni GGUF |
| Salida | Embedding de hablante de 256 dimensiones (d-vector) |
| Entrada | PCM16 mono a 16 kHz, mapeado a IDs de token de 16 bits (`u = s & 0xFFFF`, vocabulario de 65.536) |
| Compatibilidad | SM120 (NVIDIA Blackwell): RTX PRO 6000, RTX 5090 |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo base es un ResNet34 de WeSpeaker entrenado sobre VoxCeleb para aprendizaje de embeddings de hablante (Wang et al., ICASSP 2023), envuelto en el pipeline de diarización de pyannote.audio 2.1 (Bredin, INTERSPEECH 2023). La inferencia completa comprende: extracción de filtros mel Kaldi de 80 bandas (ventana Hamming de 25 ms, desplazamiento de 10 ms, eliminación de offset DC, pre-énfasis de 0,97 y normalización por media cepstral enmascarada), el cuerpo ResNet34 y un pooling estadístico temporal sin sesgo enmascarado (TSTP) que produce un vector de 256 dimensiones.

Sobre la conversión a Hyperflare: el autor pliega las estadísticas afines de `BatchNorm2d` en los núcleos `Conv2d` precedentes en FP64, convierte los pesos del backbone a BF16 en la rama `gb202` y cuantiza a `b12x` blockscaled MXFP8 `seg_1` y las convoluciones 3x3 de `layer3`/`layer4` en la rama `gb202-compact`, compilando después binarios CUDA-graph para SM120. Ambas ramas procesan el pipeline dentro de grafos capturados, con 10 grafos (B=1,4,8,16) en `gb202` y 9 grafos (B=1,4,8) en `gb202-compact`. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de "VoxCeleb", ni si hubo ajuste con RLHF/DPO (no aplicable a este tipo de modelo).

## Capacidades

- Extracción de embeddings de hablante (d-vectors de 256 dimensiones) para verificación de hablante 1:1 y comparación por coseno.
- Diarización de hablante cuando se integra con el pipeline de segmentación de pyannote.audio.
- Agrupación (clustering) de hablantes mediante similitud de coseno; la model card reporta separación del 100 % entre 4 hablantes distintos (coseno máximo entre hablantes distintos de 0,3028 en `gb202` y 0,3096 en `gb202-compact`).
- Inferencia por HTTP vía `POST /v1/embeddings` con Hyperflare `v0.8.1`, sin Python en el bucle de servicio.
- Concurrencia por lotes capturados en CUDA graphs: hasta 16 peticiones simultáneas en `gb202` y 8 en `gb202-compact`.
- Procesamiento de audio de hasta 16,0 s de duración por turno.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo puramente de embeddings de audio.

## Casos de uso

- Verificación biométrica de hablante en control de acceso: comparar el d-vector de una locución con el vector de referencia del usuario mediante coseno, con latencia HTTP mediana de 10,48 ms (`gb202`) o 11,04 ms (`gb202-compact`) por turno.
- Diarización en pipelines de transcripción de reuniones: alimentar los embeddings a un módulo de clustering (estilo pyannote) para asignar turnos a hablantes en audios de hasta 16 s por segmento.
- Detección de hablante en call centers y grabaciones de atención al cliente: agrupar llamadas por cliente o agente usando la separación de coseno documentada (máximo entre hablantes distintos de ~0,30).
- Deduplicación de contenido de audio: indexar una base de audios con d-vectors y recuperar coincidencias de voz por vecino más cercano en coseno, útil en detección de reutilización de locuciones.
- Autenticación de locutor en sistemas de voz (voice ID) en producción con GPU Blackwell: servir el modelo como microservicio HTTP stateless con el runtime Hyperflare y concurrencia de 8-16 peticiones.
- Anonimización y control de calidad de datasets de voz: detectar si un mismo hablante aparece en distintos ficheros o si un conglomerado de audios requiere revisión por mezcla de voces.
- Evaluación comparativa de pipelines de diarización: usar la rama `gb202` como referencia casi exacta (coseno 0.999865) frente a `pyannote` FP32 para validar cambios sin coste de Python.

## Benchmarks y rendimiento

La model card proporciona medidas de paridad frente a `pyannote.audio` (FP32) y de latencia, no benchmarks estándar de verificación (EER, minDCF).

| Medida | `gb202` (BF16) | `gb202-compact` (MXFP8) |
|---|---:|---:|
| Coseno medio vs `pyannote` FP32 | 0,999865 | 0,996839 |
| Coseno mínimo vs `pyannote` FP32 | 0,999812 | 0,996628 |
| Latencia HTTP mediana por turno | 10,48 ms | 11,04 ms |
| Latencia HTTP mediana con B=4 | 21,27 ms | 23,93 ms |
| VRAM pico en servicio (SM120) | 714 MiB | 768 MiB |
| Concurrencia máxima / audio máximo | 16 / 16,0 s | 8 / 16,0 s |
| Payload del núcleo firmado | 17,40 MiB | 54,91 MiB |

Paridad por locución (coseno frente a `pyannote` FP32):

| Locución (16 kHz mono) | `gb202` | `gb202-compact` |
|---|---:|---:|
| `af_heart_1` (hablante A) | 0,999862 | 0,996844 |
| `af_heart_2` (hablante A, 1,35x) | 0,999821 | 0,996628 |
| `am_fenrir` (hablante B) | 0,999919 | 0,997274 |
| `bf_emma` (hablante C) | 0,999812 | 0,996741 |
| `mandarin_real` (hablante D) | 0,999912 | 0,996710 |

Par mismo hablante (`af_heart_1` vs `af_heart_2` a 1,35x): `pyannote` oficial 0,8894; `gb202` 0,8886; `gb202-compact` 0,8862. Par hablantes distintos (máximo coseno): `gb202` 0,3028; `gb202-compact` 0,3096.

No se han publicado resultados de benchmarks estándar (EER, minDCF, DER) en la información disponible.

## Requisitos de hardware

- VRAM pico en servicio: 714 MiB en la rama `gb202` y 768 MiB en `gb202-compact`, según la model card.
- GPU objetivo: SM120 (Blackwell). Rama `gb202` diseñada para RTX PRO 6000 (96 GB); rama `gb202-compact` para RTX 5090 (32 GB) y otros equipos SM120 de borde.
- No hay datos de compatibilidad con generaciones anteriores (Ampere, Ada) ni con GPU de consumo no Blackwell; los núcleos son binarios compilados para SM120.
- Despliegue: runtime Hyperflare (`flare run ./wespeaker-gb202 --gpus 0 --port 8013`), versión `v0.8.1` o superior; descarga con `hf download` usando `--revision gb202` o `gb202-compact`.
- No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de núcleos).
- Latencia mediana de 10,48 ms por turno en `gb202` (21,27 ms con B=4) y 11,04 ms en `gb202-compact` (23,93 ms con B=4).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `malaiwah/wespeaker-voxceleb-resnet34-LM-FLARE` | Núcleos Hyperflare SM120 (ResNet34 de hablante) | 6,64 M | 16,0 s de audio por turno | CC-BY-4.0 | Hugging Face (repo de 0,1 GB), requiere Hyperflare `v0.8.1+` y GPU SM120 |
| `pyannote/wespeaker-voxceleb-resnet34-LM` | Modelo de embeddings de hablante (original) | 6,64 M | Audio variable (convencionalmente segmentos cortos) | CC-BY-4.0 | Hugging Face, ejecutable con pyannote.audio en Python |
| WeSpeaker `wespeaker-voxceleb-resnet34-LM` | Toolkit de referencia de embeddings | 6,64 M | Audio variable | Apache-2.0 según el repo de WeSpeaker (verificar) | GitHub wenet-e2e/wespeaker |
| Otros modelos de hablante (ECAPA-TDNN, x-vector) | Embeddings de hablante | ~20 M / ~5 M | Audio variable | Apache-2.0 / investigación | Varios repositorios |

La comparativa de rendimiento entre alternativas no está disponible en la información proporcionada; la única medida objetiva es la paridad de esta conversión frente al modelo `pyannote` FP32 (coseno 0,999865 en `gb202`).

## Limitaciones y advertencias

- El modelo sirve únicamente embeddings de hablante; no genera texto, no razona, no tiene tool calling ni capacidades multimodales más allá del audio.
- Depende de un runtime y hardware específicos: Hyperflare `v0.8.1` y GPU SM120 (Blackwell). No hay pesos en safetensors ni GGUF exportados en el repo; la portabilidad a otra GPU o a Python estándar no está cubierta.
- El límite de audio por turno es de 16,0 s (256.000 muestras a 16 kHz) en las configuraciones publicadas.
- La rama `gb202-compact` introduce una degradación medible de fidelidad (coseno medio 0,996839 frente a 0,999865 de `gb202`); para aplicaciones forenses o de alta exigencia conviene la rama BF16.
- Vectores de hablante son datos biométricos; su tratamiento puede estar sujeto a regulación (RGPD) en producción, aunque la licencia del modelo sea CC-BY-4.0.
- La licencia CC-BY-4.0 exige atribución a `pyannote/wespeaker-voxceleb-resnet34-LM` y a WeSpeaker, y declarar las modificaciones realizadas (plegado de BatchNorm, conversión a BF16, cuantización MXFP8, compilación de binarios SM120).
- La model card no documenta evaluación de sesgos (por ejemplo, diferencia de rendimiento entre idiomas o acentos) más allá de pruebas puntuales en inglés y mandarín; el modelo base puede presentar sesgos de género, edad y acento propios de VoxCeleb.
- Riesgo de falsos positivos/negativos en verificación de hablante en audio con ruido, reverberación o velocidad alterada: la prueba con `af_heart_2` a 1,35x da coseno 0,8886 frente a 0,9998 en la misma locución sin alterar, lo que indica sensibilidad a cambios prosódicos.
- El repo tiene 0 descargas y 0 likes y fue creado el mismo día de esta ficha; no hay evidencia comunitaria de uso en producción.
- No se proporciona información sobre la longitud máxima de lote en cola, gestión de errores, ni rendimiento bajo carga sostenida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/malaiwah/wespeaker-voxceleb-resnet34-LM-FLARE
- Modelo base: https://huggingface.co/pyannote/wespeaker-voxceleb-resnet34-LM
- Repositorio WeSpeaker: https://github.com/wenet-e2e/wespeaker
- Runtime Hyperflare: `NVIDIA/hyperflare-inference` (versión `v0.8.1`, commit `457614a1` citado en la model card)
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Paper WeSpeaker (Wang et al., ICASSP 2023): "Wespeaker: A research and production oriented speaker embedding learning toolkit"
- Paper pyannote.audio 2.1 (Bredin, INTERSPEECH 2023): "pyannote.audio 2.1 speaker diarization pipeline: principle, benchmark, and recipe"
- Matriz de similitud de ejemplo: `examples/wespeaker_similarity_comparison.png` dentro del repositorio
