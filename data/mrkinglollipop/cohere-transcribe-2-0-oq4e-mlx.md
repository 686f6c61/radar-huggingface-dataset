# MrKingLollipop/cohere-transcribe-2.0-oQ4e-MLX

## Resumen

`cohere-transcribe-2.0-oQ4e-MLX` es una cuantización mixta en 4/6/8 bits del modelo de reconocimiento automático de voz (ASR) `CohereLabs/cohere-transcribe-2.0` (2,15B parámetros, licencia Apache-2.0), convertida al formato MLX para su ejecución nativa en Apple Silicon. El checkpoint lo publica el usuario `MrKingLollipop` y no es un modelo oficial de Cohere, sino una conversión optimizada para memoria e inferencia sobre chips de Apple.

El modelo resuelve transcripción de voz a texto multilingüe (14 idiomas: en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko) con arquitectura Conformer encoder + decoder autorregresivo, e incorpora un motor "Turbo" empaquetado (`cohere_transcribe_turbo_mlx.py`) que reduce el uso de memoria a 1,27 GiB de RAM activa en Metal y acelera la inferencia entre 1,7× y 2,6× frente a la conversión 8-bit estándar de `mlx-audio`.

Su relevancia radica en que permite ejecutar un ASR de 2,15B parámetros en portátiles Apple Silicon con 1,27 GiB de memoria activa y velocidad 122,5× tiempo real, además de añadir funcionalidades ausentes en la librería original: sesgo de vocabulario mediante trie de prefijos (`initial_prompt`/`hotwords`), streaming de tokens en tiempo real y timestamps a nivel de palabra en menos de 2 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + decoder autorregresivo, 48 capas de self-attention, 48 FFNs Macaron, 8 capas de decoder |
| Parametros totales | 2,15B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 4-bit GPTQ (FFN y pointwise, group_size=64), 6-bit (self-attention del encoder), 8-bit (decoder) |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base `CohereLabs/cohere-transcribe-2.0` emplea una arquitectura Conformer con 48 bloques Macaron FFN, 48 capas de self-attention con RoPE y un decoder autorregresivo de 8 capas con embeddings de vocabulario compartidos (tied). El encoder procesa audio mediante STFT y un subsampler antes de las capas Conformer.

Esta conversión aplica una cuantización mixta sensible a la arquitectura: GPTQ con Importance-LSQ en 4-bit sobre las 96 proyecciones pointwise `1×1` (235,9M parámetros), 6-bit en las 48 capas de self-attention para preservar la precisión de RoPE y fases, y 8-bit uniforme en el decoder. Además fusiona `qkv_proj`, `kv_proj` y `gate_up_proj`, pliega los 48 módulos `BatchNorm1d` dentro de `depthwise_conv` y convierte las convoluciones pointwise en `QuantizedLinear` (eliminando 471,9 MB de pesos BF16 sin cuantizar en `mlx-audio`).

El motor Turbo incluido elimina las barreras de sincronización `mx.eval` por capa, habilita FlashAttention sin máscara en las 48 self-attentions, precalcula las `(K, V)` de cross-attention del decoder una vez por chunk, y usa `mx.async_eval` para solapar pasos CPU/GPU. El alineamiento de palabras emplea CTC forzado con caché de `WordAligner` y selección de filas dispersas (~40–100 filas únicas), pasando de ~330 ms a menos de 2 ms. No se ha publicado información sobre datos de entrenamiento (tokens, composición del dataset ni si hubo RLHF/DPO) en la información disponible.

## Capacidades

