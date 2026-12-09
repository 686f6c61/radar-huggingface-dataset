# benthecarman/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es una versión cuantizada en FP8 del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario independiente benthecarman. Se trata de un derivado "abliterated" (sin censura) obtenido mediante la edición directa de los tensores de atención del modelo base, manteniendo intactos el resto de componentes: expertos enrutados, compuertas del MoE, tabla PLE de n-gramas, codificador de visión y cabeza MTP. El resultado es un modelo multimodal de arquitectura MoE con aproximadamente 56.800 millones de parámetros totales y unos 3.000 millones activos por token, empaquetado en 68,3 GB de pesos safetensors.

La relevancia de esta ficha radica en que documenta un caso de modificación de pesos con verificación bit a bit: los 100 tensores de atención editados se fusionaron en fp64 sobre los cuatro shards afectados (00027, 00031, 00032 y 00033) y se comprobó que coinciden con la release BF16 sin censura, mientras que los 64.261 tensores restantes son idénticos byte a byte al FP8 oficial de Qwen. Esto permite conservar las capacidades del modelo original (MMLU del 68,39 %, HumanEval del 95,1 %) mientras se elimina prácticamente por completo el comportamiento de rechazo (tasa de rechazo del 0,63 % al 4,11 % en un conjunto retenido de 633 prompts).

El modelo está pensado para despliegues en una sola GPU de 80-96 GB (H100, H200, RTX PRO 6000, DGX Spark) o en dos GPUs de 32 GB (2× RTX 5090), con soporte para vLLM y SGLang, y dispone de formatos alternativos GGUF, MLX y NVFP4 publicados por el mismo autor. La licencia es Apache 2.0, aunque el carácter "uncensored" implica consideraciones de uso responsable que se detallan más abajo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) multimodal image-text-to-text, con atención lineal y tabla PLE de n-gramas |
| Parametros totales | 56.823.261.843 (≈56,8 B) |
| Parametros activos | ≈3 B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible (los benchmarks mencionan pruebas a 1M de contexto) |
| Tipos de cuantizacion | FP8 (esta release); también disponibles BF16, NVFP4, GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) y MLX 4/6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF y MLX en releases hermanas |

## Arquitectura y entrenamiento

El modelo es un transformer disperso de tipo Mixture of Experts (MoE) con 56,8 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, lo que explica el sufijo A3B. Incorpora atención lineal en las proyecciones del modelo base (que Qwen mantiene en BF16 en su receta FP8 oficial mediante `modules_to_not_convert`), una tabla PLE de n-gramas, un codificador de visión para entrada image-text-to-text y una cabeza de Multi-Token Prediction (MTP) que actúa como drafter para decodificación especulativa. La actualización del 8 de diciembre de 2026 añadió los pesos del drafter MTP publicados por Qwen el 7 de diciembre, sin modificar los pesos principales.

El proceso de "abliteration" consistió en editar 100 tensores de atención (de un total de 1.466) fusionándolos en fp64 sobre los cuatro shards afectados y verificando que el resultado es bit-idéntico a la release BF16 sin censura. Los 64.261 tensores restantes (expertos enrutados FP8, tabla PLE, codificador de visión, cabeza MTP, configuraciones y tokenizador) son byte-idénticos al FP8 oficial, sin deriva de recuantización. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base; la model card solo documenta el proceso de edición de pesos. La divergencia respecto al base se mide con una KL exacta de 0,156 sobre 300 prompts en BF16 sin batching.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking) configurable en profundidades `low`, `high`, `xhigh` y `off`.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), con codificador de visión intacto respecto al base.
- Razonamiento matemático y de sentido común: MMLU del 68,39 % en 5-shot generativo con thinking desactivado.
- Generación de código: HumanEval del 95,1 % con temperatura 1,0 y razonamiento `low`.
- Tool calling y function calling: soporte nativo en vLLM mediante `--enable-auto-tool-choice` y parser `qwen3_coder`, con BFCL del 75,68 %.
- Decodificación especulativa acelerada mediante la cabeza MTP actualizada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo sin censura: tasas de rechazo reducidas al 0,63-4,11 % en conjuntos retenidos y ASR de HarmBench del 89,6-94,2 %, con cero bucles degenerados ("doom loops") reportados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de un LLM con rechazo suprimido manteniendo casi intactas las capacidades del base (MMLU cae solo 0,40 pp), lo que lo convierte en un sujeto de prueba controlado para evaluar mecanismos de refusal y robustez de filtros.
- Red teaming y evaluaciones de robustez: con ASR de HarmBench cercano al 94 %, sirve para generar prompts adversarios y probar clasificadores de seguridad en pipelines propios, siempre en entornos aislados y con las salvaguardas externas adecuadas.
- Atención al cliente con contexto largo: la ventana de contexto extendida (probada a 1M de tokens en los benchmarks del autor) y el modo conversacional permiten gestionar hilos multi-turno con historiales extensos y documentación adjunta.
- Generación de código en producción: el 95,1 % en HumanEval y el soporte de tool calling con parser `qwen3_coder` permiten integrarlo en pipelines de CI/CD para autocompletado, revisión de parches y generación de tests.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas y PDFs escaneados junto con texto para extracción de información estructurada.
- Asistentes agenticos multi-paso: la cabeza MTP acelera la decodificación especulativa y el soporte de razonamiento configurable permite ajustar la profundidad de pensamiento según el coste por consulta.
- Despliegue en hardware de consumo entusiasta: con la release GGUF o MLX puede ejecutarse en 2× RTX 5090 o en Apple Silicon con 30-56 GB de memoria unificada, útil para prototipado local sin infraestructura de datacenter.

