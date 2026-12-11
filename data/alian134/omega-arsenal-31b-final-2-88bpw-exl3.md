# Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3

## Resumen

Omega-Arsenal-31B-Final-2.88bpw-EXL3 es una cuantizacion EXL3 (ExLlamaV3) del modelo base ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario Alian134. Su proposito es hacer viable la inferencia de un modelo de la familia Gemma 4 (etiquetado como "gemma4" en la model card) en GPUs de 16 GB de VRAM, mediante pesos cuantizados a 2,88 bits por peso (bpw) que ocupan 12,8 GB en GPU. El modelo esta orientado a roleplay, contenido NSFW y respuestas "unaligned", segun los tags del autor.

La ficha tecnica disponible es la de la cuantizacion, no la del modelo original: el autor documenta con detalle el proceso de cuantizacion, los modos de cache KV, los limites de contexto alcanzables en 16 GB y auditorias de calidad (divergencia KL, pruebas de haystack y de rol multi-turno). El repositorio pesa 29,9 GB e incluye pesos en formato safetensors para la libreria exllamav3.

Un dato relevante y llamativo: el campo de parametros totales reportado por los safetensors es de 7.623.913.708 (unos 7,6 mil millones), muy inferior a los 31B que sugiere el nombre del modelo base. Esta discrepancia debe tenerse en cuenta al evaluar el modelo; la informacion disponible no permite resolverla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Gemma 4 (etiqueta "gemma4"), con torre de vision (Gemma4VisionModel, tipo SigLIP) y atencion de ventana deslizante combinada con capas de atencion global |
| Parametros totales | 7.623.913.708 segun safetensors; el nombre del modelo base indica 31B (discrepancia no resuelta en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 73k-77k tokens en 16 GB con la variante 2.70bpw; 40k-53k con 2.88bpw; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | EXL3 a 2,88 bpw (rama principal) y 2,70 bpw (rama secundaria); cabeza lm_head a 8 bits; embeddings en BF16 sin perdida; torre de vision a 6,00 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de la familia Gemma 4 con capacidad de vision, segun los tags y la model card. La cuantizacion EXL3 aplica un perfilado de sensibilidad por capas basado en la atribucion de sensibilidad de Gemma 4 de Dino0040 (min_k = 2,0, head_bits = 8), de modo que las capas de ventana deslizante menos sensibles absorben mas compresion, mientras que se fija un bloqueo de atencion global en 10 capas para preservar la calidad. La cabeza de salida se mantiene a 8 bits para conservar los margenes de probabilidad del vocabulario completo (262.144 tokens), y los embeddings de entrada quedan en BF16 sin cuantizar (0 MB de VRAM en ExLlamaV3).

El conjunto de calibracion empleado son 360 filas de 8.192 tokens (2.949.120 tokens en total) mezclando roleplay multi-turno, ficcion creativa, fichas de personaje, dialogo y logica. La torre de vision se cuantiza a 6,00 bpw tras comparar contra el BF16 original: VB6 logra similitud coseno de 0,996350, RMSE de 0,121885 y SQNR de 21,34 dB, frente a VB4 (0,952367 / 0,438280 / 10,23 dB) y VB8 (0,999677 / 0,037616 / 31,55 dB). No se documentan en la informacion disponible los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis declarado en roleplay multi-turno.
- Modo de razonamiento conmutable mediante etiquetas think (enable_thinking), segun las auditorias de la model card.
- Capacidad de vision a traves de la torre Gemma4VisionModel cuantizada a 6,00 bpw (procesa imagenes como tokens visuales).
- Recuperacion de informacion en contexto largo: en la auditoria de haystack de 77.897 tokens recupero las 6 pistas encadenadas con distractores numericos y reglas estrictas de formato.
- Adherencia a restricciones de formato y palabras prohibidas en conversaciones multi-turno (auditoria de 12 turnos y 68.061 tokens).
- Aritmetica mental limitada: la model card advierte que, con el razonamiento desactivado, los calculos mentales pueden fallar sin un scratchpad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explicitamente; el modo de razonamiento conmutable sugiere cierto soporte, pero no hay datos.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Roleplay conversacional de larga duracion: el modelo esta calibrado y auditado sobre dialogos multi-turno, y con la variante 2.70bpw sostiene hasta 61k-73k tokens de contexto en 16 GB de VRAM, suficiente para sesiones extensas con fichas de personaje y memoria persistente.
- Generacion de ficcion creativa: el conjunto de calibracion incluye ficcion y fichas de personaje, y la cabeza a 8 bits preserva el matiz del vocabulario, lo que resulta adecuado para narrativa con estilo controlado.
- Procesamiento de documentos largos con vision: con la torre visual activada (34k tokens de contexto en modo vision) puede analizar imagenes junto a texto extenso, por ejemplo capturas o paginas escaneadas acompanadas de instrucciones.
- Recuperacion de informacion en corpus largos: la auditoria de haystack sobre Moby-Dick demuestra capacidad de localizar pistas dispersas entre decenas de miles de tokens con distractores, util para resumen y extraccion sobre novelas o informes.
- Despliegue en estaciones de trabajo con GPU de 16 GB: pensado explicitamente para GPUs consumer de 16 GB (por ejemplo RTX 4080/4090 o A4000) mediante tabbyAPI, sin desbordar a RAM del sistema segun las tablas del autor.
- Experimentacion con cuantizacion extrema: sirve como caso de estudio de EXL3 a ~2,8 bpw con perfilado de sensibilidad, util para investigadores que comparan tecnicas de compresion (KLD de 0,365981 frente a 0,423727 de un GGUF IQ4_XS).
- Asistente de personaje con restricciones estrictas de formato: las auditorias verifican el cumplimiento de reglas de formato y listas de palabras prohibidas en conversaciones largas, aplicable a bots con politicas de estilo rigidas.

## Benchmarks y rendimiento

Los unicos datos publicados son las auditorias de la cuantizacion, no benchmarks estandar (MMLU, HumanEval, GSM8K no disponibles).

| Formato / cuantizacion | Bitrate efectivo | Pesos de texto en GPU | KLD de 8 filas (65.528 tok) | Encaje en 16 GB |
|---|---|---|---|---|
| 2.88bpw (EXL3) | 2,88 bpw | 12,8 GB | 0,365981 | Si (40k-53k de contexto) |
| 2.70bpw (EXL3) | 2,70 bpw | 12,1 GB | 0,414886 | Si (61k-73k de contexto) |
| i1-IQ4_XS (GGUF / Imatrix) | 4,25 bpw | 15,6 GB | 0,423727 | No, excede 16 GB con cache KV |

| Prueba de vision | Similitud coseno | RMSE | SQNR (dB) | Contexto en 16 GB |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 | 39k |
| VB6 (6,00 bpw, elegido) | 0,996350 | 0,121885 | 21,34 | 34k |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 | 29k |

Ademas, la variante 2.70bpw supero auditorias de haystack de 77.897 tokens (6 pistas encadenadas con distractores) y de rol multi-turno de 68.061 tokens (12 turnos), con el razonamiento desactivado.

## Requisitos de hardware

- VRAM estimada: 12,8 GB de pesos de texto (2.88bpw) o 12,1 GB (2.70bpw); la torre de vision anade unos 490 MB a 6,00 bpw.
- GPU objetivo: 16 GB de VRAM, segun el autor (RTX 4080, RTX 4090, RTX 4060 Ti de 16 GB, A4000 y similares). En GPUs de 24 GB o mas (A100, H100, RTX 3090/4090 de 24 GB) cabria con contextos mayores o mayor bitrate, aunque no se documentan cifras.
- Cabe en GPU consumer de 16 GB: si, con los limites de contexto de la tabla del autor (40k-53k a 2.88bpw; 61k-73k a 2.70bpw; 20k-34k con vision).
- Despliegue: tabbyAPI con exllamav3 es la via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI (EXL3 es especifico de ExLlamaV3).
- Ajustes recomendados en Windows/WDDM: chunk_size a 2048, vision_offload en false, cache_mode 6,4 (frente a 4,4) y la variable EXL3_QC_STAGING=0 para ganar unos 4k de contexto a costa de ~20% menos velocidad de prefill.
- Latencia y throughput: no disponibles de forma numerica; solo se indica que EXL3_QC_STAGING=0 reduce el prefill aproximadamente un 20%.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omega-Arsenal-31B-Final 2.88bpw EXL3 (este) | 7,6B segun safetensors (nombre: 31B) | 40k-53k en 16 GB | KLD 0,365981 | apache-2.0 | Hugging Face, 63 descargas |
| Omega-Arsenal-31B-Final 2.70bpw EXL3 (misma familia) | idem | 61k-73k en 16 GB | KLD 0,414886 | apache-2.0 | Rama del mismo repo |
| i1-IQ4_XS GGUF (Imatrix) del mismo base | idem | No cabe con cache KV en 16 GB | KLD 0,423727 | apache-2.0 (heredada) | Formato GGUF |
| Modelo base BF16 (ReadyArt/Omega-Arsenal-31B-Final) | no disponible | no disponible | Referencia (BF16) | apache-2.0 | Hugging Face |

No se dispone de datos para comparar con modelos de otras familias de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Discrepancia de parametros: los safetensors declaran 7.623.913.708 parametros frente a los 31B del nombre del modelo base; conviene verificar el modelo original antes de asumir capacidades.
- Contenido para adultos y "unaligned": el modelo esta etiquetado como NSFW y not-for-all-audiences; no es adecuado para entornos sin moderacion ni para publico general.
- Riesgo de alucinacion: la model card reconoce que la aritmetica mental puede fallar sin scratchpad cuando el razonamiento esta desactivado.
- La cuantizacion a 2,88 bpw introduce divergencia respecto a BF16 (KLD 0,365981); la variante 2.70bpw es aun mas agresiva (0,414886), con posible perdida de calidad adicional.
- Idiomas soportados no documentados; el rendimiento fuera del ingles (idioma de las auditorias) es incierto.
- Licencia apache-2.0 declarada por el cuantizador, pero la licencia y las restricciones del modelo base deben verificarse por separado antes de uso comercial.
- Dependencia de ExLlamaV3/tabbyAPI: no hay soporte documentado para otros runners, lo que limita la portabilidad.
- En Windows (WDDM) el desbordamiento a RAM compartida puede degradar el prefill si no se siguen los ajustes recomendados.
- Sin resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Repositorio ExLlamaV3: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
