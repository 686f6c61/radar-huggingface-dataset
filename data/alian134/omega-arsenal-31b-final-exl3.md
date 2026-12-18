# Alian134/Omega-Arsenal-31B-Final-EXL3

## Resumen

Omega-Arsenal-31B-Final-EXL3 es una cuantización EXL3 (formato de ExLlamaV3) del modelo ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario Alian134. Se trata de una variante cuantizada a 2,88 bpw (rama principal) y 2,70 bpw (rama secundaria) diseñada específicamente para caber en GPUs de 16 GB de VRAM, incluyendo el tower de visión en 6,00 bpw. El modelo base pertenece a la familia Gemma 4 y está orientado a roleplay, narrativa creativa y casos de uso sin alineación restrictiva (etiqueta "unaligned").

La relevancia de esta ficha radica en que demuestra una receta de cuantización agresiva pero medida con métricas de divergencia KL y auditorías de contexto largo, algo poco habitual en cuantizaciones comunitarias. El autor documenta límites de contexto reales según el modo de caché KV, el tamaño de chunk y la activación de visión, lo que permite planificar despliegues en hardware de consumo con expectativas realistas.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en safetensors para la librería exllamav3, y está marcado como no apto para todas las audiencias por su orientación a contenido NSFW y roleplay.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (Gemma 4, proporción 5:1 entre atención local sliding-window y atención global) |
| Parametros totales | 7.623.913.708 según metadatos del Hub (el nombre del modelo indica 31B; no disponible la discrepancia exacta) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 77.897 tokens en auditoría de haystack (2.70bpw, cache_mode 6,4, sin visión); límites prácticos de 20k a 73k según modo y VRAM |
| Tipos de cuantizacion | EXL3 a 2,88 bpw y 2,70 bpw; head en 8 bits; embeddings en BF16 sin pérdida; vision tower en 6,00 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / EXL3) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 31B, un transformer con arquitectura de atención híbrida 5:1: cincuenta capas con atención local de ventana deslizante y diez capas con atención global. La cuantización EXL3 aplica un perfilado de sensibilidad basado en la atribución de sensibilidad de Gemma 4 (min_k = 2.0, head_bits = 8) y un bloqueo manual de diez capas de atención global para proteger los cuellos de botella de razonamiento. El dataset de calibración consta de 360 filas de 8.192 tokens (2.949.120 tokens) mezclando roleplay multi-turno, ficción creativa, fichas de personaje, diálogo y lógica.

La receta de cuantización incluye: media de 2,88 bpw o 2,70 bpw excluyendo la cabeza, cabeza lm_head en 8 bits para preservar márgenes de probabilidad, embeddings en BF16 sin pérdida (0 MB de VRAM en ExLlamaV3) y vision tower a 6,00 bpw. El autor justifica VB6 frente a VB4 y VB8 mediante similitud coseno, RMSE y SQNR medidos sobre embeddings SigLIP (Gemma4VisionModel): VB6 obtiene 0,996350 de similitud coseno y 21,34 dB de SQNR, frente a 0,952367 y 10,23 dB de VB4, con 5k tokens más de contexto que VB8 en 16 GB. No se documenta el proceso de entrenamiento del modelo base (número de tokens, RLHF/DPO), solo la cuantización.

## Capacidades

- Generación de texto y narrativa creativa, con orientación específica a roleplay multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) desactivable mediante enable_thinking: false; el autor advierte de que con el pensamiento desactivado la aritmética mental puede fallar sin borrador.
- Capacidad de visión mediante vision tower Gemma4VisionModel cuantizado a VB6 (6,00 bpw).
- Seguimiento de instrucciones y restricciones de formato a lo largo de contextos largos (auditorías de hasta 77.897 tokens con seis pistas enlazadas y distractores).
- Recuperación de información en contextos extensos (haystack de una sola pasada sobre texto de Moby-Dick).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el modo de pensamiento y las auditorías de restricciones sugieren cierta capacidad, pero no se detalla.

## Casos de uso

- Roleplay y narrativa interactiva de largo alcance: el modelo está calibrado con diálogo y ficción, y sostiene hasta 68k tokens en conversaciones de 12 turnos manteniendo pistas enterradas y restricciones de formato, lo que lo hace adecuado para personajes persistentes con memoria extensa.
- Generación creativa asistida en local: con 12,1-12,8 GB de pesos GPU cabe en tarjetas de 16 GB, permitiendo escribir ficción o guiones sin depender de APIs externas.
- Procesamiento de documentos largos con recuperación de pistas: la auditoría de haystack de 77.897 tokens con seis pistas enlazadas y números señuelo demuestra capacidad para tareas de extracción de información en textos extensos.
- Análisis de imágenes con contexto acotado: activando el vision tower (VB6) se dispone de 20k-33k tokens de contexto según modo, suficiente para descripción de imágenes, OCR o diálogo sobre capturas en GPUs de 16 GB.
- Evaluación de cuantizaciones y despliegues EXL3: el modelo sirve como caso de estudio reproducible de cuantización agresiva con métricas KLD, útil para investigadores que comparan formatos GGUF frente a EXL3.
- Despliegue en estaciones de trabajo con tabbyAPI: la model card incluye ajustes concretos (chunk_size 2048, cache_mode 6,4, vision_offload false, EXL3_QC_STAGING=0) para maximizar contexto en Windows WDDM.
- Experimentación con modelos sin alineación restrictiva: para proyectos de investigación sobre comportamiento de modelos "unaligned" en entornos controlados.

