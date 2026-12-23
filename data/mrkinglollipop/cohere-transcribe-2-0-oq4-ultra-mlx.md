# MrKingLollipop/cohere-transcribe-2.0-oQ4-Ultra-MLX

## Resumen

`cohere-transcribe-2.0-oQ4-Ultra-MLX` es una cuantización mixta en formato MLX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0` (2,15B parámetros, licencia Apache-2.0), publicada por el usuario MrKingLollipop. El checkpoint está pensado para ejecutarse en Apple Silicon mediante `mlx` y `mlx-audio`, y reduce el peso en disco a 1,28 GB con un uso activo de memoria Metal de 1,11 GiB (un 54 % menos que la conversión estándar de 8 bits).

El modelo base es un sistema ASR de arquitectura Conformer (encoder convolucional con auto-atención) más un decoder autorregresivo Transformer, con soporte para 14 idiomas y salida de marcas de tiempo a nivel de palabra. Esta variante aplica GPTQ de 4 bits al encoder (48 capas, 1,97B parámetros) y 8 bits uniformes al decoder (8 capas, 0,15B parámetros), además de fusionar proyecciones GEMM y plegar capas BatchNorm para acelerar la inferencia.

Su relevancia radica en que permite transcripción en tiempo real sobre hardware de consumo de Apple (portátiles y Mac mini) con latencia baja (alrededor de 25 ms hasta el primer token en modo streaming) y sin dependencias adicionales más allá de MLX y `mlx-audio`, algo poco habitual en modelos ASR de más de 2.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (encoder) + Transformer autorregresivo (decoder) |
| Parametros totales | 2,15B en el modelo base; 1,97B encoder + 0,15B decoder en esta cuantización |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GPTQ 4 bits (group_size=64) en encoder, con capas 0 y 47 a 6 bits; 8 bits uniformes (group_size=64) en decoder; sidecar de alineamiento en 8 bits CTC + BF16 |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), con sidecar `sidecars/alignment_heads.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un Conformer de 48 capas en el encoder (1,97B parámetros) seguido de un decoder Transformer autorregresivo de 8 capas con embeddings de vocabulario atados (0,15B parámetros). Esta cuantización aplica GPTQ de 4 bits con `group_size=64` sobre los FFN Macaron, las proyecciones `QuantizedLinear` de convolución puntual 1×1 y la auto-atención del encoder, dejando las capas de entrada y salida acústica (0 y 47) a 6 bits para preservar precisión en los bordes. El decoder se mantiene en 8 bits uniformes para maximizar el rendimiento de decodificación `qmv` token a token y conservar precisión en nombres propios y puntuación.

Entre las optimizaciones técnicas destacan la fusión de proyecciones GEMM (`q_proj+k_proj+v_proj` → `qkv_proj`, `k_proj+v_proj` → `kv_proj`, `gate_proj+up_proj` → `gate_up_proj`, reduciendo de 256 a 104 matmuls), el plegado algebraico de 48 módulos BatchNorm en las convoluciones depthwise (elimina 48 lanzamientos de kernel y 192 tensores), la cuantización de las convoluciones puntuales 1×1 del Conformer (471,9 MB que en la conversión estándar de `mlx-audio` quedaban en BF16 sin cuantizar), la eliminación de barreras de sincronización `mx.eval` por capa y el uso de FlashAttention sin máscara en las 48 auto-atenciones del encoder y las 8 atenciones cruzadas del decoder. El script incluido `cohere_transcribe_turbo_mlx.py` añade además decodificación multi-chunk en paralelo con `mx.async_eval`, búsqueda por haz vectorizada, streaming de tokens y sesgo de hotwords mediante prefix-trie con compuerta acústica.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO.

## Capacidades

- Transcripción de voz a texto (ASR) en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Detección automática de idioma (`language="auto"`) o selección explícita por código o nombre.
- Dos modos de transcripción: `verbatim` (literal) y `clean` (limpieza de muletillas y puntuación).
- Marcas de tiempo a nivel de palabra mediante un sidecar CTC de 24,6 MB cargado bajo demanda, con precisión declarada de ≤10 ms.
- Sesgo contextual de vocabulario mediante `initial_prompt` o `hotwords` (prefix-trie con compuerta acústica) para nombres propios y términos técnicos.
- Streaming de tokens en tiempo real (`stream=True`) con un TTFT aproximado de 25 ms.
- Búsqueda por haz vectorizada configurable (`--beam-size`).
- Decodificación multi-chunk en paralelo para grabaciones largas.
- Salida estructurada en JSON con marcas de tiempo por palabra.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo ASR puro.

## Casos de uso

