# ai-sage/GigaChat3.5-Omni-432B-A28B

## Resumen

GigaChat 3.5 Omni es un modelo multimodal any-to-any desarrollado por ai-sage (Sber). Se trata de la variante omnicanal de GigaChat 3.5 Ultra: acepta cualquier combinacion de texto, imagenes, audio y video con su banda sonora, y responde en texto. Es un modelo de mezcla de expertos (MoE) con 433.568.418.560 parametros totales y 28B parametros activos, construido sobre la arquitectura hibrida de GigaChat 3.5, que combina atencion latente multi-cabeza (MLA) con capas de atencion lineal GatedDeltaNet, GatedNorm y tres cabezas MTP para decodificacion especulativa.

El modelo resuelve el problema de procesar entradas heterogeneas de forma conjunta y en orden temporal: los fotogramas de video se muestrean a 1 fps (hasta 512 fotogramas), cada uno con su marca de tiempo, y van seguidos de su porcion correspondiente de la banda sonora, de modo que el modelo ve y escucha el video en secuencia. Soporta una longitud de contexto de 131.000 tokens y esta orientado a tareas de comprension audiovisual, razonamiento multimodal, tool calling y uso en agentes.

Es relevante ahora porque compite directamente con modelos omnicanal como Qwen3-Omni-30B-A3B, MiMo-V2.6-Pro y WeMM-Video, y lo hace con licencia MIT, lo que facilita su adopcion comercial. El checkpoint publicado esta en FP8 con cuantizacion por bloques de 128 × 128, pensado para inferencia con SGLang, y mantiene los codificadores de vision y audio y sus proyectores en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con arquitectura hibrida GigaChat 3.5: MLA + capas de atencion lineal GatedDeltaNet, GatedNorm y 3 cabezas MTP |
| Parametros totales | 433.568.418.560 (aproximadamente 432B) |
| Parametros activos | 28B |
| Longitud de contexto | 131.000 tokens |
| Tipos de cuantizacion | FP8 (cuantizacion por bloques 128 × 128); codificadores de vision y audio y proyectores en BF16 |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint FP8 para SGLang) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura hibrida de GigaChat 3.5: el modelo de lenguaje combina atencion latente multi-cabeza (MLA) con capas de atencion lineal GatedDeltaNet, complementadas con GatedNorm y tres cabezas MTP (multi-token prediction) que habilitan decodificacion especulativa. Esta combinacion busca reducir el coste computacional del contexto largo (131.000 tokens) manteniendo la calidad de atencion completa en las capas donde es necesaria.

Dos codificadores alimentan el modelo de lenguaje. Para imagenes y fotogramas de video se usa un codificador InternViT de 300M parametros con entrada de 448 × 448: una imagen se convierte en una miniatura mas hasta seis teselas de su lienzo de mejor ajuste, con 256 tokens cada una; el primer fotograma de video retiene 256 tokens y los posteriores unos 77 tokens de media. Para audio se emplea un codificador GigaAM sobre caracteristicas log-mel de 64 bins a 16 kHz, con un adaptador que produce 6,25 tokens por segundo de audio. El video con banda sonora se procesa muestreando fotogramas a 1 fps (hasta 512), cada uno con su marca de tiempo seguido de su parte proporcional de audio, de forma que el modelo recibe la informacion audiovisual intercalada en orden temporal.

La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se especifican los datos de entrenamiento de los codificadores.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas de texto, imagen, audio y video.
- Comprension de video con banda sonora: procesa fotogramas y audio de forma intercalada y en orden temporal (hasta 512 fotogramas a 1 fps).
- Comprension de audio: respuesta a preguntas sobre audio, razonamiento acustico, localizacion temporal de eventos en clips de hasta 10 minutos.
- Comprension de imagenes: MMMU, MMStar y MMBench entre los benchmarks evaluados.
- Soporte de tool calling y function calling (etiquetas del repositorio: tool-use, function-calling).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: ruso e ingles, con rendimiento destacado en ruso hablado (RuBQ spoken).
- Decodificacion especulativa mediante tres cabezas MTP.
- Contexto largo de 131.000 tokens para documentos, videos largos o conversaciones extensas.

