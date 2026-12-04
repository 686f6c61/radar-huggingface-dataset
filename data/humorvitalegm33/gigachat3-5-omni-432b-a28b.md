# humorvitalegm33/GigaChat3.5-Omni-432B-A28B

## Resumen

GigaChat 3.5 Omni es un modelo multimodal any-to-any de tipo Mixture-of-Experts desarrollado por el equipo de GigaChat (Sber). Acepta cualquier combinación de texto, imágenes, audio y vídeo con su pista de sonido, y responde en texto. Se trata de la variante multimodal del modelo de lenguaje GigaChat 3.5 Ultra, del que hereda el backbone lingüístico de 432.000 millones de parámetros totales con 28.000 millones activos por token.

El modelo combina una arquitectura híbrida de atención (Multi-head Latent Attention más capas de atención lineal GatedDeltaNet) con tres cabezas MTP para decodificación especulativa, y una longitud de contexto de 131.000 tokens. Incorpora dos codificadores externos: un InternViT de 300 millones de parámetros para imágenes y fotogramas de vídeo, y un codificador GigaAM para audio sobre características log-mel de 64 bins a 16 kHz.

Su relevancia radica en el procesamiento conjunto y alineado temporalmente de vídeo y audio (fotogramas muestreados a 1 fps con su banda sonora intercalada), una capacidad poco frecuente en modelos abiertos de esta escala. El checkpoint publicado es una cuantización FP8 con cuantización por bloques de 128 × 128, pensada para inferencia con SGLang, con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: MLA + GatedDeltaNet (atención lineal), GatedNorm, 3 cabezas MTP |
| Parámetros totales | 433.568.418.560 (≈432B) |
| Parámetros activos | 28B |
| Longitud de contexto | 131K tokens |
| Tipos de cuantización | FP8 (bloques 128 × 128); codificadores de visión y audio y sus proyectores en BF16 |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint FP8 para SGLang) |

## Arquitectura y entrenamiento

El modelo emplea un backbone lingüístico MoE con 432B parámetros totales y 28B activos, construido sobre la arquitectura híbrida de GigaChat 3.5: capas de Multi-head Latent Attention (MLA) combinadas con capas de atención lineal GatedDeltaNet, normalización GatedNorm y tres cabezas MTP (multi-token prediction) que habilitan decodificación especulativa. El contexto soportado es de 131K tokens.

La entrada multimodal se gestiona mediante dos codificadores. Para imágenes y fotogramas de vídeo se usa un InternViT de 300M parámetros con entrada de 448 × 448; cada imagen se convierte en una miniatura más hasta seis tiles de su lienzo de mejor ajuste, con 256 tokens por tile. En vídeo, el primer fotograma retiene 256 tokens y los posteriores unos 77 de media en promedio. Para audio se emplea un codificador GigaAM sobre características log-mel de 64 bins a 16 kHz, con un adaptador que produce 6,25 tokens por segundo de audio. En el caso de vídeo con banda sonora, los fotogramas se muestrean a 1 fps (hasta 512 fotogramas), cada uno con su marca temporal seguida de su porción de audio, de modo que el modelo percibe imagen y sonido en orden temporal. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Comprensión y generación de texto con razonamiento de contexto largo (131K tokens).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y razonamiento sobre documentos y escenas.
- Comprensión de vídeo con banda sonora integrada: análisis temporal conjunto de imagen y audio.
- Comprensión de audio: reconocimiento de habla, respuesta a preguntas sobre audio y localización temporal de eventos.
- Localización temporal de eventos en clips de hasta 10 minutos (mIoU).
- Soporte de tool calling y function calling.
- Capacidad multilingüe limitada a ruso e inglés.
- Salida exclusivamente en texto (entrada any-to-any, salida texto).
- Decodificación especulativa mediante cabezas MTP.

## Casos de uso

- Análisis de reuniones y videollamadas: el modelo puede procesar el vídeo con su pista de audio a 1 fps y responder preguntas sobre lo dicho y mostrado, gracias a la alineación temporal entre fotogramas y sonido y a su contexto de 131K tokens.
- Moderación y auditoría de contenido audiovisual: la localización temporal de eventos (mIoU de 48,54 en clips de hasta 10 minutos) permite señalar el intervalo exacto de un suceso en un vídeo, útil para revisión de material subido a plataformas.
- Transcripción y análisis de audio en ruso: con un 78,45 de precisión en RuBQ hablado, es adecuado para asistentes de voz y atención al cliente en ruso donde se requiera comprender preguntas habladas.
- Asistencia sobre documentación visual: su codificación de imágenes en miniatura más tiles permite responder preguntas sobre capturas, gráficos y documentos escaneados en flujos de soporte técnico.
- Indexación semántica de archivos multimedia: combinando audio y vídeo, puede generar descripciones y metadatos enriquecidos para motores de búsqueda internos sobre grandes volúmenes de grabaciones.
- Automatización con herramientas: gracias al soporte de function calling, puede integrarse en agentes que, a partir de una entrada de audio o vídeo, invoquen APIs externas (calendario, ticketing, bases de datos) en pipelines de automatización.
- Control de calidad en medios: detección de discrepancias entre lo mostrado y lo narrado en un vídeo, aprovechando la ablación que muestra mejores resultados con imagen y audio conjuntos que con cada modalidad por separado.

## Benchmarks y rendimiento

Vídeo con banda sonora:

