# mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF

## Resumen
Este repositorio contiene cuantizaciones GGUF del modelo EEU-Spark-X2.6-4B-DualMode-Abliterated, publicadas por el usuario mradermacher, conocido por distribuir versiones cuantizadas de modelos de terceros en formato llama.cpp. No se trata de un modelo original, sino de un empaquetado de pesos ya entrenados por el autor EEU, orientado a facilitar su ejecución en hardware con recursos limitados mediante distintos niveles de compresión (Q2 a Q6, incluyendo variantes IQ).

La información disponible es muy escasa: el repositorio no incluye model card propia más allá de metadatos de la herramienta de cuantización, no especifica licencia, idiomas ni pipeline, y no registra descargas ni interacciones en el momento de la consulta. El nombre sugiere un modelo de aproximadamente 4B parámetros con un modo dual (posiblemente thinking/no-thinking) y un proceso de "abliteration" orientado a eliminar rechazos de contenido.

Por tanto, esta ficha se limita a documentar lo verificable y marca explícitamente como "no disponible" todo aquello que no puede confirmarse a partir de la información proporcionada. Es relevante ahora porque los GGUF cuantizados son la vía habitual para desplegar modelos abiertos en GPUs de consumo, pero conviene tratar este artefacto con cautela dada la falta de documentación del autor original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, sin confirmar) |
| Parámetros totales | 1.772.280 según safetensors del repo (dato inconsistente con el "4B" del nombre; no disponible con certeza) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q2_K_S, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, IQ4_XS, IQ4_NL (small), Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de safetensors del modelo original) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura del modelo base. El nombre "Spark-X2.6" y el sufijo "DualMode" apuntan a un modelo con dos modos de operación (probablemente uno de razonamiento extendido y otro directo), pero no hay documentación que lo confirme. El término "Abliterated" hace referencia a una técnica de ajuste de pesos orientada a suprimir comportamientos de rechazo; no se detalla el procedimiento aplicado ni el dataset empleado.

Las cuantizaciones de este repositorio se han generado con la herramienta de cuantización de llama.cpp, empleando pesos ponderados/imatrix (según los metadatos "weighted/imatrix quants"), lo que típicamente mejora la calidad de los niveles bajos de bits. No hay información sobre tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo original.

## Capacidades
- Generación de texto: presumible, por tratarse de un modelo de lenguaje, aunque no hay confirmación explícita.
- Modo dual: el nombre sugiere alternancia entre razonamiento extendido y respuesta directa; no verificado.
- Razonamiento multi-paso: no confirmado.
- Generación de código: no confirmado.
- Matemáticas: no confirmado.
- Tool calling / function calling: no disponible.
- Capacidades de agente: no disponible.
- Multilingüismo: no disponible.
- Visión o audio: no disponible.
- Efecto de la abliteración: se espera una reducción de rechazos, pero sin documentación del autor no puede caracterizarse su alcance.

## Casos de uso
- Evaluación local en GPU de consumo: las variantes Q4_K_M e IQ4_XS permiten probar el modelo en tarjetas con 8-12 GB de VRAM mediante llama.cpp u Ollama, útil para experimentación rápida antes de comprometerse con el modelo original.
- Investigación sobre abliteración: comparar el comportamiento del modelo "abliterated" frente a su versión base para estudiar cómo cambia la tasa de rechazos y la calidad en tareas sensibles.
- Pruebas de cuantización: emplear los distintos niveles (Q2 a Q6) para medir la degradación de calidad en un mismo modelo, un caso habitual en pipelines de evaluación de llama.cpp.
- Prototipado de chatbots con modo dual: si se confirma el modo de razonamiento, podría usarse para alternar entre respuestas rápidas y respuestas razonadas en un asistente conversacional.
- Despliegue en entornos con memoria muy limitada: las variantes IQ2 e IQ3 permiten ejecutar el modelo en CPUs o GPUs de gama baja, a costa de pérdida de calidad.
- Reproducción de experimentos de terceros: servir como artefacto de referencia para quienes ya trabajan con el modelo EEU-Spark-X2.6-4B-DualMode-Abliterated y necesitan pesos ligeros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible con precisión, ya que el recuento de parámetros de safetensors (1,77M) no concuerda con el nombre "4B". Si el modelo real ronda los 4B parámetros, las cuantizaciones Q4_K_M ocuparían aproximadamente 2,5-3 GB y las Q6_K en torno a 3,5 GB; las IQ2 se situarían por debajo de 1,5 GB.
- GPU recomendadas: no disponible; para un modelo de ~4B, una RTX 3060 de 12 GB o superior sería suficiente en cuantizaciones Q4-Q6.
- GPU de consumo: probablemente sí, en la mayoría de tarjetas con 6 GB o más, siempre que el tamaño real sea ~4B.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o categoría con datos verificables.

## Limitaciones y advertencias
- Falta total de model card del autor original en este repositorio: sin licencia, idiomas, contexto ni descripción de arquitectura.
- La cifra de parámetros en safetensors (1.772.280) contradice el "4B" del nombre; conviene verificar el modelo base antes de usarlo en producción.
- El proceso de abliteración puede degradar la calidad general y aumentar la probabilidad de respuestas dañinas o sesgadas; no hay evaluación publicada.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la ausencia de benchmarks.
- Sin garantías de soporte, mantenimiento ni actualizaciones (0 descargas, 0 likes en el momento de la consulta).
- Uso comercial incierto: al no declararse licencia, no puede asumirse permiso de uso comercial.
- Las cuantizaciones de 2 bits e inferiores (IQ1, IQ2) degradan notablemente la calidad; no recomendadas para tareas sensibles.

## Enlaces
- Repositorio GGUF: https://huggingface.co/mradermacher/EEU-Spark-X2.6-4B-DualMode-Abliterated-i1-GGUF
- Modelo original: https://huggingface.co/EEU/EEU-Spark-X2.6-4B-DualMode-Abliterated
