# galinilin/prot_t5_xl_uniref50-enc-nf4

## Resumen

ProtT5-XL UniRef50 en NF4 es una versión cuantizada a 4 bits del encoder de ProtT5-XL, un modelo de lenguaje de proteínas desarrollado originalmente por el grupo Rostlab (Elnaggar et al., IEEE TPAMI 2022) dentro del proyecto ProtTrans. El modelo base se entrenó sobre UniRef50, un conjunto de secuencias proteicas, y emplea una arquitectura T5 encoder-only. Esta variante, publicada por el usuario galinilin, mantiene únicamente el encoder y almacena las capas lineales en formato NF4 de bitsandbytes, lo que reduce el peso de los pesos de 3,1 GB a 1,9 GB.

El modelo no es generativo: produce representaciones densas (embeddings) por proteína o por residuo, pensadas para tareas de predicción de propiedades, análisis y docencia. Su relevancia radica en que permite ejecutar un encoder de 1.200 millones de parámetros en GPUs de consumo con un consumo de memoria pico de aproximadamente 2,73 GB, manteniendo una calidad prácticamente idéntica a la versión fp16 en la tarea de predicción de temperatura de fusión de proteínas.

La cuantización introduce una pérdida mínima: la correlación de Spearman en el conjunto Meltome pasa de 0,666 (fp16) a 0,665 (NF4), con un intervalo de diferencia pareada de [−0,004, +0,002]. El repositorio incluye además un `tokenizer.json` listo para usar que evita el fallo de carga de `spiece.model` en versiones recientes de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 encoder-only (transformer) |
| Parametros totales | 1.208.141.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el autor usa lotes de hasta 4.096 tokens) |
| Tipos de cuantizacion | NF4 de 4 bits (bitsandbytes, bloques de 64, computo en fp16); el autor compara tambien int8 y fp16 |
| Idiomas soportados | no disponible (modelo de secuencias proteicas, no de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 2,1 GB; carpeta de 1,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un T5 encoder de 1.200 millones de parámetros entrenado por Rostlab sobre UniRef50 mediante aprendizaje autosupervisado (denoising span corruption, el objetivo estándar de T5). Esta variante conserva únicamente el encoder y cuantiza sus capas lineales a NF4 con bloques de 64 y cómputo en fp16. Las capas de salida de la feed-forward (`wo`) se mantienen en fp32 sin cuantizar por estabilidad numérica, lo que explica que el ahorro de memoria sea inferior al 4x teórico (de 3,07 GB a 1,92 GB).

No hay información sobre el número exacto de tokens de entrenamiento ni sobre la composición detallada del dataset en la información disponible. Tampoco se documenta RLHF ni DPO, algo esperable en un encoder de representaciones. La innovación técnica principal de esta ficha es la cuantización NF4 aplicada a un modelo biológico, con validación empírica del impacto en calidad y en memoria.

## Capacidades

- Generación de embeddings por proteína (media de los estados ocultos, descartando el token final `</s>`) y por residuo.
- Extracción de representaciones para predicción de propiedades fisicoquímicas (temperatura de fusión, estabilidad, etc.).
- Procesamiento de secuencias proteicas con separación de residuos por espacios; los aminoácidos no estándar U, Z, O y B se mapean a X.
- Inferencia en GPU CUDA mediante bitsandbytes; requiere `device_map` y no funciona en CPU con esta cuantización.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No tiene capacidades multilingües de lenguaje natural ni visión ni audio.
- No dispone de modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Predicción de temperatura de fusión de proteínas: el modelo genera embeddings medios que alimentan una regresión ridge; el autor reporta Spearman de 0,665 en el split mixto de FLIP Meltome, adecuado para cribados a gran escala en GPUs de consumo.
- Anotación funcional de proteínas: los embeddings por residuo permiten entrenar clasificadores ligeros para predecir localización subcelular o familias funcionales sin reentrenar el encoder.
- Búsqueda y agrupamiento de secuencias: las representaciones densas sirven para clustering de proteínas homólogas y búsqueda por similitud semántica en bases de datos grandes.
- Docencia y prototipado en investigación: al caber en 2,73 GB de VRAM pico, permite experimentar con un modelo de 1.200 millones de parámetros en una T4 de Colab o en una RTX de consumo.
- Extracción de características para pipelines de aprendizaje automático: se puede congelar el encoder y usar sus salidas como entrada de modelos downstream de estructura o función.
- Análisis de variantes y mutaciones: comparando embeddings de secuencia wild-type y mutante se pueden priorizar variantes por cambio de representación, como apoyo a estudios de estabilidad.
- Integración en flujos de bioinformática con transformers: el `tokenizer.json` incluido evita errores de carga en versiones recientes, lo que facilita su uso en entornos reproducibles.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto FLIP Meltome (split mixto, regresión ridge sobre embeddings medios, intervalos bootstrap al 95 %):

| Modelo | Spearman |
|---|---|
| ProtT5-XL fp16 | 0,666 [0,642, 0,691] |
| ProtT5-XL NF4 (este) | 0,665 [0,641, 0,690] |
| ESM-2 3B | 0,647 |
| ESM C 6B | 0,762 |

Métricas de memoria y velocidad (512 proteínas de Meltome, lotes de hasta 4.096 tokens, un modelo por proceso, T4 de Colab):

| Cuantizacion | Pesos | Memoria GPU pico | Proteinas/s |
|---|---|---|---|
| fp16 | 3,07 GB | 3,84 GB | 5,6 |
| int8 | 2,30 GB | 3,07 GB | 4,7 |
| NF4 | 1,92 GB | 2,73 GB | 5,4 |

Similitud coseno de embeddings medios frente a fp16 en tres proteínas (ubiquitina, lisozima, tiorredoxina): 0,993–0,997.

## Requisitos de hardware

- VRAM estimada: 2,73 GB de memoria GPU pico en NF4; 3,07 GB de pesos; carga en 2,4 GB según el autor.
- GPU recomendadas: cualquier GPU CUDA con al menos 3 GB libres; validado en una T4 de Colab. Funciona en RTX 3060, 4060, 4090 y superiores.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM.
- Despliegue: transformers con bitsandbytes y `device_map`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (la cuantización NF4 de bitsandbytes es específica de transformers/PyTorch).
- Latencia y throughput: 5,4 proteínas/s en T4 con lotes de hasta 4.096 tokens; 4,7 proteínas/s en int8; 5,6 proteínas/s en fp16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Spearman Meltome | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProtT5-XL NF4 (este) | 1,2 B | no disponible | 0,665 | MIT | Hugging Face |
| ProtT5-XL fp16 (base) | 1,2 B | no disponible | 0,666 | MIT | Hugging Face |
| ESM-2 3B | 3 B | no disponible | 0,647 | no disponible en la informacion | Hugging Face |
| ESM C 6B | 6 B | no disponible | 0,762 | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No evaluado para usos clínicos ni diagnósticos; el autor lo restringe explícitamente a investigación.
- Es un encoder, no un modelo generativo: no produce texto ni responde instrucciones.
- La cuantización NF4 requiere GPU CUDA y bitsandbytes; no hay ruta CPU documentada.
- Las capas `wo` permanecen en fp32, por lo que el ahorro de memoria es de aproximadamente 1,6x, no de 4x.
- Riesgo de sesgo heredado del corpus UniRef50, que sobrerrepresenta proteínas bien estudiadas; puede infrarepresentar familias poco caracterizadas.
- No hay información sobre el número de tokens de entrenamiento ni sobre la composición del dataset, lo que limita la evaluación de cobertura.
- La licencia MIT permite uso comercial, pero el autor no ha validado el modelo para producción ni para fines distintos de la investigación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/galinilin/prot_t5_xl_uniref50-enc-nf4
- Modelo base: https://huggingface.co/Rostlab/prot_t5_xl_half_uniref50-enc
- Paper de ProtT5 (Elnaggar et al., IEEE TPAMI 2022): no disponible en la informacion proporcionada
- Repositorio ProtTrans: no disponible en la informacion proporcionada
- Conjunto FLIP Meltome: no disponible en la informacion proporcionada