## Casos de uso

- Analisis de reuniones y videoconferencias: el modelo puede procesar la pista de video y el audio de una reunion (hasta 512 fotogramas con su banda sonora) y generar resumenes, actas o respuestas a preguntas sobre lo discutido, gracias a la intercalacion temporal de fotogramas y audio y a su contexto de 131.000 tokens.
- Moderacion de contenido audiovisual: clasificacion de videos por contenido visual y sonoro simultaneamente, aprovechando la capacidad de localizacion temporal de eventos en clips de hasta 10 minutos.
- Atencion al cliente por voz: transcripcion y comprension de audio entrante en ruso o ingles, con respuesta en texto, adecuado por su rendimiento en benchmarks de audio hablado (MMLU spoken 79,39; RuBQ spoken 78,45).
- Asistentes con acceso a herramientas: integracion en agentes que combinan tool calling con entrada multimodal (por ejemplo, un agente que recibe una captura de pantalla y un audio y decide que API invocar).
- Analisis de documentos con imagenes y audio adjunto: procesamiento de informes con graficos, tablas e imagenes junto con notas de voz, usando el codificador InternViT y el contexto largo.
- Investigacion en comprension audiovisual: evaluacion y experimentacion con modelos any-to-any en entornos de investigacion, favorecido por la licencia MIT y la disponibilidad del checkpoint FP8 para SGLang.
- Indexado y busqueda semantica de archivos multimedia: generacion de descripciones textuales de videos y audios para pipelines de recuperacion de informacion.

## Benchmarks y rendimiento

### Video con banda sonora

| Tarea | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | MiMo-V2.6-Pro | WeMM-Video (FP8) |
|---|---|---|---|---|
| Daily-Omni | 81,04 | 72,01 | 68,34 | **81,79** |
| WorldSense | 56,97 | 54,51 | 52,08 | **58,51** |
| Video-MME (con banda sonora) | 80,74 | 76,11 | 76,70 | **82,30** |
| Video-MME v2 | **25,92** | 18,39 | 23,26 | 22,36 |
| **Media** | 61,17 | 55,26 | 55,10 | **61,24** |

### Ablacion de entrada de video

| Tarea | Fotogramas + audio | Solo audio | Solo fotogramas |
|---|---|---|---|
| Daily-Omni | 81,04 | 63,74 | 63,16 |
| WorldSense | 56,97 | 48,01 | 46,78 |
| Video-MME | 80,74 | 68,52 | 73,07 |
| Video-MME v2 | 25,92 | 15,05 | 16,96 |

### Audio

| Tarea | Metrica | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | MiMo-V2.6-Pro | Ming-3.0-audio-flash |
|---|---|---|---|---|---|
| MMAU test-mini | acc | 78,50 | 77,10 | **78,60** | 73,00 |
| MMAU-Pro | acc | **65,85** | 62,49 | 64,42 | 64,49 |
| MMAR | acc | 69,92 | **72,54** | 71,43 | 71,13 |
| MMSU | acc | **73,83** | 71,77 | 72,28 | 53,35 |
| MMLU (spoken) | acc | **79,39** | 73,95 | 75,17 | 67,80 |
| Big Bench Audio (media de 4 tareas) | acc | **77,20** | 65,00 | **77,20** | 73,60 |
| RuBQ (spoken, ru) | acc | **78,45** | 42,66 | 27,09 | 52,15 |
| DCASE 2026 audio QA | acc | **67,62** | 56,23 | 60,02 | 34,50 |
| Localizacion temporal, ≤ 10 min | mIoU | **48,54** | 0,85 | 18,16 | 3,03 |

### Imagen

