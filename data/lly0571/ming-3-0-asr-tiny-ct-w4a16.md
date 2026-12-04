# lly0571/Ming-3.0-asr-tiny-ct-W4A16

## Resumen

Ming-3.0-asr-tiny-ct-W4A16 es una versión cuantizada a 4 bits del modelo de reconocimiento automático del habla (ASR) inclusionAI/Ming-3.0-asr-tiny, publicada por el usuario lly0571. El modelo original, desarrollado por el equipo Bailing de inclusionAI, combina el backbone de lenguaje Ling-tiny-v3 con un codificador de audio para transcribir voz en chino y en inglés, incluyendo dialectos regionales y reconocimiento contextual mediante hotwords o diálogo previo. Esta build concreta aplica cuantización AWQ W4A16 sobre las proyecciones de los expertos MoE enrutados, manteniendo el resto de componentes en BF16.

La relevancia de esta ficha radica en que reduce el peso del checkpoint original (un modelo de aproximadamente 8.870 millones de parámetros) hasta un repositorio de 7,4 GB, lo que facilita su despliegue en GPUs con menos VRAM y su servicio mediante vLLM con el kernel Marlin WNA16 para MoE. La licencia MIT del modelo base se hereda en esta versión cuantizada.

El modelo está pensado para transcripción de audio de un solo turno, con ventanas de entrenamiento de hasta 60 segundos, por lo que en producción conviene trocear el audio largo en fragmentos de 60 a 75 segundos. No se trata de un modelo de propósito general, sino de un ASR especializado con soporte de contexto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo ASR con codificador de audio + backbone de lenguaje Ling-tiny-v3 (MoE con MLA + KDA), implementación custom en Transformers |
| Parámetros totales | 8.865.800.992 (8,87 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (entrenado con ventanas de audio de hasta 60 s; `--max-model-len 8192` en el ejemplo de vLLM) |
| Tipos de cuantización | W4A16 int4 simétrico con escalas por grupo (`group_size=128`), solo en expertos MoE enrutados; resto en BF16 |
| Idiomas soportados | chino (zh) e inglés (en); dialectos regionales evaluados (cantonés, minnan, shanghainés, entre otros) |
| Licencia | MIT |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo original Ming-3.0-asr-tiny combina un codificador de audio con el backbone de lenguaje Ling-tiny-v3, que emplea una arquitectura MoE con atención MLA (Multi-head Latent Attention) y KDA. La implementación es custom dentro de Transformers y requiere `trust_remote_code=True`. El modelo procesa audio de un solo turno y genera la transcripción como texto, admitiendo indicaciones de idioma y contexto (hotwords o diálogo previo) en el prompt.

Esta build cuantizada aplica AWQ (Activation-aware Weight Quantization) mediante el `AWQModifier` de llm-compressor, con `duo_scaling=True` y `n_grid=20`. La calibración se realizó con 256 clips muestreados de un manifiesto FLEURS en inglés y mandarín. Solo se cuantizan las proyecciones `mlp.experts.{i}.{gate_proj, up_proj, down_proj}` de las capas 1 a 23; el codificador de audio, los bloques de atención (MLA + KDA), los routers, los expertos compartidos, los embeddings, la LM head, la capa densa 0 y la cabeza MTP permanecen en BF16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Reconocimiento automático del habla en chino e inglés a través de una única interfaz.
- Reconocimiento de dialectos regionales, evaluado en 15 conjuntos de prueba de dialectos.
- ASR contextual: acepta hotwords o contexto de diálogo previo para mejorar la transcripción de términos específicos de dominio.
- Robustez ante habla ruidosa y en cinco dominios de aplicación evaluados.
- Indicación explícita de idioma (`language-hint`) para mejorar la transcripción cuando se conoce.
- Salida de transcripción en formato JSON mediante el endpoint `/v1/audio/transcriptions` de vLLM.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa fragmentos de hasta 60 segundos con contexto de diálogo previo, lo que permite encadenar segmentos y mantener coherencia en términos recurrentes mediante hotwords.
- Subtitulado de vídeo en chino e inglés: se puede trocear el audio en ventanas de 60 a 75 segundos y transcribir cada una con indicación de idioma, integrando la salida en pipelines de postproducción.
- Atención al cliente con grabaciones: el ASR contextual admite hotwords con nombres de producto o marcas, lo que mejora la precisión en dominios específicos y facilita el análisis posterior de las llamadas.
- Documentación clínica o legal dictada: el uso de hotwords con terminología especializada permite transcribir dictados con vocabulario técnico en entornos donde la precisión terminológica es crítica.
- Análisis de medios y monitorización: transcripción masiva de contenido audiovisual en chino e inglés con despliegue en vLLM para procesar lotes mediante el endpoint de transcripciones.
- Investigación lingüística y de dialectos: el modelo cubre 15 conjuntos de dialectos regionales, lo que lo hace útil para estudios comparativos de reconocimiento en variedades del chino.
- Asistentes de voz con contexto: al aceptar diálogo previo como parte del prompt, puede integrarse en asistentes que necesitan desambiguar términos a partir de la conversación anterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 7,4 GB en safetensors; en vLLM con W4A16 y el resto en BF16 se recomienda al menos 16 GB de VRAM para dejar margen al KV cache y al codificador de audio.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) es viable para una instancia con `--gpu-memory-utilization 0.85`.
- Cabe en GPU de consumo: sí, en RTX 4090 y probablemente en GPUs de 16 GB con ajustes conservadores de `max-model-len` y `max-num-batched-tokens`.
- Opciones de despliegue: vLLM >= 0.34.0 (detecta compressed-tensors W4A16 y usa el kernel Marlin WNA16 MoE), o PyTorch/Transformers con `trust_remote_code=True`, BF16, SDPA y decodificación greedy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ming-3.0-asr-tiny-ct-W4A16 (esta ficha) | 8,87 mil millones | no disponible (ventanas de 60 s) | zh, en, dialectos | MIT | Hugging Face |
| inclusionAI/Ming-3.0-asr-tiny (base) | 8,87 mil millones | no disponible (ventanas de 60 s) | zh, en, dialectos | MIT | Hugging Face |
| Whisper large-v3 | no disponible en la información | no disponible | multilingüe | MIT | Hugging Face |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo fue entrenado con ventanas de audio de hasta 60 segundos; las peticiones más largas pueden detenerse antes de tiempo, por lo que conviene trocear el audio en fragmentos de 60 a 75 segundos.
- Solo se ofrece el endpoint `/v1/audio/transcriptions` en vLLM; no hay otras rutas de servicio documentadas.
- Requiere `--trust-remote-code` en vLLM y en Transformers, ya que el tokenizador incluye código remoto.
- El alcance lingüístico se limita a chino e inglés; el rendimiento en otros idiomas no está documentado.
- La cuantización solo afecta a los expertos MoE enrutados; el resto del modelo permanece en BF16, por lo que el ahorro de VRAM es parcial respecto al checkpoint original.
- No se han publicado métricas de benchmarks ni tasas de alucinación en la información disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de calibración (FLEURS) para usos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/lly0571/Ming-3.0-asr-tiny-ct-W4A16
- Modelo base: https://huggingface.co/inclusionAI/Ming-3.0-asr-tiny
- README en chino del modelo base: https://huggingface.co/inclusionAI/Ming-3.0-asr-tiny/blob/main/README.zh.md
- GitHub del modelo base: https://github.com/inclusionAI/Ming-3.0-asr
- llm-compressor (herramienta de cuantización): https://github.com/vllm-project/llm-compressor
- Instrucciones de PyTorch: https://pytorch.org/get-started/previous-versions/
