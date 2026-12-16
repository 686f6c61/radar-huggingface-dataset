# demystifying-twi/deepeyes

## Resumen

DeepEyes TWI ablations es un conjunto de 21 checkpoints de reinforcement learning (GRPO) publicados por el usuario demystifying-twi, todos ellos derivados de Qwen2.5-VL-7B-Instruct y entrenados durante 100 pasos sobre el dataset oficial DeepEyes de 47.000 muestras. El objetivo del repositorio no es distribuir un modelo final, sino documentar un estudio de ablación sobre el bucle "thinking with images" (TWI): el modelo razona, invoca una herramienta de recorte (crop) sobre la imagen y vuelve a observar el resultado antes de responder.

La aportación técnica más relevante es la corrección `custom_stop=['</tool_call>']` aplicada al recipe de GRPO original. Sin esa corrección, el modelo continúa escribiendo más allá del cierre de la llamada a herramienta y el entorno termina en la misma ronda, con lo que aproximadamente el 83 % de las llamadas nunca se ejecutan y el uso de herramientas colapsa a cero. El repositorio incluye, por tanto, pesos fusionados en safetensors, métricas de entrenamiento paso a paso y salidas de evaluación por fila para siete condiciones experimentales con tres ejecuciones cada una.

El modelo mantiene la arquitectura y el tamaño del base: un vision-language transformer de 7.000 millones de parámetros con ventana de contexto de 32.768 tokens (heredada de Qwen2.5-VL-7B-Instruct). Su interés es fundamentalmente metodológico: permite reproducir y auditar qué componentes del bucle TWI contribuyen realmente al rendimiento en benchmarks de razonamiento visual de alta resolución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (Qwen2.5-VL-7B-Instruct) |
| Parametros totales | 7B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-VL-7B-Instruct; no se indica en la model card) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en BF16/FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (4 ficheros por checkpoint, fusionados y cargables con transformers) |
| Modelo base | Qwen/Qwen2.5-VL-7B-Instruct |
| Metodo de entrenamiento | GRPO, 100 pasos, dataset DeepEyes 47k |
| Checkpoints publicados | 21 (7 condiciones × 3 ejecuciones) |
| Tamano del repositorio | 6.194,9 GB |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste por RL con GRPO de Qwen2.5-VL-7B-Instruct, sin cambios en la arquitectura del transformer ni en el codificador visual. El entrenamiento parte del dataset oficial DeepEyes de 47.000 muestras y se ejecuta durante 100 pasos con el arreglo `custom_stop=['</tool_call>']`, que fuerza la detención de la generación al cerrar la etiqueta de llamada a herramienta. El entorno de agente ejecuta el recorte solicitado, devuelve la imagen recortada y permite al modelo continuar el razonamiento en rondas sucesivas hasta emitir una respuesta final.

Las siete condiciones experimentales cubren: el bucle TWI completo (M_full), ausencia de recorte (M_no-crop, la herramienta devuelve la imagen completa), solo grounding por bbox con observación textual (M_no23), ausencia total de herramientas en dos implementaciones (camino plano y camino de agente), repensado voluntario (el modelo decide cuántas rondas hacer) y repensado forzado a tres rondas. Se añaden condiciones entrenadas en un segundo sitio: resolución inicial reducida (lado largo 256/512/1024), blackout (lienzo del tamaño completo con la región fuera del bbox en negro), draw_bbox (imagen original con el bbox dibujado en rojo) y black_crop (imagen negra del tamaño del recorte). Cada condición se ejecutó tres veces; las ejecuciones difieren solo por no determinismo, ya que no se fijó semilla explícita.

## Capacidades

- Razonamiento visual multi-ronda con invocación de herramienta de recorte (crop) sobre la imagen de entrada.
- Generación de texto y descripción de imágenes heredada de Qwen2.5-VL-7B-Instruct.
- Respuesta a preguntas de visión y matemáticas visuales (MathVista, MathVision) mediante el bucle TWI.
- Grounding espacial: emisión de coordenadas bbox en las condiciones que lo requieren.
- Modo de razonamiento explícito con etiquetas think antes de la respuesta final.
- Soporte de tool calling en el formato específico del entorno DeepEyes (`</tool_call>` como delimitador de parada).
- Ejecución de hasta 11 rondas de herramienta por consulta en el protocolo de evaluación.
- Capacidades multilingües: no disponibles en la información proporcionada (se heredan del base, no documentadas aquí).

## Casos de uso

- Investigación reproducible de RL con GRPO: el repositorio permite comparar directamente siete variantes del bucle TWI con métricas paso a paso (`metrics.csv`) y salidas de evaluación por fila, lo que sirve para validar recetas de entrenamiento antes de escalar a modelos mayores.
- Auditoría de fallos de tool calling: la corrección `custom_stop` documentada permite diagnosticar por qué recetas upstream colapsan el uso de herramientas al 0 % y verificar el arreglo en 21 checkpoints independientes.
- Evaluación de razonamiento visual en alta resolución: los benchmarks HR-Bench 4K y 8K incluidos en el protocolo son adecuados para medir si el recorte iterativo aporta ganancia frente a la observación directa de la imagen completa.
- Desarrollo de agentes visuales: las condiciones rethink_voluntary y rethink_forced permiten estudiar cuándo conviene que el modelo decida el número de rondas frente a forzar un presupuesto fijo, útil para diseñar controladores de agente en producción.
- Selección de estrategia de observación: las condiciones blackout, draw_bbox y black_crop comparan cómo representar el resultado de la herramienta (recorte, máscara o anotación), un dato relevante para quien implemente su propio entorno de herramientas visuales.
- Análisis de sensibilidad a resolución: las condiciones lowres256/512/1024 permiten estimar el coste de reducir la resolución inicial de entrada, útil para optimizar latencia y memoria en despliegues con presupuesto limitado.
- Estudio de grounding espacial: la condición M_no23 (solo bbox con observación textual) sirve para aislar la contribución del grounding frente a la del recorte real de píxeles.

