# mradermacher/basal-cortex-1.0-ultra-edge-GGUF

## Resumen

Basal-cortex-1.0-ultra-edge-GGUF es una recopilación de cuantizaciones estáticas en formato GGUF del modelo basal-cortex-1.0-ultra-edge, publicado originalmente por el usuario Remek en Hugging Face. El repositorio lo mantiene mradermacher, un perfil conocido por generar y distribuir versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. No se trata, por tanto, de un modelo entrenado por el autor del repositorio, sino de una conversión de pesos a distintos niveles de precisión.

La información disponible es muy limitada: no se publican datos sobre arquitectura, número de parámetros, longitud de contexto, idioma o licencia, ni en la model card del repositorio de cuantizaciones ni en los metadatos de Hugging Face. El modelo base (basal-cortex-1.0-ultra-edge) tampoco aporta, en la información proporcionada, especificaciones técnicas verificables. Cualquier evaluación rigurosa requiere consultar directamente el repositorio original.

La relevancia de esta ficha es, por tanto, descriptiva: documenta qué cuantizaciones existen, en qué formatos y con qué implicaciones prácticas de despliegue, advirtiendo de la ausencia de datos técnicos y de benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | x-f16, Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, IQ4_XS |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estáticas generadas con quantize_version 2, output_tensor_quantised 1, convert_type hf) |

## Arquitectura y entrenamiento

No disponible. La información proporcionada no incluye detalles sobre la arquitectura del modelo base (transformer, MoE, híbrido u otra), el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

Lo único verificable es el proceso de conversión: las cuantizaciones se han generado a partir de pesos en formato Hugging Face (convert_type: hf) mediante una herramienta de cuantización compatible con GGUF (quantize_version 2), con cuantización de tensores de salida activada (output_tensor_quantised: 1). Se ofrecen tanto cuantizaciones K-quant clásicas (Q2 a Q8) como una variante IQ4_XS de la familia i-quant, orientada a preservar calidad con menor huella de memoria.

## Capacidades

- No se dispone de información verificable sobre las capacidades del modelo base.
- No consta soporte documentado de tool calling, function calling ni razonamiento multi-paso.
- No consta soporte multilingüe declarado.
- No consta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- El único hecho contrastable es que el modelo puede ejecutarse en motores compatibles con GGUF (llama.cpp y derivados).

## Casos de uso

- Evaluación local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten probar el modelo en CPU o GPU de gama media sin necesidad de infraestructura dedicada, aunque el rendimiento real no puede estimarse sin conocer el tamaño del modelo.
- Despliegue en entornos con memoria restringida: las variantes Q2_K y Q3_K_S reducen la huella de memoria a costa de una pérdida de calidad que no puede cuantificarse sin benchmarks.
- Integración en aplicaciones de escritorio basadas en llama.cpp: el formato GGUF es directamente consumible por herramientas como llama.cpp, Ollama (previa importación) o LM Studio, lo que facilita prototipos offline.
- Comparación de degradación por cuantización: disponer de la misma familia en Q2 a Q8 permite medir empíricamente la pérdida de calidad en una tarea concreta del usuario, siempre que se valide contra el modelo original en f16.
- Reproducibilidad de experimentos: el repositorio fija versiones concretas de cuantización, lo que ayuda a replicar resultados entre máquinas con distintos recursos.
- Pruebas de concepto en investigación: útil para explorar el comportamiento del modelo base antes de comprometerse con una versión de mayor precisión o con el modelo original completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible, al desconocerse el número de parámetros del modelo base.
- GPU recomendadas: no disponible por la misma razón.
- Viabilidad en GPU de consumo: no determinable sin conocer el tamaño; en general, las variantes Q4_K_M e inferiores son las candidatas para GPUs de consumo, pero no puede confirmarse para este modelo concreto.
- Opciones de despliegue: llama.cpp y cualquier motor compatible con GGUF (por ejemplo, Ollama tras importación, LM Studio, koboldcpp). vLLM y TGI no consumen GGUF de forma nativa en su flujo estándar, por lo que requerirían el modelo original.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoría porque se desconocen el tamaño, la arquitectura y la tarea del modelo base.

## Limitaciones y advertencias

- Ausencia total de especificaciones: no se documentan parámetros, contexto, idiomas ni licencia, lo que impide evaluar su idoneidad para producción.
- Licencia desconocida: no puede confirmarse el uso comercial; debe verificarse en el repositorio del modelo original (Remek/basal-cortex-1.0-ultra-edge) antes de cualquier despliegue.
- Riesgo de alucinación: no evaluable sin benchmarks ni model card del modelo base.
- Degradación por cuantización: las variantes Q2_K y Q3_K_S pueden degradar notablemente la calidad; no hay datos que cuantifiquen esa pérdida.
- Sesgos: no documentados.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la consulta, lo que reduce la validación comunitaria y el soporte disponible.
- Fecha de creación futura (2026-12-13): metadato anómalo que conviene contrastar con el repositorio original antes de confiar en él.

## Enlaces

- Repositorio de cuantizaciones: https://huggingface.co/mradermacher/basal-cortex-1.0-ultra-edge-GGUF
- Modelo original: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
