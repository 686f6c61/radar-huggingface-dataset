# deondre-jerdebode/mossy-ModernBERT-base

## Resumen

`deondre-jerdebode/mossy-ModernBERT-base` es un fork del modelo encoder `answerdotai/ModernBERT-base` publicado por el usuario de Hugging Face deondre-jerdebode. Se trata de un modelo de tipo encoder de la familia ModernBERT, orientado a tareas de comprension y clasificacion de texto, y no a generacion autoregresiva. El repositorio se publico el 27 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta.

El modelo deriva de la revision `8949b909ec900327062f0ebf497f51aef5e6f0c8` del checkpoint original de Answer.AI. Cuenta con 149.655.232 parametros segun los metadatos del Hub y un repositorio de 3,0 GB que incluye pesos en safetensors, artefactos PyTorch y exportaciones ONNX. La model card del fork es minima: no documenta el proceso de ajuste, los datos utilizados ni las tareas especificas para las que fue entrenado, por lo que su relevancia practica depende de verificar experimentalmente en que difiere respecto al modelo base.

Es relevante porque ModernBERT es una de las arquitecturas encoder mas recientes y eficientes para sustitucion de BERT/RoBERTa en pipelines de recuperacion, clasificacion y extraccion de informacion, y este fork puede interesar a quien necesite un checkpoint derivado con licencia Apache 2.0. No obstante, al no existir evidencia publicada de evaluacion ni descripcion del ajuste, debe tratarse como un artefacto experimental y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (transformer con atencion lineal y RoPE, segun el modelo base) |
| Parametros totales | 149.655.232 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base ModernBERT-base admite hasta 8.192 tokens) |
| Tipos de cuantizacion | No disponible (el repo incluye artefactos en onnx y pesos cuantizados como base de partida, sin detalle de esquemas) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, onnx, pytorch |

## Arquitectura y entrenamiento

El checkpoint es un fork directo de `answerdotai/ModernBERT-base`, un encoder transformer bidireccional de nueva generacion que sustituye la atencion cuadratica clasica por atencion lineal y alterna capas globales y locales, incorpora RoPE (rotary positional embeddings) y usa FlashAttention para acelerar el calculo. Con 149,6 millones de parametros, entra en la categoria de modelos base de tamano BERT-base pero con ventajas de eficiencia y contexto extendido frente a BERT y RoBERTa.

No hay informacion disponible sobre el entrenamiento adicional o el ajuste aplicado en este fork. La model card solo indica que se trata de un fork de la revision `8949b909ec900327062f0ebf497f51aef5e6f0c8` del modelo original, sin detallar numero de tokens, composicion del dataset, tecnicas de RLHF/DPO ni hiperparametros. Tampoco se documentan innovaciones propias del fork. Cualquier afirmacion sobre el entrenamiento de ModernBERT-base proviene del modelo original, no de este repositorio, y los metadatos etiquetan el checkpoint como derivado y cuantizado de `answerdotai/ModernBERT-base`.

## Capacidades

- Codificacion de texto bidireccional para representaciones contextuales, util en clasificacion y ranking.
- Tareas de comprension de lenguaje natural: clasificacion de secuencias, analisis de sentimiento, deteccion de intenciones y filtrado de contenido.
- Question answering extractivo y extraccion de informacion (NER, etiquetado de tokens) si se acompana de la cabeza correspondiente.
- Clasificacion de pares de frases y similitud semantica (NLI, STS), propio de encoders de la familia BERT.
- Representaciones para recuperacion y reranking en arquitecturas RAG.
- No dispone de generacion de texto autoregresiva, tool calling ni modos de razonamiento multi-paso por su naturaleza de encoder.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Exportacion a ONNX para inferencia optimizada en CPU o runtime compatible.

## Casos de uso

