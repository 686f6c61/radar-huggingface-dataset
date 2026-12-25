# abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-3.5bpw es un checkpoint cuantizado de forma experimental del modelo de instrucciones Gemma 4 de 12B desarrollado por Google. Lo publica el usuario abliter8-ai y no es una versión oficial del modelo original, sino un derivado obtenido aplicando la receta de cuantización FITQ2 sobre los pesos BF16 del modelo base google/gemma-4-12B-it.

El objetivo del checkpoint es reducir el espacio en disco y el ancho de banda de memoria necesario para la inferencia en GPUs de gama de consumo (16 GB), empaquetando las matrices del transformer a 3,5 bits por peso (bpw) mediante un esquema FITQ2 orientado a ExLlamaV3. Los shards suman 6,61 GB en disco, frente a los más de 20 GB que ocuparía el modelo original en BF16.

Su relevancia es metodológica: el autor publica mediciones de perplejidad (PPL 22,51 frente a 20,88 en BF16) y divergencia KL (0,36 de media) sobre 9.008 tokens held-out en inglés, chino y francés, además de un informe de rendimiento real en RTX 5060 Ti y RTX 5070 Ti de 16 GB. Se trata de un experimento de cuantización agresiva con requisitos concretos de kernel y de compilación de extensiones CUDA, no de un modelo listo para producción sin más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, checkpoint cuantizado en formato gemma4_unified (ExLlamaV3 / EXL3) |
| Parametros totales | 12B en el modelo base; 3.302.972.464 parametros contabilizados en los metadatos del Hub (shards cuantizados) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ2; 3,5 bpw objetivo en las capas del transformer (4,4223 bpw totales por parametro fuente incluyendo tensores laterales); tabla de embeddings de filas a 8 bits; proyeccion de salida separada en FITQ2 a 6 bits |
| Idiomas soportados | No disponible en la model card; las mediciones held-out cubren inglés, chino y francés |
| Licencia | No disponible |
| Formato de pesos | Safetensors en layout de shards ExLlamaV3 (329 contenedores F8_E4M3 en las variantes Basalt); requiere el decoder de tensores FITQ |

Tamaño del repo en el Hub: 6,7 GB. Payload medido: 6.611.217.991 bytes (6,61 GB), equivalente a 3,4995 bpw de texto y 4,4223 bpw total por shard.

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del transformer Gemma 4 de 12B de Google en su variante instruct, sin cambios estructurales respecto al modelo base. La modificación consiste únicamente en la cuantización post-entrenamiento: las capas del transformer se empaquetan con FITQ2 a 3,5 bpw, la tabla de embeddings se reduce a 8 bits por fila y la proyección de salida (lm_head, de forma [3840, 262144]) se cuantiza por separado con FITQ2 a 6 bits.

El procedimiento de conversión mide sensibilidad local agrupando proyecciones relacionadas y evaluando dos niveles de ruido moldeado por Hessiano, y usa 256 filas de calibración de 2.048 tokens procedentes de un corpus mixto incluido. No hay información sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO) en la información proporcionada. La cuantización requiere aplicar un parche a un checkout aislado de ExLlamaV3 en el commit 4a6d9e2255f475bad2dee41a3e07c7e6783f3733 y usar tpurtell/GPTQModel en el commit 6370734015e59803378b6cbbda566aac8a7694af; sin la extensión CUDA compilada de FITQ2, la decodificación en Python de referencia baja a 0,077 tok/s sin caché.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo base google/gemma-4-12B-it.
- Proyecto de razonamiento y matemáticas: MATH-500 con 4/10 aciertos en la variante de 3,5 bpw Basalt, según la matriz de benchmarks publicada por el autor.
- Código: LCB v6 con 4/10 aciertos en la misma variante.
- Conocimiento general: MMLU-Pro con 7/10 aciertos.
- Seguimiento de instrucciones y uso de herramientas: IFEval+Tool con 7/10 aciertos.
- Capacidades multilingües: mediciones held-out en inglés, chino y francés; la cobertura oficial de idiomas no está disponible.
- Capacidad de visión: la model card indica explícitamente que las mediciones publicadas no evalúan precisión de visión.
- No hay datos sobre modo de pensamiento, audio, agentes multi-paso ni decodificación especulativa; la model card indica que las métricas no cubren velocidad especulativa.

## Casos de uso

