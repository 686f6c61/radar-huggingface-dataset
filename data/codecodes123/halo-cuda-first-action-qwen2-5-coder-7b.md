# codecodes123/halo-cuda-first-action-qwen2.5-coder-7b

## Resumen

Halo CUDA first-action es un adaptador PEFT (LoRA) publicado por el usuario codecodes123 sobre el modelo base Qwen/Qwen2.5-Coder-7B-Instruct, en el marco de la competición White Circle Halo (pista ft-hf). No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero destinado a una tarea muy concreta: la generación de la primera acción en episodios de agente sobre problemas de transformaciones afines enteras y sumas de filas con salida int64, ejecutados mediante mini-swe-agent 2.4.6 sobre una GPU H200. El adaptador aplica LoRA de rango 8 sobre las proyecciones q_proj y v_proj con formulación REINFORCE (GRPO offline), coeficiente KL de 0,02 y tasa de aprendizaje de 1e-5.

El interés técnico del artefacto no reside en su rendimiento —que es nulo— sino en su valor como registro reproducible de un experimento de RL: incluye corpus completo, manifiesto de componentes, hashes SHA-256 de los ficheros PEFT, receta de entrenamiento ejecutada y evaluación emparejada con intervalos bootstrap. La evaluación final de 12 ensayos emparejados (tres semillas por tarea en dos tareas) arroja una media de 0,0 tanto para la política base como para la entrenada, sin mejora medible.

Es relevante ahora como caso de estudio de fallo de señal en RL con recompensas escasas y como ejemplo de publicación transparente de resultados negativos, algo poco frecuente en el ecosistema de adaptadores en Hugging Face. No debe confundirse con un modelo listo para producción: es un artefacto de investigación con fecha de creación futura (diciembre de 2026) y cero validación de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 7B en el modelo base; adaptador LoRA de rango 8 sobre q_proj y v_proj (número exacto de parámetros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-Coder-7B-Instruct soporta 32.768 tokens, aunque el entrenamiento usó 8.192 tokens de prompt y 4.096 de acción |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en BF16 safetensors; el base admite cuantización estándar de Qwen2.5) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-Coder-7B-Instruct (revisión inmutable c03e6d358207e414f1eca0bb1891e29f1db0e242) |
| Dataset de entrenamiento | codecodes123/halo-cuda-first-action-rlvr |
| Descargas | 29 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. El ajuste es un LoRA de rango 8 (alpha 16, dropout 0) aplicado exclusivamente a q_proj y v_proj, entrenado en BF16 con la formulación REINFORCE de Halo offline GRPO. El entrenamiento completó tres actualizaciones de optimizador sobre el corpus scaffolded-v2, con acumulación de las 12 filas retenidas por actualización. Se registraron tres normas de gradiente finitas y no nulas, y 112 tensores del adaptador cambiaron entre los checkpoints 1 y 3; el checkpoint-3 fue predeclarado y seleccionado sin retroalimentación de evaluación.

La recolección de datos usó 16 episodios de la política base en cuatro grupos fijos, generados con mini-swe-agent 2.4.6 sobre una H200. Las tareas implementan transformaciones afines enteras (3*x - 7) y totales de filas con salida int64; cada episodio permite seis acciones, 8.192 tokens de prompt, 4.096 de acción y 600 segundos. El preprocesado estándar de Halo descartó un grupo cuyos cuatro rewards eran todos 0,8, dejando 12 filas de optimización de tres grupos. El GRPO offline entrena únicamente la primera acción muestreada, etiquetada con el reward final del episodio completo; los turnos posteriores influyen en el resultado pero no reciben pérdida directa, lo que constituye una limitación estructural del método aplicado.

## Capacidades

- Generación de texto y código sobre el modelo base Qwen2.5-Coder-7B-Instruct, incluyendo código CUDA embebido en submission.py.
- Generación de acciones de agente de un solo paso en entornos mini-swe-agent (formato de acción estructurado).
- Razonamiento sobre transformaciones afines enteras y sumas de filas con salida int64 (dominio de entrenamiento).
- Construcción de extensiones CUDA, bindings y lanzamiento en el stream actual (según el prompt de las tareas).
- Tool calling y function calling: heredados del modelo base, no validados tras el ajuste.
- Razonamiento multi-paso y agentes: el adaptador solo modela la primera acción; no se ha evaluado su comportamiento en cadenas largas.
- Capacidades multilingües: no disponibles en la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Estudio de reproducibilidad en RL: el artefacto incluye hashes SHA-256, manifiesto de componentes, receta de entrenamiento y registros de ejecución, lo que permite replicar exactamente el experimento y auditar cada decisión.
- Análisis de fallo de señal en GRPO offline: sirve para investigar por qué una recompensa escasa (0,8 en 8 de 16 episodios, 0 en 7) y un preprocesado que descarta un grupo completo no producen mejora medible.
- Referencia metodológica para evaluaciones emparejadas: el diseño de 12 ensayos con tres semillas por tarea, orden alternado base/entrenado y bootstrap de 10.000 extracciones es un patrón reutilizable en otros ajustes.
- Docencia sobre publicación de resultados negativos: útil para mostrar cómo documentar un adaptador sin inflar métricas ni ocultar fallos.
- Pruebas de infraestructura de evaluación CUDA: los informes de elegibilidad embedded-CUDA (11 starters sin modificar, 1 wrapper con .cu separado) documentan un modo de fallo concreto en pipelines de grading.
- Integración controlada en pipelines de CI para validar que un adaptador cargado produce logits finitos: el reload de producción está verificado, aunque no la calidad.
- No recomendado para generación de código en producción, atención al cliente ni tareas generales: la evaluación muestra 0,0 en ambas tareas y no hay validación fuera del dominio.

