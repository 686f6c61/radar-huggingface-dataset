# KauanACL/e5-small-boas-praticas

## Resumen

e5-small-boas-praticas es un modelo de embeddings de frases (sentence-transformers) obtenido mediante fine-tuning de intfloat/multilingual-e5-small, un transformer BERT de 117,6 millones de parámetros. Lo desarrolla KauanACL como parte del proyecto rag-boas-praticas, y su propósito es la recuperación de fragmentos (retrieval) sobre normativa brasileña de buenas prácticas en servicios de alimentación, concretamente la RDC 216/2004 y la cartilla de la Anvisa. No genera respuestas: convierte preguntas y pasajes en vectores normalizados para ordenar por similitud.

El problema que aborda es acotado pero real: en un corpus pequeño y muy especializado, un modelo multilingüe genérico puede no discriminar bien entre fragmentos normativos con vocabulario parecido. El fine-tuning se hizo con 172 pares pregunta-pasaje sintéticos generados con ayuda de un LLM sobre 45 fragmentos de entrenamiento, y se evaluó sobre 21 fragmentos reservados antes de generar las preguntas, con 84 preguntas y búsqueda sobre los 66 fragmentos del corpus.

Es relevante ahora como ejemplo reproducible de adaptación de dominio de bajo coste: el entrenamiento completo se ejecutó en unos 2 minutos en un Apple M3 vía MPS, y el modelo se distribuye también en ONNX int8 para ejecutarse en el navegador con transformers.js. La mejora medida es modesta y el propio autor advierte que no es estadísticamente significativa (p = 0,30 en test de McNemar), por lo que debe interpretarse como una prueba de concepto más que como un salto de calidad consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base e5-small admite secuencias cortas, tipicamente 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | ONNX int8 (onnx/model_quantized.onnx); pesos safetensors en precision original |
| Idiomas soportados | portugues (pt); el modelo base es multilingue, pero el fine-tuning y la evaluacion son solo en portugues |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (incluye version cuantizada int8) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base intfloat/multilingual-e5-small: un encoder transformer tipo BERT con 117,6 millones de parámetros que produce embeddings de frase mediante pooling y normalización. El fine-tuning emplea la librería sentence-transformers con la función de pérdida MultipleNegativesRankingLoss, que usa los demás elementos del lote como negativos, con un sampler NO_DUPLICATES. La configuración fue de 3 épocas, batch de 16, learning rate 2e-5, warmup del 10 % y semilla 42, con un coste de unos 2 minutos en un Apple M3 mediante MPS.

Los datos de entrenamiento son 172 pares (pregunta, fragmento) construidos sobre 45 fragmentos de la cartilla de la Anvisa y de la RDC 216/2004. Las preguntas son sintéticas, redactadas con ayuda de un LLM (Claude) a partir del texto de cada fragmento. Los 21 fragmentos de evaluación se separaron antes de generar cualquier pregunta y no aparecen en el entrenamiento, lo que evita filtración directa entre splits. No se documenta RLHF ni DPO; es un ajuste supervisado de similitud. El modelo mantiene la convención de prefijos del e5 original: `query: ` para preguntas y `passage: ` para fragmentos.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación de pasajes (retrieval), con salida normalizada para similitud coseno.
- Ranking de fragmentos normativos sobre buenas prácticas en servicios de alimentación (RDC 216/2004 y cartilla de la Anvisa).
- Soporte de la convención de prefijos query/passage heredada de e5, necesaria para un uso correcto.
- Ejecución en navegador mediante transformers.js con la versión ONNX int8 (dtype q8, pooling mean, normalize true).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según los tags del repositorio.
- No genera texto, no responde preguntas, no hace tool calling ni razonamiento multi-paso: su única función es ordenar fragmentos por relevancia.
- Capacidad multilingüe residual del modelo base no evaluada; el uso previsto y medido es solo en portugués.

## Casos de uso

- RAG sobre normativa alimentaria brasileña: indexar los 66 fragmentos del corpus (o una versión ampliada) y recuperar los pasajes más relevantes para cada pregunta del usuario antes de pasarlos a un LLM generador. Es el caso para el que fue entrenado y evaluado.
- Asistente interno para inspectores y manipuladores de alimentos: responder consultas como el tiempo máximo de conservación en caliente recuperando el fragmento exacto de la norma, con la ventaja de que el sistema cita la fuente en lugar de improvisar.
- Demo educativa en navegador: desplegar la versión ONNX int8 con transformers.js para mostrar un buscador semántico de normativa sin backend, útil en formación o talleres.
- Prototipado rápido de recuperadores de dominio: servir como plantilla reproducible (dataset pequeño, entrenamiento de minutos, evaluación con recall@k y MRR) para equipos que quieran adaptar e5 a su propio corpus regulatorio.
- Filtrado previo en pipelines de compliance: ordenar fragmentos candidatos antes de una revisión humana, reduciendo el número de pasajes que un revisor debe leer.
- Base para experimentos de destilación o comparación de cuantizaciones: el repositorio incluye métricas de la versión int8 frente a la original, lo que permite medir el coste de precisión de desplegar en entornos con recursos limitados.

