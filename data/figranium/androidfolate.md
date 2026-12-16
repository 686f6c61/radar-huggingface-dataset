# figranium/androidfolate

## Resumen

AndroidFolate es un modelo discriminativo de reordenación de elementos de interfaz de usuario (UI grounding) diseñado para automatización autónoma en Android. Lo desarrolla el autor independiente figranium y se obtiene mediante ajuste fino de `google/electra-large-discriminator` (335 millones de parámetros) como cross-encoder de clasificación de secuencias con una sola etiqueta. El modelo no genera texto: recibe una consulta en lenguaje natural y un nodo interactivo serializado de un árbol de accesibilidad de Android, y devuelve una probabilidad calibrada de relevancia entre 0.0 y 1.0.

Su relevancia radica en el despliegue en dispositivo: se exporta a LiteRT en INT8 estático (~335 MB) para ejecutarse en delegados NPU de Google Tensor, Qualcomm Hexagon, Samsung Exynos y MediaTek APU, con soporte de emuladores Android en escritorio mediante aceleradores nativos del host (ANE, GPU o XNNPACK). Cubre cuatro pilas de UI: Android nativo/Jetpack Compose, React Native, Flutter y WebViews embebidas.

El proyecto está anunciado como lanzamiento futuro (enero de 2027) y, en el momento de redactar esta ficha, no hay pesos ni resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ElectraForSequenceClassification (transformer encoder, 24 capas, 1024 de dimensión oculta, 16 cabezas de atención, num_labels=1) |
| Parametros totales | 335 millones (backbone `google/electra-large-discriminator`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (longitudes WordPiece estáticas por buckets para compilación NPU determinista; valor numérico no especificado) |
| Tipos de cuantizacion | INT8 estático (cabeza de clasificación en mayor precisión); checkpoint float32 en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT/TFLite (`model_quantized.tflite`, planificado) y safetensors float32 (`androidfolate-large`, checkpoint) |

## Arquitectura y entrenamiento

El modelo parte de `google/electra-large-discriminator` y se ajusta como cross-encoder discriminativo: cada paso de interacción en Android se convierte en pares binarios `(query, nodo serializado)` que se clasifican con una única logit de secuencia, convertida a probabilidad mediante sigmoide. La serialización unifica nodos de accesibilidad de las cuatro pilas soportadas en un esquema común con framework de origen, clase/rol abreviado del widget, identificador de recurso o testID, etiqueta de accesibilidad, texto visible y flags de estado interactivo (`clickable`, `focusable`, `scrollable`, `checked`, `selected`), podando contenedores de layout no interactivos sin etiqueta.

El conjunto de entrenamiento abarca árboles de accesibilidad de Android nativo/Compose, React Native, Flutter Semantics y WebViews embebidas en aplicaciones reales. La generación de negativos usa muestreo duro desde el mismo estado de pantalla, incluidos hermanos en listas `RecyclerView`/`LazyColumn`, y la validación se estratifica por framework. La conversión se realiza con `litert-torch` y la cuantización INT8 con `ai-edge-quantizer`, manteniendo la cabeza de clasificación en mayor precisión para conservar la calibración de las logits. No se documentan datos sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO.

## Capacidades

- Clasificación zero-shot de relevancia entre una consulta de acción en lenguaje natural y nodos candidatos de UI.
- Grounding de acciones de un solo paso: `click`, `type`, `scroll` y `long_click`.
- Salida calibrada (0.0 a 1.0) con referencia de nodo garantizada en la jerarquía de accesibilidad de origen, ordenada por relevancia descendente.
- Soporte multi-framework: Android nativo/Jetpack Compose, React Native, Flutter Semantics y WebViews embebidas.
- Ejecución en dispositivo vía LiteRT con delegados NPU (Tensor, Hexagon, Exynos, APU) y en emuladores de escritorio vía ANE, GPU o XNNPACK.
- Inferencia sin PyTorch ni `transformers` en tiempo de ejecución.
- Capacidad de reordenación (ranking) de candidatos, no de generación de texto libre.

## Casos de uso

- Automatización de pruebas de UI en Android: el modelo selecciona el nodo objetivo a partir de una instrucción en lenguaje natural, lo que permite escribir pruebas en formato de intención ("pulsa el botón de buscar vuelos") y ejecutarlas sobre árboles de accesibilidad reales.
- Agentes móviles autónomos de un solo paso: integrado en un bucle de planificación, el ranker resuelve qué elemento pulsar en cada paso con probabilidad calibrada, reduciendo la necesidad de un LLM en el dispositivo.
- Asistentes de accesibilidad: para usuarios con discapacidad visual, el modelo puede mapear instrucciones habladas a controles concretos de la pantalla y priorizar el elemento correcto entre candidatos ambiguos.
- Grounding en aplicaciones multiplataforma: al unificar React Native, Flutter y WebViews en un mismo esquema de serialización, un único modelo sirve para apps construidas con distintas pilas sin modelos específicos por framework.
- Automatización de flujos en listas largas: el muestreo de negativos duros con hermanos de `RecyclerView`/`LazyColumn` lo hace adecuado para seleccionar el ítem correcto en listas con elementos visualmente similares.
- Ejecución en emuladores de escritorio para CI: el enrutado a aceleradores del host (ANE, GPU, XNNPACK) permite correr sesiones de Android emulado en pipelines de integración sin hardware móvil.
- Clasificación zero-shot de candidatos en pantallas nuevas: al ser un cross-encoder discriminativo, puede puntuar nodos de pantallas no vistas sin reentrenamiento, siempre que la serialización siga el esquema documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que los pesos y los resultados se publicarán con el lanzamiento de enero de 2027, y describe un plan de evaluación estratificado por framework con Top-1, Top-3, Top-5, MRR y latencia NPU p50/p95 en los cuatro stacks soportados, sin cifras todavía.

## Requisitos de hardware

- RAM física mínima en dispositivo: 6 GB; recomendado 8 GB o más.
- Tamaño en disco del artefacto cuantizado: ~335 MB (INT8 LiteRT); el checkpoint float32 ocupa ~1.34 GB.
- Aceleradores objetivo en móvil: NPU Google Tensor, Qualcomm Hexagon, Samsung Exynos y MediaTek APU mediante delegados LiteRT.
- Ejecución en escritorio para emuladores Android: Apple Neural Engine (ANE), GPU o CPU con XNNPACK.
- GPU de servidor o consumer: no disponible; el modelo está orientado a NPU móvil y aceleradores de host, no a despliegue en A100/H100/RTX.
- Opciones de despliegue: LiteRT (runtime principal). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (pendientes de publicación en el plan de evaluación).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de ranking de UI en dispositivo ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El lanzamiento está anunciado para enero de 2027; en el momento de la ficha no hay pesos publicados ni resultados verificables.
- Solo admite inglés; las consultas y etiquetas de accesibilidad en otros idiomas no están cubiertas.
- Es un ranker discriminativo de un solo paso: no planifica secuencias de acciones ni genera texto, por lo que requiere un componente externo de planificación.
- La serialización de nodos debe seguir el esquema documentado; desviaciones en el formato de entrada pueden degradar la calibración.
- La cuantización INT8 puede introducir pérdida de precisión en la puntuación, mitigada parcialmente al mantener la cabeza en mayor precisión, pero sin métricas publicadas que lo confirmen.
- Requiere 6 GB de RAM física mínima en dispositivo, lo que excluye muchos terminales de gama baja.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de redistribución si se empaqueta en una aplicación.
- Riesgo de alucinación bajo por diseño (clasificación sobre nodos existentes), pero la selección puede ser incorrecta en pantallas con candidatos muy similares o etiquetas de accesibilidad pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/figranium/androidfolate
- Modelo base: https://huggingface.co/google/electra-large-discriminator
- Variante web (Folate): https://huggingface.co/figranium/folate
- Repositorio en GitHub: https://github.com/figranium/androidfolate
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
