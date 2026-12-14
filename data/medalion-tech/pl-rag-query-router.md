# medalion-tech/pl-rag-query-router

## Resumen
pl-rag-query-router es un modelo de clasificación de texto en formato ONNX desarrollado por medalion-tech, diseñado como puerta de enlace ligera (router) que se sitúa delante de un pipeline RAG o de un LLM. Su función es analizar la consulta actual del usuario junto con un historial de conversación opcional y devolver, en una sola pasada, tres decisiones coherentes: la ruta de recuperación (`retrieval_route`), la necesidad de reescribir la consulta (`needs_rewrite`) y la complejidad de la consulta (`query_complexity`).

El modelo está especializado en polaco y aborda un problema específico de este idioma: el sujeto omitido o pro-drop, donde el usuario formula preguntas sin pronombre (por ejemplo, "A można brać w ciąży?") que solo cobran sentido al recuperar el contexto de la conversación. El router detecta estos casos y decide si hay que reescribir la consulta antes de buscar, evitando llamadas innecesarias a un rewriter basado en LLM.

Técnicamente se construye sobre jhu-clsp/mmBERT-small, cuantizado a W8A32 en ONNX, con un tamaño de 144,3 MB y una latencia mediana de 23,55 ms en CPU con 4 hilos sobre 200 ejemplos, sin dependencia de PyTorch. Su relevancia actual radica en que permite optimizar costes y latencia en sistemas RAG conversacionales en producción, filtrando consultas que no requieren recuperación y dirigiendo cada petición al motor de búsqueda adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 512 tokens (ventana de entrada) |
| Tipos de cuantizacion | W8A32 (ONNX) |
| Idiomas soportados | polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (144,3 MB) |
| Modelo base | jhu-clsp/mmBERT-small |
| Tarea | Clasificación de texto multi-cabecera |
| Tamaño del repo | 0,2 GB |
| Dependencias de inferencia | onnxruntime, tokenizers, numpy, huggingface_hub (sin PyTorch) |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT orientado a multilingüismo, y se adapta mediante cabeceras de clasificación para resolver tres tareas simultáneas en una sola pasada: clasificación de ruta de recuperación en 4 clases (`NO_RETRIEVAL`, `EXACT_LOOKUP`, `SEMANTIC_RAG`, `NEEDS_CLARIFICATION`), clasificación binaria de reescritura (`needs_rewrite`) y clasificación de complejidad (`SINGLE_STEP` frente a `MULTI_STEP`, con valor `None` fuera de las rutas de recuperación). La entrada combina la consulta actual con hasta 6 mensajes previos (3 turnos) de historial.

El entrenamiento se realizó sobre un conjunto denominado `train_v4` con 40 733 ejemplos, con un conjunto de calibración (`dev_calib_v3`) y varios tests congelados. La model card menciona un test generado por un modelo independiente (`Muse-Glimmer-30B`) en dos dominios no vistos. Una innovación destacable es el "invariante de contrato" de la capa 1, que garantiza que `needs_rewrite == False` siempre que el historial esté vacío (incluido historial con cadenas vacías o solo espacios) y para las rutas `NO_RETRIEVAL` y `NEEDS_CLARIFICATION`. El modelo se distribuye cuantizado a W8A32 en ONNX para ejecución en CPU sin PyTorch.

## Capacidades
- Clasificación de ruta de recuperación en 4 clases: sin recuperación, búsqueda exacta, RAG semántico y necesidad de aclaración.
- Detección de necesidad de reescritura de consulta, con especial atención al pro-drop polaco (sujeto omitido sin pronombre).
- Distinción entre pronombres aparentes (por ejemplo, "to") y cambios reales de tema.
- Clasificación de complejidad: consulta de un solo paso frente a consulta multi-paso (comparación o agregación).
- Procesamiento conjunto de consulta e historial de conversación (hasta 6 mensajes / 3 turnos).
- Inferencia en CPU sin PyTorch ni GPU, mediante ONNX Runtime.
- Garantía de invariante: no reescribe con historial vacío ni en rutas de no recuperación o aclaración.
- Soporte exclusivo del idioma polaco.

## Casos de uso
- Enrutamiento previo en pipelines RAG conversacionales: el router decide si la consulta va a búsqueda léxica (BM25/SQL), búsqueda vectorial/híbrida o si no requiere recuperación, reduciendo llamadas innecesarias al motor de búsqueda.
- Optimización de costes de reescritura con LLM: en lugar de reescribir cada turno, solo se invoca el rewriter cuando `needs_rewrite == True` y la ruta es `EXACT_LOOKUP` o `SEMANTIC_RAG`, lo que ahorra tokens y latencia.
- Filtrado de comandos editoriales: instrucciones como "skróć powyższą odpowiedź do 2 punktów" se clasifican como `NO_RETRIEVAL` y se evita lanzar una búsqueda inútil.
- Detección de preguntas incompletas: consultas como "ile kosztuje?" sin contexto suficiente se envían a `NEEDS_CLARIFICATION`, permitiendo pedir aclaración al usuario antes de buscar.
- Búsqueda de identificadores exactos: números de artículo, facturas, NIP o códigos ICD/PKD se dirigen a `EXACT_LOOKUP` para consultas exactas o SQL, evitando que se diluyan en embeddings.
- Manejo de preguntas con sujeto omitido en atención al cliente: preguntas como "Działa w soboty?" tras un turno previo se marcan para reescritura y se enriquecen con el contexto antes de recuperar.
- Clasificación de complejidad para orquestación: preguntas de comparación o agregación se marcan como `MULTI_STEP`, lo que permite activar flujos de razonamiento multi-paso solo cuando es necesario.
- Despliegue en entornos con recursos limitados: al ejecutarse en CPU con ~24 ms de latencia, puede integrarse en servicios sin GPU o en el borde.

