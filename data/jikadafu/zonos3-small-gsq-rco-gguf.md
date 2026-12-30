# jikadafu/ZONOS3-Small-GSQ-RCO-GGUF

## Resumen

ZONOS3-Small-GSQ-RCO-GGUF es una conversión no oficial a formato GGUF del modelo ZONOS3-Small de Zyphra, orientada a síntesis de voz (TTS) y clonación de voz zero-shot. El modelo base es un MoE latente con 61.000 millones de parámetros totales de los que unos 3.900 millones se activan en inferencia. Este repositorio, publicado por el usuario jikadafu, aplica cuantización selectiva sobre los expertos enrutados (Routed Experts) y poda de expertos para ofrecer variantes que caben desde 16 GB hasta 48 GB de VRAM, además de una versión Q8_0 sin pérdida.

La relevancia del proyecto radica en que el modelo original en BF16 ocupa unos 113,852 GiB, lo que lo hace inviable en GPUs de consumo. Las versiones publicadas permiten ejecutar síntesis de voz y clonación de voz en GPUs de 16 a 48 GB mediante audio.cpp, manteniendo las matrices densas no-expert en BF16 o F32 y reajustando las proyecciones latentes mediante regresión ridge. El proyecto declara que no hay afiliación ni respaldo oficial de Zyphra, y que el alcance se limita a TTS y clonación de voz: la generación libre de música y efectos de sonido del modelo original queda fuera de la calibración y no se soporta en audio.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE latente (48 capas: primera capa densa y 47 capas MoE con top-8 de 256 expertos) |
| Parametros totales | 33.212.307.004 según metadatos del Hub; la model card indica 61.000 millones en el modelo original |
| Parametros activos | Aproximadamente 3.900 millones en inferencia |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0-GSQ, NVFP4, Q8_0, IQ3_XXS, Q3_K, Q2_K, IQ2_XXS (combinaciones por versión) |
| Idiomas soportados | Japonés y inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (múltiples ficheros: backbone, refcomp.gguf, wave-encoder.gguf, zac.gguf o zac-keep2.gguf) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 48 capas donde la primera es densa y las 47 restantes seleccionan 8 expertos de 256 mediante enrutamiento top-8. El modelo original pesa 113,852 GiB en BF16/F32 (122,25 GB) repartidos entre `lm_dense.safetensors` y `lm_experts_bf16.safetensors`. Esta distribución no oficial conserva en BF16 las matrices principales (`audio_embd`, `text_embd`, `attn_in`, `attn_output`, `gdn_in`, `blk.0.ffn_*`, `ffn_latent_down`, `ffn_latent_up`, `output.weight`) y en F32 las normalizaciones, sesgos, convoluciones, queries y el router, que se separa de la matriz combinada del original.

Las variantes se obtienen mediante cuantización selectiva de los 12.032 expertos (47 capas × up, gate y down = 141 tensores) y poda de expertos en las versiones más pequeñas. El proceso de recuperación de precisión consiste en seleccionar los expertos a conservar combinando pesos del router y contribución a la salida, suavizar diferencias extremas de peso Fisher, y ajustar capacidad y error por capa mediante programación dinámica. Posteriormente se aplica una regresión ridge en valores continuos sobre la salida comprimida que se pasa a la capa siguiente, y en las capas donde mejora la validación se guarda `ffn_latent_up` directamente en BF16. El router no se reentrena. La calibración emplea 16 hablantes sintéticos, 64 secuencias y 14.656 filas de tokens (40 de clonación, 12 de TTS, 12 de ASR), con un conjunto de validación independiente de 8 hablantes, 24 secuencias y 5.311 filas, sin solapamiento de hablantes, prompts ni semillas. Los datos de calibración se autogeneran a partir de modelos Apache-2.0 y de texto sintético en japonés e inglés.

En las variantes Q8_0 y 48 GB se mantiene el ancho de entrada de 640 sin aumento por padding, y Q8_0 no aplica reajuste de proyecciones latentes (0/47 capas). Las variantes de 32 GB, 24 GB y 16 GB requieren el parche `zonos3-small-audiocpp.patch` para audio.cpp. En la versión de 16 GB se omite `output_text.weight`, por lo que solo funciona en TTS y clonación de voz y no admite tareas de ASR.

## Capacidades