| Tarea | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | MiMo-V2.6-Pro | WeMM-Video (FP8) |
|---|---:|---:|---:|---:|
| Daily-Omni | 81,04 | 72,01 | 68,34 | 81,79 |
| WorldSense | 56,97 | 54,51 | 52,08 | 58,51 |
| Video-MME (con audio) | 80,74 | 76,11 | 76,70 | 82,30 |
| Video-MME v2 | 25,92 | 18,39 | 23,26 | 22,36 |
| Media | 61,17 | 55,26 | 55,10 | 61,24 |

Audio:

| Tarea | Métrica | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | MiMo-V2.6-Pro | Ming-3.0-audio-flash |
|---|---|---:|---:|---:|---:|
| MMAU test-mini | acc | 78,50 | 77,10 | 78,60 | 73,00 |
| MMAU-Pro | acc | 65,85 | 62,49 | 64,42 | 64,49 |
| MMAR | acc | 69,92 | 72,54 | 71,43 | 71,13 |
| MMSU | acc | 73,83 | 71,77 | 72,28 | 53,35 |
| MMLU (hablado) | acc | 79,39 | 73,95 | 75,17 | 67,80 |
| Big Bench Audio (media de 4) | acc | 77,20 | 65,00 | 77,20 | 73,60 |
| RuBQ (hablado, ru) | acc | 78,45 | 42,66 | 27,09 | 52,15 |
| DCASE 2026 audio QA | acc | 67,62 | 56,23 | 60,02 | 34,50 |
| Localización temporal, ≤ 10 min | mIoU | 48,54 | 0,85 | 18,16 | 3,03 |

Imagen:

| Benchmark | GigaChat 3.5 Omni | Qwen3-Omni-30B-A3B | Qwen3.5-397B-A17B | DeepSeek V4.1 Flash | Qwen3.8-27B NT | Gemma 4-31B NR |
|---|---:|---:|---:|---:|---:|---:|
| MMMU val | 65,33 | 61,00 | 64,33 | 65,78 | 60,56 | 64,11 |
| MMStar Hybrid | 75,57 | 71,52 | 79,91 | 77,60 | 74,57 | 72,95 |

No se han publicado en la información disponible resultados de benchmarks de texto puro (MMLU, HumanEval, GSM8K) ni del resto de la tabla de imagen, que aparece truncada en la model card.

## Requisitos de hardware

- El checkpoint FP8 ocupa 437 GB en disco; la inferencia requiere al menos esa cantidad de memoria de GPU más overhead de activaciones y KV cache, por lo que no cabe en GPU de consumo.
- GPU recomendadas: clústeres de H100 (80 GB) o H200 (141 GB) en configuración multi-GPU; un único nodo de 8 × H100 de 80 GB cubre el peso del modelo y deja margen para contexto.
- No es viable en RTX 4090 ni en GPUs de consumo por tamaño y por el soporte FP8 requerido.
- Despliegue: el repositorio está preparado para SGLang (ver sección de uso de la model card). Otros motores no se mencionan en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Modalidades |
|---|---|---|---|---|---|
| GigaChat 3.5 Omni | 432B | 28B | 131K | MIT | texto, imagen, vídeo, audio |
| Qwen3-Omni-30B-A3B | 30B | 3B | no disponible | no disponible | texto, imagen, vídeo, audio |
| MiMo-V2.6-Pro | no disponible | no disponible | no disponible | no disponible | texto, imagen, vídeo, audio |
| WeMM-Video (FP8) | 35B | 3B | 131K | no disponible | vídeo con audio |

En rendimiento multimodal, GigaChat 3.5 Omni supera a Qwen3-Omni-30B-A3B y a MiMo-V2.6-Pro en la media de vídeo con audio y en la mayoría de pruebas de audio, y queda ligeramente por debajo de WeMM-Video en tres de las cuatro tareas de vídeo, aunque lo supera en Video-MME v2. Su ventaja más marcada está en audio en ruso (RuBQ hablado: 78,45 frente a 42,66 y 27,09) y en localización temporal (48,54 mIoU frente a 0,85 y 18,16).

## Limitaciones y advertencias

- Idiomas: solo ruso e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Salida únicamente en texto: no genera imágenes, audio ni vídeo pese a la etiqueta any-to-any.
- Riesgo de alucinación inherente a modelos generativos, especialmente en descripciones de vídeo largo y en respuestas sobre audio poco claro.
- El repositorio es una réplica alojada por un usuario (humorvitalegm33) con 33 descargas y 0 likes; el checkpoint original procede de ai-sage. Conviene verificar la integridad y procedencia antes de usarlo en producción.
- Requiere SGLang y soporte FP8; no hay indicación de disponibilidad de GGUF ni de cuantizaciones de menor precisión para hardware más modesto.
- La licencia MIT permite uso comercial, pero el autor del repositorio no es el desarrollador original; verificar los términos del checkpoint fuente.
- La model card aparece truncada en la sección de imagen, por lo que faltan datos de benchmarks visuales.
- El contexto de 131K tokens con vídeo a 512 fotogramas y audio puede saturar la ventana en clips largos; la propia model card limita el muestreo a 1 fps.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/humorvitalegm33/GigaChat3.5-Omni-432B-A28B
- Modelo base de lenguaje: https://huggingface.co/ai-sage/GigaChat3.5-432B-A28B
- Codificador de audio GigaAM: https://github.com/salute-developers/GigaAM
- WeMM-Video Instruct FP8 (comparativa): https://huggingface.co/tencent/WeMM-Video-35BA3B-FP8
