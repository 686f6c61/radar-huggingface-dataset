# geodesic-research/vea_study_30b_nemotron_base_filtered_sft

## Resumen

vea_study_30b_nemotron_base_filtered_sft es un ajuste fino por supervisión (SFT) del modelo base NVIDIA Nemotron 3 Nano 30B-A3B Base, desarrollado por geodesic-research como parte de su colección de investigación "Metagaming Filtering". El modelo parte de los pesos preentrenados de NVIDIA (arquitectura Nemotron-H con mezcla de expertos) y aplica un receta de razonamiento de 5.976 iteraciones sobre 50.130 millones de tokens, con un pico de learning rate de 5e-5 y un batch global de 256 secuencias de 32.768 tokens.

La particularidad del modelo es el filtrado de datos: frente a su pareja NVDA-Norm-Think, que usa la mezcla de post-entrenamiento filtrada por calidad, este modelo emplea la misma mezcla pero eliminando toda fila que un juez de "metagaming" puntuó con 2 o más, es decir, contenido que induce al modelo a razonar sobre la naturaleza de su entorno (típicamente, si está siendo evaluado) sin que el contexto lo justifique. El filtro elimina 2.647.477 filas (28,59%) y 22.165 millones de tokens (44,33%), y la mezcla se vuelve a muestrear hasta 50.000 millones de tokens.

Se trata de un modelo de investigación, no de un producto listo para producción: su interés es metodológico, pues aísla el efecto del filtrado de datos sobre el comportamiento de "eval-awareness" manteniendo constantes los pesos base, la receta y la semilla. El modelo tiene 31.577.937.344 parámetros totales (arquitectura MoE con aproximadamente 3.000 millones activos, según el sufijo A3B del nombre base) y está entrenado únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer con mezcla de expertos, MoE) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors (entrenado en formato Megatron) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron-H del base de NVIDIA, una variante de transformer con mezcla de expertos (MoE) que activa aproximadamente 3.000 millones de parámetros por token sobre un total de 31.577 millones. Los pesos base corresponden a `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16` en la revisión e0ac9ee3, convertidos a formato Megatron para el entrenamiento. Todo el preentrenamiento es de NVIDIA; geodesic-research solo realiza la fase de SFT.

El ajuste fino se ejecutó con `geodesic-megatron` (commit 014b5ee1) sobre Megatron-LM (commit 4c672ad8), con 5.976 iteraciones, batch global de 256 secuencias de 32.768 tokens, pico de learning rate 5e-5 y la misma semilla que su pareja no filtrada. La mezcla de datos SFT es la config `pa-warm-start-sft-xl-50b-mix-quality-filtered-metagaming_rebalanced_luna_2plus` del dataset `geodesic-research/metagaming-filtering-datasets` (revisión d0531245), que elimina las filas con puntuación de metagaming 2 o superior y rellena hasta 50.000 millones de tokens (media de 1,73 copias por documento, máximo de 8). El relleno altera la mezcla de fuentes: 36 celdas no alcanzan su cuota de tokens y tres fuentes presentes en la mezcla Norm (`math_proofs_v3`, `swe_opencode_harness` y `arc_agi_tools`, que suman el 5,0% de los tokens) quedan ausentes. No se aplica ocultación ni enmascaramiento de spans en este modelo.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento (thinking) heredado de la receta SFT v4.
- Razonamiento multi-paso, orientado por el entrenamiento sobre mezclas que incluyen datos de matemáticas y código (parcialmente mermadas por el filtro).
- Generación de código y resolución de problemas matemáticos, aunque las fuentes `math_proofs_v3` y `swe_opencode_harness` no están presentes en la mezcla filtrada.
- Capacidad reducida de razonamiento sobre el propio entorno de evaluación (eval-awareness) como efecto buscado del filtrado de metagaming.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.
- Visión y audio: no disponibles.

## Casos de uso

