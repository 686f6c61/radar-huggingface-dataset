# lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct

## Resumen
LLaVA-OneVision-2.5-4B-Instruct (OV2.5-4B) es un modelo multimodal de 4B de parámetros desarrollado por el equipo EvolvingLMMs-Lab (repositorio y model card publicados bajo el perfil lmms-lab-encoder). Su propuesta central es unificar la comprensión de vídeo offline y en streaming con un único conjunto de pesos, permitiendo cambiar de modo mediante `apply_chat_template(..., streaming=True)`. Admite entradas de imagen única, múltiples imágenes y vídeo.

El modelo emplea un vision tower con patch de 16 píxeles y fusión espacial 3×3, lo que produce un token visual por cada bloque de 48×48 píxeles (compresión espacial 9×), y una ventana de contexto de 262 000 tokens. En modo streaming alcanza hasta 30 FPS mediante tokenización basada en códec, y en modo codec aprovecha el coste en bits del codificador para empaquetar las regiones informativas del vídeo en unos pocos lienzos.

Es relevante ahora porque combina en un mismo modelo de 4B tareas que habitualmente requieren arquitecturas separadas (comprensión de vídeo largo, grounding temporal y streaming de baja latencia) y lo hace con licencia Apache 2.0, con resultados competitivos frente a Qwen3.5-4B en benchmarks de vídeo como VideoMME, MVBench o LongVideoBench.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal vision-language (transformers, `llava_onevision2_5`, custom_code); vision tower patch-16 con fusión 3×3 |
| Parametros totales | 5 253 089 792 (metadatos del Hub); denominado "4B" en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262 000 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 10,5 GB) |

## Arquitectura y entrenamiento
El modelo sigue la familia LLaVA-OneVision 2.5, con un vision tower de patch 16 y una capa de fusión espacial 3×3 que reduce la secuencia visual a un token por cada 48×48 píxeles. Esta compresión 9× es lo que permite encajar vídeos largos en el contexto de 262 000 tokens. La inferencia en modo streaming se selecciona con `apply_chat_template(..., streaming=True)` y utiliza ocho tokens de protocolo para decidir, por cada frame, si permanecer en silencio, responder o describir; el resto de la entrada no cambia.

Además del muestreo uniforme de frames, el modo codec utiliza el coste en bits del codificador para seleccionar y empaquetar las regiones informativas del vídeo en un número reducido de lienzos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO; la model card no los detalla. La documentación técnica de referencia es el informe arXiv:2612.38897.

