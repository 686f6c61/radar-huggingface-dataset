# Bornelov-lab/ARCTIC-344M

## Resumen

ARCTIC-344M es un modelo de lenguaje de codones para secuencias codificantes (CDS) eucariotas, desarrollado por el grupo Bornelov-lab. Se trata de un encoder basado en ModernBERT con 344 millones de parámetros que trabaja directamente sobre codones en lugar de nucleótidos o aminoácidos, incorporando tokens `SSS` para marcar sitios de splicing. El modelo se preentrenó mediante predicción enmascarada de codones sobre aproximadamente 34 millones de CDS de RefSeq.

La relevancia del modelo radica en su granularidad: al operar a nivel de codón captura fenómenos de uso sesgado de codones (codon usage bias), optimización traduccional y estructura de exones que se pierden en representaciones a nivel de nucleótido o proteína. Esto lo hace útil para tareas de genómica computacional como predicción de expresión, clasificación de variantes sinónimas y análisis de splicing.

La arquitectura es un encoder ModernBERT de 28 capas con tamaño oculto de 1.024 y 16 cabezas de atención, con una ventana de hasta 2.046 codones. La licencia es Apache 2.0 y los pesos están en formato safetensors. El modelo no está pensado para generación de texto libre sino para extracción de embeddings y probing supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (28 capas, hidden size 1.024, 16 cabezas de atención) |
| Parametros totales | 344.326.214 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 2.046 codones |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/bf16 según repo) |
| Idiomas soportados | no disponible (modelo biológico, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ARCTIC-344M emplea un encoder ModernBERT, una variante de transformer encoder que incorpora atención lineal parcial, rotary positional embeddings y activaciones GeGLU, adaptada aquí a un vocabulario biológico. El vocabulario consta de 64 codones más el token `SSS` que marca sitios de splicing, junto con los tokens especiales `[PAD]`, `[UNK]`, `[CLS]`, `[SEP]` y `[MASK]`. La entrada máxima es de 2.046 codones, lo que corresponde a unos 6.138 nucleótidos de CDS.

El preentrenamiento se realizó mediante predicción enmascarada de codones (masked codon modeling) sobre aproximadamente 34 millones de CDS eucariotas de RefSeq. No se reporta en la información disponible el uso de RLHF, DPO ni datos de instrucciones, lo cual es coherente con un modelo encoder orientado a representaciones. La innovación principal es la tokenización a nivel de codón con marcado explícito de sitios de splicing, que permite al modelo aprender dependencias entre uso de codones y arquitectura exónica.

## Capacidades

- Extracción de embeddings por secuencia CDS (un vector por secuencia) para análisis downstream.
- Modelado enmascarado de codones, útil para probing y predicción de codones enmascarados.
- Representación sensible al uso de codones y a la estructura de exones gracias a los tokens `SSS`.
- Soporte de secuencias de hasta 2.046 codones en una sola pasada.
- Inferencia en CPU y GPU mediante la utilidad `load_model_and_tokenizer` del repositorio.
- No soporta generación de texto libre, tool calling, agentes ni capacidades multimodales.
- No se reportan capacidades multilingües en sentido lingüístico.

## Casos de uso

- Predicción de expresión génica: usar los embeddings por CDS como features en un modelo supervisado para predecir niveles de expresión o eficiencia traduccional, aprovechando la sensibilidad al uso de codones.
- Clasificación de variantes sinónimas: comparar embeddings de CDS con y sin una variante sinónima para detectar cambios funcionales que no alteran la proteína pero afectan al uso de codones o al splicing.
- Análisis de splicing alternativo: emplear los tokens `SSS` y las representaciones contextuales para estudiar cómo la arquitectura exónica modula la señal de codones.
- Anotación funcional de genes: entrenar cabezas de clasificación sobre los embeddings para predecir familias génicas o términos GO a partir de la secuencia CDS.
- Búsqueda y agrupamiento de secuencias: indexar embeddings de grandes colecciones de CDS para recuperación por similitud funcional más allá de la identidad de secuencia.
- Estudio de optimización de codones en diseño de genes: evaluar candidatos de CDS sintéticos comparando sus embeddings con los de genes endógenos altamente expresados.
- Filtrado de calidad en pipelines genómicos: usar la perplejidad del modelo enmascarado para detectar CDS anómalos o mal anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,4 GB de pesos más activaciones; en la práctica cabe holgadamente en GPUs de 8 GB.
- VRAM estimada en bf16/fp16: en torno a 0,7 GB de pesos, con margen amplio para lotes grandes.
- GPU recomendadas: cualquier GPU con al menos 8 GB (RTX 3060, RTX 4060, RTX 4090) para lotes moderados; A100/H100 solo necesarias para throughput masivo.
- Cabe en GPUs de consumo: sí, en la mayoría de tarjetas con 8 GB o más; también ejecuta en CPU.
- Opciones de despliegue: el repositorio oficial proporciona `inference/embed.py` y utilidades Python; al ser un encoder ModernBERT, es compatible con Hugging Face Transformers y potencialmente con TGI para serving de embeddings.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Unidad de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARCTIC-344M | 344M | 2.046 codones | Codón con `SSS` | Apache 2.0 | Hugging Face + GitHub |
| Nucleotide Transformer | 500M–2.5B | hasta 6 kb (aprox.) | Nucleótido | no disponible en esta ficha | Hugging Face |
| DNABERT-2 | ~117M | hasta 512 tokens | Nucleótido (BPE) | no disponible en esta ficha | Hugging Face |
| ESM-2 | 8M–15B | hasta 1.024 residuos | Aminoácido | no disponible en esta ficha | Hugging Face |

La comparación con estos modelos es orientativa: ARCTIC se distingue por operar a nivel de codón y por incorporar marcado explícito de splicing, mientras que las alternativas trabajan a nivel de nucleótido o proteína. No se dispone de comparaciones de rendimiento publicadas en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en CDS eucariotas; no debe usarse con secuencias no codificantes, procariotas o genomas completos sin adaptación.
- No es un modelo generativo de texto ni un asistente conversacional.
- La ventana de 2.046 codones limita el análisis de CDS muy largos, que requerirán truncamiento o segmentación.
- Los sesgos del modelo reflejan la composición de RefSeq, con posible sobrerrepresentación de organismos modelo y sesgo hacia genes bien anotados.
- Riesgo de alucinación en sentido biológico: las predicciones de codones enmascarados pueden ser plausibles pero incorrectas; validar experimentalmente.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento de RefSeq subyacentes.
- No hay paper publicado todavía; la citación remite al repositorio de GitHub, lo que limita la trazabilidad metodológica.
- No se reportan evaluaciones de robustez ante variantes raras, genes con splicing complejo o secuencias sintéticas.

## Enlaces

- Hugging Face: https://huggingface.co/Bornelov-lab/ARCTIC-344M
- Repositorio GitHub: https://github.com/Bornelov-lab/ARCTIC
- Notebooks de ejemplo: https://github.com/Bornelov-lab/ARCTIC/tree/main/examples
- Paper ModernBERT: https://arxiv.org/abs/2412.13663
- Referencia arXiv asociada en tags: arxiv:2412.13663
