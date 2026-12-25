# litert-community/LFM2-2.6B-Exp

## Resumen

LFM2-2.6B-Exp (LiteRT-LM) es la conversión al formato `.litertlm` del checkpoint experimental LiquidAI/LFM2-2.6B-Exp, realizada por la comunidad litert-community con la herramienta litert-torch. El modelo original lo desarrolla Liquid AI y está pensado para ejecutarse en el dispositivo (on-device / edge): GPU de móviles, GPU de Mac y CPU, mediante el runtime LiteRT-LM de Google. La conversión cuantiza el modelo a int4 e int8 para reducir el peso del repositorio a ficheros de entre 1,53 GB y 2,73 GB, frente a los 22,8 GB del repositorio completo.

El modelo base es un transformer híbrido de 2.569.272.320 parámetros repartidos en 30 capas (22 de convolución y 8 de atención), con embeddings atados y un vocabulario de 65.536 tokens. El checkpoint experimental se entrenó con refuerzo puro (pure reinforcement learning) sobre LFM2-2.6B, con foco en seguimiento de instrucciones, conocimiento y matemáticas. Su relevancia actual radica en que permite desplegar un modelo de 2,6B en hardware de consumo y móviles con cuantización agresiva y latencias de decodificación de cientos de tokens por segundo en GPU de portátil.

Esta ficha documenta exclusivamente la conversión a LiteRT-LM; para el checkpoint original en safetensors, consúltese la ficha de LiquidAI.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (22 capas de convolución + 8 capas de atención, ShortConv) |
| Parámetros totales | 2.569.272.320 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en el modelo base; 4.096 en esta conversión |
| Tipos de cuantización | int4 (blockwise-32 + OCTAV en linears, int8 en lm_head y embedding) e int8 (dynamic en linears + embedding) |
| Idiomas soportados | Inglés, árabe, chino, francés, alemán, japonés, coreano y español |
| Licencia | lfm1.0 (otra, enlazada en el repositorio) |
| Formato de pesos | .litertlm (LiteRT-LM); ficheros int4 de 1,53 GB e int8 de 2,72-2,73 GB |

## Arquitectura y entrenamiento

El modelo base LFM2-2.6B es un transformer híbrido que alterna capas de convolución (ShortConv) con capas de atención: 22 capas convolucionales y 8 de atención en 30 capas totales, con embeddings atados y un vocabulario de 65.536 tokens. La ventana de contexto nativa es de 32.768 tokens, aunque esta conversión a LiteRT-LM se ha configurado con 4.096 tokens de contexto. Según la model card, el checkpoint LFM2-2.6B-Exp se construyó sobre LFM2-2.6B mediante refuerzo puro (pure reinforcement learning), entrenado en seguimiento de instrucciones, conocimiento y matemáticas, en lugar de un pipeline clásico de SFT + RLHF/DPO documentado.

La conversión a LiteRT-LM se realizó con litert-torch y ofrece variantes por backend: para GPU en LiteRT-LM 0.20.0 se recomienda `LFM2-2.6B-Exp_int4_v0200.litertlm` (export con composites de GPU y canales de estado ShortConv en channels-last), mientras que para CPU se recomienda `LFM2-2.6B-Exp_int8.litertlm`. La model card advierte de problemas de compatibilidad conocidos entre versiones del runtime: los ficheros `_v0200` en GPU con LiteRT-LM 0.19.x producen texto corrupto sin error, y `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm` es el fichero indicado para GPU en las versiones 0.19.0-0.19.2.

## Capacidades

- Generación de texto en ocho idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Seguimiento de instrucciones, conocimiento general y matemáticas (foco declarado del entrenamiento por refuerzo).
- Extracción de datos estructurados y consultas sobre documentos (la model card muestra un ejemplo de extracción de fechas).
- Conversaciones multi-turno dentro de la ventana de contexto configurada (4.096 tokens en esta conversión).
- Tareas agénticas y RAG, según la recomendación explícita de Liquid AI para la familia LFM2.
- Escritura creativa.
- Trazas de razonamiento ocasionales: aunque la model card de Liquid AI no las documenta, en las pruebas el modelo escribió texto entre etiquetas think en algunas respuestas.
- Ejecución en dispositivos edge: GPU de móvil, GPU de Mac y CPU mediante LiteRT-LM.

## Casos de uso

