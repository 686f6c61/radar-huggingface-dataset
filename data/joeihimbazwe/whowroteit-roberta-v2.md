# joeihimbazwe/whowroteit-roberta-v2

## Resumen

`whowroteit-roberta-v2` es un modelo de clasificación de texto publicado en Hugging Face por el usuario joeihimbazwe bajo el identificador `joeihimbazwe/whowroteit-roberta-v2`. Por el nombre y la tarea declarada en el pipeline (`text-classification`), el modelo parece orientado a una tarea de atribución de autoría, es decir, determinar quien escribio un texto dado. Se distribuye en formato safetensors y es compatible con la librería transformers, así como con text-embeddings-inference y endpoints de Hugging Face.

El modelo cuenta con 124.656.398 parámetros totales, una cifra que coincide con la arquitectura RoBERTa-base (~125 M), lo que sugiere que se trata de un ajuste fino (fine-tuning) sobre una base RoBERTa. El repositorio ocupa aproximadamente 0,5 GB, coherente con un checkpoint en precisión de 32 bits o 16 bits de un modelo de ese tamano.

La información disponible es muy limitada: la model card es la plantilla autogenerada de Hugging Face y no incluye detalles sobre datos de entrenamiento, licencia, idiomas soportados, hiperparámetros ni resultados de evaluación. El modelo registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto reciente y sin validación comunitaria. Cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa (transformer encoder, presumiblemente base) |
| Parametros totales | 124.656.398 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite 512 tokens; no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion a int8/fp16 posible via herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo RoBERTa, con 124.656.398 parámetros, lo que encaja con la configuración RoBERTa-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, vocabulario de ~50k tokens BPE). El modelo se presenta con una cabeza de clasificación de secuencias (`text-classification`), por lo que produce logits por clase sobre la representación del token especial de inicio.

No hay información sobre el proceso de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si se aplicó algún tipo de ajuste adicional como RLHF o DPO (poco habitual en modelos encoder de clasificación). Tampoco se documenta la base exacta sobre la que se hizo el fine-tuning, aunque el tamano y la nomenclatura apuntan a `roberta-base`. No se han publicado innovaciones técnicas destacables en la información disponible.

## Capacidades

- Clasificación de texto: el pipeline declarado es `text-classification`, orientado presumiblemente a la atribución de autoría (identificar quien escribio un texto).
- Embeddings de texto: la etiqueta `text-embeddings-inference` sugiere que puede usarse para generar representaciones vectoriales, aunque no está confirmado que se haya entrenado con objetivo de similitud.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible`, lo que facilita su despliegue en la infraestructura de Hugging Face.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Atribución de autoría forense: dado un texto, el modelo puede clasificar la autoría entre un conjunto cerrado de candidatos (si el fine-tuning se hizo con ese objetivo). Es adecuado por su tamano reducido y su arquitectura encoder, que captura estilo y elección léxica.
- Detección de autoría en foros o redes: clasificar mensajes anónimos según el autor probable dentro de un conjunto conocido, útil para moderación o análisis de comunidades.
- Verificación de integridad académica: comprobar si un ensayo o trabajo se corresponde con el estilo de un estudiante concreto, siempre con supervisión humana y cautela legal.
- Análisis de estilo literario: agrupar textos por autor para estudios de atribución en humanidades digitales, aprovechando la representación contextual de RoBERTa.
- Clasificación de documentos por autor en archivos: etiquetar automáticamente correspondencia o documentos históricos digitalizados cuando exista un conjunto etiquetado de referencia.
- Filtrado de contenido generado: como clasificador auxiliar para distinguir textos de determinados autores o fuentes en pipelines de curación de datos.

En todos los casos, al no haber datos de evaluación ni de licencia, el uso en producción requiere una validación previa con datos propios y una revisión de las condiciones legales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,5 GB en fp32 (124 M de parámetros × 4 bytes), ~0,25 GB en fp16 y ~0,13 GB en int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; una RTX 3060, RTX 4090, T4, A10, A100 o H100 son más que suficientes. También funciona en CPU para lotes pequenos.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos diez anos, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face, ONNX Runtime, y conversión a GGUF para llama.cpp si se desea (no documentada por el autor).
- Latencia y throughput estimados: no disponibles. Por el tamano, se espera un throughput alto (cientos o miles de secuencias por segundo en GPU moderna para secuencias cortas), pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| joeihimbazwe/whowroteit-roberta-v2 | 124,6 M | no disponible | Clasificación (atribución de autoría) | no disponible | Hugging Face |
| roberta-base (FacebookAI) | 125 M | 512 | Masked LM / base para fine-tuning | MIT | Hugging Face |
| distilroberta-base | 82 M | 512 | Masked LM / base para fine-tuning | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 | Masked LM / base para fine-tuning | Apache 2.0 | Hugging Face |

La comparación es estructural: los tres modelos de referencia son bases genéricas con licencia conocida y amplia validación comunitaria, mientras que `whowroteit-roberta-v2` es un fine-tuning específico sin documentación de licencia ni evaluación. Para atribución de autoría no se dispone de un comparable directo verificado en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no documentados: no se sabe si el modelo funciona en castellano, inglés u otros idiomas; la base RoBERTa está entrenada principalmente en inglés, pero el fine-tuning podría haber cambiado el dominio.
- Sin datos de entrenamiento ni evaluación: no hay forma de conocer la calidad, el sesgo ni la generalización del modelo.
- Riesgo de alucinación y clasificación errónea: como todo clasificador, puede asignar autores de forma incorrecta, especialmente con textos cortos, atípicos o fuera de distribución.
- Sesgos potenciales: si el dataset de fine-tuning está desbalanceado por autor, el modelo puede favorecer las clases mayoritarias; no hay información al respecto.
- Contexto limitado: si se confirma RoBERTa-base, el máximo es 512 tokens; textos más largos requerirán truncamiento o segmentación.
- Sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Caveat legal: la atribución de autoría tiene implicaciones legales y éticas (por ejemplo, en contextos forenses o académicos); el modelo no debe usarse como única prueba.

## Enlaces

- Hugging Face: https://huggingface.co/joeihimbazwe/whowroteit-roberta-v2
- Paper de RoBERTa (referenciado en las etiquetas): https://arxiv.org/abs/1907.11692
- Paper de RoBERTa citado en la model card (ML Impact calculator): https://arxiv.org/abs/1910.09700
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact
- Repositorio de transformers: https://github.com/huggingface/transformers
- Documentación de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