- Síntesis de voz (TTS) en japonés e inglés con control de estilo mediante etiquetas en el texto y el campo `instructions`.
- Clonación de voz zero-shot a partir de audio de referencia procesado con `wave-encoder.gguf` y `refcomp.gguf`.
- Soporte de etiquetas de habla no verbales (risas y similares) en la versión de 24 GB y superiores.
- Modo de susurro y variaciones de estilo en las demostraciones publicadas.
- Reconocimiento de voz (ASR) en las variantes de 24 GB o superiores que conservan `output_text.weight`; no disponible en la versión de 16 GB.
- Funcionamiento en GPU única mediante audio.cpp, con opciones de offload de expertos a CPU por capas (`--moe-cpu-expert-layers`).
- Modo streaming para limitar el pico de VRAM durante la generación.
- No soporta generación libre de música o efectos de sonido (tarea `generate` del modelo original), fuera del alcance de esta calibración y no implementada en audio.cpp.

## Casos de uso

- Síntesis de voz en japonés para locución de contenido: el modelo mantiene el texto en japonés con marcas de pronunciación en kana para homófonos y palabras de lectura dependiente del contexto ("四月一日", "不忍池", "明日の朝", "上手に"), lo que resulta adecuado para guiones con topónimos y expresiones ambiguas.
- Clonación de voz en producción para doblaje o audiolibros: a partir de muestras de referencia se genera voz con el timbre del hablante objetivo; las versiones de 24 GB y 48 GB conservan entre el 90,4 % y el 97 % de los pesos del router en valuación de hablante desconocido, frente al 88,55 % de la versión de 16 GB.
- Asistentes conversacionales con voz personalizada en japonés e inglés: el modelo admite instrucciones de estilo tanto en las etiquetas del texto como en el campo `instructions`, lo que permite ajustar tono y velocidad en cada intercambio.
- Generación de audiolibros multitono en GPUs de 24 GB: la versión `24g-prune` (21,092 GiB de backbone) preserva pronunciación y timbre con un VAL_KL de 0,034677, adecuado para producción con requisitos de fidelidad.
- Despliegue en GPU de 16 GB para prototipado y síntesis de demostración: la versión `16g-prune` (13,701 GiB) cabe en una tarjeta de 16 GB con el decodificador ligero `zac-keep2.gguf`; la card advierte que se pierden lecturas de topónimos y se degrada el timbre (VAL_KL 0,139422, cuatro veces superior al de 24 GB).
- Investigación de enrutamiento MoE en audio: el repositorio incluye `routing_map/` con 19 ficheros y el mapa `routed-expert-map/v1` sobre 19.967 posiciones medidas, útil para analizar la especialización de expertos por dominio y la ortogonalidad entre rutas de referencia de hablante y entrada discreta.
- Trabajo con hardware mixto GPU-CPU: en tarjetas de 16 GB con 32 GB o más de RAM del sistema, se puede cargar el backbone de 24 GB y delegar 16 capas de expertos a CPU con `--moe-cpu-expert-layers 16`, priorizando la calidad sobre la velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta métricas internas de fidelidad de reconstrucción y de retención del router:

| Metrica | Q8_0 | 24 GB (prune) | 16 GB (prune) |
|---|---|---|---|
| VAL_KL | no disponible | 0,034677 | 0,139422 |
| ECAPA medio en japonés frente al original | 0,9241 | no disponible | 0,8776 |
| Retención media de pesos del router (hablante desconocido) | no disponible | 97,00 % | 88,55 % |
| Retención del router en posición de etiqueta | no disponible | 90,5 % | 74,2 % |
| Retención del router en posición de instrucciones | no disponible | 90,4 % | 74,2 % |
| Expertos conservados sobre 12.032 | 12.032 | 8.192 | 5.628 |

Las mediciones de VRAM se realizaron en una RTX PRO 6000 (96 GB) con wave_encoder y refcomp en CPU y midiendo el incremento desde antes del arranque. La card advierte explícitamente que los valores de "síntesis" no representan el pico durante la generación, y que las tarjetas del tamaño objetivo no fueron validadas.

## Requisitos de hardware

- VRAM estimada por versión (valores de fichero y prep, según la tabla de la card; 1 GiB = 2³⁰ bytes):
  - Q8_0: backbone 62,277 GiB, preparación 64,79 GiB, tras síntesis 65,43 GiB.
  - 48 GB: backbone 43,331 GiB, preparación 45,84 / 44,22 GiB (decodificador estándar / ligero), tras síntesis 46,47 / 44,63 GiB.
  - 32 GB: backbone 28,891 GiB, preparación 29,77 GiB, tras síntesis 30,20 GiB; requiere parche.
  - 24 GB (recomendada): backbone 21,092 GiB, preparación 21,98 GiB, tras síntesis 22,39 GiB; requiere parche.
  - 16 GB (con restricciones): backbone 13,701 GiB, preparación 14,58 GiB, tras síntesis 15,00 GiB, y 15,47 GiB de preparación si la referencia usa CUDA; requiere parche.