- Extracción de información en móvil: el modelo puede ejecutarse en la GPU de un teléfono con el fichero int4 de 1,53 GB y extraer campos (fechas, nombres, importes) de notas o mensajes sin enviar datos a la nube, como demuestra el ejemplo de la model card con extracción de fechas.
- Asistentes de teclado o escritura en dispositivo: generación de respuestas y texto creativo con latencias de decodificación de 149-220 tok/s en GPU de Mac M4 Max, suficiente para una experiencia interactiva sin conexión.
- RAG ligero en portátil: el modelo está recomendado por Liquid AI para tareas de RAG; con 4.096 tokens de contexto configurados puede responder preguntas sobre fragmentos de documentos recuperados en aplicaciones de escritorio.
- Conversaciones multi-turno en aplicaciones de escritorio: el modelo está orientado a conversaciones multi-turno, y su tamaño cuantizado permite integrarlo en apps de Mac con el backend GPU de LiteRT-LM 0.20.0.
- Procesamiento por lotes en CPU: con `LFM2-2.6B-Exp_int8.litertlm` (2,72 GB) puede procesar tareas de clasificación y extracción en servidores sin GPU, siempre que no se requiera alta concurrencia.
- Prototipado de agentes en edge: su soporte de instrucciones y matemáticas permite construir flujos agénticos simples (extracción -> transformación -> resumen) localmente en dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| GSM8K (n=100) | int8 e int4 quedan a menos de 2 ítems del modelo bf16 (cifras exactas no disponibles en el extracto) |
| IFEval-lite (n=120) | int8 e int4 quedan a menos de 2 ítems del modelo bf16 (cifras exactas no disponibles en el extracto) |
| Decodificación GPU (Mac M4 Max, litert-lm 0.20.0, 2026-11-25) | `int4_v0200`: 219,6 tok/s; `int8_v0200`: 149,1 tok/s |
| Prefill/decode (1024 prefill + 256 decode, contexto 2048) | datos parciales en la model card, no disponibles completos en el extracto |

No se han publicado resultados completos de benchmarks (MMLU, HumanEval u otros) en la información disponible. La reducción de tamaño del fichero int4 frente al int8 es del 43,8 %.

## Requisitos de hardware

- VRAM/RAM estimada: el fichero int4 ocupa 1,53 GB y el int8 entre 2,72 y 2,73 GB; el consumo en ejecución añade el estado KV y los buffers del runtime (no cuantificado en la model card).
- GPU recomendadas: GPU de Mac (probado en M4 Max) y GPU de móviles Android/iOS (la model card indica que `LFM2-2.6B-Exp_int4_v0200.litertlm` no se probó en iOS ni en móvil); no hay datos publicados para GPUs de NVIDIA.
- Cabe en hardware de consumo (portátiles Mac y teléfonos) gracias a los ficheros int4/int8; no se detalla el requisito mínimo de sistema.
- Opciones de despliegue: LiteRT-LM 0.20.0 (recomendada), LiteRT-LM 0.19.0-0.19.2 con ficheros específicos, vía `uvx --from litert-lm==0.20.0 litert-lm run`, y binario prebuilt de Android mencionado en la model card.
- Latencia/throughput: 219,6 tok/s (int4) y 149,1 tok/s (int8) en decodificación con GPU de Mac M4 Max bajo LiteRT-LM 0.20.0.
- Requisito de Python: Python 3.10 o superior para litert-lm 0.20.0 de PyPI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2-2.6B-Exp (LiteRT-LM) | 2,57B | 4.096 (32.768 en el base) | lfm1.0 | Hugging Face, formato .litertlm |
| LFM2-2.6B-Exp (original) | 2,57B | 32.768 | lfm1.0 | Hugging Face, safetensors |
| Otros modelos de 2-3B en formato LiteRT-LM | no disponible | no disponible | no disponible | no disponible |

Comparativa con modelos de terceros de la misma categoría (Gemma, Qwen, Llama en tamaños 2-3B): no disponible en la información proporcionada.

## Limitaciones y advertencias

- El propio autor (Liquid AI) desaconseja usar LFM2 para tareas intensivas en conocimiento y programación, y lo recomienda para agentes, extracción de datos, RAG, escritura creativa y conversaciones multi-turno.
- Riesgo de alucinación inherente a un modelo de 2,6B y a un entrenamiento experimental; no se mide en la model card.
- Contexto limitado a 4.096 tokens en esta conversión, frente a los 32.768 del modelo base.
- Problemas de compatibilidad conocidos: en LiteRT-LM 0.19.0-0.19.2 la GPU debe usar `LFM2-2.6B-Exp_int4_gpu_composite_v0190.litertlm`; en 0.20.0 ese fichero no funciona en GPU y los ficheros `_v0200` producen texto corrupto en GPU con versiones 0.19.x, sin error y con código de salida 0. En 0.17.1 el int8 respondió a "What is the capital of France?" como si no se hubiera hecho la pregunta.
- Versiones antiguas de los ficheros int4 e int8 repetían respuestas en CPU o GPU (corregido en el fichero del 2026-12-13, aunque según la model card ese int8 del 2026-12-13 no se probó en GPU).
- No se ha probado en iOS ni en móvil el fichero `int4_v0200`.
- Licencia lfm1.0 con condiciones de uso comercial: consultar el texto enlazado en el repositorio antes de cualquier despliegue en producción.
- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo en la model card.
- Algunas respuestas incluyen trazas de razonamiento entre etiquetas think no documentadas oficialmente por Liquid AI para este checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/LFM2-2.6B-Exp
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp
- Licencia: https://huggingface.co/LiquidAI/LFM2-2.6B-Exp/blob/main/LICENSE
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Fichero int4 (LiteRT-LM 0.20.0 GPU): https://huggingface.co/litert-community/LFM2-2.6B-Exp/blob/main/LFM2-2.6B-Exp_int4_v0200.litertlm
- Fichero int8 (CPU): https://huggingface.co/litert-community/LFM2-2.6B-Exp/blob/main/LFM2-2.6B-Exp_int8.litertlm
