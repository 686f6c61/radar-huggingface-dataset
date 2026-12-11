# BrunoHays/embeddinggemma-2-nullspace-audio

## Resumen

`BrunoHays/embeddinggemma-2-nullspace-audio` es un derivado de `google/embeddinggemma-2` desarrollado por el usuario independiente BrunoHays que extiende el espacio de embeddings del modelo base para cubrir modalidad de audio sin reentrenar los pesos originales. El modelo mantiene intactas las rutas de texto, imagen y vídeo del original y añade una cabeza congelada de 256 dimensiones que solo se activa sobre entradas de audio. La innovación consiste en proyectar características de dos capas intermedias del torre de audio Conformer sobre el espacio nulo (complemento ortogonal) de la proyección terminal del modelo, de modo que los embeddings de texto no se ven alterados.

El modelo resuelve un problema concreto: los embeddings de audio del modelo base pierden información paralingüística (género, emoción, timbre) porque las capas finales están alineadas con el espacio de texto. Recuperando esa información de capas tempranas y medias y reinyectándola en direcciones ortogonales al subespacio de texto, el autor consigue mejoras sustanciales en benchmarks de audio sin sacrificar el rendimiento en texto. Según la model card, alcanza el puesto número 1 en el leaderboard MAEB(v1, audio-only) y en el MAEB(v1) completo de 30 tareas.

El modelo se publica bajo licencia Gemma, con arquitectura derivada de un transformer multimodal (Gemma 2) más un torre de audio Conformer de 12 capas, 577 millones de parámetros totales y embeddings de 768 dimensiones. Es relevante ahora porque demuestra que es posible mejorar la representación multimodal mediante técnicas de espacio nulo y PCA congelado sin coste de entrenamiento, un enfoque barato y reproducible para la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Gemma 2) con torre de audio Conformer de 12 capas; cabeza de espacio nulo congelada de 256 dimensiones |
| Parametros totales | 577M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | Gemma |
| Formato de pesos | safetensors (`nullspace_audio_head.safetensors`, 2,37 MB); pesos base en el repositorio de `google/embeddinggemma-2` |
| Dimension del embedding | 768 (audio y texto); sin soporte de truncado Matryoshka a 512/256/128 |
| Modelo base | google/embeddinggemma-2 (revision 914f7f89142e33e77833254d9c9b90c3cef7303b) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo no entrena ningún parámetro: parte de los pesos congelados de `google/embeddinggemma-2` y añade una cabeza también congelada que solo actúa sobre audio. Para un clip de audio, el torre Conformer produce representaciones intermedias de las que se extraen dos bloques: `X₁ = [μ₂ ; σ₂]` (2048d, media y desviación típica de la capa 2, normalizadas L2) y `X₂ = μ₆` (1024d, media de la capa 6, normalizada L2). Cada bloque se proyecta mediante un estado PCA congelado (soft-whitening, ajustado sobre corpus externos) a 128 dimensiones: `z_k = normalize((X_k - m_k) @ P_k) / (s_k + ε)` con ε = 10⁻⁵. Los dos bloques se combinan en un vector unitario de 256 dimensiones: `z = normalize([√0.5 · z_1 ; √0.5 · z_2])`.

La inyección final se realiza sobre el embedding base `v_base` (768d, normalizado L2) mediante `v_final = normalize(v_base + γ · (z @ U_⊥^T))` con γ = 1,0, donde `U_⊥` es una matriz de forma [768, 256] que cumple `U_⊥^T @ U_⊥ = I` y abarca el complemento ortogonal del espacio columna de la proyección terminal `W` (768 × 512). Dado que los embeddings de texto viven en `col(W)`, son ortogonales a `U_⊥` y la inyección no altera ni los embeddings de texto ni las similitudes texto-texto.

La elección de las capas 2 y 6 se justifica por análisis capa a capa de codificadores de voz: la capa 2 captura género del hablante, timbre, tono y textura acústica (incluyendo la desviación típica para modularidad temporal de tono y formantes), mientras que la capa 6 captura emoción vocal (CREMA_D pasa del 19,7% en la salida final al 39,5% en la capa 6). Los estados PCA se ajustaron exclusivamente sobre 350 clips de cuatro corpus externos (Expresso, AudioSet, music_genres, ESC50), con clips de hasta 10 s, sin usar datos de MAEB ni MSEB (protocolo A, cero fuga de datos).

## Capacidades