- GPU recomendadas: RTX PRO 6000 (96 GB) es la tarjeta en la que se midieron las cifras; cualquier GPU con 24 GB o más puede alojar la versión recomendada, y la de 16 GB está pensada para tarjetas de 16 GB.
- En tarjetas de consumo de 16 GB, la card señala que el margen es escaso, especialmente en Windows con WDDM; recomienda `--mode streaming`, limitar `max_tokens` o usar `--moe-cpu-expert-layers 4`.
- Opciones de despliegue: audio.cpp del repositorio 0xShug0/audio.cpp, con el commit `37e97235e48f538bc4f19aeefdc39195dd4e8a7c` validado, y el commit `b9cd5577d44068dba330c61a09f83f6626ba8d07` para las mediciones de generación libre y VRAM. La versión de 16 GB no admite ASR.
- Se requieren cuatro ficheros de peso en la misma carpeta: un backbone, un decodificador (`zac.gguf` estándar o `zac-keep2.gguf` ligero), `refcomp.gguf` y `wave-encoder.gguf`; el backbone por sí solo no funciona.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros activos | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ZONOS3-Small-GSQ-RCO (este repo) | ~3,9 B | no disponible | ja, en | Apache-2.0 | GGUF (audio.cpp) |
| Zyphra/ZONOS3-Small (original BF16, 113,852 GiB) | ~3,9 B | no disponible | ja, en | Apache-2.0 | safetensors |
| gguf/backbone-q8_0.gguf (incluido en el original, 60,684 GiB) | ~3,9 B | no disponible | ja, en | Apache-2.0 | GGUF |

No hay disponibles modelos comparables de TTS zero-shot en japonés e inglés con arquitectura MoE latente de este tamaño en la información proporcionada; la comparativa se limita a las distribuciones dentro del mismo modelo base.

## Limitaciones y advertencias

- Conversión no oficial: no existe afiliación, patrocinio ni aprobación de Zyphra; la distribución no actualiza si el modelo base cambia.
- La versión de 16 GB fue recortada en un 53,2 % de expertos (5.628 de 12.032 en 2-3 bits) y provoca errores de pronunciación frecuentes (por ejemplo en "四月一日" y "不忍池"); la card recomienda especificar en kana las lecturas dependientes del contexto.
- La fidelidad de timbre e inflexión en la versión de 16 GB es más baja: VAL_KL de 0,139422 frente a 0,034677 de la de 24 GB, y ECAPA medio de 0,8776 frente a 0,9241 de Q8_0.
- Con etiquetas de habla no verbal en la versión de 16 GB, las risas y sonidos similares pueden omitirse o leerse como vocales; la retención del router cae al 74,2 % en posición de etiqueta.
- La versión de 16 GB no admite ASR porque omite `output_text.weight`; el registro externo (`--task asr`) solo es viable en versiones de 24 GB o más.
- Las versiones de 32 GB, 24 GB y 16 GB necesitan el parche `zonos3-small-audiocpp.patch`; sin él no compilan ni funcionan correctamente.
- Los valores de VRAM publicados corresponden a ficheros y preparación, no al pico durante la generación, y no se validaron en las tarjetas del tamaño objetivo (16, 24, 32 o 48 GB).
- El rendimiento con offload de expertos a CPU no está validado en hardware real.
- La generación libre de música y efectos de sonido del modelo original (`task="generate"`) no está cubierta: no se calibró y audio.cpp no la implementa.
- Limites de idioma: solo japonés e inglés; el resto de idiomas no están soportados por la calibración.
- Sesgos: no se han publicado análisis de sesgo en la información disponible.
- Riesgo de alucinación en TTS: en la síntesis se traduce en pronunciaciones incorrectas o lectura inesperada de etiquetas, no en contenido inventado, pero el riesgo existe con texto fuera de la distribución de calibración.
- La licencia Apache-2.0 permite uso comercial presumiblemente del modelo base, pero la falta de relación oficial con Zyphra y la ausencia de garantía de reproducibilidad del proceso de recorte son advertencias relevantes para producción.

## Enlaces

- Hugging Face: https://huggingface.co/jikadafu/ZONOS3-Small-GSQ-RCO-GGUF
- Modelo base Zyphra/ZONOS3-Small: https://huggingface.co/Zyphra/ZONOS3-Small/tree/39209811e793187767dc8cd633aee2314c5b44ae
- Motor audio.cpp (commit validado): https://github.com/0xShug0/audio.cpp/tree/37e97235e48f538bc4f19aeefdc39195dd4e8a7c
- Mapa de enrutamiento (routing_map/README.md): https://huggingface.co/jikadafu/ZONOS3-Small-GSQ-RCO-GGUF/tree/main/routing_map
- Ejemplos de audio de clonación: https://huggingface.co/jikadafu/ZONOS3-Small-GSQ-RCO-GGUF/tree/main/examples
