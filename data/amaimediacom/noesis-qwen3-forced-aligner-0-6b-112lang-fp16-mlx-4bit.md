# AMAImediacom/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-FP16-MLX-4bit

## Resumen

NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-FP16-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo Qwen3-ForcedAligner-0.6B, publicada por AMAImedia (Ilia Bolotnikov) como parte de su plataforma NOESIS de doblaje multilingue automatizado. El modelo original, desarrollado por Qwen, es un alineador forzado de voz y texto: dado un audio y su transcripcion, devuelve las marcas temporales a nivel de token o segmento.

La conversion de AMAImedia esta pensada para ejecutarse en macOS sobre Apple Silicon (M1 Max y otras chips de la serie M) mediante MLX y Metal, con un peso total de unos 931 MB, aproximadamente la mitad que el modelo BF16 original (1,84 GB). Se trata de una cuantizacion afin de grupo de tamano 64 con pesos empaquetados en U32 y escalas y sesgos en FP16, mientras que la torre de audio y las capas de normalizacion se mantienen sin cuantizar en FP16.

Es relevante porque permite ejecutar localmente un alineador de 112 idiomas en un portatil Apple Silicon sin depender de servicios en la nube, algo util en pipelines de doblaje, subtitulado y sincronizacion de audio. No es una release oficial de Qwen, sino una conversion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3ASRForConditionalGeneration` (`model_type: qwen3_asr`; `thinker_config.model_type: qwen3_forced_aligner`) |
| Parametros totales | 0.6B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin, `group_size=64`, escalas y sesgos en FP16; pesos empaquetados en U32 |
| Idiomas soportados | 112 (`support_languages` en `config.json`) |
| Licencia | Apache License 2.0 (texto canonico en `LICENSE`) |
| Formato de pesos | safetensors MLX (1 shard, `model.safetensors`, 971 304 921 bytes) |
| Framework de ejecucion | MLX / Metal, `mlx-audio 0.6.12` |
| Precisión base | `dtype: float16` y `thinker_config.dtype: float16` |
| Parametros de alineacion | `timestamp_token_id = 151705`, `timestamp_segment_time = 80`, `classify_num = 5000` |
| Inventario de tensores | 1104 claves: 906 F16 (510 sin cuantizar + 198 `.scales` + 198 `.biases`) y 198 U32 |
| SHA-256 (`model.safetensors`) | `b98e2761aa05c00c019d02dd25d2e8f6f134432bba19a670a8e9c5f5b1f54342` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-ASR (`Qwen3ASRForConditionalGeneration`) con un subcomponente `qwen3_forced_aligner` en el thinker. Incluye una torre de audio de 397 tensores que, en esta conversion, se mantiene integramente en FP16 sin cuantizar, junto con las capas de normalizacion del decodificador. Los 198 modulos de proyeccion se cuantizan en 4 bits con almacenamiento afin de grupo de tamano 64, descomprimiendose al vuelo en MLX.

La cuantizacion sigue el predicado oficial de `mlx_audio` (`ForcedAlignerModel.model_quant_predicate`, que excluye todo lo que empieza por `audio_tower`), de modo que la parte sensible a precision numerica conserva su formato original. El autor indica que el modelo base es BF16 convertido localmente por NOESIS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Alineacion forzada de audio y texto con marcas temporales a nivel de token y segmento.
- Soporte de 112 idiomas segun `support_languages` en `config.json`.
- Generacion de timestamps mediante tokens especiales (`timestamp_token_id = 151705`) y segmentacion temporal configurable (`timestamp_segment_time = 80`).
- Integracion con el ecosistema MLX (`mlx-audio 0.6.12`) para inferencia local en Apple Silicon.
- Capacidad de clasificacion de segmentos (`classify_num = 5000`).
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Doblaje multilingue automatizado: dentro del stack NOESIS, el modelo alinea la transcripcion de un guion con el audio original para obtener los tiempos exactos de cada palabra, permitiendo sincronizar el doblaje en cualquiera de los 112 idiomas soportados.
- Subtitulado con marcas temporales precisas: dado un audio y su transcripcion, genera timestamps por token que se pueden agrupar en lineas de subtitulo con sincronizacion fina, util para plataformas de video.
- Sincronizacion de locuciones en postproduccion: permite verificar que una locucion grabada coincide con el guion y localizar desviaciones de tiempo por palabra en un flujo de edicion en macOS.
- Generacion de datasets de ASR: al alinear transcripciones con audio, se pueden construir corpus etiquetados a nivel de token para entrenar o evaluar sistemas de reconocimiento de voz.
- Control de calidad de transcripciones: detectar palabras mal transcritas o ausentes comparando la alineacion esperada con la obtenida, como paso previo a revision humana.
- Investigacion en fonetica y prosodia: extraer duraciones por fonema o palabra en 112 idiomas para estudios acusticos o de ritmo del habla, ejecutandose localmente en un portatil Apple Silicon.
- Pipelines de audio en local sin nube: al ocupar menos de 1 GB y ejecutarse en Metal, es adecuado para entornos con requisitos de privacidad donde el audio no puede salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente (memoria unificada en Apple Silicon): el archivo de pesos ocupa 971 304 921 bytes (aproximadamente 0,9 GB); con overhead de runtime MLX se estima un consumo en torno a 1,2-1,5 GB, aunque no se ha publicado una medicion oficial.
- GPU recomendadas: Apple Silicon de la serie M (el autor menciona M1 Max como referencia); no se documenta soporte para GPU NVIDIA ni CUDA.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon y al menos 8 GB de memoria unificada; no aplica a GPUs NVIDIA porque el formato es MLX.
- Opciones de despliegue: MLX / Metal mediante `mlx_lm`, `mlx_audio` (version 0.6.12 referenciada) o el loader MLX local correspondiente a arquitecturas de voz/TTS/alineador. No se proporciona version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / runtime |
|---|---|---|---|---|---|
| NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-FP16-MLX-4bit | 0.6B | no disponible | 112 | Apache 2.0 | safetensors MLX 4-bit / MLX |
| Qwen/Qwen3-ForcedAligner-0.6B (upstream) | 0.6B | no disponible | 112 | Apache 2.0 | BF16 safetensors (1,84 GB) |
| Otros alineadores (p. ej. basados en wav2vec2 o CTC) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es con el modelo upstream de Qwen: misma arquitectura y mismos 112 idiomas, pero el original pesa 1,84 GB en BF16 y no esta optimizado para MLX, mientras que esta version reduce el peso un 47,1 % y esta lista para Apple Silicon.

## Limitaciones y advertencias

- Es una conversion independiente de AMAImedia, no una release oficial de Qwen; los autores originales conservan los derechos sobre los pesos y la arquitectura.
- La cuantizacion a 4 bits puede introducir degradacion en la precision de las marcas temporales frente al modelo BF16; no se han publicado evaluaciones comparativas.
- El modelo solo funciona en el ecosistema MLX / Apple Silicon; no hay version GGUF ni soporte CUDA en este repositorio.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones por idioma dentro de los 112 soportados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el `LICENSE` incluido y la model card del modelo upstream para confirmar obligaciones de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del funcionamiento de la conversion.
- El recuento de parametros (0.6B) procede del nombre del modelo y no ha sido verificado; no se debe inferir el tamano de pesos ni el consumo de VRAM a partir de el.
- El pipeline en Hugging Face figura como "no disponible" y los metadatos de idiomas y licencia del repositorio no estan rellenos, aunque la model card si indica Apache 2.0 y 112 idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AMAImediacom/NOESIS-Qwen3-Forced-Aligner-0.6B-112LANG-FP16-MLX-4bit
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B
- Web del autor: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Donaciones (Boosty): https://boosty.to/amaimediacom
- Donaciones (Buy Me a Coffee): https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- Donaciones (DonationAlerts): https://www.donationalerts.com/r/djbionicl