- Generación de embeddings multimodales de 768 dimensiones para texto, imagen, vídeo y audio.
- Embeddings de audio enriquecidos con información paralingüística (género, emoción, timbre, tono) recuperada de capas intermedias.
- Extracción de características de audio para búsqueda, clustering y clasificación.
- Capacidades multilingües heredadas del modelo base.
- Compatible con `sentence-transformers` y con `mteb` (PR #5775) para evaluación estandarizada.
- Soporte de entradas de audio en múltiples formatos: rutas `.wav`, arrays numpy/torch 1D a 16 kHz, tuplas `(array, sr)` y diccionarios `{"array": ..., "sampling_rate": ...}`.
- No soporta truncado Matryoshka: los embeddings de audio deben usarse a 768 dimensiones completas.
- Tool calling, agentes y razonamiento multi-paso: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda y recuperación de audio por similitud: indexar clips de audio con embeddings de 768d y recuperar por consulta de texto o de audio en un motor vectorial, aprovechando que el espacio de texto permanece intacto.
- Clasificación de emociones vocales: usar los embeddings de audio para entrenar clasificadores ligeros de emoción (CREMA_D, IEMOCAP) sin necesidad de fine-tuning del modelo base.
- Clustering de hablantes y análisis de género: agrupar segmentos de voz por características paralingüísticas recuperadas de la capa 2, útil en estudios sociolingüísticos y de diversidad.
- Etiquetado y moderación de contenido audiovisual: clasificar eventos sonoros (AudioSet, ESC50) y música por género en pipelines de moderación o catalogación.
- Sistemas de recomendación musical: generar embeddings de pistas de audio y calcular similitud entre canciones para recomendación por contenido, combinando señales acústicas y metadatos de texto.
- Investigación en representaciones multimodales: servir como baseline reproducible para estudiar la separación de subespacios (texto vs. audio) y técnicas de espacio nulo en modelos fundacionales.
- Análisis de accesibilidad: detectar y clasificar sonidos ambientales en grabaciones para generar descripciones automáticas o alertas.

## Benchmarks y rendimiento

Según la model card, el modelo alcanza el puesto número 1 (Borda y Mean Task) en el leaderboard MTEB, categoría General Purpose -> Audio, tanto en `MAEB(v1, audio-only)` (19 tareas, subiendo del puesto 26 al 1 entre 70 modelos de audio) como en el `MAEB(v1)` completo de 30 tareas (subiendo del puesto 16 al 1).

| Benchmark | Modelo | Parametros | Dim | Rank (Borda) | Mean (Task) | Mean (TaskType) |
|---|---|---:|---:|---:|---:|---:|
| MAEB(v1, audio-only) (19 tareas) | BrunoHays/embeddinggemma-2-nullspace-audio | 577M | 768 | 1 | no disponible | no disponible |
| MAEB(v1) (30 tareas) | BrunoHays/embeddinggemma-2-nullspace-audio | 577M | 768 | 1 | no disponible | no disponible |

La model card solo proporciona los rankings agregados; los valores numéricos de Mean (Task) y Mean (TaskType) no están disponibles en la información proporcionada. Tampoco se publican resultados de MMLU, HumanEval o GSM8K (no aplicables a un modelo de embeddings).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 577M parámetros, en FP16 se estiman aproximadamente 1,2 GB de pesos; en FP32 unos 2,3 GB, más el overhead del torre de audio y del procesamiento de clips.
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs consumer (RTX 3060 12 GB, RTX 4090) y en GPUs de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 577M parámetros, aunque la model card no lo confirma.
- Opciones de despliegue: `sentence-transformers`, `mteb` (vía `mteb.get_model`), script standalone con `uv` (`embeddinggemma2_nullspace.py`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Notas |
|---|---:|---:|---|---|---|
| BrunoHays/embeddinggemma-2-nullspace-audio | 577M | 768 | no disponible | Gemma | Rank #1 en MAEB(v1) y MAEB(v1, audio-only) según model card |
| google/embeddinggemma-2 (base) | no disponible | 768 | no disponible | Gemma | Rank #26 en MAEB(v1, audio-only) y #16 en MAEB(v1) según la model card del derivado |
| Otros modelos de audio de MAEB | no disponible | no disponible | no disponible | no disponible | La model card menciona 70 modelos de audio evaluados, sin detallar nombres ni cifras |

La información proporcionada no incluye datos numéricos de modelos comparables individuales (parámetros, contexto, rendimiento) más allá de los rankings agregados del modelo base. No se dispone de comparativas detalladas con alternativas concretas.

## Limitaciones y advertencias

- Los embeddings de audio deben usarse a 768 dimensiones completas; el truncado Matryoshka a 512/256/128 no está soportado porque las 256 direcciones del espacio nulo se reparten por las 768 coordenadas.
- La inyección de audio puede alterar ligeramente los rankings cross-modales (audio-texto); la model card remite a la sección MSEB para más detalle.
- El rendimiento depende de la calidad del torre de audio congelado del modelo base; no se ha entrenado ni ajustado ningún parámetro.
- Los estados PCA se ajustaron sobre cuatro corpus externos (Expresso, AudioSet, music_genres, ESC50) con clips de hasta 10 s; audios más largos o dominios muy distintos pueden degradar la representación.
- Licencia Gemma: requiere aceptar los términos de Gemma en el modelo base `google/embeddinggemma-2`; existen restricciones de uso comercial según los términos de la licencia Gemma.
- Riesgo de sesgo: los corpus de ajuste PCA (voz, eventos, música, sonidos ambientales) pueden no representar equilibradamente géneros, acentos, idiomas o culturas.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en sentido generativo, pero la similitud entre embeddings puede producir recuperaciones incorrectas en dominios fuera de distribución.
- El repositorio tiene 0 descargas y 10 likes en el momento de la consulta; es un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BrunoHays/embeddinggemma-2-nullspace-audio
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Artículo del autor (método y resultados): https://bruno-hays.github.io/posts/maeb-null-space-audio/
- Script standalone: https://huggingface.co/BrunoHays/embeddinggemma-2-nullspace-audio/resolve/main/embeddinggemma2_nullspace.py
- PR de MTEB: https://github.com/embeddings-benchmark/mteb/pull/5775
- Paper de referencia (Pasad et al., 2021): https://arxiv.org/abs/2107.04734
- Paper de referencia (Bouziane, Mdhaffar & Estève, 2026): https://arxiv.org/abs/2610.21941
- Paper de referencia adicional: https://arxiv.org/abs/2509.20354
