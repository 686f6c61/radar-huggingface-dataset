# mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF

## Resumen

Llama-3.3-70B-Instruct-Faithful-i1-GGUF es una colección de cuantizaciones GGUF generadas por mradermacher a partir del modelo abacusai/Llama-3.3-70B-Instruct-Faithful, un ajuste fino de Llama 3.3 70B Instruct orientado a resumen fiel y reducción de alucinaciones. El modelo subyacente cuenta con 70.553.706.560 parámetros y está etiquetado para la tarea de summarization, con soporte únicamente para inglés según los metadatos del repositorio.

La relevancia de esta publicación radica en que facilita el despliegue local de un modelo de 70B mediante cuantizaciones con imatrix (método i1), que preservan mejor la calidad que las cuantizaciones estáticas equivalentes en tamaño. El repositorio ofrece un abanico amplio de niveles de compresión, desde IQ1_M (16,9 GB) hasta Q6_K (58,0 GB), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

El modelo se distribuye bajo licencia llama3.3 y está pensado para pipelines de resumen y verificación de fidelidad factual, no como un modelo conversacional generalista. La información disponible no incluye detalles sobre el entrenamiento del ajuste fino ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.3 70B Instruct; detalles concretos no disponibles) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix: IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q6_K |
| Idiomas soportados | en |
| Licencia | llama3.3 |
| Formato de pesos | GGUF (también existe una versión estática en mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF) |

## Arquitectura y entrenamiento

El modelo base es abacusai/Llama-3.3-70B-Instruct-Faithful, un ajuste fino de Llama 3.3 70B Instruct. Los metadatos del repositorio no proporcionan información sobre la arquitectura interna más allá de su origen en la familia Llama 3.3, ni sobre el número de tokens de entrenamiento, la composición del dataset o el uso de técnicas como RLHF o DPO en el ajuste.

La innovación técnica de esta publicación concreta es el proceso de cuantización: mradermacher genera cuantizaciones ponderadas con imatrix (denominadas i1), que utilizan una matriz de importancia calculada sobre datos de calibración para asignar más precisión a los pesos más relevantes. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamaño similar, y señala Q4_K_M (42,6 GB) como la opción rápida y recomendada, y Q4_K_S (40,4 GB) como el punto óptimo entre tamaño, velocidad y calidad. También se incluye el fichero imatrix (0,2 GB) para quien quiera generar sus propias cuantizaciones.

## Capacidades

- Generación de texto y resumen (pipeline declarado: summarization).
- Enfoque específico en fidelidad al texto fuente y mitigación de alucinaciones, según las etiquetas faithfulness y hallucination.
- Conversación multi-turno (etiqueta conversational).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Resumen fiel de documentos largos: el modelo está ajustado específicamente para resumir sin introducir información no presente en la fuente, lo que lo hace adecuado para actas, informes técnicos y documentación legal donde la fidelidad es crítica.
- Verificación de fidelidad en pipelines de RAG: puede utilizarse como evaluador o generador de resúmenes que citen únicamente el contexto recuperado, reduciendo el riesgo de afirmaciones inventadas en sistemas de recuperación aumentada.
- Generación de resúmenes de noticias o informes financieros: con la cuantización Q4_K_M (42,6 GB) puede desplegarse en un servidor con una GPU de 48 GB o en dos GPU de 24 GB, manteniendo calidad suficiente para producción.
- Análisis de contratos y documentación regulatoria: el ajuste orientado a fidelidad permite extraer cláusulas y resúmenes con menor probabilidad de alucinación, un requisito habitual en entornos de cumplimiento normativo.
- Despliegue en estaciones de trabajo con llama.cpp u Ollama: las cuantizaciones de menor tamaño (IQ2_M, 24,2 GB; Q3_K_M, 34,4 GB) permiten ejecutar el modelo en equipos con 24-32 GB de VRAM o incluso en configuraciones con memoria unificada.
- Integración en pipelines de CI/CD para revisión de documentación: mediante la API compatible con endpoints, el modelo puede generar resúmenes automáticos de cambios en documentación técnica o registros de incidencias.
- Evaluación comparativa de cuantizaciones: el fichero imatrix y la amplia gama de niveles permiten a investigadores medir el impacto de la cuantización en tareas de fidelidad de resumen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según el tamaño del fichero GGUF, más overhead de contexto y KV cache):
  - IQ1_M: 16,9 GB (calidad muy baja, uso experimental).
  - IQ2_M: 24,2 GB.
  - Q3_K_M: 34,4 GB.
  - Q4_K_S: 40,4 GB.
  - Q4_K_M: 42,6 GB (recomendado por el autor).
  - Q5_K_S: 48,8 GB.
  - Q6_K: 58,0 GB.
- GPU recomendadas: A100 80 GB o H100 para las cuantizaciones de mayor tamaño; A6000/RTX 6000 Ada (48 GB) para Q4_K_M; dos RTX 4090 (24 GB cada una) para Q4_K_M o Q4_K_S con reparto de capas.
- Cabe en consumer GPU: sí, en configuraciones de 24 GB con cuantizaciones IQ2_M o inferiores; en RTX 4090 única con Q2_K (26,5 GB) queda muy justo y requiere offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; la versión original en transformers puede servirse con vLLM o TGI si se dispone de hardware suficiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.3-70B-Instruct-Faithful-i1-GGUF | 70,55B | no disponible | Resumen fiel, anti-alucinación | llama3.3 | GGUF (imatrix) |
| abacusai/Llama-3.3-70B-Instruct-Faithful | 70,55B | no disponible | Resumen fiel, anti-alucinación | llama3.3 | Pesos originales (transformers) |
| Llama-3.3-70B-Instruct-Faithful-GGUF (mradermacher) | 70,55B | no disponible | Resumen fiel, cuantización estática | llama3.3 | GGUF estático |
| Llama 3.3 70B Instruct (Meta) | 70B | no disponible en esta ficha | Instrucción general | llama3.3 | Pesos originales y múltiples cuantizaciones |

La comparativa se limita a variantes del mismo modelo base, ya que la información proporcionada no incluye datos de rendimiento frente a alternativas de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Llama 3.3 hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: el ajuste está orientado a reducirla, pero no la elimina; en cuantizaciones de baja precisión (IQ1_M, IQ2_XXS) la calidad se degrada notablemente, según las notas del autor ("mostly desperate", "very low quality").
- Limitaciones de contexto o idioma: el modelo está etiquetado únicamente para inglés; la longitud de contexto no se especifica en la información disponible.
- Restricciones de licencia: licencia llama3.3, que impone condiciones de uso comercial y de redistribución; es necesario revisar los términos completos antes de un despliegue en producción.
- Caveats para producción: las cuantizaciones por debajo de Q4_K_S sacrifican calidad de forma significativa; el autor recomienda Q4_K_M o superior para uso real. El repositorio ocupa 543,3 GB en total, por lo que conviene descargar solo el fichero necesario. No hay datos publicados de benchmarks que validen el rendimiento tras la cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Modelo base: https://huggingface.co/abacusai/Llama-3.3-70B-Instruct-Faithful
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Llama-3.3-70B-Instruct-Faithful-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Llama-3.3-70B-Instruct-Faithful-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos del autor: https://huggingface.co/mradermacher/model_requests
- Empresa del autor: https://www.nethype.de/