## Capacidades
- Comprensión de imagen única y de múltiples imágenes (pipeline `image-text-to-text`).
- Comprensión de vídeo offline y en streaming con los mismos pesos.
- Streaming de vídeo a plena tasa de frames, hasta 30 FPS, mediante tokenización basada en códec.
- Modo codec para comprimir regiones informativas del vídeo en pocos lienzos.
- Grounding temporal en vídeo (mIoU/mAP en tareas tipo TimeLens y JumpScore).
- Comprensión de vídeo largo con ventana de 262 000 tokens.
- Generación de texto conversacional (tags `conversational`, `text-generation`).
- Capacidad multilingüe: no disponible (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.

## Casos de uso
- Vigilancia y análisis de vídeo en directo: el modo streaming con hasta 30 FPS y los ocho tokens de protocolo permiten decidir frame a frame cuándo permanecer en silencio y cuándo emitir una alerta o descripción, sin procesar el vídeo completo a posteriori.
- Indexado y búsqueda de archivos de vídeo largos: con 262 000 tokens de contexto y compresión 9×, un vídeo de larga duración cabe en una sola ventana, lo que facilita resúmenes y preguntas sobre el contenido completo.
- Grounding temporal y edición automática: las métricas de TimeLens (mIoU/mAP) indican capacidad para localizar el instante exacto de un evento; útil para generar clips o marcas de tiempo en herramientas de edición.
- Análisis de vídeo egocéntrico y de primera persona: los resultados en EgoSchema (79,8-80,0) lo hacen adecuado para asistencia en tareas grabadas desde wearable o cámara corporal.
- Descripción automática de vídeo en modo codec: el empaquetado por coste en bits concentra la información relevante en pocos lienzos, útil para generar subtítulos o descripciones de contenido en pipelines con presupuesto de tokens limitado.
- Asistencia multimodal en aplicaciones de imagen y multi-imagen: el pipeline `image-text-to-text` permite diálogo sobre varias imágenes en un mismo turno, por ejemplo comparación de productos o revisión de capturas.
- Evaluación de modelos de vídeo en investigación: al publicar resultados en VideoMME, MVBench, LongVideoBench o LVBench junto a Qwen3.5-4B, sirve como línea base reproducible para experimentos de comprensión de vídeo.

## Benchmarks y rendimiento
Resultados de vídeo publicados en la model card (OV2.5-4B en modo codec y modo frames frente a Qwen3.5-4B):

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
| TimeLens ActivityNet (mIoU/mAP) | 59,1 | 58,8 | 53,8 |
| TimeLens Charades (mIoU/mAP) | 61,3 | 60,6 | 48,1 |
| TimeLens QVHighlights (mIoU/mAP) | 70,3 | 68,4 | 67,5 |
| JumpScore (mAP) | 85,1 | 82,0 | 33,6 |

La sección de benchmarks de streaming de la model card está truncada en la información disponible; no se han podido extraer sus cifras. Tampoco se han publicado en la información disponible resultados de benchmarks de texto puro (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, los pesos en safetensors ocupan 10,5 GB en el repositorio.
- GPU recomendadas: no especificadas por el autor en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información proporcionada.
- Opciones de despliegue: la model card indica `transformers` con `custom_code` y `llava_onevision2_5`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; la model card afirma soporte de streaming a hasta 30 FPS mediante tokenización basada en códec, sin cifras de latencia medidas.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | VideoMME (sin subs.) | MVBench | LongVideoBench val |
|---|---|---|---|---|---|---|
| LLaVA-OneVision-2.5-4B-Instruct | 5,25B (metadatos Hub) | 262 000 tokens | Apache-2.0 | 71,9 | 75,5 | 71,1 |
| Qwen3.5-4B | No disponible | No disponible | No disponible en la información | 71,7 | 64,0 | 62,7 |

Alternativas adicionales de la misma categoría (modelos multimodales de ~4B): no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias
- No se detallan sesgos conocidos, composición del dataset ni procesos de alineación, por lo que el riesgo de sesgo y alucinación no puede evaluarse con los datos disponibles.
- Riesgo de alucinación en descripciones de vídeo y grounding temporal: no se reportan tasas de error ni evaluaciones de fiabilidad.
- Idiomas soportados: no disponible; no hay garantía explícita de rendimiento multilingüe.
- La ventana de 262 000 tokens es amplia, pero el coste de tokens visuales crece con la longitud y fps del vídeo; el propio modo codec se presenta como mitigación.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de dependencias con `custom_code` y del vision tower subyacente.
- El modelo requiere `trust_remote_code` en `transformers` (tag `custom_code`), lo que implica ejecutar código del repositorio.
- Los benchmarks publicados están centrados en vídeo; el rendimiento en tareas de texto puro y en imagen fija no se documenta en la model card.
- La model card advierte de que la sección de benchmarks de streaming está incompleta en la copia disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lmms-lab-encoder/LLaVA-OneVision-2.5-4B-Instruct
- Repositorio GitHub: https://github.com/EvolvingLMMs-Lab/LLaVA-OneVision-2.5
- Página del proyecto: https://evolvinglmms-lab.github.io/LLaVA-OneVision-2.5/
- Informe técnico (arXiv): https://arxiv.org/abs/2612.38897
- Papers en Hugging Face: https://huggingface.co/papers/2612.38897
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