## Benchmarks y rendimiento

El repositorio publica evaluaciones sobre 13 benchmarks (mmbench_en_dev, mmmu_val, mmstar, realworldqa, vstar_bench, mme_realworld_lite, mmvet, mathvision_mini, mathvista_mini, hr_bench_4k, hr_bench_8k, seed_bench y pope) en subconjuntos limitados a 300 filas (V* y MM-Vet completos). El juez es Qwen3-30B-A3B-Instruct-2507 con temperatura 0 en el primer lote, y Qwen3.8-27B en el segundo, por lo que los valores absolutos no son comparables entre tablas ni con los números de los papers.

| Dato | Valor |
|---|---|
| HR-Bench 4K, toolstop run1 (protocolo completo, 800 filas) | 75,00 (paper: 75,1) |
| Resto de resultados por condición | Publicados en `eval/<ablation>/final_acc*.json`; no se incluyen cifras agregadas en la model card |
| Métrica primaria | Filas que se detienen a mitad del bucle sin respuesta final puntúan 0 |

No se han publicado resultados de benchmarks agregados en la información disponible más allá del dato de HR-Bench indicado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-18 GB para los 7B parámetros más el codificador visual y el buffer de imágenes.
- VRAM estimada con cuantización de 8 bits: en torno a 9-10 GB; con 4 bits, en torno a 6-7 GB (estimaciones estándar para un VLM de 7B; el repositorio no publica cuantizaciones).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación con lotes grandes; RTX 4090 (24 GB) suficiente para inferencia en BF16 con una imagen por petición.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 (24 GB) y, con cuantización, en GPUs de 12-16 GB.
- Opciones de despliegue: transformers (pesos safetensors fusionados), vLLM (usado en la evaluación del propio repositorio, con límite de 12 imágenes por petición), TGI; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles; el repositorio solo publica logs de evaluación sin métricas de rendimiento.
- Almacenamiento: el repositorio ocupa 6.194,9 GB, pero cada checkpoint individual pesa aproximadamente el tamaño de un modelo 7B en BF16 (unos 15-16 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepEyes TWI ablations (este) | 7B | 32.768 | RL GRPO con bucle TWI y ablaciones | Apache-2.0 | Hugging Face (demystifying-twi/deepeyes) |
| Qwen2.5-VL-7B-Instruct | 7B | 32.768 | VLM instructivo sin bucle de herramientas | Apache-2.0 | Hugging Face (Qwen/Qwen2.5-VL-7B-Instruct) |
| DeepEyes original (paper) | 7B | 32.768 | RL GRPO con thinking with images | No disponible en la información | No disponible en la información |

Frente al base Qwen2.5-VL-7B-Instruct, este repositorio añade el bucle de recorte iterativo y la corrección del delimitador de parada, pero no cambia tamaño ni contexto. Frente al DeepEyes original, la diferencia principal es la corrección `custom_stop` y la publicación de las 21 condiciones de ablación con trazas completas.

## Limitaciones y advertencias

- No se fijó semilla explícita en ninguna receta: las tres ejecuciones por condición difieren solo por no determinismo, por lo que la varianza entre semillas puede estar subestimada.
- mathvision_mini aparece sistemáticamente más bajo en las ejecuciones entrenadas en octubre, sin explicación documentada.
- Los resultados se calculan sobre subconjuntos de 300 filas (salvo V* y MM-Vet), por lo que no son comparables con cifras de papers sobre conjuntos completos.
- El juez cambia entre el primer lote (Qwen3-30B-A3B-Instruct-2507) y el segundo (Qwen3.8-27B), lo que impide comparar puntuaciones absolutas entre tablas.
- En `draw_bbox_toolstop_run6` hay filas con error por el límite de vLLM de 12 imágenes por petición (mmmu_val índices 3414 y 3431), puntuadas como 0.
- Hay filas sin respuesta final (87 en `none`, 80 en `draw_bbox` sobre 3695) que agotan las 11 rondas y puntúan 0 según el protocolo.
- El repositorio no incluye shards de FSDP ni estado de optimizador; solo los pesos fusionados.
- El tamaño del repositorio (6.194,9 GB) lo hace poco práctico para descarga completa; conviene descargar solo el checkpoint de interés.
- Licencia Apache-2.0: permite uso comercial, pero el modelo hereda los sesgos y riesgos de alucinación de Qwen2.5-VL-7B-Instruct, no evaluados en esta model card.
- No se documentan idiomas soportados ni evaluaciones multilingües específicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/demystifying-twi/deepeyes
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Dataset de evaluación citado (subconjuntos de 300 filas): https://huggingface.co/datasets/Icey444/tsv_sample
- Paper de DeepEyes: no disponible en la información proporcionada
- Repositorio de código del recipe GRPO: no disponible en la información proporcionada
