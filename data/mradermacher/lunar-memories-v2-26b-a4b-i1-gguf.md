# mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF

## Resumen

Lunar-Memories-V2-26B-A4B-i1-GGUF es una colección de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo base Lunar-Memories-V2-26B-A4B, publicado por el usuario Sorihon en Hugging Face. El identificador "26B-A4B" indica un modelo Mixture of Experts (MoE) con aproximadamente 26 000 millones de parámetros totales y unos 4000 millones activos por token, aunque estos datos no se detallan en la información disponible.

El repositorio contiene versiones cuantizadas en decenas de variantes (desde IQ1_S hasta Q6_K) pensadas para ejecución local con llama.cpp y derivados, con el objetivo de reducir el consumo de VRAM o RAM en función de las capacidades del hardware. Las cuantizaciones son de tipo "i1", es decir, generadas con un método basado en imatrix (matriz de importancia) para preservar calidad en rangos de bits bajos.

La relevancia de este repositorio radica en que facilita el despliegue de un modelo MoE grande en equipos de consumo mediante GGUF; sin embargo, no se dispone de información detallada sobre la arquitectura interna, licencia, idiomas ni evaluación de benchmarks en el material consultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según convención "A4B", no confirmada en la model card) |
| Parametros totales | 25.971.339.550 (~26B) |
| Parametros activos | ~4B (según denominación "A4B", no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, IQ3_M, Q4_K_S, IQ3_XXS, Q3_K_M, small-IQ4_NL, Q4_K_M, IQ2_M, Q6_K, IQ4_XS, Q2_K_S, IQ1_M, Q3_K_S, IQ2_XXS, Q3_K_L, IQ2_XS, Q5_K_S, IQ2_S, IQ1_S, Q5_K_M, Q4_0, IQ3_XS, Q4_1, IQ3_S |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (imatrix weighted) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo base en el material disponible. La denominación "26B-A4B" es compatible con un transformer Mixture of Experts de ~26 000 millones de parámetros totales y ~4 000 millones activos por token, pero este dato no se confirma explícitamente en la model card.

El repositorio contiene cuantizaciones cuantizadas con técnica imatrix ("i1"), lo que sugiere que las matrices se calibraron con un dataset de importancia para minimizar la pérdida de calidad en cuantizaciones de baja precisión. No hay datos sobre los datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento a partir de las capacidades heredadas del modelo base (no detalladas en la información disponible).
- Soporte de cuantizaciones de baja precisión (IQ1, IQ2, IQ3) para entornos con recursos limitados.
- Compatible con endpoints de Hugging Face (etiqueta "endpoints_compatible").
- Uso como modelo de chat en herramientas que consumen GGUF via llama.cpp, Ollama u otras.
- Capacidades multilingües: no disponible.
- Tool calling, agentes o modos de razonamiento especial: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: cargar la variante Q4_K_M (o similar) con llama.cpp para obtener una inferencia MoE grande en GPU con 24-48 GB de VRAM, aprovechando los ~4B parámetros activos por token.
- Evaluación rápida de calidad vs. coste: usar las variantes IQ2/IQ3 (menor tamaño) para prototipar y experimentar con el modelo en GPUs de gama media (RTX 3090/4090) antes de pasar a cuantizaciones superiores.
- Investigación en cuantización: comparar el impacto de la técnica imatrix (i1) frente a cuantizaciones estándar del mismo modelo base usado para mediciones de calidad de inferencia.
- Asistentes en entornos con memoria limitada: emplear las versiones Q2_K/Q3_K_L para despliegues en máquinas con 16-32 GB de RAM y CPU, priorizando latencia baja frente a calidad máxima.
- Servicio de generación de texto batch: integrar llama.cpp server o llama-cpp-python en un pipeline con cuantización Q4_K_M para tareas de resumen, clasificación o generación sin exponer datos a API externas.
- Experimentación educativa: usar el conjunto de cuantizaciones como material de estudio sobre cómo distintas resoluciones de cuantización afectan a un modelo MoE de ~26B.
- Análisis de modelos MoE en inferencia local: probar distintas variantes para estudiar latencia y throughput según el número de parámetros activos (siempre que la naturaleza MoE se confirme).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia, un modelo de ~26B parámetros en GGUF Q4_K_M suele ocupar en torno a 15-17 GB de pesos; en Q2_K en torno a 9-10 GB; en Q6_K alrededor de 21-22 GB. Estas cifras son estimaciones basadas en proporciones habituales, no datos del repositorio.
- GPU recomendadas: A100/H100 para las variantes Q4-Q6 con contexto amplio; RTX 4090/3090 para variantes Q3-Q4; GPUs con 16-24 GB para Q2/IQ2/IQ3.
- Cabe en GPU consumer: sí, al menos en variantes Q2-Q4 en GPUs con 16-24 GB de VRAM (depende del contexto, que no está especificado).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (previo empaquetado de Modelfile), llama-cpp-python, KoboldCpp y cualquier runtime que consuma GGUF.
- Latencia y throughput: no disponibles. Al ser presumiblemente MoE con ~4B activos, la velocidad esperada sería superior a la de un modelo dense de 26B, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lunar-Memories-V2-26B-A4B-i1-GGUF | ~26B totales (~4B activos, no confirmado) | no disponible | no disponible | Hugging Face | Cuantizaciones GGUF imatrix |
| Modelo base Sorihon/Lunar-Memories-V2-26B-A4B | ~26B totales | no disponible | no disponible | Hugging Face | Pesos originales |
| Otras cuantizaciones GGUF del mismo base | ~26B | no disponible | no disponible | Hugging Face | No identificadas en la información |
| Modelos MoE similares de código abierto | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables publicados en el material |

## Limitaciones y advertencias

- La model card no especifica licencia, idiomas ni pipeline; el uso comercial no puede confirmarse sin consultar el modelo base.
- No hay benchmarks ni evaluación de calidad publicada para esta cuantización.
- Las cuantizaciones por debajo de Q4 (IQ1, Q2, IQ3) pueden degradar significativamente la calidad de salida, especialmente en modelos MoE, aunque la técnica imatrix amortigua el efecto.
- Posible riesgo de alucinación inherente a modelos generativos; no se han publicado evaluaciones específicas.
- La naturaleza MoE y el número de parámetros activos no están confirmados explícitamente en la model card.
- El repositorio declara 0 descargas y 0 likes, por lo que no hay evidencia de uso generalizado ni de validación comunitaria.
- Contexto máximo desconocido: no debe asumirse que soporta ventanas largas (>8k) sin consultar el modelo base.
- Tamaño del repo 64,8 GB: incluye todas las cuantizaciones; descargar solo los archivos de la variante deseada.

## Enlaces

- Hugging Face (cuantizaciones GGUF): https://huggingface.co/mradermacher/Lunar-Memories-V2-26B-A4B-i1-GGUF
- Modelo base: https://huggingface.co/Sorihon/Lunar-Memories-V2-26B-A4B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
