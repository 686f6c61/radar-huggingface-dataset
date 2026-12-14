# lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct

## Resumen

LLaVA-OneVision-2.5-4B-Instruct es un modelo vision-lenguaje (VLM) de 4B parámetros desarrollado por el equipo lmms-lab-encoder, dentro de la línea LLaVA-OneVision. Está diseñado para tareas de comprensión de imagen única, múltiples imágenes y vídeo, con una novedad destacada: soporta tanto inferencia offline clásica como **streaming de vídeo**, donde los fotogramas llegan uno a uno y el modelo decide en cada paso si permanecer en silencio o responder.

El modelo combina un tower de visión con patch-16 y fusión 3×3 que logra una compresión espacial de 9× (un token visual por cada 48×48 píxeles), lo que permite procesar vídeos largos dentro de una ventana de contexto de 262k tokens. Además incorpora un modo "codec" que utiliza el coste de bits del codificador para empaquetar las regiones informativas del vídeo en unos pocos lienzos, y un esquema de ocho tokens de protocolo para las decisiones por fotograma en modo streaming.

Es relevante ahora porque unifica en un solo conjunto de pesos y una sola plantilla de chat los modos offline y streaming, algo poco común en modelos de esta escala, y ofrece licencia Apache 2.0 con pesos en safetensors. Los resultados publicados en benchmarks de vídeo (VideoMME, MVBench, LongVideoBench, TimeLens, entre otros) lo sitúan por delante de alternativas de tamaño similar como Qwen3.5-4B en varias tareas de vídeo y grounding temporal.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal tipo LLaVA-OneVision (tower de visión patch-16 con fusión 3×3 + LLM; detalles internos del LLM no disponibles) |
| Parámetros totales | 5.253.089.792 (metadatos del Hub); el nombre comercial indica 4B |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262k tokens (según la model card) |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 10,5 GB) |

## Arquitectura y entrenamiento

La model card describe un modelo vision-lenguaje para entrada de imagen única, múltiples imágenes y vídeo. El componente de visión es un tower con patch-16 y fusión 3×3 que produce un token visual por cada 48×48 píxeles, lo que supone una compresión espacial de 9× y permite encajar vídeos largos en el contexto de 262k tokens. El modelo soporta dos modos de procesamiento de vídeo: muestreo uniforme de fotogramas y un modo *codec* que emplea el coste de bits del codificador para empaquetar las regiones informativas del vídeo en unos pocos lienzos.

En cuanto a la modalidad streaming, el modelo está entrenado para recibir fotogramas de uno en uno y decidir en cada paso si permanecer en silencio, responder o generar una descripción. Esta decisión se controla mediante ocho tokens de protocolo y se activa con `apply_chat_template(..., streaming=True)`, sin cambiar el resto de la entrada. No se proporcionan en la información disponible datos sobre número de tokens de entrenamiento, composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la arquitectura interna del LLM base.

## Capacidades

