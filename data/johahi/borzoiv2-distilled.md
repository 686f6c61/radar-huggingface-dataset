# johahi/borzoiV2-distilled

## Resumen

borzoiV2-distilled-2 es un modelo de predicción de función genómica (sequence-to-function) desarrollado por el usuario johahi. Toma como entrada 524.288 pares de bases de ADN y predice tracks genómicos de cobertura a resolución de 32 bp, con cabezas de salida específicas por especie y ensayo. Arquitectónicamente sigue el linaje Borzoi/Flashzoi, con aproximadamente 249 millones de parámetros en pesos fp32 y un diseño de type CNN con ramas de cobertura y de splines.

El modelo es un segundo estudiante destilado: parte de `johahi/borzoiV2-distilled` y se destila adicionalmente a partir de 16 modelos maestros entrenados más tiempo, siguiendo la receta de AlphaGenome. Su relevancia radica en la predicción de efectos de variantes (VEP) y en el estudio de regulación génica en múltiples especies, con 4.316 tracks humanos de RNA-seq, DNase-seq, ATAC-seq y Fiber-seq, además de tracks de ratón y 12 cabezas adicionales para otras especies de mamíferos.

La versión distill-2 mantiene un rendimiento similar a `borzoiV2-distilled` en los benchmarks de eQTL de GTEx, pero con un proceso de destilación más profundo sobre 16 maestros, lo que busca mejorar la estabilidad y la calidad de las predicciones en regiones distales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borzoi/Flashzoi (CNN con ramas de cobertura y splines) |
| Parametros totales | 248.751.853 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 524.288 bp de ADN de entrada |
| Tipos de cuantizacion | No disponible (pesos fp32, entrenamiento en bf16 autocast) |
| Idiomas soportados | No aplica (modelo genómico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo es una red tipo Borzoi/Flashzoi con aproximadamente 249 M de parámetros. Procesa 524.288 pb de secuencia de ADN y genera predicciones de tracks genómicos a resolución de 32 bp. Dispone de una cabeza de salida por conjunto de datos de especie: la cabeza humana (GRCh38) con 4.316 tracks de RNA-seq (incluida una track fusionada por tejido GTEx), DNase-seq, ATAC-seq y accesibilidad Fiber-seq; la cabeza de ratón (mm10) con los 828 tracks de Borzoi; y 12 cabezas adicionales para gato, chimpancé, vaca, perro (dos ensamblados), cabra, caballo, macaco, ratón (`mouse_ms`), cerdo, conejo y oveja, mayoritariamente RNA-seq.

El entrenamiento se basa en destilación. Los maestros son 16 copias de una misma arquitectura, idénticas salvo por la semilla aleatoria, cada una entrenada durante 300k pasos con batch 16 en todos los folds genómicos, usando tracks de cobertura de humano y ratón más los conjuntos de datos de las otras especies, con enmascaramiento de bases de baja mapeabilidad en la pérdida. El estudiante parte de `johahi/borzoiV2-distilled` (estudiante de 64 maestros entrenado 150k pasos cada uno, 300k pasos de estudiante con batch 64) y se entrena 100k pasos adicionales con batch 64, con cada maestro en 4 de las 64 GPUs, sobre entradas mutadas aleatoriamente etiquetadas por los maestros (salidas de maestros promediadas sobre ambas hebras). La tasa de aprendizaje se recalentó durante 10k pasos hasta 2e-4 y luego decayó en coseno hasta 2e-6 en el paso 400k. Se eliminaron las filas de cabeza que nunca recibieron pérdida de entrenamiento (filas CAGE/ChIP estándar de las cabezas humana y de ratón), manteniendo el resto de pesos sin cambios.

## Capacidades

- Predicción de tracks genómicos de cobertura (RNA-seq, DNase-seq, ATAC-seq, Fiber-seq) a partir de secuencia de ADN de 524.288 bp.
- Predicción multi-especie: 14 cabezas de salida para humano, ratón y 12 especies adicionales de mamíferos.
- Predicción de efectos de variantes (variant effect prediction) mediante comparación de salidas entre secuencias de referencia y mutadas.
- Salida promediada sobre hebra directa y reversa complementaria.
- Capacidad de generar predicciones con precisión bf16 mediante autocast en GPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües ni de visión, audio o thinking mode.

## Casos de uso

- Predicción de efectos de variantes no codificantes: el modelo permite comparar las predicciones de tracks de accesibilidad y expresión entre una secuencia de referencia y una variante, lo que ayuda a priorizar variantes reguladoras en estudios de asociación.
- Anotación funcional de regiones genómicas: dada una secuencia de 524.288 bp, el modelo genera predicciones de cobertura para miles de tracks, útil para caracterizar regiones candidatas en genomas recién ensamblados.
- Estudio de regulación génica tejido-específica: la cabeza humana incluye una track fusionada por tejido GTEx, lo que permite analizar patrones de expresión específicos de tejido sin necesidad de datos experimentales.
- Análisis comparativo entre especies: las 14 cabezas permiten predecir tracks en genomas de gato, chimpancé, vaca, perro, cabra, caballo, macaco, ratón, cerdo, conejo y oveja, facilitando estudios de conservación funcional.
- Priorización de variantes en estudios de eQTL: el modelo se ha evaluado en benchmarks de eQTL de GTEx, por lo que puede integrarse en pipelines de análisis de asociación para filtrar variantes con efectos predichos.
- Investigación en epigenómica: la predicción de tracks de DNase-seq, ATAC-seq y Fiber-seq permite inferir accesibilidad de cromatina en regiones sin datos experimentales.
- Destilación y ajuste fino: al ser un estudiante destilado con licencia MIT y pesos en safetensors, puede servir como base para nuevos estudiantes o para ajuste fino en tareas específicas de genómica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, en los benchmarks de eQTL de GTEx del autor, el modelo rinde de forma aproximadamente equivalente a `borzoiV2-distilled`, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 1 GB (248,7 M de parámetros × 4 bytes); con activaciones para secuencias de 524.288 bp y salidas de hasta 4.316 × 6.144, la VRAM necesaria puede ser considerablemente mayor, aunque no se dispone de cifras exactas.
- GPU recomendadas: el entrenamiento se realizó en 64 GPUs, lo que sugiere un requisito de hardware de数据中心; para inferencia se recomienda una GPU con al menos 16-24 GB de VRAM, como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) para inferencia con bf16, aunque no se confirma en la información disponible.
- Opciones de despliegue: el modelo se usa mediante la librería `borzoiv2` (PyTorch) con `from_pretrained` y `model.predict`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| borzoiV2-distilled-2 | 248,7 M | 524.288 bp | MIT | Hugging Face |
| borzoiV2-distilled | No disponible | 524.288 bp | MIT | Hugging Face |
| Borzoi (original) | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No hay regiones held-out: los maestros se entrenaron en todos los folds genómicos, por lo que el modelo ha visto todas las regiones de todos los genomas de entrenamiento; cualquier benchmark sobre estos genomas mide rendimiento en regiones vistas.
- Entrenado y evaluado bajo bf16 autocast en GPU; los efectos de variantes distales pequeños están cerca del error de redondeo de bf16.
- No hay entrada de tipo celular: cada biosample es una track de salida separada.
- No es para uso clínico.
- Riesgo de sesgo por composición de los datos de entrenamiento (mayoritariamente humano y ratón, con menor representación de otras especies).
- No aplica a tareas de lenguaje natural, tool calling ni agentes.
- La licencia MIT permite uso comercial, pero el autor restringe el uso a investigación en regulación génica y predicción de efectos de variantes.

## Enlaces

- Hugging Face: https://huggingface.co/johahi/borzoiV2-distilled
- Repositorio de código: https://github.com/johahi/borzoiV2
- Modelos maestros: https://huggingface.co/johahi/borzoiV2-teacher-replicate-0 (y -1 a -3)
- Modelo estudiante base: https://huggingface.co/johahi/borzoiV2-distilled
