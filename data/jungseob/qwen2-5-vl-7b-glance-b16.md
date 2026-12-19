# jungseob/Qwen2.5-VL-7B-GLANCE-b16

## Resumen

Qwen2.5-VL-7B-GLANCE-b16 es un cabezal de borrador (*draft head*) de difusión por bloques diseñado para decodificación especulativa sin pérdida sobre el modelo objetivo Qwen/Qwen2.5-VL-7B-Instruct, que permanece congelado y sin modificar. Lo desarrolla Jungseob Lee y colaboradores (proyecto GLANCE), y se publica bajo licencia MIT. No es un modelo generativo autónomo: es un componente que acelera la inferencia del modelo objetivo sin alterar su salida.

El cabezal tiene 1,23B parámetros en bf16, 5 capas y un tamaño de bloque de 16. Lee los estados ocultos fusionados de visión y lenguaje de las capas 1, 7, 13, 19 y 25 del objetivo, rellena un bloque completo de tokens candidatos en una sola pasada y convierte las marginales por posición en un árbol de candidatos amplio (presupuesto 63, branch-k 8) que el modelo objetivo verifica en una única pasada. A temperatura 0 la salida es idéntica, token a token, a la decodificación greedy del objetivo.

Su relevancia radica en que mejora la aceptación de bloques frente al cabezal ViSpec publicado (0,35B) en cuatro de las cinco tareas evaluadas, con una sola pasada de borrador por ronda en lugar de tres, manteniendo la propiedad de decodificación exacta auditada en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de borrador por difusion de bloques (DFlashDraftModel), 5 capas |
| Parametros totales | 1,23B (bf16); metadatos del Hub: 1.229.499.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible (heredados del modelo objetivo Qwen2.5-VL-7B-Instruct) |
| Licencia | MIT (el uso del objetivo se rige por la licencia de Qwen2.5-VL) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El cabezal es un modelo de difusión por bloques de 5 capas y 1,23B parámetros que lee los estados ocultos fusionados de visión y lenguaje del objetivo congelado en las capas 1, 7, 13, 19 y 25. En una sola pasada rellena un bloque de 16 tokens candidatos y transforma las marginales por posición en un árbol de candidatos de presupuesto 63 con branch-k 8, que el objetivo verifica en una única pasada. La innovación clave es que el borrador consume directamente los estados ocultos multimodal del objetivo, de modo que la información visual no se trata como sobrecoste y la verificación es exacta a temperatura 0.

El entrenamiento se realizó desde cero durante 7 épocas con batch global de 48, sobre 26.180 filas de salidas greedy del propio objetivo: 8.000 de captioning, 8.000 de TextVQA y 10.180 de OCR (DocVQA, ChartQA, InfoVQA), disjuntas de los prompts de evaluación. No se menciona RLHF ni DPO. El método se apoya en el estilo de DFlash (arXiv:2602.06036), citado explícitamente.

## Capacidades

- Decodificación especulativa sin pérdida sobre Qwen2.5-VL-7B-Instruct: a temperatura 0 la salida coincide token a token con la greedy del objetivo.
- Borrador de bloques completos de 16 tokens en una sola pasada, con árbol de candidatos de presupuesto 63 y branch-k 8.
- Consumo de estados ocultos multimodal (visión y lenguaje) de las capas 1, 7, 13, 19 y 25 del objetivo.
- Verificación en una sola pasada por parte del modelo objetivo.
- Aplicable a tareas de imagen-texto: captioning, VQA de texto en imagen, OCR sobre documentos, gráficos e infografía.
- No es un modelo de chat ni de generación autónoma: requiere el modelo objetivo para producir texto.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento propios del cabezal.

## Casos de uso

- Aceleración de pipelines de captioning de imágenes a escala: el cabezal permite aceptar bloques de hasta 4,00 tokens por pasada del objetivo en captioning, reduciendo el número de pasadas necesarias para generar descripciones largas.
- OCR sobre documentos y facturas en producción: con aceptación de 3,12 tokens por pasada en DocVQA, se acelera la extracción de texto estructurado de documentos escaneados sin alterar la salida del objetivo.
- Comprensión de gráficos e infografía: la aceptación de 4,72 tokens por pasada en ChartQA lo hace adecuado para pipelines que extraen valores y tendencias de gráficos de forma masiva.
- Atención al cliente multimodal con imágenes: integrado en un servicio que recibe capturas o fotos, acelera la respuesta del modelo objetivo manteniendo exactitud greedy en entornos deterministas.
- Evaluación comparativa de métodos de decodificación especulativa: sirve como referencia reproducible (con auditoría fp32 sin divergencias en ocho prompts por tarea) para medir aceptación y latencia frente a ViSpec u otros borradores.
- Despliegue en entornos con presupuesto de latencia ajustado: al requerir una sola pasada de borrador por ronda en lugar de tres, reduce el coste computacional del borrador en servicios de inferencia interactiva.
- Procesamiento de preguntas visuales (TextVQA): útil en aplicaciones de lectura de texto en escenas, aunque en esta tarea la aceptación (2,61) es inferior a la del cabezal ViSpec (3,26).

