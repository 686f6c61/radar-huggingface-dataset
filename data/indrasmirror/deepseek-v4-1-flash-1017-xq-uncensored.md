# IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1017-XQ-Uncensored es una cuantización mixta de precisión extremadamente agresiva del modelo base DeepSeek-V4.1-Flash-1017, publicada por el usuario IndrasMirror bajo licencia MIT. El modelo original es un MoE de 552.000 millones de parámetros con 40 capas y 384 expertos enrutados por capa (top-6 por token), más un experto compartido, Hyper-Connections, atención dispersa CSA y una memoria n-gram llamada Engram. La versión XQ comprime los 15.360 expertos enrutados a una media de 2,25 bits por peso mediante una mezcla de formatos ternario (PTQ1_0), 2-bit (Q2_0), 3-bit (Q3_K) y FP4 nativo (MXFP4), reduciendo el tamaño a 163 GB en la build V4.

El objetivo declarado es ejecutar un modelo de 552B en un PC de gama alta con una RTX 4090 (24 GB de VRAM), 90 GB de RAM y almacenamiento NVMe, algo inviable con cuantizaciones convencionales. Para ello se apoya en Xolotl (antes Strata-DSV4.1), un motor de inferencia específico que carga los formatos por experto que llama.cpp, Ollama o LM Studio no soportan. La variante está marcada como "uncensored" y dispone de más de 8.300 descargas y 69 likes en el Hub, con la última actualización el 31 de diciembre de 2026.

La relevancia actual reside en que demuestra que un MoE de este tamaño puede servir en hardware de consumo con un compromiso calidad/velocidad medido (86,9 % de acuerdo top-1 con el modelo completo en filas retenidas) y tasas de decodificación de 26 a 41 tokens por segundo según el modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con 40 capas, 384 expertos enrutados por capa (top-6), experto compartido, Hyper-Connections, atención dispersa CSA, memoria Engram n-gram |
| Parametros totales | 552.000 millones en el modelo base; los metadatos del Hub informan de 35.405.824 para el repositorio cuantizado |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona pruebas con prompts de 6,5K y 8K) |
| Tipos de cuantizacion | Mezcla por experto: PTQ1_0 ternario (1,75 bits), Q2_0 (2,25 bits), Q3_K (3,44 bits), MXFP4 nativo (4,25 bits); media de 2,25 bits en expertos. Mitad densa en Q8_0 o Q6_K; embedding, compresor e indexador en F16; normas, router y mHC en F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Propietario de Xolotl (no es GGUF estándar); builds v2, v3, v4 y v4-fast |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura MoE con 40 capas y 384 expertos enrutados por capa, seleccionando 6 por token, lo que suma 15.360 expertos que contienen 543.600 millones de pesos. A ellos se añade un experto compartido, mecanismos Hyper-Connections, atención dispersa CSA y una memoria Engram basada en n-gramas.

La cuantización XQ asigna a cada proyección gate/up y down de cada experto un formato distinto según su "calor" (frecuencia de activación): el 57,7 % de los pesos de expertos queda en ternario PTQ1_0, el 22,7 % en Q2_0, el 12,7 % en Q3_K y el 6,9 % en MXFP4 nativo sin modificar. La build V4 incorpora una refinación XQ sobre todos los expertos enrutados y un conjunto de calibración más amplio extraído de datos reales de código y agentes. La mitad densa se recuantiza a Q6_K en carga por defecto mediante `STRATA_DENSE_REQUANT=q6_K`, liberando unos 1,7 GB de VRAM. Existe un modo rápido opcional que crea una copia en Q2_K de los dos formatos de experto más grandes (1.056 expertos FP4 nativos y 1.778 Q3_K), construida con una matriz de importancia a partir de 120 prompts de código y agentes. No se dispone de información sobre los datos de entrenamiento originales ni sobre si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de propósito general.
- Generación de código y tareas de agente ("agentic coding"), con el modo de pensamiento activado en las pruebas de Gauntlet.
- Ejecución de tareas multi-turno y multi-paso; el benchmark Gauntlet v3-small evalúa agentes con 10 turnos y pruebas ocultas.
- Soporte de etiquetas think para razonamiento interno (mencionadas en la model card como modo de pensamiento activado).
- Capacidades multilingües: no disponibles.
- Visión y audio: no disponibles.
- Capacidad de tool calling y function calling: no disponible en la información proporcionada.
- Variante "uncensored": el autor elimina o atenúa restricciones de contenido, aunque no se documentan mecanismos concretos.

## Casos de uso

- Ejecución local de un MoE de gran tamaño en un PC de gama alta: la cuantización de 2,25 bits por experto permite cargar 163 GB en RTX 4090 + 90 GB de RAM + NVMe, algo imposible con formatos estándar como GGUF Q4.
- Agentes de código autónomos: el modo rápido decodifica a 41,1 tok/s resolviendo 8 de 12 tareas Gauntlet, adecuado para ejecuciones largas de agente donde la latencia importa más que el token exacto.
- Asistente de generación de código en editor con contexto de 8K: el modo normal mantiene un 87,01 % de acuerdo top-1 y 0,512 de NLL, con 26,1 tok/s.
- Investigación en cuantización extrema: el repositorio sirve como referencia para estudiar formatos ternarios, MXFP4 y asignación por experto en modelos MoE.
- Despliegue en entornos sin GPU de datacenter: la combinación VRAM+RAM+NVMe permite servir el modelo sin H100 ni A100, útil para prototipos y pruebas de concepto.
- Borradores y chat interactivo: el modo fast, al ser lossy (86,16 % top-1), encaja en generación de borradores o generación especulativa, mientras que el modo normal se reserva para producción donde cada token cuenta.
- Evaluación y benchmarking de modelos MoE comprimidos: las métricas de KL y acuerdo top-1 frente al modelo FP8 permiten medir el coste de la compresión en casos de uso concretos.