## Benchmarks y rendimiento
Resultados reportados en la model card sobre el test congelado `test_muse_unseen` (n = 1 996, dos dominios no vistos) y otros conjuntos:

| Metrica | Resultado | Baseline comparado |
|---|---|---|
| `retrieval_route` macro-F1 (`test_muse_unseen`) | 0,9761 | TF-IDF + LogReg: 0,7988 (+17,7 pp) |
| `retrieval_route` accuracy (`test_muse_unseen`) | 98,15% | no disponible |
| `needs_rewrite` F1 | 0,9189 | Heurística de pronombres: 0,3430 |
| `needs_rewrite` recall / FPR | 88,4% / 1,40% | no disponible |
| Recall en subconjunto sin pronombres (proxy pro-drop) | 84,36% | Heurística de pronombres: 0,00% |
| `query_complexity` F1 | 0,8033 | no disponible |
| Violaciones del invariante de historial vacío | 0 | no disponible |
| Accuracy tras deduplicación (`n = 1 590`) | 97,80% | TF-IDF + LogReg: macro-F1 0,6330 (modelo: 0,8276) |
| Test `test_clarify_and_hard_edge` (n = 140) macro-F1 | 0,8354 | TF-IDF + LogReg: 0,4797 |
| `NEEDS_CLARIFICATION` precision / recall / F1 (80 ejemplos) | 0,9219 / 0,7375 / 0,8194 | no disponible |
| Pares mínimos únicos (281) | 81,14% | no disponible |
| Enrutamiento a retrieval en PolQA | 90,83% | no disponible |
| Enrutamiento a retrieval en Legal Questions | 86,50% | no disponible |
| Enrutamiento a retrieval en Allegro FAQ | 62,67% | no disponible |

La model card advierte de que el test `test_muse_unseen` presentaba solapamiento en la clase `NEEDS_CLARIFICATION` (229 de 250 filas repetían pares de `train_v4`), por lo que se aportan métricas adicionales tras deduplicación y un nuevo test independiente.

## Requisitos de hardware
- VRAM: no requiere GPU; inferencia en CPU.
- GPU recomendadas: no aplica (modelo ONNX de 144,3 MB orientado a CPU).
- Cabe en cualquier CPU consumer; latencia mediana de 23,55 ms con 4 hilos sobre 200 ejemplos.
- Opciones de despliegue: ONNX Runtime con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`; sin dependencia de PyTorch.
- Throughput y latencia: mediana de ~23,55 ms por petición en CPU con 4 hilos (ventana de hasta 512 tokens).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pl-rag-query-router | no disponible (base mmBERT-small) | 512 tokens | Router RAG multi-cabecera en polaco | Apache 2.0 | Hugging Face (ONNX) |
| TF-IDF + LogReg (baseline) | no aplica | no aplica | Clasificación de ruta RAG | no disponible | Entrenado sobre `train_v4` |
| Heurística de pronombres (baseline) | no aplica | no aplica | Detección de reescritura | no disponible | Regla manual |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias
- Modelo especializado exclusivamente en polaco; no soporta otros idiomas.
- Ventana de contexto limitada a 512 tokens y a un máximo de 6 mensajes / 3 turnos de historial.
- La clase `NEEDS_CLARIFICATION` mostró solapamiento con el conjunto de entrenamiento en el test `test_muse_unseen`; las métricas de esa clase deben interpretarse con cautela y apoyarse en el test independiente `test_clarify_and_hard_edge`.
- El recall de `NEEDS_CLARIFICATION` es moderado (0,7375), lo que puede provocar que algunas preguntas incompletas no se detecten.
- El enrutamiento a retrieval en Allegro FAQ es notablemente inferior (62,67%) que en otros conjuntos (90,83% en PolQA), lo que sugiere variabilidad según el dominio.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sus decisiones condicionan el comportamiento del pipeline RAG posterior.
- Licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales ni sesgos conocidos en la información disponible.
- El modelo depende de la calidad del historial de conversación; historiales vacíos o mal formados activan el invariante que fuerza `needs_rewrite == False`.

## Enlaces
- Hugging Face: https://huggingface.co/medalion-tech/pl-rag-query-router
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Imagen de ejemplo (dark): https://huggingface.co/medalion-tech/pl-rag-query-router/resolve/main/assets/example_dark.png
- Imagen de ejemplo (light): https://huggingface.co/medalion-tech/pl-rag-query-router/resolve/main/assets/example_light.png