- Transcripción de voz a texto en 14 idiomas con detección automática de idioma (`language="auto"`).
- Modos de transcripción `verbatim` y `clean`.
- Sesgo de vocabulario mediante trie de prefijos con compuerta acústica (`initial_prompt`/`hotwords`) para nombres propios y términos técnicos.
- Streaming de tokens en tiempo real (`stream=True`) con TTFT de ~25 ms.
- Timestamps a nivel de palabra con sidecar cargado bajo demanda (`word_timestamps=True`).
- Búsqueda por haz vectorizada (`--beam-size`).
- Decodificación paralela de múltiples chunks para grabaciones largas.
- Salida estructurada en JSON vía CLI (`--json`).
- Integración directa con `mlx-audio` (`mlx_audio.stt.load`, `mlx_audio.stt.generate`, `mlx_audio.server`).
- No soporta tool calling, agentes ni visión: es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en portátil Apple Silicon: con 1,27 GiB de RAM activa y 122,5× tiempo real, una hora de audio se transcribe en menos de 30 segundos sin saturar la memoria unificada del equipo.
- Subtitulado y transcripción con timestamps de palabra: el sidecar `alignment_heads.safetensors` (24,6 MB) permite generar subtítulos sincronizados en menos de 2 ms por segmento, adecuado para pipelines de vídeo.
- Atención al cliente con vocabulario específico: el sesgo por trie de prefijos (`--prompt "Producto, Marca"`) mejora el reconocimiento de nombres de producto y términos de dominio sin reentrenar.
- Dictado en tiempo real para aplicaciones de escritorio: el streaming con TTFT de ~25 ms habilita interfaces de dictado con retroalimentación inmediata.
- Transcripción multilingüe de contenido audiovisual: cobertura de 14 idiomas (incluidos árabe, japonés, chino, coreano, griego y polaco) con detección automática de idioma.
- Procesamiento por lotes de grabaciones largas: la decodificación paralela multi-chunk y el modo JSON facilitan la integración en pipelines de datos y archivado.
- Servidor local de ASR: el parche `--install-into-mlx-audio` permite servir tanto este checkpoint Turbo como `mlx-community/cohere-transcribe-2.0-8bit` a través de `mlx_audio.server` sin cambios de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (ni WER por idioma ni comparativas con otros ASR). Los únicos datos de rendimiento aportados por el autor son:

| Metrica | Valor |
|---|---|
| Memoria activa en Metal | 1,27 GiB |
| Tamano en disco | 1,36 GB (repo 1,4 GB) |
| Velocidad de transcripcion | 122,5× tiempo real |
| Reduccion de memoria vs 8-bit stock | -47% |
| Aceleracion vs 8-bit stock | 1,7×–2,6× |
| TTFT en streaming | ~25 ms |
| Tiempo de alineamiento de palabras | <2 ms (antes ~330 ms) |
| RAM residente del sidecar de alineamiento | 0,0 MB (carga bajo demanda) |

## Requisitos de hardware

- VRAM/RAM activa estimada: 1,27 GiB en Metal (memoria unificada en Apple Silicon).
- GPU recomendadas: cualquier chip Apple Silicon (M1 o superior); el autor no especifica modelos concretos.
- No compatible con GPU NVIDIA/AMD: el checkpoint es exclusivamente MLX (Apple Silicon).
- Opciones de despliegue: `mlx-audio` (con el parche Turbo), CLI standalone `cohere_transcribe_turbo_mlx.py`, y `mlx_audio.server` tras aplicar `--install-into-mlx-audio`.
- Latencia y throughput: 122,5× tiempo real, TTFT ~25 ms en streaming.
- Dependencias: `mlx`, `mlx-audio`, `tokenizers`, `huggingface_hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-oQ4e-MLX | 2,15B (base) | no disponible | 122,5× RTF, 1,27 GiB RAM | Apache-2.0 | MLX (Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 | 2,15B | no disponible | no disponible | Apache-2.0 | Pesos originales |
| mlx-community/cohere-transcribe-2.0-8bit | 2,15B (base) | no disponible | ~2,4 GiB RAM (estimado por -47%) | Apache-2.0 | MLX (Apple Silicon) |

No se dispone de datos de benchmarks ni de otros modelos ASR comparables en la información proporcionada. Las cifras de memoria del checkpoint 8-bit son inferidas a partir de la reducción del 47% declarada por el autor.

## Limitaciones y advertencias

- Checkpoint no oficial: publicado por un usuario individual, no por Cohere Labs; la reproducibilidad y el mantenimiento no están garantizados.
- Exclusivo para Apple Silicon: no puede ejecutarse en CUDA ni en CPU genérica sin reconversión.
- Requiere aplicar el parche `cohere_transcribe_turbo_mlx.enable()` antes de cargar con `mlx-audio`; sin él, la carga puede fallar o degradarse por las proyecciones pre-fusionadas y las convoluciones cuantizadas.
- La cuantización mixta 4/6/8 bits puede degradar la precisión (WER) frente al modelo base en idiomas menos representados o audio con ruido; no se han publicado mediciones de WER.
- Riesgo de alucinación en segmentos de silencio o audio de baja calidad, común en modelos ASR autorregresivos.
- No se ha documentado la longitud máxima de audio procesable ni el contexto del decoder.
- El modelo base no incluye capacidades de razonamiento, tool calling ni visión; no es adecuado para tareas fuera de ASR.
- Aunque la licencia Apache-2.0 permite uso comercial, la ausencia de benchmarks oficiales hace recomendable validar el WER en el dominio de producción antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/cohere-transcribe-2.0-oQ4e-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Checkpoint 8-bit de referencia: https://huggingface.co/mlx-community/cohere-transcribe-2.0-8bit