## Benchmarks y rendimiento

Resultados publicados en la model card (RTX 4090, V4, Q6_K denso, prompt de 8K):

| Métrica | Normal | Fast |
|---|---|---|
| Decodificación (tok/s) | 26,1 | 33,0 (+27 %) |
| Acuerdo top-1 (short34) | 87,01 % | 86,16 % |
| NLL (short34) | 0,512 | 0,540 |
| Gauntlet v3-small (tareas resueltas) | 8/12 | 8/12 |
| Puntuación Gauntlet | 4,99 | 4,99 |
| Decodificación en tareas Gauntlet (tok/s) | 32,6 | 41,1 (+26 %) |

Otros datos: con `rank-1017-v4.bin` se obtiene 86,9 % de acuerdo top-1 y KL 0,306, frente a 86,8 % y 0,316 con la ranking de V3. El cambio de densa Q8_0 a Q6_K costó KL 0,2281 a 0,2306 y acuerdo top-1 de 85,87 % a 85,76 % en 100 fixtures (frente al modelo FP8).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 24 GB en RTX 4090 como mínimo recomendado; el modo denso Q6_K libera ~1,7 GB. El modelo completo ocupa 163 GB (V4/V3) o 152 GB (V2), repartidos entre VRAM, 90 GB de RAM y NVMe.
- GPU recomendadas: RTX 4090 (24 GB) es la configuración objetivo del autor. No se documentan otras GPU.
- Consumer GPU: sí, en RTX 4090 con 90 GB de RAM y NVMe. No se especifica soporte en GPU con menos VRAM.
- Opciones de despliegue: exclusivamente Xolotl (con `ds41-engine.sh`); incompatible con llama.cpp, Ollama y LM Studio porque usa formatos por experto no estándar. El modo fast requiere Xolotl del 7 de noviembre de 2026 o posterior y 40 GB adicionales en NVMe.
- Latencia y throughput: 26,1 tok/s normal y 33,0 tok/s fast en prompt de 8K; 32,6 y 41,1 tok/s en tareas de agente Gauntlet.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-XQ (este) | 552B MoE, ~2,25 bits/expertos | no disponible | 87,01 % top-1 en pruebas propias; 8/12 Gauntlet | MIT | Hugging Face, requiere Xolotl |
| DeepSeek-V4.1-Flash-1017 (base) | 552B MoE | no disponible | referencia de precisión completa | no disponible | Hugging Face (`deepseek-ai`) |
| Build V3 de la misma serie | 552B MoE, 163 GB | no disponible | 86,8 % top-1, KL 0,316 | MIT | Hugging Face |
| Build V2 de la misma serie | 552B MoE, 152 GB | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks frente a modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2,25 bits por experto es extremadamente agresiva; se pierde precisión respecto al modelo completo (86-87 % de acuerdo top-1, no 100 %).
- El modo fast es lossive (lossy) por diseño: degrada el NLL de 0,512 a 0,540 y el top-1 de 87,01 % a 86,16 %; debe usarse solo de forma opt-in.
- Riesgo de alucinación no evaluado en la model card; la cuantización puede amplificar errores en tareas sensibles.
- Sesgos conocidos: el autor la etiqueta como "uncensored", lo que implica que puede generar contenido que el modelo base filtrado rechazaría; no hay guías de uso responsable documentadas.
- Idiomas soportados no especificados; no está claro el comportamiento en castellano u otros idiomas distintos del inglés.
- Incompatible con runtimes estándar: no es un GGUF de llama.cpp/Ollama/LM Studio; requiere Xolotl y sus kernels específicos.
- Requiere hardware poco común: RTX 4090 + 90 GB de RAM + NVMe con espacio para 163 GB (más 40 GB si se usa el modo fast).
- El repositorio ocupa 532,5 GB, por lo que la descarga completa es costosa en tiempo y almacenamiento.
- Licencia MIT permite uso comercial, pero no se documentan restricciones adicionales del modelo base ni del contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IndrasMirror/DeepSeek-V4.1-Flash-1017-XQ-Uncensored
- Motor Xolotl: https://github.com/Indras-Mirror/Xolotl
- Base Strata: https://github.com/Niko1221/Strata
- Documentación del modo fast: https://github.com/Indras-Mirror/Xolotl/blob/main/docs/XOLOTL_FAST.md
- Herramienta Gauntlet: https://github.com/Indras-Mirror/Xolotl/tree/main/tools/gauntlet
- Proyecto PROMETHEVS (idea de compress-then-correct): https://github.com/Magnvs7/Promethevs
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
