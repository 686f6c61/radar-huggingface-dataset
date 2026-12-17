# kcz358/TileStream-9B

## Resumen

TileStream-9B es un modelo multimodal "omni" desarrollado por Kaichen Zhang y colaboradores (kcz358), orientado a comprensión de vídeo tanto en modo offline (video question answering) como en interacción audiovisual en streaming en tiempo real. El modelo combina un codificador de visión heredado de Qwen3.5 con una arquitectura de fusión de teselas RGB guiada por codec (x265 bitcost), que asigna teselas finas de 32×32 a regiones activas y teselas fusionadas de hasta 256×256 a fondos predecibles, manteniendo cobertura espacial completa.

La propuesta técnica destaca por unificar el procesamiento offline y el streaming en un único reloj causal que intercala teselas RGB fusionadas, 25 tokens de audio por segundo (Qwen2-Audio), texto del usuario y salidas del modelo con tasa controlada (silencio o 13/25/50 tokens/s) con reutilización de caché KV. Según el autor, esto reduce entre 2,5 y 3,5 veces el número de tokens visuales, rebaja el TTFT unas 3 veces a 256 fotogramas (de 10,50 s a 3,51 s) y permite procesar entre 3,1 y 4,6 veces más fotogramas en un contexto de streaming de 262K tokens.

