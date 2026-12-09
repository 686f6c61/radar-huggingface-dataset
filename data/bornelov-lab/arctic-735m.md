# Bornelov-lab/ARCTIC-735M

## Resumen

ARCTIC-735M es un modelo de lenguaje de codones para secuencias codificantes (CDS) eucariotas, desarrollado por el grupo Bornelov-lab. Se trata de un encoder basado en la arquitectura ModernBERT con 735 millones de parámetros, preentrenado mediante predicción enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq. El modelo introduce tokens `SSS` para marcar sitios de splicing, lo que le permite modelar la estructura de exones e intrones en el contexto de la secuencia codificante.

A diferencia de los modelos de lenguaje convencionales que operan sobre tokens de texto, ARCTIC trabaja sobre un vocabulario de 64 codones, lo que lo convierte en una herramienta especializada para genómica computacional. Su objetivo es capturar patrones de uso de codones en eucariotas, un fenómeno relevante para entender la eficiencia traduccional, el plegamiento de proteínas y la evolución de secuencias.

El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, con un tamaño de repositorio de 2,9 GB. Está pensado como base para extracción de embeddings, probing y predicciones sobre secuencias de ADN codificante, y su código de inferencia y ejemplos están disponibles en el repositorio de GitHub del proyecto. La publicación formal aún está en preparación, por lo que la documentación disponible es la model card y el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (28 capas, hidden size 1.280, feed-forward 5.120, 20 cabezas de atención) |
| Parametros totales | 735.805.510 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de secuencias genomicas, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ARCTIC-735M emplea un encoder ModernBERT con 28 capas, dimensión oculta de 1.280, tamaño de feed-forward de 5.120 y 20 cabezas de atención. El vocabulario está compuesto por 64 codones, el token especial `SSS` que marca sitios de splicing, y los tokens estándar `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`. La entrada admite hasta 2.046 codones, lo que equivale a secuencias codificantes de aproximadamente 6.138 nucleótidos.

El preentrenamiento se realizó mediante predicción enmascarada de codones (masked codon prediction) sobre cerca de 34 millones de CDS de RefSeq. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de ajuste fino supervisado o preferencias (RLHF/DPO). La innovación principal es la tokenización a nivel de codón y la inclusión de tokens de sitio de splicing, que permiten al modelo aprender representaciones sensibles a la estructura exón-intrón.

## Capacidades

- Extracción de embeddings por secuencia CDS, con un vector por secuencia para tareas downstream.
- Modelado de uso de codones en eucariotas mediante predicción enmascarada.
- Representación de sitios de splicing gracias a los tokens `SSS`.
- Soporte de probing sobre las representaciones internas para tareas de clasificación o regresión genómica.
- Inferencia en CPU y GPU (el código permite `device="cuda"` o `"cpu"`).
- Procesamiento de entradas en formato CSV o FASTA a través del script `inference/embed.py`.
- No dispone de tool calling, capacidades de agente, visión, audio ni generación de texto en lenguaje natural.

## Casos de uso

- Análisis de uso de codones: el modelo permite obtener embeddings de CDS para estudiar sesgos de uso de codones entre especies o genes, aprovechando su vocabulario de 64 codones y su contexto de hasta 2.046 codones.
- Predicción de estructura de splicing: los tokens `SSS` permiten al modelo representar sitios de splicing, útil para tareas de anotación de exones en secuencias codificantes.
- Clasificación funcional de genes: mediante probing sobre los embeddings generados, se pueden entrenar clasificadores ligeros para predecir familias génicas o funciones a partir de la secuencia CDS.
- Búsqueda de similitud entre secuencias: los embeddings por secuencia permiten agrupar o recuperar CDS similares en bases de datos genómicas.
- Análisis de variantes: comparar embeddings de secuencias wild-type y mutantes para detectar cambios en la representación asociados a variantes codificantes.
- Investigación en eficiencia traduccional: estudiar la relación entre patrones de codones y características de expresión génica mediante representaciones aprendidas.
- Preentrenamiento como base para ajuste fino en tareas genómicas específicas, como predicción de expresión o estabilidad de mRNA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 735M parámetros en fp32, aproximadamente 2,9 GB de pesos; en fp16, alrededor de 1,5 GB; en int8, cerca de 0,8 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con suficiente VRAM.
- Opciones de despliegue: el repositorio oficial proporciona scripts de inferencia en Python (`inference/embed.py`) y utilidades de carga (`arctic.utils.load_model_and_tokenizer`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARCTIC-735M | 735M | 2.046 codones | CDS eucariotas | Apache 2.0 | Hugging Face |
| Nucleotide Transformer | no disponible en la informacion | no disponible | Genomica general | no disponible | no disponible |
| DNABERT-2 | no disponible en la informacion | no disponible | Genomica general | no disponible | no disponible |
| HyenaDNA | no disponible en la informacion | no disponible | Genomica general | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre ARCTIC-735M y estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en CDS eucariotas; no es adecuado para texto en lenguaje natural ni para secuencias no codificantes sin ajuste.
- No se han publicado evaluaciones de sesgo ni de robustez frente a secuencias fuera de distribución.
- Riesgo de alucinación en el sentido de predicciones de codones poco fiables en regiones con baja cobertura en RefSeq.
- La longitud de contexto está limitada a 2.046 codones; secuencias más largas requieren truncamiento o segmentación.
- No hay información sobre el rendimiento en especies poco representadas en RefSeq.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ha publicado una evaluación de riesgos para aplicaciones clínicas o diagnósticas.
- La ausencia de benchmarks publicados impide validar su rendimiento frente a alternativas.
- El paper está en preparación; la documentación disponible es limitada y puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-735M
- Repositorio GitHub: https://github.com/Bornelov-lab/ARCTIC
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Notebooks de ejemplo: https://github.com/Bornelov-lab/ARCTIC/tree/main/examples
