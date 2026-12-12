# lajithomas/food-router-modernbert-turns

## Resumen

`lajithomas/food-router-modernbert-turns` es un modelo de clasificación de texto en inglés, resultado del ajuste fino (*fine-tuning*) del modelo base `lajithomas/food-router-modernbert`, a su vez derivado de la familia ModernBERT. Lo desarrolla el usuario lajithomas y se publica bajo licencia Apache 2.0. Su propósito, a juzgar por el nombre ("food-router"), parece ser actuar como clasificador o enrutador de consultas relacionadas con comida, aunque la model card no detalla la tarea exacta ni el conjunto de etiquetas.

El modelo emplea la arquitectura ModernBERT, un transformer encoder moderno que incorpora mejoras como atención con rotaciones posicionales (RoPE), atención local y global alternada y una longitud de contexto extendida. Con 395.835.396 parámetros (aproximadamente 396 millones), se sitúa en la gama de encoders de tamaño medio, adecuado para tareas de clasificación y extracción de embeddings con requisitos de cómputo moderados.

Es relevante en tanto que ilustra el uso de ModernBERT para tareas de enrutamiento/clasificación específicas de dominio, y porque el ajuste se realizó con Unsloth (según la model card, con entrenamiento "2x más rápido"). No obstante, la información publicada es muy escasa: no hay datos de entrenamiento, benchmarks ni descripción funcional detallada, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 395.835.396 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, un transformer de tipo encoder que moderniza la arquitectura BERT clásica mediante atención con codificación posicional rotatoria (RoPE), una combinación de capas de atención local y global, y mecanismos de activación y normalización actualizados. El repositorio contiene pesos en formato safetensors con 395.835.396 parámetros y un tamaño de repositorio de 1,6 GB, coherente con un encoder de ~396M de parámetros en precisión de 16 bits.

El ajuste fino se realizó sobre el checkpoint `lajithomas/food-router-modernbert`, partiendo de una tarea de clasificación de texto. La model card indica que el entrenamiento se llevó a cabo con Unsloth, que acelera el proceso aproximadamente 2x, y que se emplearon las librerías `transformers` y `trl`. No se especifican el número de tokens de entrenamiento, la composición del dataset, el número de épocas ni si se aplicaron técnicas de RLHF o DPO (poco habituales en encoders de clasificación). Tampoco se documenta ninguna innovación técnica adicional más allá de las propias de ModernBERT.

## Capacidades

- Clasificación de texto: tarea principal declarada en el pipeline (`text-classification`), orientada presumiblemente al enrutamiento de consultas relacionadas con comida.
- Generación de embeddings de texto: los tags incluyen `text-embeddings-inference`, lo que sugiere uso para representaciones vectoriales.
- Procesamiento de turnos conversacionales: el sufijo "turns" del nombre apunta a que el modelo se entrenó con datos de conversaciones multiturno, aunque no se detalla el formato.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Enrutamiento de consultas en asistentes culinarios: el modelo puede clasificar la intención de un mensaje de usuario (buscar receta, consultar ingredientes, pedir recomendación) y dirigirlo al módulo adecuado dentro de un pipeline de atención al cliente o chatbot de cocina.
- Moderación y etiquetado de contenido gastronómico: clasificar grandes volúmenes de reseñas o comentarios sobre comida para su categorización automática, aprovechando el bajo coste de inferencia de un encoder de 396M.
- Filtrado previo en sistemas RAG: usar el modelo como clasificador de relevancia para decidir si una consulta pertenece al dominio alimentario antes de invocar un recuperador vectorial, reduciendo llamadas innecesarias a modelos mayores.
- Análisis de conversaciones multiturno: al haberse ajustado con datos de turnos, puede emplearse para detectar cambios de tema o intención a lo largo de un diálogo en aplicaciones de soporte.
- Clasificación en tiempo real en entornos con recursos limitados: su tamaño permite despliegue en CPU o GPU de gama baja, útil para APIs de alto volumen con latencia estricta.
- Generación de embeddings para búsqueda semántica de recetas: los tags de `text-embeddings-inference` permiten integrarlo en un servicio de embeddings para indexar y recuperar recetas o productos alimentarios.
- Etiquetado de datos para entrenamiento: usar sus predicciones como preetiquetado en pipelines de anotación de datasets de dominio alimentario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en fp16 (396M parámetros) y alrededor de 0,4 GB en int8; en fp32, unos 1,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; modelos como RTX 3060, RTX 4060, T4, L4, A10 o superiores son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `transformers` (pipeline de clasificación), Text Embeddings Inference (TEI), Text Generation Inference (TGI, según los tags), y exportación a ONNX para inferencia optimizada en CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| food-router-modernbert-turns | 395,8M | no disponible | Clasificación de texto | Apache 2.0 | Hugging Face |
| ModernBERT-base | ~149M | 8192 tokens | Encoder generalista | Apache 2.0 | Hugging Face |
| BERT-base | ~110M | 512 tokens | Encoder generalista | Apache 2.0 | Hugging Face |
| DeBERTa-v3-base | ~184M | 512 tokens | Encoder generalista | MIT | Hugging Face |

La comparación con modelos base es orientativa: este checkpoint está especializado en una tarea concreta de dominio alimentario y no se dispone de métricas que permitan comparar su rendimiento con los anteriores. El tamaño (396M) es mayor que el de los encoders base habituales, lo que sugiere que el modelo base pudo ampliarse o que los pesos incluyen componentes adicionales; no se detalla en la model card.

## Limitaciones y advertencias

- Información muy escasa: la model card no describe la tarea exacta, las etiquetas de salida, el dataset ni el proceso de evaluación, lo que dificulta validar su calidad.
- Riesgo de alucinación y errores de clasificación: al ser un encoder entrenado con datos no documentados, puede presentar sesgos y errores sistemáticos en categorías poco representadas.
- Limitación de idioma: solo se declara soporte de inglés; su uso en castellano no está garantizado.
- Longitud de contexto no documentada: se desconoce si hereda la ventana extendida de ModernBERT y cómo se comporta con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la procedencia de los datos de entrenamiento por posibles riesgos legales.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en producción ni validación por la comunidad.
- Uso en producción: se recomienda evaluar con un conjunto de validación propio antes de desplegarlo, dado que no hay benchmarks publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lajithomas/food-router-modernbert-turns
- Modelo base: https://huggingface.co/lajithomas/food-router-modernbert
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