- Experimentación con cuantización a muy bajo bitrate: el checkpoint permite estudiar el compromiso entre tamaño (6,61 GB) y deriva de distribución (KLD 0,36 de media, PPL 22,51 frente a 20,88) en un modelo instruct de 12B, usando el parche y el script de verificación incluidos.
- Inferencia en GPU de consumo de 16 GB: con una RTX 5070 Ti (896 GB/s) la variante de 3,5 bpw alcanza 61,3 tok/s en decodificación de prosa a pp512 y 59,3 tok/s a pp2048, con un TTFT end-to-end de 150 ms, lo que permite uso interactivo local siempre que se compile la extensión CUDA de FITQ2.
- Evaluación comparativa de recetas de cuantización: las métricas PPL y KL sobre 9.008 tokens en inglés, chino y francés permiten contrastar FITQ2 frente a ExL3 de referencia o frente al modelo BF16 en tareas de modelado de lenguaje.
- Pruebas de generación de código asistida en local: con 61,9 tok/s en decodificación de código a pp512 sobre RTX 5070 Ti, es viable integrar el modelo en un flujo de autocompletado o generación de fragmentos cortos en estación de trabajo, con la limitación de un acierto de 4/10 en LCB v6.
- Validación de seguimiento de instrucciones y tool calling en entornos controlados: los 7/10 en IFEval+Tool permiten prototipar llamadas a herramientas y evaluar formatos de salida antes de migrar a un checkpoint de mayor precisión.
- Investigación sobre alucinación y degradación con cuantización agresiva: el informe del autor registra 33/40 degeneraciones y 3 bloqueos en la variante de 3,5 bpw, lo que convierte el checkpoint en material útil para estudiar fallos de generación a bajo bpw.
- Monitorización de deriva en pipelines multilingües: las mediciones teacher-forced en tres idiomas sirven como línea base para detectar regresiones de calidad al cuantizar modelos instruct de 12B.

## Benchmarks y rendimiento

Matriz publicada por el autor (4x10 Overall sobre cuatro pruebas de 10 ítems cada una; LCB v6, MATH-500, MMLU-Pro e IFEval+Tool):

| Variante | Hardware | 4x10 Overall | LCB v6 | MATH-500 | MMLU-Pro | IFEval+Tool | Decode prosa (pp512/pp2048) | Decode código (pp512/pp2048) | e2e TTFT (pp512) |
|---|---|---:|---:|---:|---:|---:|---|---|---:|
| 12B 3,5bpw-BASALT (13,96 GB) | RTX 5070 Ti 16 GB (896 GB/s) | 55,0% (22/40) | 4/10 | 4/10 | 7/10 | 7/10 | 61,3 / 59,3 tok/s | 61,9 / 59,8 tok/s | 150 ms |
| 12B 2,5bpw-BASALT (13,96 GB) | RTX 5060 Ti 16 GB (448 GB/s) | 30,0% (12/40) | 0/10 | 2/10 | 4/10 | 6/10 | 33,8 / error=2 tok/s | 34,0 / 32,8 tok/s | 262 ms |
| 12B 4,5bpw (ExL3 ref, sin FITQ_SO) | Doble 16 GB PCIe | Timeout (0/1, 300 s) | — | — | — | — | 0,077 tok/s sin caché | — | 38,7 s (3 tokens) |
| 12B-Heretic 4,5bpw (ExL3 ref, sin FITQ_SO) | Doble 16 GB PCIe | Timeout (0/0, 300 s) | — | — | — | — | ~0,44 tok/s con caché FP16 parcial | — | >300 s |
| 31B-Heretic 3,0bpw (ExL3 ref, sin FITQ_SO) | Doble 16 GB PCIe | Forward OOM | — | — | — | — | Crash en forward | — | — |

Calidad de modelado de lenguaje (9.008 tokens teacher-forced, 27 filas, inglés, chino y francés):

| Referencia | PPL referencia | PPL empaquetado | KL mediana | KL media |
|---|---:|---:|---:|---:|
| Source (BF16) | 20,87996 | 22,51461 | 0,177921 | 0,364605 |

Nota del autor: estas mediciones describen deriva de texto y no miden recuperación de benchmarks, comportamiento de rechazo, precisión de visión ni velocidad especulativa.

## Requisitos de hardware

- VRAM estimada para inferencia: los shards pesan 6,61 GB en disco, pero la ruta de referencia de ExLlamaV3 expande los pesos durante la inferencia, por lo que el tamaño de fichero no predice el consumo en tiempo de ejecución. El chunking de lm_head [3840, 262144] reduce la asignación pico de más de 15,47 GiB (OOM) a 2,81 GiB asignados y 2,93 GiB reservados.
- GPU recomendadas: RTX 5070 Ti de 16 GB para la variante de 3,5 bpw-BASALT (61,3 tok/s en prosa); RTX 5060 Ti de 16 GB para 2,5 bpw-BASALT (33,8 tok/s, con error=2 en pp2048).
- Comportamiento en consumer GPU: cabe en GPUs de 16 GB con la extensión CUDA de FITQ2 compilada. En configuraciones de doble GPU de 16 GB por PCIe sin la extensión, la decodificación cae a 0,077–0,45 tok/s y los benchmarks agotan el tiempo límite de 300 s. El control BF16 de Gemma-4-12B repartido en dos GPUs de 16 GB cargó 12,92 + 12,83 GiB y falló en apply_rotary_pos_emb por desajuste de dispositivo en el tensor RoPE.
- Opciones de despliegue: ExLlamaV3 con el parche patch_exllamav3_fitq2.py en el commit indicado, tpurtell/GPTQModel en el commit indicado y la variable FITQ2_STREAM_LAYER=1 para el smoke test. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput medidos: latencia end-to-end hasta el primer token de 150 ms en RTX 5070 Ti (pp512) y 262 ms en RTX 5060 Ti; throughput de 61,3–61,9 tok/s frente a 33,8–34,0 tok/s, atribuido en la model card a la diferencia de ancho de banda (896 frente a 448 GB/s) porque ambas variantes Basalt envían contenedores idénticos de 13.962.500.158 bytes.

