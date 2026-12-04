# medalion-tech/pl-drug-reranker

## Resumen

pl-drug-reranker es un cross-encoder de reordenación (reranking) especializado en documentación farmacéutica polaca: las Charakterystyki Produktu Leczniczego (ChPL, equivalentes a la ficha técnica) y los prospectos para pacientes. Lo desarrolla medalion-tech y se construye por ajuste fino del modelo base OPI-PIB/pl-ModernBERT-base, con 149.329.921 parámetros totales y una ventana de contexto de hasta 8192 tokens.

El modelo resuelve un problema concreto en pipelines RAG: dada una pareja (pregunta, fragmento de documento), devuelve una puntuación entre 0 y 1 que indica si el fragmento responde a la pregunta y si corresponde al fármaco consultado. Se sitúa como segunda etapa tras una búsqueda léxica (BM25) o vectorial, y permite descartar respuestas cuando ningún candidato supera el umbral recomendado de 0,7, devolviendo "la documentación no lo indica" en lugar de alucinar.

Su relevancia actual radica en la especialización: frente a rerankers multilingües genéricos como BAAI/bge-reranker-v2-m3, mejora la precisión en preguntas sobre fármacos cuyas sustancias activas no aparecieron en el entrenamiento. La licencia es Apache 2.0 y el modelo se distribuye también en formato ONNX (fp32 e int8), lo que permite ejecución en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT), cross-encoder de reordenación |
| Parámetros totales | 149.329.921 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (recomendado 1024 en CPU) |
| Tipos de cuantización | ONNX fp32 y ONNX int8 (152 MB); safetensors en bf16/fp32 según repo |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | OPI-PIB/pl-ModernBERT-base |
| Pipeline | text-ranking |
| Librería | sentence-transformers |
| Tamaño del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en ModernBERT en variante polaca. El modelo recibe la concatenación de pregunta y fragmento y produce una puntuación escalar calibrada en el rango 0–1. La función de pérdida combina LambdaLoss sobre listas de fragmentos con entropía cruzada binaria, de modo que la salida mantenga una escala estable y comparable entre consultas.

Los datos de entrenamiento proceden del Rejestr Produktów Leczniczych (Centro e-Zdrowia, datos.gov.pl, CC BY 4.0), descargado el 29 de noviembre de 2026: 11.520 ChPL y 11.413 prospectos, fragmentados en trozos de hasta unos 1400 caracteres. Los fármacos se dividieron en entrenamiento, validación y test por sustancia activa, evitando fuga de información entre conjuntos. Se generaron 78.171 preguntas para ChPL y 17.988 para prospectos con Gemma 4 26B-A4B, variando el perfil del autor (paciente, cuidador, farmacéutico, médico, enfermera, buscador, asistente), la forma (palabras clave, pregunta corta, descripción de situación) y la forma de nombrar el fármaco (marca, marca con dosis, sustancia, sin nombre). Entre el 35% y el 40% de las preguntas incluyen eliminación de diacríticos polacos o erratas deliberadas, y el conjunto incorpora preguntas sin respuesta en la documentación.

El ajuste fino se realizó durante 5557 pasos con learning rate 2e-5, precisión bf16 y listas de 16 fragmentos. Los objetivos de etiqueta son granulares: el fragmento del que se generó la pregunta es positivo; una respuesta parcial y un fragmento de otra marca de la misma sustancia (cuando la pregunta indica marca) reciben 0,35; otro variante de marca, otra sustancia o un fragmento sin el detalle consultado reciben 0.

## Capacidades

- Reordenación de candidatos en pipelines de recuperación de información (BM25 o búsqueda vectorial) para documentación farmacéutica en polaco.
- Puntuación calibrada 0–1 por pareja pregunta-fragmento, apta para umbralización (recomendado 0,7).
- Discriminación entre fármacos distintos y entre variantes de una misma marca (dosis y forma farmacéutica) cuando el fragmento incluye cabecera con nombre, dosis, forma, sustancia y título de sección.
- Distinción entre secciones de la ficha técnica: responde correctamente a preguntas de embarazo, lactancia, posología, interacciones, etc., descartando fragmentos de otras secciones del mismo fármaco.
- Detección de ausencia de respuesta: si ningún candidato supera el umbral, el pipeline puede responder que la documentación no lo indica.
- Robustez ante erratas y ausencia de diacríticos polacos, gracias a la composición del conjunto de entrenamiento.
- Ejecución en CPU mediante ONNX int8 (152 MB), además de GPU.
- No soporta tool calling, agentes ni multimodalidad; es exclusivamente un modelo de ranking de texto.

## Casos de uso

- Buscadores de medicamentos en farmacias online: tras recuperar candidatos con BM25 o embeddings, el reranker ordena los fragmentos de ChPL y prospectos para mostrar la sección relevante (por ejemplo, contraindicaciones en embarazo) en lugar de un listado plano.
- Asistentes RAG para farmacéuticos: el modelo filtra los fragmentos recuperados antes de pasarlos al generador, reduciendo respuestas basadas en secciones irrelevantes del mismo fármaco o en fármacos distintos.
- Asistentes para pacientes: con el umbral de 0,7, el sistema puede responder "la documentación no lo indica" cuando la pregunta queda fuera del prospecto, evitando respuestas inventadas sobre dosis o efectos adversos.
- Atención al cliente en e-commerce farmacéutico: clasificación de consultas de usuarios (con erratas o sin diacríticos) contra la ficha del producto para derivar a la sección correcta o a un profesional.
- Verificación de respuestas generadas: uso como filtro de grounding, comprobando que el fragmento citado por un LLM responde realmente a la pregunta y corresponde al fármaco consultado.
- Herramientas de consulta para personal sanitario: búsqueda en el registro completo de ChPL (más de 11.000 documentos) para localizar la sección de interacciones o precauciones de un principio activo concreto.
- Procesamiento por lotes en CPU: con ONNX int8 y max_length=1024, permite reordenar candidatos en entornos sin GPU a un coste de aproximadamente 0,45 s por pareja en 8 núcleos.