## Benchmarks y rendimiento

Los únicos datos publicados son la evaluación emparejada del adaptador frente a la política base, no benchmarks estándar (MMLU, HumanEval, GSM8K).

| Tarea emparejada | Media base | Media entrenada | Entrenada − base | Intervalo pareado 95% |
|---|---|---|---|---|
| FP32 TopK | 0,0 | 0,0 | 0,0 | null |
| Contornos OpenCV | 0,0 | 0,0 | 0,0 | null |
| Agregado equiponderado | 0,0 | 0,0 | 0,0 | null |

El intervalo es null porque las 10.000 extracciones bootstrap fueron todas cero. Tres pares por tarea no establecen equivalencia general entre políticas. Los 12 ensayos fallaron la elegibilidad embedded-CUDA: 11 starters quedaron sin modificar y el restante usó un wrapper Python con fichero .cu separado. No se evaluaron casos de corrección ni de tiempo. Las referencias de confianza pasaron 196/196 comprobaciones TopK y 1.156/1.156 de contornos. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 7B en BF16 requiere aproximadamente 14-16 GB; en cuantización de 4 bits, unos 4-5 GB. El adaptador LoRA añade una cantidad marginal (rango 8 sobre dos proyecciones).
- GPU recomendadas: H200 (usada en la recolección), A100 40/80 GB, H100 para entrenamiento y evaluación a gran escala.
- Consumer GPU: cabe en RTX 4090 (24 GB) en BF16 y en RTX 3090/4080 (16 GB) con cuantización de 8 bits; en 4 bits cabe en GPUs de 8 GB.
- Despliegue: vLLM, TGI, llama.cpp y Ollama para el modelo base fusionado; el adaptador PEFT requiere cargarlo con la librería peft o fusionarlo previamente con merge_and_unload.
- Latencia y throughput: no disponibles. El entrenamiento usó 8.192 tokens de prompt y 4.096 de acción por episodio con 600 segundos de límite, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Halo CUDA first-action (este) | 7B + LoRA r8 | no disponible | 0,0 en ambas tareas | apache-2.0 | Hugging Face, 29 descargas |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | 32.768 tokens | 0,0 en ambas tareas (política base) | apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores GRPO comparables en la competición | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores de la competición White Circle Halo en la información proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- Rendimiento nulo medido: base y entrenada obtienen 0,0 en las dos tareas; no hay evidencia de mejora.
- Todos los ensayos fallaron la elegibilidad embedded-CUDA, por lo que la evaluación no midió corrección ni tiempos reales.
- El GRPO offline solo entrena la primera acción; los turnos posteriores no reciben pérdida directa, lo que limita el aprendizaje de cadenas largas.
- El preprocesado descartó un grupo completo (cuatro rewards de 0,8), reduciendo el corpus a 12 filas de tres grupos.
- Solo tres actualizaciones de optimizador: insuficiente para extraer conclusiones generales sobre el método.
- Tres pares por tarea no establecen equivalencia entre políticas; los intervalos son null.
- Sesgos conocidos: no documentados; hereda los del modelo base Qwen2.5-Coder-7B-Instruct.
- Riesgo de alucinación: alto en código CUDA fuera del dominio entrenado, dado que no hay validación de calidad.
- Idiomas soportados no documentados; no se garantiza comportamiento multilingüe.
- Licencia apache-2.0 permite uso comercial del adaptador, pero el modelo base tiene sus propios términos que deben respetarse.
- Fecha de creación futura (2026-12-09) y repo de 0,0 GB: verificar integridad antes de cualquier uso.
- No usar en producción sin una evaluación propia sobre el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codecodes123/halo-cuda-first-action-qwen2.5-coder-7b
- Dataset de entrenamiento y registros: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr
- Receta de entrenamiento ejecutada: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/24cb5d55bf413e1109a68b35b1a8cfdca7c78559/reproduction/training.yaml
- Registro de finalización del entrenamiento: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/training/scaffolded-v2/training/completed.json
- Manifiesto de componentes: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/release-manifest.json
- Resumen de evaluación: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/evaluation/081bfb2889834d5aa77725b92852ca6b/eval-corrected/evaluation/summary.json
- Recibo de fuente de evaluación: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/evaluation/081bfb2889834d5aa77725b92852ca6b/audit/source.json
- Preflight de referencia TopK: https://huggingface.co/datasets/codecodes123/halo-cuda-first-action-rlvr/blob/main/evaluation/081bfb2889834d5aa77725b92852ca6b/eval-corrected/reference-preflight/topk-full.json
- Writeup del proyecto: https://huggingface.co/spaces/codecodes123/halo-cuda-rlvr
- Commit de lanzamiento en GitHub: https://github.com/aseembits93/halo/commit/457dc991819b938edd88d6eeb20d3a10ac6eac60
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
