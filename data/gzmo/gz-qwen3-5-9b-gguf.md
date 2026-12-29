# gzmo/GZ-Qwen3.5-9B-GGUF

## Resumen

GZ-Qwen3.5-9B-GGUF es una cuantización GGUF del modelo Qwen/Qwen3.5-9B, publicada por el usuario gzmo, orientada a despliegue en el borde (edge AI) con llama.cpp. El repositorio incluye dos ficheros GGUF de 7,53 GiB cada uno que combinan una receta de cuantización mixta con imatrix (tensores sensibles en Q8_0 y capas FFN en Q5_K_M) con la preservación íntegra de la cabeza Multi-Token Prediction (MTP), que se usa como borrador para decodificación especulativa nativa en llama.cpp mediante `--spec-type draft-mtp`.

La propuesta diferencial es la eficiencia energética por tarea y la preservación de la cabeza MTP, que según el autor se pierde silenciosamente en el flujo estándar de fusión de adaptadores de Hugging Face. El autor declara que la cuantización no degrada la precisión frente al Q8_0 completo del modelo base, y publica telemetría NVML medida en una RTX 5070 Ti de 16 GiB (julios por intento, tokens por segundo y aciertos por kilojulio).

Los dos ficheros disponibles corresponden a recetas de entrenamiento distintas: uno basado en una fusión de LoRAs especialistas con QR TSV-M (la versión de referencia para los benchmarks publicados) y otro con destilación on-policy de fase 2, recomendado por el autor como configuración por defecto. El modelo es solo de texto, declarado en inglés y con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con cabeza Multi-Token Prediction (MTP); cuantizado a GGUF para llama.cpp |
| Parametros totales | No disponible (el autor indica que el recuento de parámetros no está verificado; el nombre del modelo sugiere ~9B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible de forma explícita; el benchmark RULER/NoLiMa se evalúa a 16K |
| Tipos de cuantizacion | GGUF mixto Q8_0 (tensores sensibles) + Q5_K_M (FFN), con imatrix; caché KV sugerida ctk q8_0 y ctv q4_0 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se distribuye en formato GGUF para llama.cpp. La cuantización es mixta y guiada por imatrix: los tensores sensibles se mantienen en Q8_0 y las capas feed-forward en Q5_K_M, dando un fichero de 7,53 GiB. Se preservan los 527 tensores no LoRA, incluidos los de la cabeza MTP (`blk.32.*` / `mtp.layers.0.*`), que se exportan sin modificar para habilitar la decodificación especulativa con la opción `--spec-type draft-mtp` de llama.cpp.

El primer fichero (Wave-10 SDPO TSV-M) proviene de la fusión de cuatro LoRAs especialistas de rango 16 entrenados sobre el Qwen3.5-9B canónico: `w4_sftrpo` (SFT+RPO multi-dominio), `w4_coding` (RLVR de código), `w5_sftrpo` (SFT+RPO dirigido) y `w10_sdpo` (SDPO sobre trazas de `bwrap` en vivo). La fusión se realiza con un método de bajo rango QR TSV-M y blanqueado de Procrustes, que procesa 248 tensores de adaptador en 21 s de CPU con un error máximo absoluto de 8,11e-05. El autor indica un solapamiento de vectores singulares por pares de 0,0117-0,0168 (aproximadamente 98,5 % ortogonales) y una verificación de fuga de datos por solapamiento de 13-gramas igual a cero frente a los conjuntos de evaluación retenidos. El segundo fichero aplica una receta de destilación on-policy de fase 2 (fase que el autor denomina Phase-2 Tier-2 OPD) sobre la misma base y cuantización.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline `text-generation` y aptitud declarada para endpoints compatibles.
- Razonamiento y matemáticas: la model card reporta resultados en MATH-500 (niveles de dificultad L4-L5) y AIME 24/25, lo que evidencia entrenamiento orientado a razonamiento.
- Programación: evaluación en HumanEval, MBPP, LiveCodeBench v5/v6 y BigCodeBench-Hard, además de un flujo de reparación con `bwrap` en un turno.
- Tool calling / function calling: evaluado con BFCL (400 casos), con una precisión declarada del 93,5 %.
- Decodificación especulativa nativa mediante la cabeza MTP (`--spec-type draft-mtp`, con `--spec-draft-n-max` configurable en 2 o 4).
- Contexto largo: el benchmark RULER/NoLiMa se evalúa a 16K, con un 98 % de acierto declarado.
- No se declaran capacidades de visión, audio ni otros idiomas distintos del inglés.
- La model card menciona etiquetas think asociadas a la familia Qwen, aunque esta ficha no dispone de detalles adicionales sobre su formato en esta cuantización.

## Casos de uso

- Asistente de código en local con reparación automática: el modelo se evalúa específicamente en un flujo de reparación de un turno con `bwrap`, lo que permite integrarlo en bucles de ejecución y corrección de código en un entorno aislado sin conexión.
- Agentes con tool calling en el borde: con un 93,5 % declarado en BFCL y soporte de llama-server, puede actuar como motor de agentes en dispositivos con una sola GPU de consumo, llamando a herramientas locales mediante function calling.
- Servicio de razonamiento batcheado con eficiencia energética: el modo `-np 8` con borrador MTP K=2 alcanza, según el autor, 27,545 aciertos por kilojulio y 551,9 tok/s en una RTX 5070 Ti, adecuado para procesamiento por lotes de consultas matemáticas o de código.
- Despliegue en hardware de borde con VRAM limitada: el fichero de 7,53 GiB cabe en GPU de consumo de 16 GiB con caché KV cuantizada (ctk q8_0, ctv q4_0), lo que permite inferencia local de un modelo de ~9B sin servidores centrales.
- Procesamiento de documentos o contexto largo (hasta 16K verificados en RULER/NoLiMa): resumen y extracción sobre contratos, informes o transcripciones de hasta 16.000 tokens con un 98 % de acierto declarado en esa tarea.
- Data-parallel en dos GPUs de consumo: la configuración con dos instancias `-np 8` en dos RTX 5070 Ti alcanza 999,0 tok/s agregados según el autor, útil para laboratorios con estaciones de trabajo de doble GPU.
- Evaluación comparativa de cuantizaciones: el repositorio expone la receta completa (imatrix, fusión QR TSV-M, telemetría NVML) y un espacio interactivo de Pareto, lo que lo hace útil como caso de estudio reproducible para quien investiga cuantización con pérdida cero.

## Benchmarks y rendimiento

Los datos siguientes son resultados declarados por el autor del modelo (`verified: false`), obtenidos con el fichero Wave-10 sobre `ext-bench` (HumanEval + MBPP + BFCL + GSM8K, n=2140):

| Metrica | Valor | Verificado |
|---|---|---|
| 4-Axis Combined Accuracy (ext-bench, n=2140) | 89,53 % (1916/2140) | No |
| BFCL Tool-Calling Accuracy (n=400) | 93,5 % | No |
| HumanEval Solo + 1-Turn bwrap Repair (n=164) | 83,54 % | No |

Según la model card, el valor de 89,53 % empata estadísticamente (p = 0,461) con el Q8_0 completo del modelo (89,67 %) y supera al Qwen3.5-9B-Q8_0 sin ajustar (85,46 %) en 4,07 puntos porcentuales (p < 10⁻¹⁰).

Prueba "Hard Un-Saturated Gate" (n=912, telemetría NVML aislada), comparando Wave-10 y Phase-2 OPD, ambos de 7,53 GiB:

| Suite | Wave-10 | Phase-2 OPD | Energia media Phase-2 | corr/kJ Phase-2 |
|---|---|---|---|---|
| MATH-500 L4-L5 (262) | 56,49 % (148) | 59,92 % (157) | 388,0 J | 1,544 |
| AIME 24/25 (60) | 6,67 % (4) | 5,00 % (3) | 846,0 J | 0,059 |
| LiveCodeBench v5/v6 (342) | 25,44 % (87) | 25,44 % (87) | 369,2 J | 0,689 |
| BigCodeBench-Hard (148) | 4,73 % (7) | 5,41 % (8) | 146,8 J | 0,368 |
| RULER / NoLiMa 16K (100) | 98,00 % (98) | 98,00 % (98) | 597,7 J | 1,640 |
| Combined (912) | 37,72 % (344) | 38,71 % (353) | 394,9 J | 0,980 |

Resumen de rendimiento en RTX 5070 Ti (telemetría NVML aislada, ext-bench n=2140):

| Configuracion | ext-bench | Energia / intento | Throughput | Eficiencia |
|---|---|---|---|---|
| Qwen3.5-9B-Q8_0 sin ajustar (base) | 85,46 % (1829) | 415,7 J | No disponible | 2,165 corr/kJ |
| Este GGUF (-np 1, MTP K=4) | 89,53 % (1916) | 99,9-102,6 J | 201,4 tok/s | 9,263 corr/kJ |
| Este GGUF (-np 8, MTP K=2) | 89,53 % (1916) | 35,40 J | 551,9 tok/s | 27,545 corr/kJ |
| Doble GPU data-parallel (2x -np 8) | 89,53 % (1916) | 36,30 J | 999,0 tok/s | 25,479 corr/kJ |

El autor también declara una reducción de energía de 3,29 veces frente a Dory2.0-4B L=4 (394,9 J frente a 1301,0 J) con 3,43 puntos porcentuales más en MATH-500 L4-L5.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF ocupa 7,53 GiB; con caché KV cuantizada (ctk q8_0, ctv q4_0) y margen para el servidor llama.cpp, 16 GiB de VRAM son suficientes en la configuración validada por el autor.
- GPU validadas por el autor: RTX 5070 Ti de 16 GiB, en configuración de una GPU y de dos GPU en data-parallel.
- Caben en GPU de consumo de 16 GiB o superiores (la RTX 5070 Ti es la referencia medida). No se han publicado pruebas en GPU de 8, 12 o 24 GiB para este fichero.
- Opciones de despliegue: llama.cpp / llama-server con `--spec-type draft-mtp`; el repositorio no menciona recetas para vLLM, Ollama o TGI.
- Latencia y throughput declarados por el autor en RTX 5070 Ti: 0,51 s/tarea en modo interactivo (`-np 1`, MTP K=4) a 201,4 tok/s; 0,185 s/tarea en modo batcheado (`-np 8`, MTP K=2) a 551,9 tok/s; 0,1019 s/tarea y 999,0 tok/s agregados con dos RTX 5070 Ti.
- Consumo declarado: 99,9-102,6 J/intento (interactivo) y 35,40 J/intento (batcheado).

## Comparativa con modelos similares

| Modelo | Tamano en disco | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GZ-Qwen3.5-9B-GGUF (este) | 7,53 GiB (GGUF Q8_0/Q5_K_M) | 16K verificados en RULER/NoLiMa | ext-bench 89,53 %; BFCL 93,5 % | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen/Qwen3.5-9B | No disponible en esta ficha | No disponible | Base del modelo; Q8_0 sin ajustar 85,46 % en ext-bench según el autor | No disponible en esta ficha | Hugging Face (modelo base) |
| Qwen3.5-9B-Q8_0 (cuantización de referencia) | 9,11 GiB | No disponible | 89,67 % en ext-bench (p = 0,461 frente a este modelo); 415,7 J/intento | No disponible en esta ficha | No disponible |
| Dory2.0-4B L=4 | No disponible | No disponible | 1301,0 J/intento; 3,43 puntos porcentuales menos en MATH-500 L4-L5 según el autor | No disponible</td> | No disponible |

No se ha dispuesto de datos de otros modelos comparables en la información proporcionada; los valores de referencia anteriores son los que cita la propia model card.

## Limitaciones y advertencias

- Todos los resultados de benchmarks y telemetría están marcados como `verified: false`; los datos de energía se limitan a una única plataforma (RTX 5070 Ti 16 GiB) y no se han replicado en otro hardware.
- El modelo sólo declara soporte de inglés; no hay evidencia de calidad multilingüe.
- La cuantización mixta Q5_K_M en capas FFN implica una pérdida de precisión no nula en algunos tensores, aunque el autor argumenta equivalencia estadística con Q8_0 en ext-bench.
- La cabeza MTP puede perderse al re-fusionar o re-exportar el modelo con herramientas estándar de Hugging Face; es necesario conservar el GGUF tal como se distribuye o replicar la receta QR TSV-M.
- La decodificación especulativa con MTP depende de opciones específicas de llama.cpp (`--spec-type draft-mtp`); el rendimiento degradado por debajo de las cifras declaradas si se usa un servidor o versión sin soporte para `draft-mtp`.
- Riesgo de alucinación no cuantificado: el autor no publica tasas de alucinación ni evaluaciones de seguridad; los benchmarks son solo de precisión en tareas de código, matemáticas y tool calling.
- Resultados bajos en tareas de razonamiento duro: 6,67 % en AIME 24/25 y 5,41 % en BigCodeBench-Hard (fase 2), lo que limita su uso en escenarios de razonamiento complejo sin verificación.
- Licencia Apache 2.0: no se indican restricciones de uso comercial en la información disponible, pero el usuario debe verificar las condiciones de los conjuntos de datos y adaptadores empleados durante el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gzmo/GZ-Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Conjunto de datos de telemetría: https://huggingface.co/datasets/gzmo/sovereign-edge-nvml-telemetry
- Showcase interactivo de Pareto: https://huggingface.co/spaces/gzmo/sovereign-edge-pareto-showcase
- Página del autor: https://www.gzmo.at