- Comprensión de imagen única y de múltiples imágenes.
- Comprensión de vídeo offline con muestreo uniforme de fotogramas.
- Comprensión de vídeo en modo *codec*, empaquetando regiones informativas según el coste de bits.
- Streaming de vídeo: procesamiento fotograma a fotograma con decisión por paso de permanecer en silencio, responder o describir.
- Grounding temporal en vídeo (métricas mIoU/mAP en benchmarks TimeLens y JumpScore).
- Comprensión de vídeo largo gracias al contexto de 262k tokens y la compresión espacial de 9×.
- Generación de texto conversacional (pipeline `image-text-to-text`, etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales: modo streaming con tokens de protocolo; no se mencionan visión de audio ni modo thinking.

## Casos de uso

- **Vigilancia y análisis de vídeo en tiempo real**: el modo streaming permite alimentar fotogramas uno a uno y que el modelo decida cuándo emitir una alerta o descripción, lo que encaja en pipelines de cámaras donde no interesa generar texto en cada fotograma.
- **Resumen y búsqueda en vídeos largos**: con 262k tokens de contexto y compresión 9×, el modelo puede procesar vídeos de larga duración (hasta cientos o miles de fotogramas según el benchmark) para responder preguntas sobre su contenido, como en tareas de LongVideoBench o LVBench.
- **Grounding temporal en edición y postproducción**: los resultados en TimeLens (mIoU/mAP) indican que puede localizar eventos concretos en el tiempo, útil para generar marcas de corte o índices de escenas automáticamente.
- **Análisis de vídeo egocéntrico**: los resultados en EgoSchema subset (80,0 en modo frames) lo hacen adecuado para aplicaciones de primera persona, como asistencia en grabaciones de acción o wearable.
- **Comprensión de documentos con múltiples imágenes**: al soportar multi-imagen, puede emplearse para responder preguntas sobre conjuntos de capturas, diapositivas o páginas escaneadas en una misma conversación.
- **Modo codec para transmisión con ancho de banda limitado**: en escenarios donde el vídeo se codifica con un códec estándar, el modo codec aprovecha el coste de bits para priorizar regiones informativas, reduciendo el número de tokens visuales necesarios.
- **Asistente conversacional multimodal**: con la etiqueta `conversational` y pipeline `image-text-to-text`, puede integrarse en chats que combinen texto e imágenes en múltiples turnos.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan OV2.5-4B en modo codec y modo frames frente a Qwen3.5-4B:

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
| LVBench | 61,6 | 62,0 | 56,5 |
| MLVU dev | 77,1 | 75,3 | 73,8 |
| LongVideoBench val | 71,1 | 69,0 | 62,7 |
| VideoEval-Pro | 64,6 | 64,4 | 62,8 |
| TimeLens ActivityNet | 59,1 | 58,8 | 53,8 |
| TimeLens Charades | 61,3 | 60,6 | 48,1 |
| TimeLens QVHighlights | 70,3 | 68,4 | 67,5 |

La model card incluye además la fila JumpScore (mAP), pero el valor queda truncado en la información proporcionada y no puede reproducirse. No se han publicado en la información disponible resultados de benchmarks de imagen o de texto puro (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- **VRAM estimada para inferencia**: el repo pesa 10,5 GB en safetensors (parámetros totales 5.253.089.792). En precisión completa (fp32) serían unos 21 GB; en bf16/fp16, unos 10,5 GB solo de pesos, más overhead de activaciones y caché KV para contexto largo. Con cuantización de 8 bits o 4 bits podría reducirse a rangos aproximados de 5-6 GB y 3-4 GB respectivamente, aunque no se proporcionan cifras oficiales de cuantización.
- **GPU recomendadas**: no disponibles en la información proporcionada. Por tamaño de pesos, cabría esperar que una GPU consumer de 16-24 GB (por ejemplo RTX 4090) pueda ejecutar bf16 con contexto moderado, y GPUs de datacenter (A100, H100) para contextos de 262k tokens; estas estimaciones no están confirmadas por la model card.
- **Cabe en consumer GPU**: no confirmado oficialmente; por el tamaño de los pesos (10,5 GB en safetensors) es plausible en GPUs de 16 GB o más en bf16, y en GPUs de 8-12 GB con cuantización, pero requiere verificación.
- **Opciones de despliegue**: la librería indicada es `transformers` con `custom_code`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| LLaVA-OneVision-2.5-4B-Instruct | 4B (5,25B en metadatos) | 262k | Apache 2.0 | MVBench 75,5; LongVideoBench 71,1; TimeLens Charades 61,3 (codec) |
| Qwen3.5-4B | 4B (según nombre) | No disponible | No disponible | MVBench 64,0; LongVideoBench 62,7; TimeLens Charades 48,1 |
| Alternativas adicionales | No disponible | No disponible | No disponible | No disponible |

La única comparativa directa publicada en la model card es frente a Qwen3.5-4B, con ventaja de OV2.5-4B en la mayoría de benchmarks de vídeo y grounding temporal, salvo en VideoMME con subtítulos y TOMATO (modo codec). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF/DPO, lo que dificulta evaluar sesgos y alineación.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo VLM, puede generar descripciones plausibles pero incorrectas de imágenes o vídeos.
- El contexto de 262k tokens es amplio, pero el coste de atención y memoria crece con la longitud; en vídeos muy largos el rendimiento puede degradarse (los benchmarks muestran configuraciones variables de fotogramas y resolución).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes base del LLM y del tower de visión, no detallados aquí.
- La etiqueta `custom_code` implica que la carga requiere `trust_remote_code=True` en transformers, con el riesgo de seguridad asociado a ejecutar código del repositorio.
- El modo streaming depende de tokens de protocolo específicos y de la plantilla de chat; cambios en la plantilla o en el pipeline pueden romper el comportamiento.
- No se han publicado resultados de benchmarks de imagen o de texto puro en la información disponible, por lo que su rendimiento en esas tareas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- GitHub del proyecto: https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5
- Página del proyecto: próximamente (según la model card)
- Informe técnico: próximamente (según la model card)
