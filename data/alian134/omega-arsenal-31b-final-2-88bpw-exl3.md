# Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3

## Resumen

Omega-Arsenal-31B-Final-2.88bpw-EXL3 es una cuantización EXL3 (ExLlamaV3) del modelo base ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario Alian134. Se trata de una versión comprimida a 2,88 bits por peso (bpw) pensada específicamente para GPUs con 16 GB de VRAM, con una variante alternativa a 2,70 bpw en una rama separada. El modelo base pertenece a la familia Gemma 4 (31B) y está orientado a roleplay, ficción creativa y conversación, con soporte de visión y modo de razonamiento opcional.

La relevancia de esta publicación radica en su receta de cuantización: combina un perfilado de sensibilidad por capa, un bloqueo manual de atención global en 10 capas, embeddings en BF16 sin pérdida y una torre de visión cuantizada a 6,00 bpw. El autor documenta métricas de divergencia KL, auditorías de contexto largo (hasta ~78.000 tokens) y límites de contexto recomendados según el modo de caché KV, lo que la convierte en una ficha técnica poco habitual en cuantizaciones de este tipo.

El repo ocupa 29,9 GB e incluye los pesos en formato EXL3 (safetensors), con la librería exllamav3. Los metadatos del Hub indican 7.623.913.708 parámetros de pesos completos, un dato que no concuerda con la denominación "31B" del modelo base y que probablemente refleje un recuento parcial o de un componente concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención local sliding-window y atención global (5:1, 50 capas locales según la model card); familia Gemma 4 |
| Parametros totales | 31B según el nombre del modelo base; los metadatos del Hub indican 7.623.913.708 parámetros de pesos completos (dato no coincidente) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | Hasta 74.752 tokens (73k) en 2.70bpw con configuración máxima; 40.960-54.272 tokens en 2.88bpw; 20.480-33.792 tokens con visión activada |
| Tipos de cuantizacion | EXL3 a 2,88 bpw (principal) y 2,70 bpw (rama 2.70bpw); lm_head a 8 bits; embeddings en BF16 sin pérdida; torre de visión a 6,00 bpw |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (safetensors), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Gemma 4 de 31B con atención híbrida en proporción 5:1: 50 capas con atención local de ventana deslizante y 10 capas de atención global. La cuantización EXL3 aplica un perfilado de sensibilidad por capa (basado en la atribución de sensibilidad de Gemma 4 de Dino0040, con min_k = 2.0 y head_bits = 8) para que las capas de ventana deslizante, menos sensibles, absorban más compresión, mientras que los cuellos de botella de razonamiento quedan protegidos mediante un bloqueo manual de 10 capas de atención global.

El conjunto de calibración consta de 360 filas de 8.192 tokens (2.949.120 tokens en total), mezclando roleplay multi-turno, ficción creativa, fichas de personaje, diálogo y lógica. El autor no documenta datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). Como innovaciones técnicas destacables de la cuantización: el head de salida se mantiene a 8 bits para preservar matices del vocabulario, los embeddings de tokens quedan en BF16 sin pérdida (0 MB de VRAM en ExLlamaV3) y la torre de visión se cuantiza a 6,00 bpw tras evaluar VB4, VB6 y VB8 frente al original BF16.

## Capacidades

- Generación de texto y conversación multi-turno orientada a roleplay y ficción creativa.
- Modo de razonamiento opcional (etiquetas think), desactivable mediante enable_thinking.
- Capacidad de visión: procesamiento de imágenes mediante torre SigLIP (Gemma4VisionModel) cuantizada a 6,00 bpw.
- Recuperación de información en contexto largo: según el autor, recupera 6 pistas encadenadas en un haystack de 77.897 tokens y mantiene reglas de formato estrictas.
- Adherencia a restricciones de formato y listas de palabras prohibidas en conversaciones de 12 turnos y 68.061 tokens.
- Multilingüismo: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente; el autor advierte de que, con el razonamiento desactivado, la aritmética mental puede fallar sin un scratchpad.

## Casos de uso

- Roleplay y ficción interactiva en local: el modelo está calibrado específicamente con datos de roleplay, fichas de personaje y diálogo, y su ventana de 40k-73k tokens permite mantener personajes y tramas coherentes en sesiones largas sin salir de una GPU de 16 GB.
- Asistente de escritura creativa con contexto extenso: con 61k-73k tokens en la variante 2.70bpw, puede trabajar sobre novelas o borradores completos en una sola pasada, como demuestra la auditoría de haystack de 77.897 tokens sobre Moby-Dick.
- Análisis de documentos e imágenes en local: el modo de visión (torre SigLIP a 6,00 bpw, ~490 MB) permite describir o razonar sobre imágenes manteniendo 20k-33k tokens de contexto en 16 GB de VRAM.
- Despliegue en estaciones de trabajo con RTX 4080/4090 o similares de 16 GB: la cuantización está optimizada para ese perfil de VRAM, con ajustes documentados para tabbyAPI en Windows (chunk_size 2048, cache_mode 6,4, vision_offload false).
- Auditoría de adherencia a instrucciones y formato: las pruebas del autor muestran que el modelo respeta reglas de formato y palabras prohibidas en conversaciones multi-turno largas, útil para validar prompts de sistema complejos antes de llevarlos a producción.
- Evaluación comparativa de cuantizaciones: al incluir métricas KLD y límites de contexto medidos, sirve como referencia para decidir entre EXL3 2.88bpw, 2.70bpw y GGUF i1-IQ4_XS en un mismo hardware.
- Experimentación en investigación sobre compresión extrema: la receta (perfilado de sensibilidad, bloqueo de capas globales, embeddings BF16, head a 8 bits) es un caso de estudio reproducible para quienes investigan cuantización sub-3 bits.