El modelo tiene 10.052.029.680 parámetros según los metadatos del Hub (etiquetado comercialmente como 9B), un repositorio de 20,1 GB en formato safetensors y soporte declarado únicamente para inglés. Es relevante porque aborda uno de los cuellos de botella principales de los modelos de vídeo: el coste computacional de procesar secuencias largas de fotogramas en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal omni (visión + audio + texto) con fusión de teselas RGB guiada por codec; codificador visual heredado de Qwen3.5 y audio de Qwen2-Audio |
| Parametros totales | 10.052.029.680 (metadatos del Hub; etiquetado como 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262K tokens en streaming (según la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

TileStream-9B es un modelo multimodal que procesa tres modalidades de forma conjunta: vídeo (como teselas RGB), audio (25 tokens por segundo mediante el codificador de Qwen2-Audio) y texto. Su innovación principal es la fusión de teselas guiada por codec: utiliza el coste en bits de x265 para decidir qué regiones del fotograma reciben teselas finas de 32×32 y cuáles se agrupan en teselas de hasta 256×256, manteniendo el 100 % de cobertura espacial y reutilizando directamente el codificador visual preentrenado de Qwen3.5 sin añadir un codificador de codec adicional.

La arquitectura unifica el modo offline y el streaming intercalando teselas RGB fusionadas, tokens de audio, texto del usuario y salidas del modelo con tasa controlada (silencio o 13, 25 y 50 tokens/s) sobre un único reloj causal con reutilización de caché KV. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El autor publica un dataset asociado (TileStream-Data) y un paper en arXiv (2612.24502).

## Capacidades

- Comprensión de vídeo offline mediante video question answering (pipeline video-text-to-text).
- Interacción audiovisual en streaming en tiempo real con reloj causal compartido.
- Procesamiento conjunto de vídeo, audio y texto (modelo omni).
- Generación de texto con tasa de salida controlable (silencio, 13, 25 o 50 tokens/s).
- Reutilización de caché KV para mantener coherencia en secuencias largas de streaming.
- Comprensión de audio a 25 tokens por segundo mediante el codificador de Qwen2-Audio.
- Cobertura espacial completa del fotograma mediante fusión adaptativa de teselas.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos.

## Casos de uso

- **Asistentes en directo para retransmisiones**: el modelo puede analizar un flujo de vídeo y audio en tiempo real con latencia reducida (TTFT de 3,51 s a 256 fotogramas según el autor), lo que lo hace adecuado para comentar eventos deportivos o retransmisiones con preguntas del usuario intercaladas.
- **Vigilancia y monitorización de vídeo**: la fusión de teselas guiada por codec concentra los tokens en regiones activas y reduce el coste en fondos estáticos, permitiendo procesar secuencias largas con un presupuesto de 262K tokens de contexto.
- **Accesibilidad audiovisual**: transcripción y descripción combinadas de contenido con audio y vídeo, aprovechando el procesamiento conjunto de ambas modalidades a 25 tokens de audio por segundo.
- **Análisis de reuniones y videollamadas**: el modo streaming con reloj causal permite responder preguntas sobre lo dicho y mostrado en una llamada sin reprocesar el histórico completo gracias a la caché KV.
- **Video question answering offline**: evaluación de modelos sobre benchmarks de comprensión de vídeo, con la ventaja de un menor número de tokens visuales (2,5–3,5 veces menos) frente a enfoques de teselado fijo.
- **Robótica y sistemas embebidos de percepción**: la reducción de tokens visuales y el control de tasa de salida (13/25/50 tokens/s) permiten ajustar el consumo computacional a los límites de latencia del sistema.
- **Análisis de contenido multimedia a gran escala**: el pipeline video-text-to-text con safetensors y transformers facilita la integración en infraestructuras existentes de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de eficiencia: reducción de 2,5–3,5 veces en tokens visuales, TTFT 3,0 veces menor a 256 fotogramas (10,50 s → 3,51 s) y 3,1–4,6 veces más fotogramas en un contexto de streaming de 262K tokens.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la información proporcionada. Con 10.052 millones de parámetros y pesos en safetensors (repositorio de 20,1 GB, aproximadamente bf16), se requiere al menos ~20 GB solo para pesos, más la caché KV para contextos de hasta 262K tokens.
- **GPU recomendadas**: no disponible. Por tamaño, cabría esperar GPUs de数据中心 como A100 40/80 GB o H100 para contexto completo; no hay confirmación del autor.
- **Consumer GPU**: no disponible. Un modelo de ~10B en bf16 no cabe en GPUs de 24 GB sin cuantización; no se documentan formatos cuantizados.
- **Opciones de despliegue**: el repositorio oficial indica el uso de `third_party/vllm` y `third_party/codec-video-prep` como submódulos, con scripts de instalación (`scripts/install/install_eval.sh`). Soporte de llama.cpp, Ollama o TGI: no disponible.
- **Latencia y throughput**: TTFT de 3,51 s a 256 fotogramas según el autor; tasa de salida configurable de 13, 25 o 50 tokens/s en modo streaming.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada. Como referencias arquitectónicas, el modelo reutiliza el codificador visual de Qwen3.5 y el codificador de audio de Qwen2-Audio, pero no se ofrecen métricas comparativas frente a esos u otros modelos omni.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TileStream-9B | 10,05B | 262K (streaming) | no disponible | Hugging Face (kcz358/TileStream-9B) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma**: soporte declarado únicamente para inglés; el rendimiento en castellano u otros idiomas no está documentado.
- **Licencia**: no disponible; no se puede confirmar el uso comercial sin consultar al autor.
- **Sesgos**: no se documentan análisis de sesgos en la información proporcionada.
- **Alucinación**: no hay datos sobre tasas de alucinación en tareas de vídeo o audio.
- **Madurez del proyecto**: el modelo tiene 0 descargas y 1 like en el Hub, con fecha de creación en diciembre de 2026; el ecosistema de despliegue depende de submódulos propios (`third_party/vllm`, `third_party/codec-video-prep`) y no de integraciones estándar.
- **Requisitos de contexto**: el contexto de 262K tokens en streaming implica un consumo de memoria KV considerable; no se documentan opciones de cuantización para reducirla.
- **Dependencia de codec**: la fusión de teselas depende del coste en bits de x265, lo que introduce una dependencia del pipeline de codificación de vídeo.
- **Formato de pesos**: solo safetensors; no se ofrecen versiones GGUF ni cuantizadas para hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/kcz358/TileStream-9B
- Paper (arXiv): https://arxiv.org/abs/2612.24502
- Código: https://github.com/kcz358/TileStream
- Sitio del proyecto: https://kcz358.github.io/TileStream/
- Dataset: https://huggingface.co/datasets/kcz358/TileStream-Data
