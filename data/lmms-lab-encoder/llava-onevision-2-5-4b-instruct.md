# lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct

## Resumen

LLaVA-OneVision-2.5-4B-Instruct (OV2.5-4B) es un modelo multimodal de 4B parámetros efectivos (5.253.089.792 parámetros totales según los metadatos del Hub) desarrollado por el grupo lmms-lab-encoder dentro del ecosistema LMMs-Lab. Resuelve un problema doble: unificar la comprensión de vídeo offline y en streaming con los mismos pesos, y mantener ese rendimiento en un tamaño que cabe en una GPU de consumo.

Su innovación principal es la tokenización alineada con códecs de vídeo: combina un muestreo uniforme de fotogramas con un modo "codec" que usa el coste de bits del encoder para empaquetar las regiones informativas de un vídeo en unos pocos lienzos, permitiendo streaming a plena tasa de fotogramas de hasta 30 FPS. Gracias a una torre de visión patch-16 con fusión 3×3 (un token visual por cada 48×48 píxeles, 9× de compresión espacial), los vídeos largos caben en una ventana de contexto de 262k tokens.

Es relevante ahora porque demuestra que un modelo de 4B puede competir con alternativas de tamaño similar (Qwen3.5-4B) en benchmarks de vídeo largo, grounding temporal y streaming, y porque el cambio entre modo offline y streaming se hace con un simple flag en `apply_chat_template(..., streaming=True)`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer (LLaVA-OneVision 2.5): torre de visión patch-16 con fusión 3×3 + LLM; definición exacta del backbone de texto no disponible |
| Parametros totales | 5.253.089.792 (metadatos del Hub); tamaño nominal de la serie: 4B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cifras oficiales de cuantización) |
| Idiomas soportados | No disponible (la model card está en inglés y chino, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (biblioteca transformers, `custom_code`) |

## Arquitectura y entrenamiento

OV2.5-4B es un modelo multimodal de tipo LLaVA-OneVision 2.5 con dos componentes: una torre de visión de patch-16 con fusión espacial 3×3 y un modelo de lenguaje como decodificador. La fusión 3×3 reduce la densidad de tokens visuales a un token por cada 48×48 píxeles, lo que permite procesar vídeos largos dentro de los 262k tokens de contexto. Para vídeo, el modelo admite dos modos: muestreo uniforme de fotogramas y un modo codec que aprovecha el coste de bits del encoder H.264/HEVC para seleccionar las regiones informativas y empaquetarlas en lienzos compactos.

El punto técnico distintivo es la unificación de offline y streaming con pesos compartidos. Ocho tokens de protocolo codifican la decisión por fotograma (permanecer en silencio, responder o describir), de modo que el modelo puede operar como asistente de vídeo en directo a hasta 30 FPS sin cambiar el resto de la entrada. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Comprensión de imagen única, múltiples imágenes y vídeo.
- Vídeo offline y en streaming con el mismo modelo; cambio de modo mediante `apply_chat_template(..., streaming=True)`.
- Streaming a plena tasa de fotogramas de hasta 30 FPS mediante tokenización basada en códecs.
- Seis modos de protocolo por fotograma: permanecer en silencio, responder o describir (ocho tokens de protocolo).
- Comprensión de vídeo largo: hasta 1024+ fotogramas en benchmarks de vídeo largo (LVBench, MLVU, LongVideoBench).
- Localización temporal (grounding) en vídeo: tareas de tipo TimeLens y JumpScore.
- Generación de texto conversacional con `pipeline_tag: image-text-to-text`.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, function calling y uso como agente: no disponibles en la información proporcionada.

## Casos de uso

- Vigilancia y análisis de vídeo en directo: el modelo puede recibir fotogramas a 30 FPS y decidir por fotograma si mantener silencio o emitir una respuesta, lo que permite alertar de eventos concretos (intrusos, caídas, objetos abandonados) sin procesar el vídeo en diferido.
- Indexación y búsqueda de archivos de vídeo largos: con 262k tokens de contexto y el modo codec, se pueden resumir o responder preguntas sobre grabaciones de varias horas (reuniones, clases, partidos) sin trocear el contenido.
- Etiquetado temporal de contenidos para broadcast y publicidad: las tareas de grounding temporal (TimeLens, JumpScore) permiten localizar el instante exacto de una acción o de un patrón publicitario en el vídeo.
- Asistentes accesibles para personas con discapacidad visual: descripción continua de escenas en tiempo real a través del streaming a 30 FPS, con la decisión por fotograma de describir o no para no saturar al usuario.
- Análisis de vídeo ego (cámaras deportivas, gafas inteligentes): los buenos resultados en EgoSchema subset (80,0) lo hacen adecuado para resúmenes de primera persona en entornos de alta densidad temporal.
- Revisión de calidad en producción audiovisual: detección de planos defectuosos, cortes o contenido fuera de guion mediante preguntas concretas sobre el vídeo con ventana de contexto amplia.
- Integración en pipelines de búsqueda multimodal: extracción de descripciones y metadatos temporales para alimentar un índice vectorial, usando el modelo como generador de captions estructurados.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan OV2.5-4B en modo codec (TC) y modo fotogramas frente a Qwen3.5-4B.

| Benchmark | OV2.5-4B (codec) | OV2.5-4B (frames) | Qwen3.5-4B |
|---|---|---|---|
| VideoMME (sin subtítulos) | 71,9 | 69,7 | 71,7 |
| VideoMME (con subtítulos) | 74,7 | 75,2 | 75,9 |
| MotionBench | 64,2 | 62,4 | 60,1 |
| TOMATO | 36,0 | 39,2 | 32,4 |
| MVBench | 75,5 | 72,0 | 64,0 |
| NextQA MC test | 86,4 | 86,1 | 80,7 |
| TempCompass MC | 79,7 | 75,8 | 73,4 |
| Video-MME-v2 | 17,2 | 16,4 | 15,5 |
| EgoSchema subset | 79,8 | 80,0 | 68,2 |
| Video-Index | 23,1 | 20,0 | 19,6 |
| LVBench (vídeo largo) | 61,6 | 62,0 | 56,5 |
| MLVU dev | 77,1 | 75,3 | 73,8 |
| LongVideoBench val | 71,1 | 69,0 | 62,7 |
| VideoEval-Pro | 64,6 | 64,4 | 62,8 |
| TimeLens ActivityNet | 59,1 | 58,8 | 53,8 |
| TimeLens Charades | 61,3 | 60,6 | 48,1 |
| TimeLens QVHighlights | 70,3 | 68,4 | 67,5 |
| JumpScore (mAP) | 85,1 | 82,0 | 33,6 |

La model card incluye además una tabla de streaming video cuyo contenido no estaba disponible en la información proporcionada. No hay resultados publicados de benchmarks de texto puro (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5.253.089.792 parámetros, en bf16 el peso ocupa unos 10,5 GB (coincide con el tamaño del repo, 10,5 GB) más el coste de activaciones y KV cache para hasta 262k tokens, que es el factor dominante en vídeo largo.
- GPU recomendadas: A100 40/80 GB y H100 para contexto largo y streaming a 30 FPS; RTX 4090 (24 GB) es suficiente en bf16 para contexto moderado.
- GPU de consumo: cabe en RTX 4090 y en tarjetas de 16 GB con cuantización de 8 bits; en 4 bits podría entrar en 8-10 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El streaming a 30 FPS se anuncia como capacidades de la arquitectura, pero no se publican cifras de latencia evaluadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | VideoMME (sin subs) | LVBench | LongVideoBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| LLaVA-OneVision-2.5-4B-Instruct | 4B (5,25B totales) | 262k | 71,9 (codec) | 61,6 | 71,1 | Apache-2.0 | Hugging Face (transformers) |
| Qwen3.5-4B | 4B | no disponible | 71,7 | 56,5 | 62,7 | no disponible | referenciado en la model card |
| Otras alternativas de ~4B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Frente a Qwen3.5-4B, OV2.5-4B gana en vídeo largo (LVBench +5,1; LongVideoBench +8,4), grounding temporal (Charades +13,2; JumpScore +51,5) y NextQA (+5,7); pierde ligeramente en VideoMME con subtítulos (74,7 frente a 75,9).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al ser un modelo multimodal entrenado con datos web, cabe esperar sesgos de género, etnia y contexto cultural, pero no se documentan.
- Riesgo de alucinación: no se documenta; en tareas de descripción de vídeo en streaming el riesgo de inventar contenido por fotograma es relevante y no hay evaluación publicada de ello.
- Rendimiento en texto puro y en tareas de lenguaje, matemáticas o código: sin benchmarks publicados.
- Idiomas: la lista de idiomas soportados no está declarada; la model card solo existe en inglés y chino.
- Contexto: los 262k tokens son un techo teórico; con vídeo a 30 FPS la ventana se agota en pocos minutos, por lo que el streaming sostenido requiere ventanas deslizantes.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene revisar las licencias de los componentes de visión y del backbone de texto, que no se detallan.
- `custom_code` en transformers: requiere confiar en código remoto al cargar el modelo (`trust_remote_code=True`), lo que implica revisión de seguridad en producción.
- Resultados de la tabla de streaming video no disponibles para verificación.
- Requiere el entorno de evaluación exacto (resoluciones y número de tokens indicados en la tabla, p. ej. TC128×313.600) para reproducir las cifras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Repositorio de código: https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5
- Página del proyecto: https://evolvinglmms-lab.github.io/LLaVA-OneVision-2.5/
- Informe técnico (arXiv): https://arxiv.org/abs/2612.38897
- Página del paper en HF: https://huggingface.co/papers/2612.38897
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
