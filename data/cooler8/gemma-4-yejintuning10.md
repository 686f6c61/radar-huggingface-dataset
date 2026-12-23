# cooler8/Gemma-4-yejintuning10

## Resumen

`cooler8/Gemma-4-yejintuning10` es un checkpoint de generación de texto en coreano e inglés derivado de la familia Gemma 4 de Google, publicado por el usuario cooler8 en Hugging Face. Se trata de un ajuste fino (fine-tuning) sobre `google/gemma-4-31B-it` con mezcla selectiva de capas de modelos intermedios (`VIDraft/JGOS-31B-Think`, `FINAL-Bench/JGOS-31B-Citizen-R` y `ActionPower/ActionPower-ELLI-v3`), orientado a razonamiento en coreano con modo "thinking" nativo.

El modelo conserva la arquitectura `Gemma4ForCausalLM` en su variante puramente textual (`gemma4_text`), con la torre de visión eliminada por completo, y suma exactamente 29.954.167.100 parámetros (por debajo de los 30.000 millones). Se distribuye cuantizado en FP8 dinámico mediante `compressed-tensors` (31,38 GB en 7 shards), lo que reduce el peso a la mitad frente a BF16 (59,9 GB) manteniendo, según el autor, métricas equivalentes o superiores en evaluaciones emparejadas.