## Benchmarks y rendimiento

Longitud de aceptación (tokens confirmados por pasada del objetivo) sobre Qwen2.5-VL-7B con decodificación greedy, según la tabla principal del paper. GLANCE usa el árbol de presupuesto 63.

| Borrador (pasadas de borrador por ronda) | Parametros | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Sin perdida |
|---|---:|---:|---:|---:|---:|---:|---|
| ViSpec, cabezal publicado (3) | 0,35B | 3,34 | **3,26** | 3,21 | 3,04 | 3,59 | exacta, auditada |
| GLANCE (1) | 1,23B | **4,00** | 2,61 | **3,47** | **3,12** | **4,72** | exacta, auditada |

La auditoría en fp32 no encuentra divergencias respecto a la decodificación greedy en ocho prompts de cada tarea. No se publican resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para el cabezal: aproximadamente 2,5 GB en bf16 (tamaño del repositorio 2,5 GB, 1,23B parámetros).
- VRAM adicional necesaria para el modelo objetivo Qwen2.5-VL-7B-Instruct congelado, que debe cargarse en paralelo; no se especifica en la información disponible.
- GPU recomendadas: no se indican en la model card. Por tamaño del cabezal, cabe en GPU de consumo (por ejemplo, RTX 4090) junto al objetivo si este se cuantiza o se dispone de VRAM suficiente; no hay datos confirmados.
- Opciones de despliegue: paquete `glance-vlm[decode]` desde el repositorio GitHub de GLANCE, con carga del cabezal mediante `glance.load_block_head` o `AutoModel.from_pretrained` con `trust_remote_code=True`; también se incluye `dflash.py` para carga con `trust_remote_code`.
- Latencia y throughput: no se proporcionan cifras absolutas de ms por token ni throughput; la API devuelve `stats.tau` y `stats.ms_per_token` en tiempo de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Pasadas de borrador | Caption | TextVQA | InfoVQA | DocVQA | ChartQA | Licencia |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| GLANCE (este) | 1,23B | 1 | 4,00 | 2,61 | 3,47 | 3,12 | 4,72 | MIT |
| ViSpec (cabezal publicado) | 0,35B | 3 | 3,34 | 3,26 | 3,21 | 3,04 | 3,59 | No disponible |
| Qwen3-VL-8B-GLANCE-b16 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | MIT |

GLANCE supera a ViSpec en aceptación en cuatro de cinco tareas con un tercio de las pasadas de borrador, a costa de un cabezal 3,5 veces mayor (1,23B frente a 0,35B). El checkpoint hermano para Qwen3-VL-8B-Instruct se menciona como relacionado, sin datos de rendimiento en la información disponible.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere Qwen2.5-VL-7B-Instruct congelado y no puede usarse solo para generar texto.
- La garantía de salida idéntica a la greedy solo se cumple a temperatura 0; a temperaturas mayores el comportamiento no está documentado.
- En TextVQA la aceptación (2,61) es inferior a la del cabezal ViSpec (3,26), por lo que no es la mejor opción para esa tarea concreta.
- El cabezal es 3,5 veces mayor que ViSpec (1,23B frente a 0,35B), lo que incrementa el coste de memoria y carga.
- La evaluación se limita a cinco tareas de imagen-texto y a ocho prompts por tarea en la auditoría fp32; no hay datos de sesgos, alucinación ni robustez fuera de ese conjunto.
- Los idiomas soportados no están documentados y dependen del modelo objetivo.
- El uso comercial está sujeto a la licencia MIT del cabezal y a la licencia de Qwen2.5-VL para el modelo objetivo.
- La carga requiere `trust_remote_code=True` o el paquete `glance-vlm`, lo que implica ejecutar código del repositorio.
- No se documentan requisitos de VRAM conjuntos ni cifras de latencia absolutas para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jungseob/Qwen2.5-VL-7B-GLANCE-b16
- Modelo objetivo: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Checkpoint hermano: https://huggingface.co/jungseob/Qwen3-VL-8B-GLANCE-b16
- Paper GLANCE: https://arxiv.org/abs/2609.00355
- Paper DFlash: https://arxiv.org/abs/2602.06036
- Repositorio GitHub: https://github.com/js-lee-AI/GLANCE
- Pagina del proyecto: https://js-lee-ai.github.io/GLANCE/
- Proyecto DFlash: https://z-lab.ai/projects/dflash/
