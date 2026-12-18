# chengli-thu/laya-multilingual-zh-ai-detector-023

## Resumen

Laya Multilingual AI Text Detector 023 es un modelo de clasificación de tokens (token-classification) desarrollado por Cheng Li (chengli-thu) que detecta texto generado por IA en chino y en inglés. Se obtiene mediante fine-tuning del modelo base `convaiinnovations/laya-multilingual` y se distribuye como un checkpoint FP16 con tres cabezas de predicción: una para chino estándar, otra para subtítulos en chino sin puntuación y otra para inglés.

El modelo resuelve un problema concreto: distinguir documentos escritos por humanos de los generados por modelos de lenguaje, devolviendo no solo una probabilidad a nivel de documento, sino también probabilidades y offsets a nivel de token, una proporción estimada de texto IA y una máscara por token (`ai_mask`). Esto permite señalar qué fragmentos concretos de un texto son sospechosos de haber sido generados por IA, algo útil en entornos académicos, editoriales y de moderación de contenido.

Con 309 millones de parámetros y un tamaño de repositorio de 0,7 GB, el modelo se posiciona como una alternativa de código abierto frente a detectores propietarios. Su relevancia actual radica en que los benchmarks publicados por el autor muestran mejoras sustanciales frente a la versión anterior de Laya y frente a otros detectores chinos de código abierto en conjuntos de datos como Zhihu, C-HAT y GPABench2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de tres cabezas (fine-tuning de `convaiinnovations/laya-multilingual`) |
| Parametros totales | 309.154.948 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 (checkpoint publicado); FP32 para inferencia en CPU por defecto |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | No disponible (el repositorio no declara licencia global; se preserva la licencia Apache-2.0 y el NOTICE del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone `convaiinnovations/laya-multilingual` y añade tres cabezas de clasificación a nivel de token, una por tipo de entrada: `zh` (chino estándar con puntuación), `zh_subtitle` (texto de subtítulos en chino sin puntuación y con espacios entre frases) y `en` (inglés estándar). La salida combina probabilidades por token con offsets en puntos de código Unicode y en UTF-16, lo que facilita la alineación con el texto original en distintas plataformas.

El entrenamiento retuvo todos los datos de la iteración 011 y añadió negativos duros (hard negatives) procedentes de Zhihu y de novelas, además de 15.000 registros simulados de subtítulos. La selección del checkpoint se realizó mediante una puntuación compuesta de Macro-F1 a nivel de documento en Zhihu split 0 y en el conjunto de negativos duros de Zhihu, con pesos iguales. El checkpoint publicado corresponde a la época 3 de la tarea 023-06 y se convirtió a FP16 sin pérdida medible de Macro-F1 respecto al checkpoint FP32 seleccionado en los tres benchmarks evaluados (zhihu_split0, zhihu_hardnegative y novel_hardnegative, con delta de 0,000000 en todos ellos).

## Capacidades

- Detección de texto generado por IA a nivel de documento y a nivel de token, con probabilidades, offsets y máscara por token (`ai_mask`).
- Clasificación de texto en chino estándar, chino estilo subtítulo (sin puntuación) e inglés, seleccionable mediante el parámetro `text_type`.
- Estimación de la proporción de texto generado por IA dentro de un documento (`ai_proportion`).
- Decisión umbralizada a nivel de documento (`prediction`) con metadatos de cobertura.
- Soporte de inferencia en GPU con cómputo FP16 por defecto y en CPU con FP32 por defecto.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Moderación de contenido editorial: el modelo permite revisar artículos y detectar párrafos concretos sospechosos de haber sido generados por IA gracias a sus probabilidades y offsets por token, lo que facilita la revisión humana selectiva en lugar de descartar documentos completos.
- Verificación de trabajos académicos: universidades y revistas pueden integrar el detector en flujos de revisión para marcar secciones con alta probabilidad de texto IA en chino o inglés, usando la máscara `ai_mask` para señalar fragmentos concretos.
- Análisis de reseñas y comentarios en plataformas: con 309 millones de parámetros y FP16, el modelo puede desplegarse en GPUs de gama media para filtrar grandes volúmenes de reseñas generadas automáticamente en Zhihu, foros o marketplaces.
- Detección en subtítulos y transcripciones: la cabeza `zh_subtitle`, entrenada con 15.000 registros simulados, permite analizar texto sin puntuación y con espacios entre frases, un formato habitual en plataformas de vídeo como Bilibili.
- Control de calidad en generación de contenido: equipos que producen contenido con LLM pueden usar el detector como filtro interno para verificar que el texto generado cumple los umbrales de originalidad antes de publicarse.
- Investigación sobre detección de IA: el modelo y su código de evaluación permiten reproducir experimentos sobre robustez frente a negativos duros y comparar con otros detectores chinos en benchmarks como C-HAT o GPABench2.
- Análisis forense de documentos: la combinación de probabilidad documental, proporción estimada y offsets token a token permite reconstruir qué partes de un documento son sospechosas, útil en auditorías de contenido o investigaciones de fraude documental.

## Benchmarks y rendimiento

Resultados del checkpoint FP16 publicado frente al checkpoint FP32 seleccionado (Macro-F1 a nivel de documento):

| Benchmark | FP32 Macro-F1 | FP16 Macro-F1 | Delta |
|---|---:|---:|---:|
| zhihu_split0 | 0,9910 | 0,9910 | +0,000000 |
| zhihu_hardnegative | 0,9959 | 0,9959 | +0,000000 |
| novel_hardnegative | 0,9978 | 0,9978 | +0,000000 |

Zhihu mixto: Macro-F1 de segmentación por carácter 0,9133; MAE de proporción 0,1020; caracteres comunes 10.092.217.

C-HAT-Bench (media macro de 11 condiciones):

| Modelo | Umbral | Filas válidas | AUROC | AP | Accuracy | Macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| Laya antiguo | 0,050000 | 60.018 | 0,92267 | 0,94308 | 0,8481 | 0,8288 |
| 023 epoch 3 FP16 | 0,077518 | 60.018 | 0,95352 | 0,96867 | 0,8759 | 0,8640 |

GPABench2 / CheckGPT (media macro de 36 combinaciones):

| Modelo | Umbral | Filas válidas | AUROC | AP | Accuracy | Macro-F1 |
|---|---:|---:|---:|---:|---:|---:|
| Laya antiguo | 0,050000 | 714.099 | 0,99329 | 0,99078 | 0,5736 | 0,4760 |
| 023 epoch 3 FP16 | 0,077518 | 714.099 | 0,99044 | 0,98828 | 0,8398 | 0,8352 |

Comparativa descriptiva con siete detectores (AUROC / AP a nivel de documento):

| Modelo | Zhihu split 0 (n=9.997) | Zhihu hardneg (n=8.000) | Novel hardneg (n=6.000) | C-HAT (n=60.018) | AUROC medio |
|---|---:|---:|---:|---:|---:|
| Laya 023 epoch 3 FP16 | 0,9996 / 0,9996 | 0,9995 / 0,9990 | 0,9999 / 0,9999 | 0,9790 / 0,9955 | 0,9945 |
| Laya FP16 alternativo | 0,9990 / 0,9991 | 0,8480 / 0,8650 | 0,8251 / 0,8183 | 0,9657 / 0,9925 | 0,9095 |
| AIGC Detector Zh v3 | 0,9221 / 0,9125 | 0,6963 / 0,6729 | 0,7625 / 0,7300 | 0,8799 / 0,9704 | 0,8152 |
| AIGC Detector Zh v3 Short | 0,9247 / 0,9004 | 0,7114 / 0,6713 | 0,7734 / 0,7379 | 0,8370 / 0,9596 | 0,8116 |
| Hello-SimpleAI 中文 RoBERTa | 0,5430 / 0,5200 | 0,5452 / 0,5501 | 0,5717 / 0,5522 | 0,6127 / 0,8700 | 0,5682 |
| 晓语 V3.3 | 0,9772 / 0,9764 | 0,7944 / 0,7733 | 0,9373 / 0,9339 | 0,9305 / 0,9832 | 0,9099 |
| Mike0307 中英 INT8 | 0,8508 / 0,8233 | 0,8397 / 0,8929 | 0,9016 / 0,9345 | 0,7945 / 0,9054 | 0,8467 |

El autor advierte de que estos resultados no constituyen una evaluación ciega: Zhihu split 0 tiene exposición histórica al desarrollo, los conjuntos hardneg participaron en la selección y fueron minados con Laya temprano, y C-HAT y GPABench2 presentan solapamiento con los datos de entrenamiento y calibración.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en FP16 para los pesos (309 millones de parámetros); en torno a 1,2 GB en FP32. Con activaciones y overhead de runtime, el consumo real será algo mayor.
- Cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter como A100 o H100 sin problema.
- También es viable la inferencia en CPU en FP32, adecuada para volúmenes moderados.
- Opciones de despliegue: el repositorio incluye un script `predict.py` con la clase `ThreeHeadDetector` y un método `from_pretrained`. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo safetensors estándar puede cargarse con Transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | AUROC medio (4 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laya 023 epoch 3 FP16 (este modelo) | 309 M | No disponible | 0,9945 | No disponible (upstream Apache-2.0) | Hugging Face |
| Laya FP16 alternativo | No disponible | No disponible | 0,9095 | No disponible | Hugging Face |
| AIGC Detector Zh v3 | No disponible | No disponible | 0,8152 | No disponible | No disponible |
| 晓语 V3.3 | No disponible | No disponible | 0,9099 | No disponible | No disponible |
| Hello-SimpleAI 中文 RoBERTa | No disponible | No disponible | 0,5682 | No disponible | Hugging Face |
| Mike0307 中英 INT8 | No disponible | No disponible | 0,8467 | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks no son una evaluación ciega: Zhihu split 0 tiene exposición histórica al desarrollo, los conjuntos hardneg se usaron en selección y fueron minados con Laya temprano, y C-HAT y GPABench2 presentan solapamiento con datos de entrenamiento y calibración (16.707/60.018 filas en C-HAT y 511.613/714.099 filas en GPABench2).
- Tras excluir los grupos de origen expuestos conocidos en C-HAT solo quedan 95 filas y 2 grupos de origen, insuficiente para conclusiones sólidas de generalización.
- La cabeza `zh_subtitle` se entrenó con ejemplos simulados y no existe un conjunto de test independiente de Bilibili, por lo que su rendimiento en subtítulos reales está por validar.
- El repositorio no declara licencia global: la licencia Apache-2.0 del modelo base no se aplica automáticamente al checkpoint fine-tuneado, al código del proyecto ni a los datos de entrenamiento, cuyos derechos no están resueltos. Antes de uso comercial debe aclararse este punto.
- Los datos de entrenamiento y las predicciones por muestra de los benchmarks no se incluyen, lo que dificulta la reproducción completa.
- El modelo está orientado a chino e inglés; no se declara soporte para otros idiomas.
- Como todo detector de texto IA, existe riesgo de falsos positivos en textos humanos con estilo muy formal o repetitivo, y de falsos negativos frente a modelos generadores no representados en el entrenamiento.
- La longitud de contexto no está documentada, lo que limita el diseño de pipelines para documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/chengli-thu/laya-multilingual-zh-ai-detector-023
- Repositorio GitHub (Zhihuman): https://github.com/LC1332/zhihuman-ai-detect
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
