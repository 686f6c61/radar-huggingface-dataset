# eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO

## Resumen
CellTrack-Repair-Qwen3.8-27B-DPO es un modelo vision-lenguaje derivado de Qwen/Qwen3.8-27B mediante fine-tuning supervisado y posterior optimización de preferencias a nivel de trayectoria (DPO), desarrollado por el usuario eternalaudrey para corregir el seguimiento celular en vídeos de microscopía. El modelo actúa como agente de revisión: inspecciona imágenes de microscopía, sigue el movimiento y el linaje de las células, propone ediciones sobre el tracking y cierra un episodio de reparación, tras el cual un harness externo (celltrack-agent) aplica las ediciones y puntúa el resultado.

La relevancia del modelo radica en su especialización agéntica: no es un VLM genérico, sino un VLM entrenado para trabajar con un conjunto de herramientas de evidencia y ediciones estructuradas en un bucle de hasta 16 llamadas por episodio. El repositorio contiene pesos en safetensors ya fusionados tras el DPO (no requiere adaptadores LoRA en inferencia), y se publica bajo licencia Apache 2.0. El modelo se acompaña de un benchmark específico, CellTrack-Repair-Bench, con 647 casos y 881 errores objetivo de tracking.

El interés actual reside en la escasez de modelos abiertos orientados a proofreading de tracking celular con evaluación reproducible y receta de entrenamiento publicada (incluido un paper en arXiv). Aun así, su uso queda acotado a investigación científica y depende de la calidad del tracking inicial y del harness.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (base Qwen3.8-27B) preparada para uso agéntico con herramientas |
| Parametros totales | 27.356.728.560 (fuente: metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors sin cuantizar; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fusionados (shards), mas configuración y tokenizer/processor |
| Pipeline | image-text-to-text |
| Tamaño del repo | 54,7 GB |
| Modelo base | Qwen/Qwen3.8-27B (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B, una arquitectura transformer vision-lenguaje. Sobre ella se aplica un fine-tuning supervisado y, a continuación, un DPO a nivel de trayectoria ("trajectory-level DPO") cuyos pesos se fusionan en el modelo final. En inferencia no se mantiene ningún adaptador LoRA.

Los datos de DPO consisten en 1.524 pares de entrenamiento y 78 pares de validación, con una época, tasa de aprendizaje 5e-05, beta 0,1, coeficiente RPO 0,2 y configuración LoRA de rank 32 y alpha 64. El modelo se entrena específicamente para operar dentro de un harness (celltrack-agent) que expone herramientas de inspección de imágenes y de edición estructurada del tracking; el harness aplica las ediciones propuestas y puntúa el resultado. Se cita un paper asociado con identificador arXiv:2612.30657, aunque en la información disponible no se describe el detalle del dataset de SFT ni la composición de los 1.524 pares de preferencias.

## Capacidades
- Generación de texto sobre imágenes de microscopía (pipeline image-text-to-text).
- Razonamiento visual sobre vídeos de microscopía: seguimiento del movimiento celular y del linaje.
- Propuesta de ediciones estructuradas de tracking a través de la herramienta `apply_edit` del harness.
- Uso agéntico con múltiples llamadas a herramientas (presupuesto documentado de 16 llamadas por episodio).
- Modo de razonamiento de bajo esfuerzo ("low-effort reasoning") según la receta de evaluación publicada.
- Temperatura 0 en la configuración recomendada de evaluación, lo que implica uso determinista.
- Capacidades multilingües: no disponible (no se documentan idiomas).
- Capacidades generales (código, matemáticas, tool calling genérico): no documentadas específicamente más allá del uso agéntico en este harness.

## Casos de uso
- Proofreading automatizado de tracking celular en investigación de bioimagen: el modelo revisa un vídeo con su tracking inicial, inspecciona los errores candidatos mediante herramientas y propone ediciones que el harness aplica; su ventana de trabajo se adapta al episodio de reparación definido por el harness (hasta 16 llamadas).
- Revisión de linajes celulares en estudios de división y migración: el modelo sigue la trayectoria de las células y propone correcciones de asociación antes de validar el linaje contra anotaciones de referencia.
- Triaje de conjuntos de datos de tracking de alta tasa de error: se usaría para localizar y corregir de forma semiautomática los errores más frecuentes antes de una revisión manual posterior, dado que el benchmark reporta tasas de eliminación de objetivos de entre el 53,0% (out-of-distribution) y el 72,2% (in-distribution).
- Punto de partida para pipelines de anotación asistida: el modelo y su harness pueden integrarse en flujos donde un anotador humano valida las ediciones propuestas, reduciendo el tiempo de limpieza de tracks en vídeos de microscopía largos.
- Evaluación reproducible de agentes en bioimagen: CellTrack-Repair-Bench permite comparar versiones del modelo y del harness sobre 647 casos de siete colecciones de microscopía y 110 vídeos reservados.
- Investigación sobre DPO en tareas agénticas de visión: la receta publicada (1.524 pares, beta 0,1, RPO 0,2, LoRA rank 32) sirve de base para reproducir o transferir la técnica a otros dominios de edición estructurada con herramientas.
- Despliegue en plataformas compatibles con endpoints de Hugging Face: el tag `endpoints_compatible` sugiere que puede servirse sin adaptaciones específicas en infraestructura estándar de transformers.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre CellTrack-Repair-Bench (647 casos, 881 errores objetivo en siete colecciones de microscopía; razonamiento de bajo esfuerzo con el razonamiento previo retenido, temperatura 0, presupuesto de 16 llamadas a herramientas por episodio):

| Split | Episodios evaluados | Objetivos eliminados | Episodios limpios | Errores introducidos | Tasa de rechazo de ediciones | Segundos medios por episodio |
|---|---:|---:|---:|---:|---:|---:|
| In-distribution | 387 | 369/511 (72,2%) | 228 (58,9%) | 191 | 7,4% | 75,8 |
| Zero-shot OOD | 260 | 196/370 (53,0%) | 108 (41,5%) | 111 | 9,7% | 103,1 |
| Todos los casos | 647 | 565/881 (64,1%) | 336 (51,9%) | 302 | 8,4% | 86,8 |

Definiciones de la card: un episodio limpio es aquel que elimina todos los objetivos sin introducir un nuevo error de tracking; la tasa de rechazo de ediciones es la fracción de llamadas a `apply_edit` rechazadas por el harness.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparativas con modelos de la misma categoría.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 27.356.728.560 parámetros en safetensors (54,7 GB de repo), el cálculo en precisión nativa (bf16/fp16) supera los 50 GB de pesos, lo que sugiere hardware de clase A100 80 GB, H100 o H200 para una carga completa sin cuantizar.
- GPU recomendadas: no documentadas por el autor. Por tamaño, se esperarían A100 80 GB, H100 80 GB o nodos multi-GPU para el modelo fusionado; no se documenta compatibilidad con GPU de consumo.
- Cabe en GPU de consumo: no disponible (no se publican cuantizaciones ni versiones GGUF en este repo).
- Opciones de despliegue: el autor referencia un script de servicio para Qwen3.8 en el repo `celltrack-agent` (`scripts/train/serve_qwen38.sh`) y una guía de ejecución agéntica (`docs/running.md`). El tag `endpoints_compatible` indica compatibilidad con endpoints estándar. Concretamente, no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: la card reporta tiempo medio por episodio en la evaluación de 75,8 s (in-distribution), 103,1 s (zero-shot OOD) y 86,8 s (todos los casos). El propio autor advierte que el tiempo de ejecución depende del hardware y de la configuración de servicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en cell tracking repair | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellTrack-Repair-Qwen3.8-27B-DPO | 27.356.728.560 | no disponible | 64,1% de objetivos eliminados, 51,9% episodios limpios en CellTrack-Repair-Bench (647 casos) | Apache 2.0 | Hugging Face (57 descargas) |
| Qwen/Qwen3.8-27B (base) | 27B (aprox., según nombre) | no disponible | no disponible (no evaluado en esta tarea en la card) | licencia de Qwen (no detallada aquí) | Hugging Face |
| Alternativas específicas de proofreading de cell tracking | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información disponible modelos abiertos comparables o con evaluación en el mismo benchmark. La única comparación documentada es la atribución al modelo base Qwen/Qwen3.8-27B.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos específicos. Al ser un modelo derivado de Qwen3.8-27B entrenado sobre datos de microscopía, hereda cualquier sesgo del modelo base; no se detalla su composición.
- Riesgo de alucinación: la propia card advierte que las ediciones predichas "pueden introducir errores"; en la evaluación se introdujeron 302 errores nuevos en 647 episodios, frente a 336 episodios limpios.
- Rendimiento variable según tipo celular y modalidad de microscopía: la card indica explícitamente que el rendimiento depende del tipo de célula, la modalidad de microscopía y la calidad del tracking inicial. La brecha entre in-distribution (72,2% de objetivos eliminados) y zero-shot OOD (53,0%) es notable.
- Dependencia del harness: el modelo no funciona de forma autónoma; requiere el harness `celltrack-agent`, las herramientas de inspección y edición, y un episodio interactivo. Sin ese entorno no puede aplicar cambios.
- Limitaciones de idioma y contexto: no disponible (no se documentan idiomas soportados ni longitud de contexto).
- Uso previsto restrictivo: la card indica uso para investigación científica en proofreading automatizado de cell tracking; no se documentan usos fuera de ese dominio.
- Licencia: Apache 2.0 para el modelo, pero el benchmark asociado contiene colecciones bajo sus propios términos, que habría que revisar por separado antes de reutilizarlo.
- Restricciones de producción: no se documentan garantías de servicio, ni cuantizaciones optimizadas, ni benchmarks generales. La tasa de rechazo de ediciones del harness (8,4% global) obliga a controlar el coste de recuperación de errores en bucles agénticos.

## Enlaces
- Ficha de Hugging Face: https://huggingface.co/eternalaudrey/CellTrack-Repair-Qwen3.8-27B-DPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de evaluación: https://huggingface.co/datasets/eternalaudrey/CellTrack-Repair-Bench
- Paper (arXiv:2612.30657): https://arxiv.org/abs/2612.30657
- Repositorio del harness: https://github.com/audreyeternal/celltrack-agent
- Guía de ejecución agéntica: https://github.com/audreyeternal/celltrack-agent/blob/main/docs/running.md
- Script de servicio para Qwen3.8: https://github.com/audreyeternal/celltrack-agent/blob/main/scripts/train/serve_qwen38.sh
