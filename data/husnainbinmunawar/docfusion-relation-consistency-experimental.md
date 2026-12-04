# husnainbinmunawar/docfusion-relation-consistency-experimental

## Resumen

DocFusion relation-consistency experimental candidate es un checkpoint de investigación derivado del modelo compacto multimodal DocFusion, orientado al análisis de documentos y a la clasificación de relaciones entre entidades de layout. Lo publica el usuario husnainbinmunawar en Hugging Face y no sustituye a la versión insignia de DocFusion: solo entrena la cabeza de relaciones sobre el modelo existente, manteniendo congelados el codificador, la cabeza de entidades y la cabeza de orden de lectura.

El problema que aborda es la degradación del rendimiento cuando faltan modalidades en producción: documentos sin texto OCR/PDF, sin imagen de página o sin ambas. Mediante vistas multimodales aumentadas y un término de consistencia KL entre vistas, el modelo busca que la predicción de relaciones sea estable ante esas ausencias. Es relevante como evidencia acotada de robustez multimodal, no como un modelo listo para producción.

El repositorio es de tamaño 0.0 GB y no redistribuye los medios fuente, los PDF ni el texto OCR; el checkpoint se distribuye bajo licencia CDLA-Permissive-1.0. No se dispone de información sobre arquitectura interna detallada, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal compacto DocFusion (codificador, cabeza de entidades y cabeza de orden de lectura congelados; solo se entrena la cabeza de relaciones); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cdla-permissive-1.0 |
| Formato de pesos | no disponible (repositorio PyTorch; tamaño 0.0 GB) |

## Arquitectura y entrenamiento

El checkpoint parte de un modelo multimodal compacto DocFusion y congela el codificador, la cabeza de entidades y la cabeza de orden de lectura; únicamente se reentrena la cabeza de relaciones. Las entradas de esa cabeza son características derivadas de geometría numérica procedente de DocLayNet, estadísticas de celdas OCR/PDF, estadísticas de imagen de página y anotaciones de relación. El entrenamiento emplea 62 documentos y 9.000 pares de relación, con vistas completas, con OCR/PDF ausente, con imagen ausente y con ambas modalidades ausentes, además de un término de consistencia KL entre vistas.

La evaluación se realiza sobre 18 documentos de validación disjuntos no vistos y 1.129 pares de relación. El autor indica que un verificador independiente reprodujo todas las puertas declaradas de entidad, orden de lectura, relación, recall por clase de relación y consistencia entre vistas. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO; tampoco se documentan innovaciones de decodificación o atención.

## Capacidades

- Clasificación de relaciones entre entidades de layout en documentos.
- Análisis de layout y comprensión documental multimodal (geometría, OCR/PDF e imagen de página).
- Robustez ante ausencia de modalidades: mantiene precisión cuando falta OCR/PDF, falta la imagen o faltan ambas.
- Consistencia entre vistas: predicciones alineadas entre vistas completas y degradadas gracias al término KL.
- Predicción de entidades y de orden de lectura mediante las cabezas congeladas del modelo base.
- No se documentan capacidades de generación de texto, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de robustez en pipelines documentales: usar el checkpoint para medir cuánto cae la precisión de relaciones cuando el OCR falla o la imagen no está disponible, comparando con la línea base.
- Investigación en análisis de layout: experimentar con la cabeza de relaciones sobre geometría numérica de DocLayNet sin reentrenar el resto del modelo.
- Validación de consistencia multimodal: comprobar si las predicciones se mantienen estables entre vistas completas y degradadas antes de desplegar un sistema de extracción.
- Pruebas de regresión en sistemas de comprensión documental: integrar el checkpoint en un banco de pruebas que simule documentos escaneados de baja calidad o PDF sin capa de texto.
- Estudio de clasificación de relaciones: analizar el recall por clase de relación en documentos con tablas y celdas, usando las estadísticas de celdas OCR/PDF como señal.
- Referencia para ablaciones: servir como punto de comparación frente a la versión insignia de DocFusion en experimentos académicos sobre fusión de modalidades.

## Benchmarks y rendimiento

Resultados de validación declarados por el autor (18 documentos disjuntos, 1.129 pares de relación):

| Particion de validacion | Precision linea base | Candidato | Delta |
|---|---:|---:|---:|
| Completa | 0.961027 | 0.967228 | +0.006200 |
| OCR/PDF ausente | 0.906997 | 0.964570 | +0.057573 |
| Imagen ausente | 0.943313 | 0.968113 | +0.024801 |
| OCR/PDF e imagen ausentes | 0.921169 | 0.973428 | +0.052259 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni tamaño de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio declara la librería PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota: el tamaño del repositorio es 0.0 GB, por lo que el checkpoint podría no estar incluido en el repositorio o distribuirse por otra vía; conviene verificar los ficheros antes de planificar el despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DocFusion relation-consistency experimental | no disponible | no disponible | Cabeza de relaciones sobre DocFusion congelado, robustez multimodal | cdla-permissive-1.0 | Hugging Face |
| DocFusion insignia | no disponible | no disponible | Modelo multimodal compacto completo | no disponible | Referenciado por el autor, no sustituido |
| Alternativas de análisis de layout (p. ej. LayoutLMv3, DiT) | no disponible en esta ficha | no disponible | Comprensión documental y layout | no disponible | no disponible |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un benchmark acotado de características derivadas para relaciones; no establece calidad de OCR, calidad de parseo de PDF, extracción semántica ni generalización a documentos de producción.
- No sustituye a la versión insignia de DocFusion; el autor lo declara explícitamente como candidato de investigación.
- El conjunto de evaluación es pequeño (18 documentos, 1.129 pares), lo que limita la significación estadística de las mejoras reportadas.
- No se redistribuyen medios fuente, PDF ni texto OCR, lo que dificulta la reproducibilidad completa por terceros.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni restricciones adicionales de uso comercial más allá de la licencia CDLA-Permissive-1.0.
- Solo se entrena la cabeza de relaciones; cualquier mejora en entidades u orden de lectura depende del modelo base congelado.
- El SHA-256 del checkpoint declarado es 2a7be30d3e6c7bd4035d2f84655fb8d25c0d38135ae2ea0b08f851d820d0cf98; verificar su integridad antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/husnainbinmunawar/docfusion-relation-consistency-experimental
- Evaluación: docfusion_relation_consistency_evaluation.json (referenciado en la model card)
- Verificador: docfusion_relation_consistency_verification.json (referenciado en la model card)
- Registro de investigación: docfusion_relation_consistency_record.json (referenciado en la model card)
- DocLayNet (origen de la geometría numérica): no disponible en la información proporcionada
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
