# Multiqueue/braid-toroid-520m-surgical

## Resumen

Braid Toroid-520M Surgical es un checkpoint de preentrenamiento continuado del modelo base Multiqueue/braid-toroid-520m (paso 80.000), desarrollado por Multiqueue. Se trata de un transformer recurrente en profundidad (recurrent-depth) con arquitectura "toroid-transformer" y 520.212.992 parámetros, entrenado sobre un presupuesto adicional de solo 22,94 millones de tokens (el 0,44 % del preentrenamiento original) seleccionados mediante una técnica propietaria denominada Platonic Residual Cartography.

El modelo aborda un problema concreto de eficiencia en el entrenamiento: cómo mejorar el rendimiento en dominios específicos con un coste computacional mínimo. Para ello proyecta 250.000 documentos no vistos de FineWeb-Edu a través de la capa intermedia del propio Braid-520M (sin inferencia de un modelo profesor ni generación sintética) y selecciona documentos naturales que caen en las tres brechas conceptuales más profundas identificadas por un sistema de diagnóstico de 7 familias llamado Xenobrane: Earth & Ecology, History & Geopolitics y Philosophy & Ethics.

Su relevancia radica en que el repositorio publica ambos brazos del experimento (el quirúrgico y un control uniforme con idéntico presupuesto, optimizador y schedule) junto con las trayectorias completas de resultados, lo que permite reproducir directamente la comparación. Es un checkpoint base sin ajuste por instrucciones, orientado a investigación en selección activa de datos y extrapolación de profundidad en tiempo de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Toroid-transformer con recurrent-depth (profundidad recurrente) |
| Parametros totales | 520.212.992 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Multiqueue/braid-toroid-520m |
| Tamano del repositorio | 2,1 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La arquitectura es un transformer con profundidad recurrente ("toroid-transformer"): el modelo puede aplicar un número variable de pasadas (passes) sobre sus bloques, de modo que la profundidad efectiva en tiempo de inferencia crece con el número de pasadas N. Según los datos del autor, con N=1 se ejecutan 10 capas, con N=4 se alcanzan 28 capas y con N=12 se llega a 76 capas, lo que permite extrapolar profundidad en test-time sin reentrenar.

El entrenamiento de este checkpoint es un preentrenamiento continuado desde el paso 80.000 del modelo base, con 22,94 millones de tokens adicionales (0,44 % del preentrenamiento). La selección de datos usa Platonic Residual Cartography: se proyectan 250.000 documentos no vistos de FineWeb-Edu por la capa intermedia del propio modelo, sin corpus de profesor, sin generación sintética y sin tokenizador compartido, para cosechar documentos naturales que caen en las tres brechas conceptuales más profundas del diagnóstico Xenobrane de 7 familias. El brazo quirúrgico mezcla 50 % de documentos dirigidos por mapa y 50 % de replay balanceado; el brazo de control usa 50 % de FineWeb-Edu uniforme y 50 % del mismo replay, con optimizador (Moonlight Muon), schedule de learning rate y presupuesto de tokens idénticos. El repositorio incluye ambos brazos y los ficheros de trayectorias stage2b_results.json y stage2b_behavioral.json.

## Capacidades

- Generación de texto autoregresiva en inglés, en modo modelo base (no instruido).
- Razonamiento multi-paso evaluado con pruebas nativas de MultiHop (66,7 % con N=4 y N=8) y Analogía/World (90,0 % con N=4).
- Razonamiento matemático evaluado con val_math (perplejidad 3,97; 0,763 BPB).
- Extrapolación de profundidad en tiempo de inferencia: aumentar el número de pasadas N mejora la perplejidad hasta N=4-6 y se estabiliza en N=12.
- Capacidad de diagnóstico interno mediante proyección de capa intermedia (Platonic Residual Cartography) para selección de datos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo "thinking" con etiquetas think.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Investigación en selección activa de datos: el repositorio publica el brazo quirúrgico y el control uniforme con presupuesto idéntico, lo que permite reproducir y auditar el efecto de la selección dirigida por mapa conceptual frente a muestreo uniforme en un experimento controlado.
- Estudio de extrapolación de profundidad en test-time: con la tabla de pasadas N=1 a N=12, se puede analizar cómo escala la perplejidad al aumentar la profundidad efectiva (de 10 a 76 capas) sin reentrenar, útil para investigar transformers recurrentes en profundidad.
- Evaluación de olvido catastrófico: las métricas val_easy y val_reasoning se mantienen constantes (2,60 y 1,51) tras el entrenamiento continuado, por lo que el checkpoint sirve como caso de estudio de continuidad de capacidades con presupuesto mínimo de tokens.
- Benchmarking de modelos pequeños en inglés: con 520M parámetros y métricas BPB nativas (0,900 BPB en val_general, 0,763 BPB en val_math, que según el autor supera a LFM3-1.7B en 0,767), es adecuado como referencia de modelos compactos en tareas de lenguaje y matemáticas.
- Generación de texto de dominio en inglés: el checkpoint quirúrgico reduce la perplejidad en pasajes retenidos de Earth & Ecology, History & Geopolitics y Philosophy & Ethics (caídas de 0,20, 0,19 y 0,21 respectivamente), por lo que puede usarse como base para fine-tuning en esos dominios.
- Reproducción de experimentos de preentrenamiento continuado: los ficheros stage2b_results.json y stage2b_behavioral.json permiten replicar paso a paso las trayectorias y las evaluaciones nativas con braid_cli (C++).

