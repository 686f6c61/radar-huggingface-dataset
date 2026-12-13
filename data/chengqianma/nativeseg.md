# ChengqianMa/NativeSeg

## Resumen

NativeSeg es un sistema de segmentación semántica de tomografías computarizadas (TC) en 3D que combina un modelo de lenguaje y visión (VLM) con un decodificador espacial específico para imágenes médicas. Lo desarrolla ChengqianMa y se presenta en el artículo arXiv 2611.24443, con código en GitHub y pesos publicados en Hugging Face bajo licencia Apache 2.0. El modelo parte del backbone Qwen/Qwen3.8-27B, cuyas capas visuales y las 48 capas inferiores del lenguaje permanecen congeladas, y añade adaptadores LoRA, un decodificador espacial y una cabeza de compuerta (gate head) entrenables.

El problema que aborda es la segmentación nativa de estructuras anatómicas en volúmenes de TC a partir de instrucciones en lenguaje natural, sin depender de pipelines especializados separados. Para ello introduce tokens visuales espaciales y un mecanismo de zoom local verificado que refina las predicciones en regiones ambiguas, con una compuerta que decide cuándo aplicar dicho refinamiento. El repositorio contiene cuatro checkpoints del modelo (etapas A y B, refinador local y variante de corte único) y tres baselines controlados para reproducir las comparaciones del artículo.

La relevancia actual reside en que demuestra que un VLM de propósito general, adaptado con un número reducido de parámetros entrenables (entre 34,65 y 56 millones), puede alcanzar una precisión competitiva en segmentación 3D de TC, con valores de DSC de validación en torno al 85-89 por ciento según el checkpoint. El tamaño del repositorio es de 1,0 GB, ya que solo se distribuyen los pesos de los adaptadores y decodificadores, no el backbone completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en transformer (Qwen3.8-27B congelado) con adaptadores LoRA, decodificador espacial y gate head |
| Parametros totales | no disponible (solo se publican los parametros entrenables: 34,65M-56,00M por checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 1,0 GB con checkpoints por carpeta; formato concreto no especificado) |

## Arquitectura y entrenamiento

NativeSeg se construye sobre Qwen/Qwen3.8-27B manteniendo congelados el torreón visual y las 48 capas inferiores del modelo de lenguaje. Sobre esa base se entrenan adaptadores LoRA junto con un decodificador espacial y una cabeza de compuerta. El sistema opera con tokens visuales espaciales que permiten al modelo razonar sobre la geometría del volumen de TC, y con un mecanismo de zoom local multiescala verificado que refina la segmentación en regiones dudosas. La compuerta `<err>` decide cuándo activar ese refinamiento, con un AUROC reportado de 0,957 en su propio conjunto y 0,942 frente a un 2D nnU-Net.

El entrenamiento se organiza en etapas. La etapa A entrena un decodificador de cinco cortes (`five_slice`) con 56,00M de parámetros entrenables y produce la lectura Round-0, usada como ancla de consenso. La etapa B entrena de forma conjunta y extremo a extremo el modelo multironda, también con decodificador de cinco cortes. El refinador local (`nativeseg_local_refiner`) usa un decodificador de corte único con 34,65M de parámetros y aporta el zoom multiescala verificado y la compuerta de error. La variante `nativeseg_single_slice` sirve como inicializador del zoom desacoplado por etapas y como baseline controlado. El artículo no detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, aunque los resultados se reportan sobre TotalSegmentator y un conjunto pediátrico.

## Capacidades