| Benchmark | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | Qwen3.5-397B-A17B | DeepSeek V4.1 Flash | Qwen3.8-27B NT | Gemma 4-31B NR |
|---|---|---|---|---|---|---|
| MMMU val | 65,33 | 61,00 | 64,33 | **65,78** | 60,56 | 64,11 |
| MMStar Hybrid | 75,57 | 71,52 | **79,91** | 77,60 | 74,57 | 72,95 |
| MMBench | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de MMBench estan truncados en la informacion disponible. En los benchmarks de video, todos los modelos usan las mismas preguntas y prompts; GigaChat 3.5 Omni y MiMo-V2.6-Pro ven 1 fps hasta 512 fotogramas con la banda sonora completa, Qwen3-Omni ve 2 fps hasta 768 fotogramas (192 en Video-MME) con el audio como entrada separada, y WeMM-Video se evaluo con fotogramas y banda sonora completa, 2 fps objetivo, hasta 128 fotogramas, decodificacion greedy y contexto de 131.072 tokens.

## Requisitos de hardware

- El checkpoint publicado esta en FP8 con cuantizacion por bloques de 128 × 128; el tamano del repositorio es de 437 GB, por lo que la inferencia requiere un nodo con memoria agregada suficiente para alojar los pesos FP8.
- No cabe en GPU de consumo: los 437 GB de pesos FP8 superan con creces los 24 GB de una RTX 4090 o los 32 GB de una RTX 5090. Se requiere un despliegue multi-GPU en hardware de centro de datos (A100 80 GB, H100 80 GB, H200, etc.).
- El numero exacto de GPUs necesarias no se especifica en la informacion disponible; como referencia, 437 GB de pesos FP8 requieren al menos 6 aceleradores de 80 GB solo para los pesos, mas memoria para KV cache y activaciones.
- Opciones de despliegue: el checkpoint esta preparado para SGLang (asi lo indica la model card). No se mencionan soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Punto fuerte |
|---|---|---|---|---|---|
| GigaChat 3.5 Omni | 432B | 28B | 131K | MIT | Mejor media en video con audio (61,17) y localizacion temporal (48,54 mIoU) |
| Qwen3-Omni-30B-A3B | 30B | 3B | no disponible | no disponible | Menor tamano; mejor en MMAR (72,54) |
| MiMo-V2.6-Pro | no disponible | no disponible | no disponible | no disponible | Competitivo en MMAU (78,60) y Big Bench Audio (77,20) |
| WeMM-Video (FP8) | 35B | 3B | 131.072 | no disponible | Mejor en Daily-Omni, WorldSense y Video-MME |

GigaChat 3.5 Omni destaca en Video-MME v2 (25,92 frente a 18,39 de Qwen3-Omni y 23,26 de MiMo), en RuBQ hablado en ruso (78,45 frente a 42,66 y 27,09) y en localizacion temporal (48,54 mIoU frente a 0,85 y 18,16). WeMM-Video obtiene mejores resultados en tres de las cuatro tareas de video con audio, pero GigaChat 3.5 Omni lidera en Video-MME v2. La licencia MIT es una ventaja frente a los modelos comparados, cuya licencia no se detalla en la informacion disponible.

## Limitaciones y advertencias

- Idiomas: solo ruso e ingles declarados; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: no se documenta en la model card; como en cualquier modelo generativo, es un riesgo a mitigar en produccion, especialmente en tareas de audio y video donde la evidencia es parcial.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- El checkpoint publicado es FP8 con cuantizacion por bloques; la calidad puede diferir de los pesos originales en BF16, aunque los codificadores y proyectores se mantienen en BF16.
- El despliegue esta orientado a SGLang; no se documentan otras rutas de inferencia.
- El contexto de 131.000 tokens es amplio pero finito: videos muy largos (mas de 512 fotogramas a 1 fps, es decir, mas de unos 8,5 minutos a esa tasa) requieren muestreo o truncado.
- La resolucion de imagen esta limitada a 448 × 448 en el codificador InternViT, con hasta seis teselas por imagen.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones de los componentes de terceros (InternViT, GigaAM) no detalladas en la informacion disponible.
- No se han publicado datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO), lo que dificulta evaluar la procedencia y los sesgos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/ai-sage/GigaChat3.5-Omni-432B-A28B
- Modelo base (GigaChat 3.5 Ultra): https://huggingface.co/ai-sage/GigaChat3.5-432B-A28B
- Codificador de audio GigaAM: https://github.com/salute-developers/GigaAM
- Checkpoint WeMM-Video Instruct FP8 (comparativa): https://huggingface.co/tencent/WeMM-Video-35BA3B-FP8
