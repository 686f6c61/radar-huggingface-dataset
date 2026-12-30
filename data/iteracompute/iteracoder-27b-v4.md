# IteraCompute/IteraCoder-27B-v4

## Resumen

IteraCoder-27B-v4 es un ajuste fino (finetune) de tipo LoRA SFT + ORPO + RLVR sobre el modelo base Qwen/Qwen3.8-27B, desarrollado por IteraCompute. La model card lo describe como un fine-tune orientado a ingeniería de software (SWE), generación de código y uso estructurado de herramientas, con un modo de razonamiento adaptativo que reduce la sobrecarga de tokens de razonamiento en tareas sencillas.

El modelo mantiene la arquitectura multimodal del modelo base (pipeline `image-text-to-text`), con codificador de visión y cabeza de decodificación especulativa Multi-Token Prediction (`mtp.*`) preservados. Según la model card, el ajuste se aplica exclusivamente a las 300 proyecciones del backbone de lenguaje mediante LoRA con rango 8 y alpha 16, fusionando los deltas directamente sobre los shards de safetensors para no eliminar los tensores de visión ni de MTP.

Es relevante ahora como ejemplo de fine-tune que prioriza eficiencia de razonamiento (menos tokens de pensamiento en tareas simples) sin sacrificar la decodificación especulativa ni la visión del modelo base. El repositorio ocupa 55,6 GB y declara licencia Apache-2.0, con variantes publicadas en FP8 y GGUF. El recuento de parámetros indicado en la información disponible no está verificado, por lo que no se infiere tamaño de pesos ni VRAM a partir del nombre del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen/Qwen3.8-27B (familia Qwen 3.5), con codificador de visión y cabeza MTP de decodificación especulativa |
| Parámetros totales | No disponible (el recuento de parámetros de la información disponible no está verificado) |
| Parámetros activos | No disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16 (pesos originales, 51,75 GiB), FP8 [128x128], GGUF (Q4_K_M, Q6_K, Q8_0) en repositorios separados |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1199 tensores, 51,75 GiB según la model card) |

## Arquitectura y entrenamiento

IteraCoder-27B-v4 parte de Qwen/Qwen3.8-27B en un commit fijado (37561816e66b5b9153b1b64c10968c18c1e6f4a0). El fine-tune aplica LoRA con r=8 y alpha=16 únicamente a las 300 proyecciones del backbone de lenguaje y fusiona los deltas directamente sobre los shards de safetensors, en lugar de usar el flujo estándar `merge_and_unload().save_pretrained()`. Según la model card, este método preserva bit a bit los 333 tensores de visión (`model.visual.*`) y los 15 tensores de decodificación especulativa (`mtp.*`).

El entrenamiento es de tres etapas: LoRA SFT, ORPO ligero y KL-RLVR en línea. El conjunto de datos es IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, con 1369 ventanas de SFT y 505 pares contrastivos ORPO orientados a eficiencia de longitud. La model card destaca el ajuste de "disciplina adaptativa" sobre las etiquetas think del plantilla de chat: cierre temprano de las mismas en invocaciones de herramientas de un solo paso (-70,9% de tokens en tareas de nivel `fast`, -61,4% en conjunto), manteniendo razonamiento estructurado en tareas SWE y algorítmicas con múltiples restricciones.

## Capacidades

- Generación de código y resolución de tareas de ingeniería de software (SWE-agent), incluyendo correcciones con múltiples restricciones.
- Uso de herramientas (tool-use) y function calling estructurado, con especial atención a flujos agénticos de varios pasos.
- Razonamiento adaptativo: modo de razonamiento con etiquetas think que reduce la longitud del mismo en tareas simples.
- Capacidades multimodales de entrada (imagen y texto), heredadas del modelo base junto con su codificador de visión.
- Decodificación especulativa mediante la cabeza MTP preservada del modelo base.
- Multilingüe limitado a inglés y chino.
- Conversacional, con plantilla de chat compatible con `enable_thinking`.

## Casos de uso

- Agentes de ingeniería de software (SWE-agent): el modelo está ajustado para resolver tareas de repositorio con uso de herramientas; la preservación de la cabeza MTP permite decodificación especulativa y la disciplina adaptativa de razonamiento reduce la latencia en pasos simples.
- Asistentes de programación en IDE: generación y edición de código con function calling; la variante GGUF Q4_K_M/Q6_K/Q8_0 facilita despliegue local en máquinas de desarrollo.
- Automatización de pipelines de CI/CD: invocación de herramientas estructuradas para consultar estado de builds, abrir parches o interpretar logs; el bajo overhead de tokens de razonamiento en tareas `fast` reduce coste por invocación.
- Atención a desarrolladores con soporte multimodal: el codificador de visión preservado permite adjuntar capturas de errores o diagramas junto con el texto para diagnóstico de problemas de código.
- Evaluación de eficiencia de razonamiento: adecuado para investigación sobre trade-offs entre trayectorias de razonamiento y calidad, ya que la familia incluye versiones de distintos tamaños (según la colección enlazada) y una diagnosticación de presupuesto acotado.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, en comparación con otros fine-tunes de modelos abiertos.
- Benchmarking de function calling: preparado para pruebas con BFCL v3 (simple, multiple, parallel, parallel_multiple, irrelevance) y EvalPlus/LiveCodeBench, según los harness publicados.