## Benchmarks y rendimiento

| Formato / Cuantizacion | Bitrate efectivo | Pesos de texto en GPU | KLD 8-Row (65.528 tok) | Encaje en 16 GB VRAM |
|---|---|---|---|---|
| 2.88bpw (EXL3) | 2,88 bpw | 12,8 GB | 0,365981 | Cabe (40k-53k ctx) |
| 2.70bpw (EXL3) | 2,70 bpw | 12,1 GB | 0,414886 | Cabe (61k-73k ctx) |
| i1-IQ4_XS (GGUF / Imatrix) | 4,25 bpw | 15,6 GB | 0,423727 | Excede 16 GB con caché KV |

| Vision bitrate | Similitud coseno | RMSE | SQNR (dB) | Contexto en 16 GB lean |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 | 39.936 (39k) |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 | 34.816 (34k) |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 | 29.696 (29k) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son de divergencia KL y de calidad de cuantización del vision tower, no de capacidad de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: 12,1 GB (2.70bpw) o 12,8 GB (2.88bpw) de pesos de texto en GPU; el vision tower VB6 añade aproximadamente 490 MB.
- GPU recomendadas: cualquier GPU con 16 GB de VRAM (el modelo está etiquetado como 16gb-vram); no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB con los límites de contexto documentados (20k-73k según modo).
- Opciones de despliegue: ExLlamaV3 y tabbyAPI; el autor documenta ajustes específicos para tabbyAPI en Windows WDDM.
- Límites de contexto recomendados: 2.70bpw (6,4) hasta 62.464 tokens en escritorio estándar y 74.752 en techo máximo; 2.88bpw (6,4) hasta 40.960 y 54.272; 2.88bpw (6,6) hasta 32.768 y 46.080; visión activada (VB6) hasta 20.480 y 33.792.
- Latencia y throughput: no disponibles; el autor indica que EXL3_QC_STAGING=0 reduce la velocidad de prefill en torno a un 30 % a cambio de ~4k tokens extra de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final-EXL3 (2.88bpw) | 7.623.913.708 según Hub (31B nominal) | 40k-53k en 16 GB | KLD 0,365981 a 65.528 tok | Apache 2.0 | Hugging Face, EXL3 |
| Omega-Arsenal-31B-Final-EXL3 (2.70bpw) | 7.623.913.708 según Hub (31B nominal) | 61k-73k en 16 GB | KLD 0,414886 a 65.528 tok | Apache 2.0 | Hugging Face, EXL3 |
| i1-IQ4_XS GGUF del mismo base | No disponible | No disponible | KLD 0,423727 a 65.528 tok | Apache 2.0 (heredada) | Hugging Face, GGUF |
| Modelo base ReadyArt/Omega-Arsenal-31B-Final | 31B nominal | No disponible | Referencia BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW y "unaligned": el modelo está marcado como not-for-all-audiences y orientado a roleplay sin alineación restrictiva, lo que implica riesgos de contenido inapropiado en producción.
- Discrepancia de parámetros: los metadatos del Hub indican 7.623.913.708 parámetros mientras el nombre del modelo indica 31B; conviene verificar antes de planificar recursos.
- Riesgo de alucinación: no se documentan evaluaciones de factualidad; el autor advierte de que con el pensamiento desactivado la aritmética mental puede fallar sin borrador.
- Limitaciones de contexto: los límites prácticos dependen del modo de caché KV, el chunk_size y la activación de visión; en Windows WDDM el desbordamiento a RAM compartida aparece alrededor de 32k-36k tokens con chunk_size reducido.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado por un modelo "unaligned" puede incumplir políticas de plataforma o requisitos legales del despliegue.
- Caveat de producción: la cuantización a 2,70-2,88 bpw introduce degradación medible (KLD 0,36-0,41 frente a BF16); para tareas sensibles a precisión conviene validar con datos propios.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingüe fuera del inglés sin evaluación previa.
- Sin benchmarks estándar publicados: no hay MMLU, HumanEval ni GSM8K en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
