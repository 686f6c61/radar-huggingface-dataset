# datagodzilla/MedCPT-Cross-Encoder-ONNX

## Resumen

MedCPT-Cross-Encoder-ONNX es una exportación a formato ONNX del modelo ncbi/MedCPT-Cross-Encoder, un cross-encoder basado en BERT especializado en la reordenación (reranking) de pares consulta-documento en el dominio biomédico. Lo publica el usuario datagodzilla como artefacto derivado, sin modificar los pesos originales, y su propósito es permitir la inferencia del modelo en el navegador mediante transformers.js.

El modelo original, desarrollado por el National Center for Biotechnology Information (NCBI), evalúa un par formado por una pregunta y el título más el resumen de un artículo científico, y devuelve un logit de relevancia: cuanto mayor es el valor, más pertinente es el documento para la consulta. Es, por tanto, una pieza de una arquitectura de recuperación en dos fases, donde un retriever denso propone candidatos y este cross-encoder los reordena.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un reranker biomédico de calidad en entornos sin GPU y en aplicaciones web del lado del cliente, algo poco habitual en modelos de este dominio. El repositorio ocupa 0,5 GB e incluye dos variantes de pesos: fp32 sin alterar y una cuantización dinámica de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (cross-encoder para clasificación de pares) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y q8 (cuantización dinámica de 8 bits) |
| Idiomas soportados | no disponible (el modelo original está orientado a literatura biomédica en inglés) |
| Licencia | ncbi-medcpt (license: other; ver enlace a la licencia del modelo original) |
| Formato de pesos | ONNX (`onnx/model.onnx` en fp32, `onnx/model_quantized.onnx` en q8) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un cross-encoder basado en BERT: la consulta y el documento se concatenan en una única secuencia de entrada y el modelo produce una puntuación de relevancia a partir de la representación conjunta. Este diseño permite modelar interacciones token a token entre pregunta y documento, a diferencia de los bi-encoders, a costa de requerir una pasada por par evaluado.

Esta exportación no aporta información propia sobre el entrenamiento. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO; esos datos corresponden al modelo original ncbi/MedCPT-Cross-Encoder, cuya model card se enlaza como referencia. La única innovación técnica documentada aquí es la conversión a ONNX con dos variantes de precisión (fp32 y q8 dinámica) realizada con la herramienta `tools/medcpt/convert.py` del proyecto PaperGraph Lite, con el objetivo de habilitar la ejecución en navegador vía transformers.js.

## Capacidades

- Puntuación de relevancia de pares (pregunta, título y resumen) en el dominio biomédico: devuelve un logit donde un valor mayor indica mayor relevancia.
- Reordenación de resultados de búsqueda (reranking) sobre candidatos previamente recuperados por un retriever.
- Clasificación de texto en el pipeline `text-classification` de transformers.js.
- Inferencia en el navegador del lado del cliente gracias al formato ONNX y a la variante cuantizada q8.
- No dispone de generación de texto, razonamiento libre, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda bibliográfica biomédica: dado un conjunto de artículos candidatos recuperados por un motor de búsqueda vectorial, el modelo reordena los resultados según su relevancia para la pregunta clínica del usuario, mejorando la precisión de la primera página de resultados.
- Asistentes de revisión sistemática: se emplea para priorizar resúmenes potencialmente relevantes antes de la lectura manual, reduciendo el volumen de documentos que el revisor debe cribar.
- Aplicaciones web de consulta médica sin backend: al ejecutarse en el navegador mediante transformers.js, permite ofrecer reranking en herramientas estáticas o de bajo coste de infraestructura, sin enviar las consultas a un servidor.
- Enriquecimiento de bases de conocimiento internas: integrado en un pipeline de procesamiento documental, puntúa la afinidad entre preguntas frecuentes y fragmentos de literatura para construir índices de preguntas y respuestas.
- Filtrado de resultados en buscadores especializados: actúa como segunda etapa de ranking sobre los candidatos de un índice léxico o denso, descartando documentos con puntuaciones bajas antes de mostrarlos.
- Evaluación offline de sistemas de recuperación: sirve como componente de referencia para medir la calidad de un retriever comparando el orden previo y posterior al reranking con métricas como nDCG o MRR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,5 GB con dos variantes) y la naturaleza de un encoder BERT, la variante q8 debería caber holgadamente en memoria de CPU y en GPUs de consumo.
- GPU recomendadas: no disponibles en la información proporcionada; al ser un modelo de clasificación de tamaño moderado, no requiere GPUs de centro de datos como A100 o H100.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño reducido del artefacto, aunque no se documentan cifras concretas.
- Opciones de despliegue: transformers.js (objetivo principal, en navegador); al ser un export ONNX, también podría ejecutarse con runtimes ONNX genéricos, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| datagodzilla/MedCPT-Cross-Encoder-ONNX | Cross-encoder biomédico (BERT) | ONNX fp32 y q8 | ncbi-medcpt | Hugging Face |
| ncbi/MedCPT-Cross-Encoder | Cross-encoder biomédico (BERT) | PyTorch (safetensors/bin) | ncbi-medcpt | Hugging Face |
| ncbi/MedCPT-Query-Encoder | Bi-encoder de consultas | PyTorch | ncbi-medcpt | Hugging Face |
| ncbi/MedCPT-Article-Encoder | Bi-encoder de artículos | PyTorch | ncbi-medcpt | Hugging Face |

La comparación relevante es frente al modelo original del que deriva: esta versión añade el formato ONNX y la cuantización q8 para ejecución en navegador, pero no modifica los pesos ni el comportamiento del modelo. Los otros dos componentes de la familia MedCPT (query encoder y article encoder) son bi-encoders pensados para la fase de recuperación, no para el reranking, por lo que son complementarios y no sustitutos directos.

## Limitaciones y advertencias

- Es un artefacto derivado: los pesos y la licencia pertenecen a NCBI, y los términos de uso, atribución y citación deben consultarse en la model card del modelo original.
- La licencia "ncbi-medcpt" (license: other) puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia antes de desplegarlo en producción.
- El modelo está especializado en literatura biomédica y probablemente rinda por debajo en otros dominios; no se documentan capacidades multilingües.
- Al ser un cross-encoder, requiere una pasada por cada par consulta-documento, lo que encarece el reranking de conjuntos grandes de candidatos.
- Riesgo de alucinación no aplica a la generación de texto, pero sí existe riesgo de puntuaciones poco fiables ante consultas ambiguas o documentos fuera del dominio de entrenamiento.
- El repositorio registra cero descargas y cero likes, y fue creado recientemente; no hay evidencia de validación independiente de la exportación.
- No se documentan métricas de rendimiento ni comparativas de calidad frente al modelo original en formato PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/datagodzilla/MedCPT-Cross-Encoder-ONNX
- Modelo original: https://huggingface.co/ncbi/MedCPT-Cross-Encoder
- Licencia (referenciada en el modelo original): https://huggingface.co/ncbi/MedCPT-Cross-Encoder
- transformers.js: https://github.com/huggingface/transformers.js