## Benchmarks y rendimiento

La model card anuncia secciones de benchmarks de terceros (EvalPlus: HumanEval/HumanEval+ y MBPP/MBPP+; BFCL v3; LiveCodeBench) y una diagnosticación interna de eficiencia con presupuesto acotado. Sin embargo, en la información disponible no se incluyen las cifras numéricas de esos resultados.

| Benchmark | Resultado |
|---|---|
| HumanEval / HumanEval+ (EvalPlus) | No disponible |
| MBPP / MBPP+ (EvalPlus) | No disponible |
| BFCL v3 (function calling) | No disponible |
| LiveCodeBench | No disponible |
| Reducción de tokens de razonamiento | -61,4% en conjunto; -70,9% en tareas de nivel `fast` (según la model card) |

## Requisitos de hardware

- Pesos BF16: 51,75 GiB según la model card; requiere GPU con al menos 80 GB de VRAM (p. ej. A100 80GB, H100 80GB) para inferencia en BF16 con margen para caché KV.
- Variante FP8 [128x128]: reduce aproximadamente a la mitad el requisito de memoria; orientada a GPU con soporte de FP8 como H100 o L40S (estimación basada en el formato, no indicada en la ficha del autor).
- Variantes GGUF Q4_K_M, Q6_K y Q8_0: permiten despliegue local en GPUs de consumo; Q4_K_M es la opción más viable para GPUs de 24 GB (p. ej. RTX 4090), aunque el tamaño exacto de los ficheros GGUF no está disponible en la información.
- Opciones de despliegue: transformers y vLLM (los ejemplos de la model card usan backend vLLM para EvalPlus); llama.cpp y Ollama son viables con los GGUF; TGI no está mencionado.
- La preservación de los tensores `mtp.*` habilita decodificación especulativa para mejorar throughput, si el motor de inferencia lo soporta; no se publican cifras de latencia ni throughput.
- El recuento de parámetros de la información disponible no está verificado y no se usa para estimar VRAM.

## Comparativa con modelos similares

| Modelo | Relación | Licencia | Idiomas | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B | Modelo base | Apache-2.0 | No indicado en esta ficha | Sí (heredada) | IteraCoder-27B-v4 es un fine-tune de este modelo; la model card reporta reducir tokens de razonamiento frente a su plantilla por defecto |
| IteraCoder-27B-v4-FP8 | Variante de cuantización del mismo modelo | Apache-2.0 | en, zh | Sí | Formato FP8 [128x128] |
| IteraCoder-27B-v4-GGUF | Variante de cuantización del mismo modelo | Apache-2.0 | en, zh | No indicado en esta ficha | GGUF Q4_K_M / Q6_K / Q8_0 |
| Otros fine-tunes de la familia IteraCoder (2B, 4B, 9B según la colección) | Modelos hermanos | Apache-2.0 (según colección) | No disponible | No disponible | No se dispone de cifras comparativas en la información |

No se dispone de benchmarks numéricos que permitan comparar el rendimiento frente a alternativas de la misma categoría, por lo que la comparación se limita a datos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: inherente a modelos de lenguaje; no se aportan evaluaciones de factualidad.
- Idiomas: solo inglés y chino; no hay soporte declarado de español u otros idiomas, lo que limita su uso directo en producción en castellano.
- Longitud de contexto: no disponible; no debe asumirse igual que la del modelo base sin verificación.
- El recuento de parámetros de la información no está verificado; no se debe inferir tamaño exacto de pesos a partir de él.
- Los benchmarks anunciados (EvalPlus, BFCL v3, LiveCodeBench) no incluyen cifras en la información proporcionada; no se puede afirmar superioridad cuantitativa frente al modelo base.
- La reducción de tokens de razonamiento (-61,4%) es una métrica reportada por el autor; no se dispone de evaluación independiente de si compromete la calidad en tareas complejas.
- En producción, asegurarse de que el motor de inferencia soporta los tensores `mtp.*` y de visión si se quieren aprovechar; los flujos estándar de exportación con `transformers` pueden eliminarlos, según advierte la model card.
- Licencia Apache-2.0: permite uso comercial sin restricción adicional conocida, pero el cumplimiento debe verificarse también para el modelo base y los datasets utilizados.
- El repositorio se publicó los días 27 y 28 de diciembre de 2026, con 106 descargas y 1 like: es un modelo muy reciente y con validación comunitaria escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub de código de entrenamiento y evaluación: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