## Benchmarks y rendimiento

Evaluación del autor: 84 preguntas sobre 21 fragmentos de evaluación, búsqueda sobre los 66 fragmentos del corpus, acierto solo si coincide el fragmento exacto anotado.

| Modelo | recall@1 | recall@5 | MRR@10 |
|---|---|---|---|
| multilingual-e5-small (base) | 0,571 | 0,881 | 0,699 |
| e5-small-boas-praticas (este modelo) | 0,631 | 0,905 | 0,744 |

| Versión cuantizada | recall@1 | recall@5 | MRR@10 |
|---|---|---|---|
| ONNX int8 (onnxruntime, Python) | 0,583 | 0,893 | 0,714 |
| ONNX int8 en navegador (transformers.js 4.3.2) | 0,595 | 0,881 | 0,721 |

En recall@1, 10 preguntas pasaron a acertar y 5 pasaron a fallar respecto al base. El test exacto de McNemar da p = 0,30, por lo que el autor concluye que la mejora no es estadísticamente significativa con este tamaño de evaluación. No se midió la varianza entre semillas porque solo hubo un entrenamiento. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales, y no tendrían sentido para un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en precisión original ocupa aproximadamente 0,5 GB (117,6 M de parámetros en fp32); la versión ONNX int8 es sustancialmente menor, en el orden de decenas de MB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB libres basta; no requiere A100 ni H100. El autor entrenó en un Apple M3 con MPS.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna, e incluso en CPU para lotes pequeños.
- Despliegue: sentence-transformers (Python), ONNX Runtime, transformers.js en navegador, y text-embeddings-inference según los tags del repositorio. También es viable servir embeddings con FastAPI o similar.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento completo tardó unos 2 minutos en M3, lo que da una idea del reducido coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| e5-small-boas-praticas | 117,6 M | no disponible | recall@1 0,631; MRR@10 0,744 | MIT | Hugging Face, ONNX, demo en Spaces |
| intfloat/multilingual-e5-small (base) | 117,6 M | no disponible | recall@1 0,571; MRR@10 0,699 | MIT | Hugging Face |
| Otros modelos de embeddings de dominio alimentario | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra su modelo base, del que parte y al que supera en todas las métricas reportadas, aunque sin significación estadística. No se han identificado en la información proporcionada alternativas especializadas en normativa alimentaria brasileña con las que contrastar.

## Limitaciones y advertencias

- Dominio muy estrecho: solo 2 documentos y 66 fragmentos. No cabe esperar ganancias fuera de buenas prácticas en alimentación, y el autor señala que puede haber perdido calidad en otros dominios, algo que no se midió.
- Las preguntas de entrenamiento son sintéticas y reutilizan el vocabulario de los fragmentos; las preguntas reales de usuarios pueden ser más difíciles y degradar el recall.
- Los documentos base son de 2004/2005 y no incorporan actualizaciones posteriores de la norma; usarlo como fuente de verdad regulatoria es arriesgado.
- El modelo no responde preguntas: solo ordena fragmentos. Cualquier decisión sanitaria debe contrastarse con la normativa vigente y la vigilancia local.
- La mejora frente al base no es estadísticamente significativa (p = 0,30) y no se midió la varianza entre semillas; un único entrenamiento limita la confianza en los resultados.
- La versión ONNX int8 pierde rendimiento frente a la original (recall@1 0,583-0,595 frente a 0,631), un compromiso a tener en cuenta si se despliega en navegador.
- Licencia MIT, que permite uso comercial, pero la precisión y la vigencia normativa del contenido recuperado no están garantizadas por el autor.
- Riesgo de alucinación no aplica a la generación (no genera texto), pero sí el riesgo de recuperar fragmentos desactualizados o incompletos que un sistema posterior presente como respuesta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KauanACL/e5-small-boas-praticas
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio del proyecto: https://github.com/KauanACL/rag-boas-praticas
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/KauanACL/rag-boas-praticas
- Dataset de entrenamiento: https://huggingface.co/datasets/KauanACL/boas-praticas-anvisa-qa
- Cartilla de buenas prácticas de la Anvisa: https://www.gov.br/anvisa/pt-br/centraisdeconteudo/publicacoes/alimentos/manuais-guias-e-orientacoes/cartilha-boas-praticas-para-servicos-de-alimentacao.pdf
- RDC 216/2004: https://bvsms.saude.gov.br/bvs/saudelegis/anvisa/2004/res0216_15_09_2004.html