- Segmentación 3D de tomografías computarizadas a partir de instrucciones en lenguaje natural.
- Generación de máscaras de segmentación con decodificador espacial de cinco cortes o de corte único según el checkpoint.
- Refinamiento local multiescala mediante zoom verificado en regiones ambiguas.
- Detección de error mediante compuerta `<err>` con AUROC de 0,957 (propia) y 0,942 (frente a 2D nnU-Net).
- Razonamiento visual-lenguaje sobre volúmenes médicos gracias al backbone Qwen3.8-27B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Segmentación automática de órganos en TC abdominales: el modelo recibe el volumen y una instrucción textual y devuelve la máscara de las estructuras solicitadas, apoyándose en el decodificador de cinco cortes para capturar continuidad entre cortes adyacentes.
- Refinamiento de contornos en regiones ambiguas: el refinador local aplica zoom multiescala verificado sobre las zonas donde la compuerta `<err>` detecta incertidumbre, lo que resulta útil en estructuras pequeñas o de bajo contraste.
- Control de calidad en pipelines de radiómica: la compuerta de error permite marcar automáticamente los casos que requieren revisión humana antes de extraer características cuantitativas.
- Investigación en segmentación pediátrica: el checkpoint de etapa A reporta 85,99 por ciento de DSC en el conjunto pediátrico, lo que lo hace adecuado para estudios con poblaciones infantiles.
- Generación de datasets de entrenamiento: las máscaras producidas pueden usarse como pseudoetiquetas para preentrenar modelos de segmentación supervisados, con la compuerta filtrando los casos de baja fiabilidad.
- Reproducción de baselines académicos: el repositorio incluye los baselines controlados LISA, DenseMLLM y LRN CNN editor sobre Qwen3.8-27B, lo que permite comparar arquitecturas en igualdad de condiciones.
- Integración en estaciones de trabajo radiológicas: al ser un adaptador LoRA sobre un backbone estándar, puede desplegarse junto al VLM base sin reentrenar el modelo completo.

## Benchmarks y rendimiento

Los resultados publicados en la model card se refieren a DSC (Dice Similarity Coefficient) sobre distintos conjuntos:

| Checkpoint | Test DSC | Pediatric DSC | Val DSC | Val6 DSC |
|---|---|---|---|---|
| `nativeseg_stage_a` | 86,01 % | 85,99 % | 85,65 % | 88,72 % |
| `nativeseg_stage_b` | 85,83 % | 86,54 % | 85,44 % | 89,09 % |
| `nativeseg_local_refiner` (AUROC) | 0,957 (propia) | 0,942 (2D nnU-Net) | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K, ni comparaciones numéricas completas frente a los baselines en las tablas del artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio solo contiene los adaptadores y decodificadores (1,0 GB), por lo que la VRAM real depende del backbone Qwen3.8-27B completo, que debe cargarse aparte.
- GPU recomendadas: no disponible en la información proporcionada; el backbone de 27B requiere previsiblemente GPUs de clase A100 o H100 para inferencia completa en precisión nativa.
- ¿Cabe en GPU de consumo? No disponible. El adaptador es pequeño, pero el backbone de 27B excede la VRAM de GPUs de consumo típicas salvo con cuantización agresiva, dato no confirmado.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros entrenables | Contexto | DSC reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NativeSeg (stage B) | 56,00M | no disponible | 89,09 % (Val6) | Apache 2.0 | Hugging Face |
| Baseline LISA sobre Qwen3.8-27B | 34,65M | no disponible | no disponible en la información | Apache 2.0 | Hugging Face (carpeta `baselines/`) |
| Baseline DenseMLLM sobre Qwen3.8-27B | 34,65M | no disponible | no disponible en la información | Apache 2.0 | Hugging Face (carpeta `baselines/`) |
| Baseline LRN CNN editor (2D U-Net) | 10,05M | no aplica | no disponible en la información | Apache 2.0 | Hugging Face (carpeta `baselines/`) |

La comparación con otros sistemas de segmentación médica de la literatura (por ejemplo, nnU-Net) no está disponible de forma numérica en la información proporcionada, salvo el AUROC de 0,942 del refinador frente a un 2D nnU-Net.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre TC, el rendimiento puede degradarse en otras modalidades (RM, PET) no representadas.
- Riesgo de alucinación: no cuantificado en la model card; la compuerta `<err>` mitiga parcialmente este riesgo al marcar casos de baja fiabilidad, pero no lo elimina.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no se especifican; el uso está orientado a instrucciones en lenguaje natural sin detallar cobertura multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el backbone Qwen3.8-27B tiene su propia licencia que debe verificarse por separado antes de un despliegue comercial.
- Caveat para producción: solo se distribuyen los adaptadores y decodificadores; es necesario descargar el backbone completo (Qwen3.8-27B) y aplicar los pesos LoRA, lo que añade complejidad de despliegue y requisitos de VRAM no triviales.
- Validación clínica: no se reportan estudios prospectivos ni validación regulatoria; el uso en diagnóstico clínico requeriría evaluación adicional.
- Reproducibilidad: los resultados de las tablas del artículo no están completos en la model card, lo que limita la verificación independiente de las comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChengqianMa/NativeSeg
- Artículo en arXiv: https://arxiv.org/abs/2611.24443
- Repositorio de código: https://github.com/step-out/NativeSeg
- Backbone base: https://huggingface.co/Qwen/Qwen3.8-27B
