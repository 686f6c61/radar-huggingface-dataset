# cella110n/SushiUI-Harmony

## Resumen

SushiUI-Harmony es una familia de modelos de reconocimiento de acordes, notas de bajo y extensiones armónicas en música, publicada por el usuario cella110n dentro del proyecto SushiUI. El repositorio agrupa diez variantes numeradas (v1 a v8-xl) que cubren desde ensembles ligeros ejecutables en CPU hasta una arquitectura v8 completamente autocontenida basada en un codificador de audio musical Band-Split Dual-Path TF-RoFormer y una cabeza Gated Conformer de 28 bandas equiparable en tono.

La relevancia principal de la versión v8 es que elimina por completo las dependencias externas de separación de fuentes (stem separation): el propio codificador realiza el desentrelazado espectral de cuatro stems, de modo que cada archivo `.safetensors` funciona de forma aislada. El modelo más grande, v8-xl, tiene 162,7 millones de parámetros en fp16 (~310 MiB) y procesa una canción de 3,5 minutos en 0,82 s sobre una RTX 6000 Ada, lo que equivale a unas 257 veces el tiempo real.

La familia se distribuye bajo licencia Apache 2.0, un detalle poco común en modelos de MIR (music information retrieval), y ofrece varias opciones intermedias (v6.2 con un ensemble heterogéneo de 4 modelos de 41,6M parámetros, v5, v4.2, v4.1-motion, v3, v2 y v1) para distintos compromisos de precisión y coste computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Band-Split Dual-Path TF-RoFormer (encoder) + cabeza Gated Harmonic Conformer de 28 bandas (v8); en v6.2, ensemble de 4 modelos: HarmonicConformerV6, AxialHarmonicConformerV6 y Conformer profundo de 8 capas |
| Parametros totales | v8-base: 65,0M; v8-large: 105,9M; v8-xl: 162,7M; v8-ensemble: 333,7M; v6.2: 41,6M (4-model ensemble); resto: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | v6.2: 40 s en los Conformers HarmonicConformerV6/AxialHarmonicConformerV6 y 60 s en el Conformer profundo; v8: no disponible |
| Tipos de cuantizacion | fp16 (formatos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La familia v8 está formada por un codificador Band-Split Dual-Path TF-RoFormer Musical Audio Encoder entrenado desde cero sobre 165,2 horas de música no perteneciente al conjunto de test, con desentrelazado espectral de cuatro stems, 35 % de MAE y flujo de onsets como objetivos. Este codificador se acopla a una cabeza Gated Harmonic Conformer de 28 bandas de 10,5-10,7M parámetros con equivariancia en tono. Los pesos del codificador pueden cargarse de forma independiente a través de `backend/utils/audio_encoder.py` de SushiUI como encoder fundacional de audio musical (salida `latent`, `stems_vq`, `onset`, `embedding`).

La versión v6.2 combina un front-end estéreo casi sin pérdidas a 22,05 kHz con 20 Hz de tasa de frames y 288 bins de tono fino (C1-B8 en 3 bins por semitono), alimentando un ensemble heterogéneo de 4 modelos: dos HarmonicConformerV6 (CNN 2D con dilatación harmónica de octava/quinta, mezcla cíclica de 12 bandas equivariante en tono y Conformer RoPE a 10 Hz con 40 s de contexto), un AxialHarmonicConformerV6 con self-attention RoPE en el eje de tono sobre los 96 semitonos y supervisión auxiliar de centro tonal en 24 tonalidades, y un Conformer profundo de 8 capas con kernel 21 y 60 s de contexto. La decodificación usa Viterbi conjunto sobre 204 estados de acorde y 12 clases de bajo con modos de tensión Standard/Precision/Strict.

## Capacidades

- Estimación de acordes, notas de bajo y extensiones armónicas en audio musical estéreo.
- Decodificación Viterbi conjunta de acorde y bajo con 204 estados de acorde y 12 clases de bajo.
- Seguimiento de cambios armónicos rápidos (variante v4.1-motion) y contexto melódico con estimaciones de quinta abierta.
- Detección de pilas de cuartas (v2) y clasificador de candidatos quartales (v6.2).
- Modos de tensión de acorde (Standard, Precision, Strict) con sensibilidad graduada a extensiones.
- Supervisión de centro tonal en 24 tonalidades (v6.2, capa auxiliar).
- Encoder desacoplado de latentes, stems VQ, onsets y embeddings reutilizable como modelo fundacional de audio.
- Ejecución con fallback automático de CUDA a CPU.
- No dispone de generación de texto, capacidades multimodales de lenguage natural ni multilingualidad textual.

## Casos de uso

- Análisis armónico offline de colecciones musicales: procesar bibliotecas completas de canciones en GPU para extraer progresiones de acordes y notas de bajo con la variante v8-ensemble (333,7M parámetros, 62,86 % body en BeatSync) y almacenar los resultados en una base de datos musical.
- Gestión de repertorio en servicios de streaming o karaoke: clasificar las piezas por tonalidad y progresión de acordes para recomendar canciones compatibles con la tesitura de cantantes o instrumentos.
- Transcripción armónica para músicos: obtener las etiquetas de acorde y bajo con marcas temporales sobre una grabación para generar partituras de acompañamiento aproximadas.
- Evaluación comparativa de arreglos o covers: comparar dos renders de la misma pieza para detectar cambios de progresión, tensiones o sustituciones de acorde.
- Herramientas de composición asistida: consultar el modelo v8-xl (62,78 % body en BeatSync) para extraer la armonía de una referencia y reutilizarla como base para generar variaciones.
- Investigación en MIR y replicación: usar el encoder Band-Split TF-RoFormer como base para tarefas de extracción de stems, detección de onsets o clasificación tonal, con la ventaja de que funciona sin separador externo.
- Integración en servidores SushiUI: elegir la variante según hardware (v6.2 en CPU con 79,6 MiB, v8-xl en CUDA) y descargar los archivos bajo verificación SHA-256.

## Benchmarks y rendimiento

Resultados en el conjunto de test BeatSync held-out (122 grabaciones, Viterbi) y Raw (140 grabaciones):

| Modelo | 140 Raw Body | 140 Raw Joint | 140 Raw Slash | 122 Body | 122 Joint | 122 Inv | 122 Extra Slash | 122 Tension |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v5 | 51,80 % | 55,12 % | 30,99 % | 55,84 % | 56,18 % | 33,49 % | 6,89 % | 6,48 % |
| v6.2 (4-model) | 61,18 % | 61,67 % | 37,54 % | 62,41 % | 62,41 % | 36,28 % | 4,62 % | 22,70 % |
| v8-base | 61,17 % | 61,79 % | 38,03 % | 62,57 % | 62,50 % | 37,09 % | 4,44 % | 24,38 % |
| v8-large | 61,05 % | 61,53 % | 38,27 % | 62,55 % | 62,60 % | 37,52 % | 4,48 % | 23,86 % |
| v8-xl | 61,29 % | 61,90 % | 37,84 % | 62,78 % | 62,66 % | 37,01 % | 4,46 % | 23,92 % |
| v8-ensemble | 61,45 % | 62,03 % | 38,39 % | 62,86 % | 62,95 % | 37,54 % | 4,37 % | 24,48 % |

Métricas de velocidad publicadas para v8:

| Variante | Parámetros | Tiempo de inferencia (canción 3,5 min, RTX 6000 Ada) | Factor tiempo real |
|---|---:|---:|---:|
| v8-base | 65,0M | 0,39 s | 540× |
| v8-large | 105,9M | 0,59 s | 358× |
| v8-xl | 162,7M | 0,82 s | 257× |
| v6.2 | 41,6M | <0,5 s | no disponible |

## Requisitos de hardware

- v8-base: 65,0M parámetros, ~124 MiB en fp16; cabe en GPUs de consumo y en CPU con coste alto.
- v8-large: 105,9M parámetros, ~202 MiB en fp16; cómoda en cualquier GPU moderna con ≥4 GB de VRAM.
- v8-xl: 162,7M parámetros, ~310 MiB en fp16; cabe holgadamente en RTX 3060, RTX 4070, RTX 4090 y GPUs de datacenter.
- v8-ensemble: 333,7M parámetros equivalentes; combina los tres archivos sin duplicar almacenamiento y requiere cargar tres checkpoints en memoria.
- v6.2: ensemble de 4 modelos, 41,6M parámetros, 79,6 MiB en fp16; ejecutable en CPU sin GPU.
- Variantes v1 a v5: diseñadas explícitamente para CPU.
- Requisito de VRAM total muy bajo (por debajo de 1 GB para todos los casos), lo que permite ejecutar inferencia en paralelo sobre varias canciones.
- Opciones de despliegue: servidor SushiUI, con descarga automática y verificación SHA-256 de cada archivo desde `models/harmony/`. Renderizado de latencia: 0,39-0,82 s por canción en RTX 6000 Ada; en CPU, por encima del tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (BeatSync body) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| SushiUI-Harmony v8-ensemble | 333,7M | no disponible | 62,86 % | Apache 2.0 | Hugging Face (cella110n/SushiUI-Harmony) |
| SushiUI-Harmony v8-xl | 162,7M | no disponible | 62,78 % | Apache 2.0 | Hugging Face |
| SushiUI-Harmony v6.2 | 41,6M | 40-60 s | 62,41 % | Apache 2.0 | Hugging Face |
| Separadores de fuentes tipo Demucs / MVSep | no disponible | no disponible | no disponible | según versión | no comparado en la información disponible |
| Modelos de reconocimiento de acordes tipo BTC / MADMOM | no disponible | no disponible | no disponible | no disponible | no comparados en la información disponible |

No se dispone en la información proporcionada de comparaciones contra modelos externos de reconocimiento de acordes, por lo que la comparativa anterior queda limitada a las variantes de la propia familia y a posibles alternativas de la misma categoría. Las cifras de claridad de separación de stems, onsets y clasificación tonal no se han publicado para el encoder v8 de forma aislada.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe comunidad que haya validado los resultados de forma independiente.
- Gráficos de benchmark publicados únicamente en el README; no se mencionan papers revisados por pares ni protocolos de evaluación externos.
- Las tasas de "extra slash" (4,37-6,89 %) y "tension" (6-24 %) indican que la precisión sobre extensiones y sustituciones es notablemente inferior a la precisión de cuerpo de acorde y bajo.
- El modelo está orientado exclusivamente a audio musical estéreo; no aplica a texto, voz o vídeo.
- Los benchmarks se han calculado sobre conjuntos BeatSync y Raw propios; la generalización a otros estilos musicales (jazz, música clásica, percusión sin armonía) no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la titularidad de los datos de entrenamiento porque la model card no detalla la procedencia de las 165,2 horas de música.
- La ejecución en CPU para v8, según la model card, parece estar limitada a "v6.2 y v8 con autofallback"; v1-v5 funcionan en CPU y v6.2/v8 en CUDA con fallback. La latencia en CPU para v8 no se documenta y puede ser elevada.
- Los modelos son de tamaño reducido (65-333M), por lo que su precisión estructural está por debajo de sistemas como GPT-4.1 o Claude en tareas de razonamiento armónico.

## Enlaces

- Hugging Face: https://huggingface.co/cella110n/SushiUI-Harmony
- Índice de versiones y hashes (dentro del repo): https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/versions.json
- Licencia Apache 2.0 (dentro del repo): https://huggingface.co/cella110n/SushiUI-Harmony/blob/main/LICENSE
- Página de SushiUI: no disponible
- Repositorio de código de SushiUI: no disponible
- Papers o blogs asociados: no disponible