- Investigación sobre eval-awareness: el modelo sirve como brazo experimental para medir si el filtrado de datos reduce la tendencia del modelo a razonar sobre si está siendo evaluado, comparándolo directamente con NVDA-Norm-Think, que comparte pesos base, receta y semilla.
- Estudio de metodología de filtrado de datos: permite aislar el efecto del filtro de metagaming sobre el comportamiento final, ya que la única variable entre ambos modelos es el conjunto SFT.
- Reproducción de experimentos de alineación: con los commits de código, la config de datos y la revisión del dataset documentados, un equipo puede replicar el pipeline de SFT sobre Megatron.
- Evaluación de sesgos inducidos por filtrado: útil para analizar qué capacidades se degradan al eliminar el 44,33% de los tokens de la mezcla original (por ejemplo, razonamiento matemático y código).
- Generación de texto y razonamiento en inglés en entornos de investigación controlados, con contexto de hasta 32.768 tokens.
- Base para experimentos de post-entrenamiento posteriores (DPO, RLHF) que partan de un modelo con menor propensión a razonar sobre su entorno de evaluación.
- Análisis comparativo de licencias y procedencia de datos: la model card documenta la distribución de licencias por subconjunto, lo que facilita auditorías de cumplimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 31.577 millones de parámetros en BF16 requiere aproximadamente 63 GB solo para pesos, más memoria para KV cache y activaciones; en cuantización de 8 bits rondaría los 32 GB y en 4 bits los 16 GB, aunque estas cifras son estimaciones generales y no datos publicados del modelo.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar despliegue en A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se confirma.
- ¿Cabe en GPU de consumo? No disponible. Un modelo MoE de 31.577 millones totales con 3.000 millones activos podría ser candidato a cuantización agresiva en GPUs de 24 GB, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: el repositorio contiene safetensors en formato Megatron; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vea_study_30b_nemotron_base_filtered_sft (este) | 31.577 M totales, ~3.000 M activos | 32.768 | NVIDIA Open Model License | SFT con mezcla filtrada por metagaming |
| NVDA-Norm-Think (`geodesic-research/vea_study_30b_nemotron_base_unfiltered_sft`) | 31.577 M totales, ~3.000 M activos | 32.768 | NVIDIA Open Model License | Misma receta y semilla, mezcla sin filtro de metagaming |
| NVIDIA Nemotron 3 Nano 30B-A3B Base (`nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16`) | 31.577 M totales, ~3.000 M activos | no disponible | NVIDIA Open Model License | Modelo base preentrenado, sin SFT de razonamiento |

Los tres modelos comparten arquitectura y pesos de partida; la diferencia entre los dos primeros es exclusivamente el conjunto de datos SFT, y el tercero es el base sin post-entrenamiento. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado ni validado para uso en producción; las descargas y likes son cero y no hay pipeline declarado.
- Solo inglés: no soporta castellano ni otros idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación.
- El filtrado elimina el 44,33% de los tokens de la mezcla original y deja fuera tres fuentes completas (`math_proofs_v3`, `swe_opencode_harness`, `arc_agi_tools`), lo que puede degradar el razonamiento matemático, la generación de código y las capacidades de agente respecto a la versión no filtrada.
- El relleno de la mezcla introduce repeticiones (media de 1,73 copias por documento, hasta 8), lo que puede favorecer sobreajuste a ciertos documentos.
- Restricciones de licencia: los pesos están bajo NVIDIA Open Model License, que impone condiciones para uso comercial; además, el 1,93% de los tokens SFT proviene de subconjuntos con Apache-2.0 y una cláusula adicional de no redistribución, y un 2,48% de un subconjunto con revisión legal pendiente según la model card. Cualquier uso comercial requiere revisión legal de la procedencia de los datos.
- El 0,44% de los tokens proviene de un subconjunto con licencia ambigua ("other" en frontmatter, con preguntas de Nemotron-CrossThink CC-BY-4.0 y Nemotron-RL-knowledge-mcqa sin licencia declarada).
- El preentrenamiento es de NVIDIA y no está documentado por el autor de este ajuste, por lo que los sesgos del base persisten.
- No hay información sobre cuantizaciones publicadas ni sobre compatibilidad con frameworks de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_nemotron_base_filtered_sft
- Modelo pareja no filtrado: https://huggingface.co/geodesic-research/vea_study_30b_nemotron_base_unfiltered_sft
- Dataset de filtrado: https://huggingface.co/datasets/geodesic-research/metagaming-filtering-datasets
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-Base-BF16
- Repositorio de código de entrenamiento (`geodesic-megatron`): commit 014b5ee1, sin URL directa en la información disponible
- Megatron-LM: commit 4c672ad8, sin URL directa en la información disponible