- Transcripción en directo en aplicaciones de notas de voz para macOS o iOS: el modelo cabe en 1,11 GiB de RAM Metal y ofrece streaming con TTFT de ~25 ms, lo que permite mostrar el texto mientras el usuario habla en un portátil Apple Silicon sin GPU dedicada.
- Subtitulado automático de vídeo y podcasts: la salida de marcas de tiempo por palabra con precisión de ≤10 ms permite generar ficheros SRT o VTT alineados directamente, y la decodificación multi-chunk en paralelo acelera el procesamiento de grabaciones largas.
- Atención al cliente con grabaciones de llamadas: los 14 idiomas soportados y el modo `clean` permiten transcribir conversaciones multilingües y limpiar muletillas antes de pasarlas a un sistema de análisis o búsqueda.
- Dictado médico o jurídico con vocabulario especializado: el sesgo de hotwords mediante prefix-trie permite forzar la transcripción correcta de nombres de fármacos, términos legales o nombres propios que un modelo genérico confundiría.
- Pipeline de accesibilidad en tiempo real: integrado en una app de videoconferencia o asistente de voz, el streaming de tokens y el consumo reducido de memoria permiten generar subtítulos en vivo en equipos de consumo.
- Procesamiento por lotes de archivos de audio en servidores Mac: el runner CLI con salida JSON y marcas de tiempo facilita la ingesta masiva de audios en un pipeline de datos para entrenamiento o indexación.
- Integración en aplicaciones existentes de `mlx-audio`: el parche opcional `--install-into-mlx-audio` sustituye el motor estándar por el Turbo sin cambios de código, acelerando tanto este checkpoint como el `mlx-community/cohere-transcribe-2.0-8bit`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible. Los únicos datos de rendimiento declarados por el autor son:

| Metrica | Valor declarado |
|---|---|
| Memoria Metal activa | 1,11 GiB |
| Tamano en disco | 1,28 GB (repo: 1,3 GB) |
| Reduccion de memoria vs. 8-bit estandar | 54 % |
| Diferencia de palabras vs. modelo base | 0,00 % |
| Precision de marcas de tiempo | ≤10 ms |
| RTF (real-time factor) | 122× |
| TTFT en streaming | ~25 ms |
| Mejora de velocidad vs. 8-bit estandar | 1,7×–2,6× |
| Matmuls tras fusion GEMM | 104 (desde 256) |

## Requisitos de hardware

- VRAM/RAM unificada estimada: 1,11 GiB activos en Metal para el checkpoint cuantizado; el sidecar de marcas de tiempo añade 24,6 MB solo si se solicita `word_timestamps=True`.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está diseñado para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx` y `mlx-audio` (librería `mlx`, pipeline `automatic-speech-recognition`); runner CLI incluido `cohere_transcribe_turbo_mlx.py`; servidor `mlx_audio.server` tras aplicar el parche opcional. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que no soportan el formato MLX.
- Latencia y throughput: RTF de 122× (es decir, procesa audio 122 veces más rápido que en tiempo real según el autor) y TTFT de ~25 ms en streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| cohere-transcribe-2.0-oQ4-Ultra-MLX (este) | 2,15B (cuantizado 4/8 bits) | No disponible | 14 | Apache-2.0 | MLX (Apple Silicon) |
| CohereLabs/cohere-transcribe-2.0 (base) | 2,15B | No disponible | 14 | Apache-2.0 | Pesos originales |
| mlx-community/cohere-transcribe-2.0-8bit | 2,15B (8 bits) | No disponible | 14 | Apache-2.0 | MLX (Apple Silicon) |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada. La diferencia principal entre este checkpoint y la conversión estándar de 8 bits de `mlx-community` es el uso de memoria (54 % menor), la velocidad (1,7×–2,6× superior según el autor) y las funciones adicionales del runner Turbo (streaming, hotwords, marcas de tiempo).

## Limitaciones y advertencias

- Es un modelo exclusivamente de reconocimiento del habla: no genera texto libre, no razona, no ejecuta código ni soporta tool calling.
- Requiere Apple Silicon y la librería MLX; no puede ejecutarse en GPUs NVIDIA, AMD ni en CPU convencional con los runners estándar.
- El checkpoint depende de un script adicional (`cohere_transcribe_turbo_mlx.py`) para aprovechar las optimizaciones; cargarlo con `mlx-audio` sin aplicar el parche `enable()` o `--install-into-mlx-audio` puede no funcionar correctamente debido a las proyecciones fusionadas y las convoluciones cuantizadas.
- Los datos de rendimiento (RTF, TTFT, diferencia de palabras) son declaraciones del autor de la cuantización, no resultados verificados de forma independiente.
- No se han publicado métricas de WER por idioma ni evaluación de sesgos; la precisión en idiomas menos representados (griego, vietnamita, polaco) no está documentada.
- La cuantización a 4 bits del encoder puede degradar la precisión en audio con ruido de fondo o acentos marcados, aunque el autor declara 0,00 % de diferencia de palabras frente al modelo base.
- El modelo tiene solo 21 descargas y 0 likes en el momento de la consulta: es un checkpoint reciente y poco validado por la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `CohereLabs/cohere-transcribe-2.0` antes de desplegarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/MrKingLollipop/cohere-transcribe-2.0-oQ4-Ultra-MLX
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversión 8 bits de referencia: https://huggingface.co/mlx-community/cohere-transcribe-2.0-8bit