Su relevancia radica en que es un ejemplo de "model merging quirúrgico" con preservación selectiva de capas: aplica un rampa coseno de protección en las capas bajas (L0–24 con factor 0,15) para conservar representaciones coreanas puras del modelo base, mientras mantiene al 100 % el comportamiento de razonamiento en las capas altas. El autor reporta mejoras de +2,36 puntos porcentuales en su suite interna `kai7_strict` respecto a la versión anterior (v8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `Gemma4ForCausalLM` (`model_type = "gemma4_text"`), 60 capas, `intermediate_size = 20736` |
| Parametros totales | 29.954.167.100 (29,9542 B; margen de 45,83 M bajo 30,0 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de uso de vLLM configura `max_model_len=16384`) |
| Tipos de cuantizacion | FP8 dinámico (`compressed-tensors`, `FP8_DYNAMIC`); pesos en BF16 (1,41 B) y F8_E4M3 (28,54 B) |
| Idiomas soportados | Coreano (`ko`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (7 shards, 31,38 GB en FP8; repo total 31,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y aplica una técnica de mezcla de capas denominada por el autor "surgical-layer-breed" y "layer-selective-merge". Concretamente, conserva las 60 capas del transformer sin eliminar ninguna (`zero layer deletion`), y realiza un injerto selectivo en las capas 34–59 de los pesos MLP procedentes de `FINAL-Bench/JGOS-31B-Citizen-R` con un factor del 40 % (`mlp_a40`). La cuantización se realiza mediante Cholesky-Wanda con precisión float64 y `Multi-Ridge`, con un error relativo de 1,1214 % sobre el conjunto de calibración `calib_256_balanced`.

La innovación principal de esta versión (v10) frente a v9 es la "Steep Lower-Layer Protection Cosine Ramp": un factor de protección que va de 0,15 en las capas L0–24 hasta 1,00 en las capas L36–59. Según el autor, esto preserva el 85 % de la representación coreana pura del modelo JGOS en las capas bajas mientras mantiene intacto el comportamiento de razonamiento (etiquetas `thought` / `channel`) en las capas altas. El entrenamiento se apoya en trazas de razonamiento sintéticas verificadas, aunque el autor no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. Se declara "zero contamination" con 0 coincidencias sobre un índice de 13-gramas de 1.170.030 entradas que cubre 14 benchmarks en coreano e inglés.

## Capacidades

- Generación de texto en coreano e inglés con modo de razonamiento (`enable_thinking=True` por defecto en la plantilla de chat canónica de Gemma 4).
- Razonamiento multi-paso con cadenas de pensamiento extensas (el autor evalúa con `max_tokens=8192` y reporta longitudes medias de ~3.355 tokens en KoBALT-700).
- Razonamiento matemático y STEM: evaluado en `Ko-MuSR` (0,8213) y `Hard-STEM-500` (0,8100).
- Comprensión lingüística avanzada en coreano: sintaxis, semántica y pragmática (KoBALT-700 con 0,6929; nivel L3 de lingüística dura 0,4396).
- Conocimiento profesional coreano: KMMLU-Pro con 0,7682 y CLIcK con 0,9479.
- Seguimiento de instrucciones: IFEval-Ko con 0,9191 (media de 4) y Multi-Marker-600 con 0,8550.
- No soporta visión (la torre de visión se eliminó por completo).
- No se documenta soporte de tool calling / function calling ni de agentes multi-paso en la información proporcionada.
- Capacidad multilingüe limitada a coreano e inglés.

## Casos de uso

- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno en coreano con razonamiento interno activado, adecuado para consultas que requieren explicación de pasos (por ejemplo, resolución de dudas sobre procedimientos administrativos o financieros) gracias a su ventana de contexto amplia configurable en vLLM.
- Generación de código y explicaciones técnicas en coreano: aunque no se documenta tool calling, el modelo puede redactar y comentar código en coreano con cadenas de razonamiento, útil para documentación técnica localizada.
- Evaluación y tutoría educativa en STEM: con 0,8100 en Hard-STEM-500 y 0,8213 en Ko-MuSR, es adecuado para generar explicaciones paso a paso de problemas matemáticos y científicos en coreano.
- Procesamiento de documentos con instrucciones estrictas: IFEval-Ko de 0,9191 lo hace apto para tareas de formato controlado (resúmenes con marcadores, extracción estructurada) en pipelines de automatización documental.
- Clasificación y análisis lingüístico en coreano: su rendimiento en KoBALT-700 (nivel L3 de lingüística dura) lo hace útil para herramientas de análisis sintáctico, corrección de estilo o generación de material didáctico de idioma coreano.
- Despliegue en producción con requisitos de memoria moderados: al estar cuantizado en FP8 (31,38 GB), puede servirse con una sola GPU de 48 GB o con dos GPU de 24 GB en vLLM, con un rendimiento 1,42x superior a BF16 según el autor, lo que lo hace viable para servicios de generación de texto en coreano con presupuesto de hardware contenido.
- Investigación en merging de modelos: el checkpoint sirve como referencia reproducible de técnicas de mezcla selectiva de capas (Cholesky-Wanda, surgical-layer-breed) para investigadores que estudian la preservación de capacidades lingüísticas tras el fine-tuning.

## Benchmarks y rendimiento

Resultados de la suite interna `eval8` del autor (8.209 ítems, `enable_thinking=True`, `max_tokens=8192`, temperatura 0,0):

| Benchmark | v8 (nothink) | v9 | v10 | Δ v8 → v10 |
|---|---|---|---|---|
| KMMLU-Pro (2.822) | 0,7066 | 0,7644 | 0,7682 | +0,0616 |
| CLIcK (1.995) | 0,9830 | 0,9378 | 0,9479 | −0,0351 |
| Ko-MuSR (750) | 0,7653 | 0,8613 | 0,8213 | +0,0560 |
| Com2-Ko (500) | 0,7800 | 0,7440 | 0,7640 | −0,0160 |
| KoBALT-700 | 0,6571 | 0,6486 | 0,6929 | +0,0358 |
| IFEval-Ko (media 4) | 0,8657 | 0,9177 | 0,9191 | +0,0534 |
| Hard-STEM-500 | 0,7920 | 0,8240 | 0,8100 | +0,0180 |
| Multi-Marker-600 | 0,8200 | 0,8467 | 0,8550 | +0,0350 |
| kai7_strict | 0,6844 | 0,7035 | 0,7080 | +0,0236 |
| kai7_mean4 | 0,6882 | 0,7059 | 0,7111 | +0,0229 |

Escalado por longitud de generación (4 benchmarks, `max_tokens` de 2048 a 8192):

| Límite | KMMLU-Pro | CLIcK | Ko-MuSR | Com2-Ko | Media 4 |
|---|---|---|---|---|---|
| 2048 | 0,7172 | 0,9223 | 0,7747 | 0,7360 | 0,7875 |
| 4096 | 0,7473 | 0,9353 | 0,8160 | 0,7600 | 0,8146 |
| 8192 | 0,7682 | 0,9479 | 0,8213 | 0,7640 | 0,8254 |

Comparación A/B de precisión del autor (1.770 ítems emparejados): FP8 dinámico (31,38 GB, 1,42x más rápido) frente a BF16 (59,9 GB), con `bf16_gain = −0,0020`, KoBALT-175 0,6686 en ambos y IFEval 0,8947 en ambos. No se han publicado resultados de benchmarks estándar externos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en FP8: ~31,38 GB de pesos, más overhead de KV cache; con `max_model_len=16384` y `gpu_memory_utilization=0.90` cabe en una GPU de 40–48 GB.
- VRAM estimada en BF16: ~59,9 GB, requiere GPU de 80 GB (A100 80GB, H100 80GB) o sharding en dos GPU.
- GPU recomendadas: A100 80GB, H100 80GB, L40S 48GB o dos RTX 4090/5090 de 24 GB con tensor parallelism.
- No cabe en una única GPU de consumo de 24 GB en FP8 sin sharding; en cuantizaciones GGUF de menor precisión (no publicadas en este repo) podría reducirse, pero no hay datos disponibles.
- Opciones de despliegue: vLLM (documentado en la model card con `max_model_len=16384`), TGI y llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Rendimiento: el autor reporta que FP8 dinámico es 1,42x más rápido que BF16; no se publican cifras absolutas de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| cooler8/Gemma-4-yejintuning10 | 29,95 B | No disponible (ejemplo vLLM a 16.384) | Apache-2.0 | Hugging Face (162 descargas) | FP8, coreano/inglés, thinking nativo |
| google/gemma-4-31B-it | ~31 B | No disponible | Gemma License | Hugging Face | Modelo base oficial, multimodal |
| ActionPower/ActionPower-ELLI-v3 | No disponible | No disponible | No disponible | Hugging Face | Profesor BF16 usado en el merge |
| VIDraft/JGOS-31B-Think | ~31 B | No disponible | No disponible | Hugging Face | Modelo fuente de razonamiento coreano |
| FINAL-Bench/JGOS-31B-Citizen-R | ~31 B | No disponible | No disponible | Hugging Face | Modelo fuente de conocimiento cívico |

La comparativa con alternativas de la misma categoría (modelos de razonamiento coreano de ~30 B) no está disponible más allá de los propios modelos base citados por el autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al derivar de Gemma 4 y de modelos coreanos, es esperable sesgo hacia el coreano y hacia dominios cívicos y administrativos de Corea del Sur.
- Riesgo de alucinación: el modo thinking con cadenas de hasta 8.192 tokens puede producir razonamientos plausibles pero incorrectos; el autor reporta un 16 % de truncamiento en KoBALT-700 a 8.192 tokens, lo que indica que algunas respuestas no se completan.
- Limitaciones de contexto e idioma: solo coreano e inglés; el contexto máximo no está documentado en la información disponible (el ejemplo de vLLM usa 16.384 tokens).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al derivar de `google/gemma-4-31B-it` conviene revisar los términos de la licencia Gemma original, que pueden imponer condiciones adicionales.
- Caveats para producción: el modelo es un fine-tuning personal con 162 descargas y 0 likes, sin validación externa independiente; los benchmarks son internos del autor y no comparables directamente con evaluaciones estándar. La torre de visión está eliminada, por lo que no sirve para tareas multimodales. El truncamiento al 16 % en tareas de razonamiento largo puede requerir aumentar `max_tokens` o gestionar respuestas incompletas.

## Enlaces

- Hugging Face: https://huggingface.co/cooler8/Gemma-4-yejintuning10
- Modelo base principal: https://huggingface.co/google/gemma-4-31B-it
- Modelo fuente de razonamiento: https://huggingface.co/VIDraft/JGOS-31B-Think
- Modelo fuente cívico: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
- Modelo fuente ELLI: https://huggingface.co/ActionPower/ActionPower-ELLI-v3