## Comparativa con modelos similares

| Aspecto | Gemma-4-12B-it-FITQ2-3.5bpw | 12B 2,5bpw-BASALT | 12B 4,5bpw (ExL3 ref) | 12B-Heretic 4,5bpw (ExL3 ref) |
|---|---|---|---|---|
| Base | google/gemma-4-12B-it | Gemma 4 12B | Gemma 4 12B | Gemma 4 12B (variante Heretic) |
| Shards en disco | 6,61 GB (329 contenedores F8_E4M3, 13,96 GB en Basalt según la matriz) | 13,96 GB | No disponible | No disponible |
| Bits por peso | 3,5 bpw trans. / 4,4223 bpw total | 2,5 bpw | 4,5 bpw | 4,5 bpw |
| 4x10 Overall | 55,0% (22/40) | 30,0% (12/40) | Timeout | Timeout |
| Decode prosa pp512 | 61,3 tok/s | 33,8 tok/s (error=2 en pp2048) | 0,077 tok/s sin caché | ~0,44 tok/s con caché FP16 parcial |
| Licencia | No disponible | No disponible | No disponible | No disponible |

Advertencia del propio autor: las variantes de 2,5 bpw y 3,5 bpw envían los mismos contenedores Basalt de 13.962.500.158 bytes, por lo que la diferencia de velocidad medida corresponde a la GPU utilizada (5060 Ti frente a 5070 Ti) y no a la receta de cuantización. La variante de 2,5 bpw registra además 22/40 degeneraciones, frente a 33/40 degeneraciones y 3 bloqueos en la de 3,5 bpw.

## Limitaciones y advertencias

- Cuantización agresiva: la PPL empaquetada sube de 20,88 a 22,51 y la KL media es 0,3646, lo que implica deriva de texto medible. El propio autor señala que estas métricas no miden recuperación de benchmarks, rechazo, visión ni velocidad especulativa.
- Degeneraciones y bloqueos en generación: 33/40 degeneraciones y 3 bloqueos en la variante de 3,5 bpw-BASALT; 22/40 degeneraciones y un error=2 en pp2048 en la de 2,5 bpw.
- Riesgo de alucinación: no cuantificado en la información disponible; los resultados de 4/10 en MATH-500 y 4/10 en LCB v6, junto con los 7/10 en MMLU-Pro, indican un rendimiento limitado en tareas de razonamiento y código.
- Dependencia de kernel: sin la extensión CUDA compilada de FITQ2, la ruta Python de referencia ExLlamaV3 decodifica a 0,077 tok/s sin caché y agota timeouts de 300 s; no es un checkpoint utilizable con Transformers estándar.
- Memoria en ejecución: los shards ocupan 6,61 GB, pero la ruta de referencia expande los pesos en inferencia; el consumo real de VRAM puede superar ampliamente el tamaño del fichero, y sin chunking del lm_head se han observado OOM por encima de 15,47 GiB.
- Licencia no disponible: no se especifica en los metadatos del Hub ni en la model card, por lo que no puede asumirse uso comercial sin verificar los términos del modelo base google/gemma-4-12B-it.
- Idiomas y contexto: no se publica cobertura oficial de idiomas ni longitud de contexto soportada; las mediciones held-out se limitan a inglés, chino y francés.
- Compatibilidad de engine: el checkpoint usa un layout de shards específico de ExLlamaV3 con commits fijados; no hay evidencia en la información disponible de soporte en vLLM, llama.cpp, Ollama o TGI.
- Control BF16 en multi-GPU: el reparto del modelo base en dos GPUs de 16 GB falló en apply_rotary_pos_emb por desajuste de dispositivo, lo que limita las comparativas de referencia en ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-3.5bpw
- Modelo base (revisión pinada): https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Informe interactivo "Gemma-4 FITQ2 Family Evaluation": https://artifacts.abliter8.ai/reports/fitq2-gemma4-family.html
- Informe interactivo "FITQ2 Suite Overview": https://artifacts.abliter8.ai/reports/fitq2-suite-overview.html
