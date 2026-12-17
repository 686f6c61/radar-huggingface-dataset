# mradermacher/Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF

## Resumen

Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF es una colección de cuantizaciones GGUF generada por mradermacher a partir del modelo base Spark-X2.5-4B-Abliterixed-BF16, publicado por GCSA-AiLab. Se trata de un modelo de aproximadamente 4.000 millones de parámetros (el repositorio declara 1.772.280 parámetros en metadatos del Hub, cifra que no concuerda con la nomenclatura "4B" y que probablemente refleje un recuento parcial o erróneo) distribuido en formato GGUF para su uso con motores de inferencia locales como llama.cpp u Ollama.

El interés de esta ficha radica en que es un ejemplo de cuantización comunitaria con matriz de importancia (imatrix) en múltiples niveles de precisión, desde IQ1_S hasta Q6_K, lo que permite ejecutar el modelo en hardware de consumo con distintos compromisos de memoria y calidad. El sufijo "Abliterixed" sugiere una modificación del modelo original orientada a eliminar o atenuar comportamientos de rechazo, aunque no se proporciona documentación técnica al respecto.

No hay información pública sobre arquitectura interna, datos de entrenamiento, idiomas soportados ni licencia en la información disponible, por lo que esta ficha se limita a describir lo que puede verificarse y marca explícitamente los campos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, sin confirmar) |
| Parametros totales | 4B segun nomenclatura; metadatos del Hub indican 1.772.280 (dato inconsistente) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ3_XXS, IQ4_XS, IQ4_NL (small-IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones derivadas de un modelo en BF16) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Spark-X2.5-4B-Abliterixed-BF16. El repositorio únicamente documenta que se trata de una conversión a GGUF con cuantizaciones ponderadas por matriz de importancia (weighted/imatrix quants), generadas con una versión de cuantización v2 y con tensores de salida cuantizados (`output_tensor_quantised: 1`). El tipo de conversión indicado es `hf`, lo que sugiere que el punto de partida era un checkpoint en formato Hugging Face.

El sufijo "Abliterixed" en el nombre del modelo base apunta a una intervención de tipo abliteration, técnica que modifica los pesos para reducir la tendencia del modelo a rechazar peticiones. No hay documentación sobre el procedimiento aplicado, el impacto en capacidades ni los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en formato GGUF, ejecutable con llama.cpp, Ollama y otros motores compatibles.
- No se documentan capacidades específicas de razonamiento, código, matemáticas o visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documenta modo de razonamiento extendido (etiquetas think), visión, audio ni otras modalidades.
- La cuantización imatrix sugiere que el autor priorizó preservar la calidad en capas sensibles, pero no hay evaluación publicada que lo confirme.

## Casos de uso

- Inferencia local en equipos de consumo: el modelo puede ejecutarse con cuantizaciones Q4_K_M o Q5_K_M en GPUs con 8-12 GB de VRAM mediante llama.cpp u Ollama, lo que permite experimentar con un modelo de ~4B sin depender de servicios en la nube.
- Prototipado de aplicaciones de chat: al ser un modelo pequeño y cuantizable, es adecuado para levantar un servidor local de pruebas con la API compatible de Ollama y validar flujos conversacionales antes de migrar a modelos mayores.
- Evaluación de cuantizaciones: la disponibilidad de 25 niveles de cuantización (desde IQ1_S hasta Q6_K) permite comparar empíricamente el impacto de la precisión en la calidad de salida, útil para investigación sobre compresión de modelos.
- Despliegue en entornos con memoria limitada: las variantes IQ2/IQ3 permiten cargar el modelo en dispositivos con 4-6 GB de RAM o VRAM, útil para pruebas en portátiles o mini-PCs.
- Integración en pipelines de generación de texto offline: al no requerir conexión a red, puede emplearse en entornos air-gapped para tareas de resumen o generación de borradores, siempre que se valide su calidad previamente.
- Base para fine-tuning o experimentación con abliteration: al derivar de un modelo "Abliterixed", puede servir como referencia para estudiar el efecto de estas intervenciones en el comportamiento del modelo, comparándolo con el modelo original si está disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de ~4B en GGUF): aproximadamente 2,5-3 GB en Q4_K_M, 3,5-4 GB en Q5_K_M, 4,5-5 GB en Q6_K, y entre 1,5 y 2,5 GB en cuantizaciones IQ2/IQ3.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060, RTX 4060, RTX 4070) para cuantizaciones Q4-Q6; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 6-8 GB de VRAM usando cuantizaciones Q4 o inferiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y otros motores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF | ~4B (nomenclatura) | no disponible | no disponible | GGUF (25 cuantizaciones) | Cuantización imatrix comunitaria |
| Modelo base Spark-X2.5-4B-Abliterixed-BF16 | ~4B | no disponible | no disponible | BF16 (safetensors) | Punto de partida de esta conversión |
| Alternativas de ~4B en GGUF | ~4B | variable | variable | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas. La única comparación directa posible es con el modelo base en BF16 del que derivan estas cuantizaciones.

## Limitaciones y advertencias

- La licencia no está especificada, por lo que no puede asumirse uso comercial sin verificar el modelo base en GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16.
- El sufijo "Abliterixed" indica una modificación de los pesos que puede alterar el comportamiento del modelo de formas no documentadas; no hay evaluación de seguridad ni de calidad tras la intervención.
- Los metadatos del Hub declaran 1.772.280 parámetros, cifra incompatible con la nomenclatura "4B"; conviene verificar el tamaño real antes de planificar el despliegue.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación comunitaria.
- El tamaño del repositorio se indica como 0.0 GB, lo que sugiere que los archivos pueden no estar completamente subidos o que los metadatos están incompletos.
- Las cuantizaciones IQ1/IQ2 de muy baja precisión degradan notablemente la calidad; no se recomiendan para producción.
- Al ser una cuantización comunitaria sin benchmarks, no hay garantía de que la imatrix preserve el rendimiento del modelo original.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Spark-X2.5-4B-Abliterixed-BF16-i1-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-BF16