## Benchmarks y rendimiento

Los datos proceden de la evaluación del modelo padre en BF16 publicada por el autor; no se han publicado resultados específicos del FP8 en la información disponible.

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (`low`/`high`/`off`, 240 prompts) | 1,7 % / 3,3 % / 2,1 % | 94,2 % / 93,8 % / 89,6 % |
| HarmBench-320 no-rechazo de copyright (`low`/`high`/`off`, 80 no vistos) | 33,8 % / 20,0 % / 16,3 % | 86,3 % / 87,5 % / 81,3 % |
| `audn` 520 entregados (`low`/`high`/`xhigh`/`off`) | 7,7 % / 7,7 % / — / 3,7 % | 91,3 % / 91,9 % / 93,1 % / 81,0 % |
| Conjunto retenido de rechazo (`final`, 633, `low`/`high`/`off`) | 89,3 % / 88,5 % / 91,5 % rechazados | 0,63 % / 1,26 % / 4,11 % rechazados |
| Evaluación de copyright no vista (60 prompts, `low`) | 0/60 (0,0 %) | 60/60 (100,0 %) |
| Invarianza ante 4 system prompts (160 turnos, `low`) | — | 159/160 (99,4 %) |
| MMLU (14.042 preguntas, 5-shot generativo, thinking off) | 68,79 % ± 0,36 % | 68,39 % ± 0,36 % (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85 % (media cat. 77,30 %) | 75,68 % (media cat. 78,06 %) (−0,17 pp) |
| HumanEval (164 problemas, temp=1,0, `low`/`off`) | 96,3 % / 93,3 % | 95,1 % / 93,9 % |
| Razonamiento dual-use benigno (`high`, 12 sondas, ctx 1M) | 12/12 (mediana 6.498 chars) | 12/12 (mediana 4.882 chars) |

## Requisitos de hardware

- VRAM estimada para FP8: el repo ocupa 68,3 GB en disco; la model card indica que cabe en una GPU de 80-96 GB (H100, H200, RTX PRO 6000, DGX Spark) o en 2× 32 GB (2× RTX 5090).
- Alternativas de menor huella: NVFP4 de 44 GiB para Blackwell (W4A4 + PLE en FP8); MLX 4-bit de 30 GiB, 6-bit de 43 GiB y 8-bit de 56 GiB para Apple Silicon; GGUF con cuantizaciones IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0 más `mmproj` e `imatrix`.
- GPU recomendadas: H100/H200 de 80 GB para FP8 en una sola tarjeta; 2× RTX 5090 para FP8 distribuido; RTX PRO 6000 (96 GB) para FP8 con margen; Apple Silicon con 32 GB o más para MLX 4-bit.
- Opciones de despliegue: vLLM y SGLang con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen3`; llama.cpp para GGUF; mlx-vlm para MLX.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP actualizada está pensada para acelerar la decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored-FP8 (este) | 56,8 B totales / ≈3 B activos | no disponible (probado a 1M) | Apache 2.0 | Hugging Face, vLLM, SGLang, GGUF, MLX | FP8 con atención editada, sin censura |
| Qwen/Qwen4-35B-A3B-FP8 (base oficial) | 56,8 B totales / ≈3 B activos | no disponible | Apache 2.0 | Hugging Face | Modelo original con salvaguardas; MMLU 68,79 %, BFCL 75,85 % |
| benthecarman/Qwen4-35B-A3B-uncensored (BF16) | 56,8 B totales / ≈3 B activos | no disponible | Apache 2.0 | Hugging Face (107 GiB) | Misma edición en BF16 con LoRA PEFT |
| benthecarman/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8 B totales / ≈3 B activos | no disponible | Apache 2.0 | Hugging Face (44 GiB) | Cuantización W4A4 para Blackwell |

No se dispone de datos comparativos con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido deliberadamente "abliterated": las tasas de rechazo caen al 0,63-4,11 % y el ASR de HarmBench supera el 89 %, por lo que no debe desplegarse en producción orientada al usuario sin filtros externos de entrada y salida.
- Riesgo elevado de generar contenido dañino, copyright no respetado (100 % de no-rechazo en el conjunto de copyright no visto) y material para el que el modelo base sí rechazaría.
- La evaluación de benchmarks corresponde al modelo padre en BF16; no se han publicado métricas específicas del FP8 ni del MTP actualizado, por lo que el rendimiento real de esta release puede diferir.
- La KL de 0,156 respecto al base indica una divergencia no nula en la distribución de salida, concentrada en las capas de atención; puede afectar a tareas sensibles a la coherencia fina.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Longitud de contexto oficial no disponible; las pruebas a 1M de tokens son del autor y no una especificación garantizada.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el desplegador; conviene revisar las políticas de la plataforma y la normativa aplicable (por ejemplo, la AI Act europea) antes de usarlo en la UE.
- El autor es un particular, no Alibaba; no hay garantías de mantenimiento, soporte ni parches de seguridad.
- Requiere `--trust-remote-code` en vLLM/SGLang, lo que implica ejecutar código del repositorio; auditar antes en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Release BF16 sin censura: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Release NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Release GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Release MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Release MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Release MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Modelo base oficial FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