## Benchmarks y rendimiento

Resultados publicados por el autor (Braid-520M, N=4 pasadas):

| Benchmark | Baseline 80k | Control uniforme | Xenobrane Surgical | Diferencia |
|---|---:|---:|---:|---|
| Held-Out Gap Passages PPL | 15,89 | 15,84 (-0,05) | 15,64 (-0,25) | Caída 5,0x mayor |
| Earth & Ecology (PPL retenida) | 13,74 | 13,61 (-0,13) | 13,54 (-0,20) | Caída 1,6x mayor |
| History & Geopolitics (PPL retenida) | 16,34 | 16,30 (-0,04) | 16,15 (-0,19) | Caída 4,8x mayor |
| Philosophy & Ethics (PPL retenida) | 16,32 | 16,29 (-0,03) | 16,12 (-0,21) | Caída 6,0x mayor |
| braid_cli val_general | 18,25 | 18,18 (-0,07) | 18,13 (-0,12) | Ganancia 1,7x (0,900 BPB) |
| braid_cli val_math | 3,99 | 3,97 (-0,02) | 3,97 (-0,02) | 0,763 BPB (supera a LFM3-1.7B: 0,767) |
| val_easy / val_reasoning | 2,61 / 1,51 | 2,60 / 1,51 | 2,60 / 1,51 | Sin olvido |
| MultiHop (N=4 / N=8) | 65,0 % / 63,3 % | 66,7 % / 66,7 % | 66,7 % / 66,7 % | +1,7 / +3,4 pp |
| Analogy/World (N=4) | 90,0 % (+3,45) | 90,0 % (+3,59) | 90,0 % (+3,57) | +15 pp sobre LFM3-1.7B |
| Diag. 7-Fam Xeno: Top-3 Gaps | 62,13 % | 61,07 % | 61,60 % | +0,53 pp vs control (3/3) |
| Diag. 7-Fam Xeno: External (100) | 70,04 % | 69,56 % | 70,28 % | +0,72 pp (+0,24 neto) |
| Diag. 7-Fam Xeno: Emerald (20) | 78,40 % | 78,80 % | 80,00 % | +1,20 pp (+1,60 neto) |

Extrapolación de pasadas en test-time (checkpoint quirúrgico, braid_cli):

| Pasada N | 1 (10L) | 2 (16L) | 3 (22L) | 4 (28L) | 6 (40L) | 12 (76L) |
|---|---:|---:|---:|---:|---:|---:|
| val_general | 19,76 | 18,42 | 18,20 | 18,13 | 18,13 | 18,14 |
| val_math | 4,29 | 4,02 | 3,98 | 3,97 | 3,97 | 3,98 |
| val_easy | 2,69 | 2,61 | 2,60 | 2,60 | 2,60 | 2,60 |
| val_reasoning | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 | 1,51 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 520M parámetros en FP16/BF16, aproximadamente 1,0-1,1 GB solo de pesos, más overhead de activaciones y KV cache; el repositorio ocupa 2,1 GB (incluye los dos brazos y ficheros de resultados). No se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabe en GPUs de consumo con al menos 4-8 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI; el autor referencia una CLI nativa en C++ llamada braid_cli para evaluación, y el formato de pesos es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento citado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Braid Toroid-520M Surgical | 520,2 M | No disponible | val_math 0,763 BPB; MultiHop 66,7 %; Analogy/World 90,0 % | Apache 2.0 | Hugging Face (Multiqueue) |
| Braid Toroid-520M (base, paso 80k) | 520,2 M | No disponible | val_general 18,25; val_math 3,99 PPL; MultiHop 65,0 % | Apache 2.0 | Hugging Face (Multiqueue) |
| LFM3-1.7B | 1.700 M (aprox.) | No disponible | val_math 0,767 BPB (según el autor); Analogy/World 15 pp por debajo | No disponible | Referenciado por el autor |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (transformers recurrentes en profundidad de ~500M parámetros).

## Limitaciones y advertencias

- Es un checkpoint base de preentrenamiento, no ajustado por instrucciones: no debe usarse directamente como asistente conversacional sin fine-tuning o alineación posterior.
- Solo soporta inglés; no se declaran capacidades multilingües.
- La longitud de contexto no está documentada, lo que impide planificar usos que dependan de ventanas largas.
- Riesgo de alucinación inherente a un modelo base pequeño (520M) sin RLHF ni DPO documentados.
- Los benchmarks publicados son internos del autor (braid_cli, diagnóstico Xenobrane, pruebas MultiHop y Analogía/World) y no corresponden a suites estándar como MMLU, HumanEval o GSM8K; la comparación con LFM3-1.7B se basa en métricas BPB nativas del autor.
- Las ganancias del brazo quirúrgico frente al control son pequeñas en términos absolutos (por ejemplo, -0,25 PPL en pasajes retenidos y +0,53 pp en Top-3 Gaps), por lo que la significancia estadística no está documentada.
- El diagnóstico Xenobrane Top-3 Gaps empeora ligeramente respecto al baseline (61,60 % frente a 62,13 %), aunque mejora frente al control uniforme.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo base sin alineación, el despliegue en producción exige evaluación y salvaguardas adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Multiqueue/braid-toroid-520m-surgical
- Modelo base: https://huggingface.co/Multiqueue/braid-toroid-520m
- Writeup y visores 3D interactivos: https://azoa.online/writing/an-fmri-for-llms.html