## Benchmarks y rendimiento

| Formato / cuantizacion | Bitrate efectivo | Pesos de texto en GPU | KLD 8 filas (65.528 tokens) | Encaje en 16 GB VRAM |
|---|---|---|---|---|
| 2.88bpw (EXL3) | 2,88 bpw | 12,8 GB | 0,365981 | Sí (40k-53k de contexto) |
| 2.70bpw (EXL3) | 2,70 bpw | 12,1 GB | 0,414886 | Sí (61k-73k de contexto) |
| i1-IQ4_XS (GGUF / Imatrix) | 4,25 bpw | 15,6 GB | 0,423727 | No, excede 16 GB con caché KV |

La métrica KLD se calculó sobre 8 secuencias completas de 8.192 tokens (8 × 8.191 tokens, vocabulario completo de 262.144 en float32) frente a log-probabilidades BF16 cacheadas. El 2.88bpw obtiene una divergencia KL un 13,6% menor que i1-IQ4_XS ahorrando 2,8 GB de pesos residentes en GPU.

Evaluación de la torre de visión frente al BF16 sin cuantizar:

| Bitrate de visión | Similitud coseno | RMSE | SQNR (dB) | Contexto en visión (16 GB) |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 | 39.936 (39k) |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 | 34.816 (34k) |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 | 29.696 (29k) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 12,8 GB de pesos de texto en 2.88bpw y 12,1 GB en 2.70bpw; la torre de visión añade ~490 MB cuando está activa. El repo completo ocupa 29,9 GB en disco.
- GPU objetivo: GPUs de 16 GB de VRAM, como RTX 4080, RTX 4090 (con margen) o RTX 4060 Ti de 16 GB. El autor documenta ajustes específicos para el límite WDDM de 15,6 GB en Windows.
- Cabe en GPU de consumo: sí, es el caso de uso principal; no está pensado para A100/H100, donde el modelo cabría holgadamente pero la cuantización sub-3 bits no aportaría ventaja.
- Opciones de despliegue: ExLlamaV3 y tabbyAPI (documentado por el autor). Otras opciones como vLLM, llama.cpp, Ollama o TGI no son compatibles con el formato EXL3 según la información disponible.
- Límites de contexto recomendados (cache_mode 6,4, chunk_size 2048, visión desactivada): 2.70bpw con escritorio estándar 62.464 tokens y techo máximo 74.752; 2.88bpw con escritorio estándar 40.960 y techo máximo 54.272. Con visión activada: 20.480 en escritorio estándar y 33.792 en techo máximo.
- Latencia y throughput: no disponibles de forma numérica; el autor indica que activar EXL3_QC_STAGING=0 libera ~4k tokens de contexto extra a costa de un ~30% menos de velocidad de prefill.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final 2.88bpw EXL3 | 31B (base) | 40k-53k en 16 GB | KLD 0,365981 (65.528 tokens) | Apache 2.0 | Hugging Face, formato EXL3 |
| Omega-Arsenal-31B-Final 2.70bpw EXL3 | 31B (base) | 61k-73k en 16 GB | KLD 0,414886 (65.528 tokens) | Apache 2.0 | Hugging Face, rama 2.70bpw |
| i1-IQ4_XS (GGUF / Imatrix) | 31B (base) | No cabe en 16 GB con caché KV | KLD 0,423727 (65.528 tokens) | Apache 2.0 | Hugging Face, formato GGUF |
| ReadyArt/Omega-Arsenal-31B-Final (BF16) | 31B | Depende del hardware | Referencia de evaluación | Apache 2.0 | Hugging Face, pesos completos |

No se dispone de comparativas con modelos de otros autores de la misma categoría (roleplay/ficción en 31B) en la información proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: los tags incluyen nsfw y not-for-all-audiences; el modelo puede generar contenido no apto para todos los públicos y requiere filtrado si se despliega en entornos generalistas.
- Modelo "unaligned": el tag sugiere un ajuste menos restrictivo de lo habitual, lo que aumenta el riesgo de respuestas fuera de política y de alucinaciones no corregidas.
- Cuantización sub-3 bits: aunque el KLD es bajo, la compresión a 2,70-2,88 bpw puede degradar tareas de razonamiento fino; el propio autor advierte de que la aritmética mental falla sin scratchpad cuando el razonamiento está desactivado.
- Dependencia de ExLlamaV3: el formato EXL3 no es portable a otros motores de inferencia, lo que limita las opciones de despliegue y la portabilidad a producción.
- Sensibilidad al entorno en Windows: los límites de contexto documentados dependen de ajustes concretos (cache_mode 6,4, chunk_size 2048, vision_offload false, EXL3_QC_STAGING=0) y del uso de memoria del escritorio; con aplicaciones de fondo el contexto útil se reduce.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe homogéneo.
- Datos de parámetros inconsistentes: los metadatos del Hub (7.623.913.708 parámetros) no coinciden con la denominación 31B del modelo base; conviene verificar el modelo original antes de asumir capacidades.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus datos de entrenamiento pueden tener condiciones adicionales no detalladas en esta ficha.
- Sin resultados de benchmarks estándar: las únicas métricas publicadas son KLD y auditorías de contexto largo del propio autor, no comparables directamente con MMLU, HumanEval o GSM8K.

## Enlaces

- Hugging Face (repo principal, 2.88bpw): https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw?not-for-all-audiences=true
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Referencia mencionada en la model card: atribución de sensibilidad de Gemma 4 de Dino0040 (sin enlace directo en la información disponible)