## Benchmarks y rendimiento

El test incluye fármacos cuyas sustancias activas no aparecieron en entrenamiento ni validación. Cada modelo evalúa las mismas listas de 30 candidatos generadas con BM25. Se considera correcto el fragmento que queda primero y responde por completo a la pregunta sobre el fármaco adecuado. El intervalo de confianza del 95% se calculó por bootstrap agrupando por familias de marcas.

| Conjunto | pl-drug-reranker | bge-reranker-v2-m3 | Diferencia (IC 95%) |
|---|---:|---:|---:|
| ChPL, registro completo (1391 preguntas) | 82,2% | 75,1% | +7,1 pp (5,5–8,8) |
| ChPL, documentos de un solo fármaco (1740) | 83,3% | 67,7% | +15,6 pp (13,6–17,8) |
| Prospectos, registro completo (644) | 84,0% | 79,3% | +4,7 pp (2,3–7,0) |
| Prospectos, un solo fármaco (858) | 86,2% | 72,7% | +13,5 pp (11,1–16,1) |

En preguntas sin respuesta en la documentación, el mejor fragmento supera el umbral de 0,7 en el 4,2% de las preguntas sobre ChPL (8 de 190) y en el 1,4% en el ámbito de un solo fármaco (2 de 139). El mismo umbral descarta entre el 8% y el 11% de los fragmentos correctos. La versión int8 con re-evaluación de los tres mejores fragmentos en fp32 difiere de PyTorch en como máximo 0,2 pp.

Las preguntas de test fueron generadas por Qwen3.8-27B y evaluadas por dos modelos de lenguaje; las de entrenamiento, por Gemma 4 (otra familia). No hubo revisión manual de preguntas ni de evaluaciones, ni se usaron preguntas de usuarios reales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB en fp16/bf16 para los 149 millones de parámetros, más overhead de activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- GPU recomendadas: para evaluación de secciones completas de hasta 8192 tokens conviene una GPU (A100, H100, L40S, RTX 4090 o similar); para fragmentos de 1024 tokens basta una GPU de gama media.
- GPU de consumo: sí, cabe en RTX 3060, RTX 4060, RTX 4090 y cualquier GPU con al menos 2 GB de VRAM.
- CPU: viable con ONNX int8 (152 MB) y max_length=1024; una pareja de 1024 tokens tarda unos 0,45 s en 8 núcleos, mientras que una de 8192 tokens tarda unos 17 s.
- Opciones de despliegue: sentence-transformers (CrossEncoder), ONNX Runtime, Text Embeddings Inference (el modelo incluye el tag text-embeddings-inference y endpoints_compatible).
- Throughput: no disponible de forma agregada; el dato publicado es la latencia por pareja en CPU indicada arriba.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-drug-reranker | 149,3 M | 8192 | Cross-encoder especializado en ChPL y prospectos polacos | Apache 2.0 | Hugging Face, ONNX fp32/int8 |
| BAAI/bge-reranker-v2-m3 | no disponible en la información | no disponible en la información | Cross-encoder multilingüe genérico | no disponible en la información | Hugging Face |
| OPI-PIB/pl-ModernBERT-base | no disponible en la información | no disponible en la información | Encoder base polaco (no reranker) | no disponible en la información | Hugging Face |

Frente a bge-reranker-v2-m3, el modelo especializado obtiene entre 4,7 y 15,6 puntos porcentuales más de acierto en el primer puesto según el conjunto evaluado. El modelo base pl-ModernBERT-base no es un reranker y requeriría ajuste propio para esta tarea.

## Limitaciones y advertencias

- Solo cubre polaco; no está entrenado para otros idiomas.
- No responde preguntas ni genera texto: únicamente puntúa parejas pregunta-fragmento.
- No verifica si el documento está actualizado; la vigencia de la ficha técnica debe comprobarse en la fuente oficial.
- No es un producto sanitario y no sustituye a médico ni farmacéutico.
- El umbral de 0,7 descarta entre el 8% y el 11% de los fragmentos correctos, por lo que en producción conviene calibrarlo según el coste relativo de falsos negativos y falsos positivos.
- En preguntas sin respuesta, el umbral deja pasar entre el 1,4% y el 4,2% de casos con puntuación alta, lo que puede producir respuestas espurias si el pipeline no aplica controles adicionales.
- El rendimiento depende del formato del fragmento: debe incluir cabecera con nombre, dosis, forma, sustancia y título de sección; sin ella no distingue variantes de una misma marca.
- Las preguntas de entrenamiento y test fueron generadas y evaluadas por modelos de lenguaje sin revisión humana, lo que puede introducir sesgos en la distribución de consultas.
- Riesgo de alucinación indirecta: el modelo no genera texto, pero un generador situado aguas abajo puede inventar contenido a partir de fragmentos mal ordenados.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las obligaciones de atribución y las condiciones de los datos de origen (CC BY 4.0 del registro).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medalion-tech/pl-drug-reranker
- Modelo base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Modelo comparado: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Rejestr Produktów Leczniczych (Centrum e-Zdrowia): https://dane.gov.pl
- Librería sentence-transformers: https://www.sbert.net
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