- Clasificacion de tickets de soporte: el encoder puede asignar categorias y prioridades a incidencias en tiempo casi real gracias a su tamano contenido (150 millones de parametros) y a la exportacion ONNX para despliegue en CPU.
- Reranking en pipelines RAG: usar las representaciones del modelo para reordenar documentos recuperados por un retriever previo y mejorar la precision de la respuesta final.
- Deteccion de spam y moderacion de contenido: clasificacion binaria o multiclase de textos breves con latencia baja en entornos de alto trafico.
- Extraccion de entidades en documentos: etiquetado de tokens para extraer nombres, fechas o importes en facturas y contratos tras un ajuste especifico de la cabeza de clasificacion.
- Analisis de sentimiento de resenas: evaluacion de polaridad y aspectos concretos en resenas de producto o comentarios de clientes.
- Busqueda semantica en bases documentales internas: generacion de embeddings para indexar y consultar corpus empresariales, siempre que se valide su calidad frente al modelo base.
- Filtrado previo en pipelines de datos: puntuacion de calidad o relevancia de documentos antes de alimentar un modelo generativo de mayor tamano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 0,6 GB solo para pesos (150 M de parametros x 4 bytes), mas activaciones y memoria del entorno; con lotes grandes puede superar 1,5 GB.
- VRAM en fp16/bf16: aproximadamente 0,3 GB para pesos, adecuado para GPU consumer de gama media.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 resultan sobredimensionadas para un encoder de este tamano salvo en despliegues de altisimo throughput.
- Cabe sobradamente en GPU consumer, incluidas GPUs integradas con soporte ONNX o CPU con AVX2.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (el repo incluye artefactos ONNX), Transformers de Hugging Face, y servidores de inferencia compatibles con modelos encoder. No se ha confirmado soporte especifico en vLLM, llama.cpp u Ollama, orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deondre-jerdebode/mossy-ModernBERT-base | 149.655.232 | No disponible | Apache 2.0 | Hugging Face (0 descargas) | Fork sin documentar de ModernBERT-base |
| answerdotai/ModernBERT-base | ~149 millones | Hasta 8.192 tokens | Apache 2.0 | Hugging Face, oficial | Modelo base con documentacion y evaluacion publicadas |
| google-bert/bert-base-uncased | 110 millones | 512 tokens | Apache 2.0 | Hugging Face, oficial | Referencia clasica, sin atencion lineal ni contexto extendido |
| FacebookAI/roberta-base | 125 millones | 512 tokens | MIT | Hugging Face, oficial | Encoder robusto y ampliamente usado, contexto limitado |

La comparativa se limita a caracteristicas estructurales conocidas; no hay datos de rendimiento publicados para el fork que permitan comparar metricas con estos modelos.

## Limitaciones y advertencias

- La model card no documenta el proceso de ajuste ni los datos empleados; se desconoce en que difiere el fork respecto a `answerdotai/ModernBERT-base` y si el rendimiento se ha degradado.
- Ausencia total de evaluacion publicada: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks ni validacion externa.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, es previsible que arrastre los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: aunque un encoder no genera texto libre, si se usa con cabezas de clasificacion o QA puede producir extracciones incorrectas o etiquetas erroneas, especialmente fuera del dominio de entrenamiento.
- Limitaciones de idioma: no se especifican los idiomas soportados. El modelo base ModernBERT-base esta orientado principalmente al ingles, por lo que su uso en castellano requeriria validacion especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion de avisos, pero conviene verificar la cadena de derivacion por ser un fork sin documentacion.
- Caveat para produccion: al no existir validacion ni descripcion del entrenamiento, no se recomienda desplegarlo en produccion sin una evaluacion propia frente al modelo base en las tareas y el dominio objetivo. El repositorio de 3,0 GB incluye artefactos PyTorch, ONNX y safetensors, lo que aumenta el espacio necesario frente a un checkpoint solo en safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/deondre-jerdebode/mossy-ModernBERT-base
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Revision de origen indicada en la model card: `8949b909ec900327062f0ebf497f51aef5e6f0c8` (repositorio de answerdotai/ModernBERT-base)
- Paper de ModernBERT: no disponible en la informacion proporcionada
- Repositorio oficial de ModernBERT: no disponible en la informacion proporcionada
- Demos o demos Spaces: no disponibles en la informacion proporcionada
