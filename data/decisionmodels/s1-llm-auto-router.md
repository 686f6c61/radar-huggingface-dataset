# decisionmodels/s1-llm-auto-router

## Resumen
s1-llm-auto-router es un modelo de decisión de tipo clasificador, desarrollado por decisionmodels, que se utiliza para enrutar peticiones hacia distintos modelos de lenguaje antes de ejecutarlos. Se basa en jhu-clsp/mmBERT-small, podado a 11 capas y destilado a partir de un profesor mmBERT-base afinado, con siete cabezas de clasificación que responden simultáneamente a las preguntas clave de un enrutador automático: categoría, dificultad, riesgo, necesidad de herramientas, visión, contexto largo y seguimiento.

El modelo está orientado a la inferencia en CPU con ONNX Runtime, sin dependencias de PyTorch ni de transformers, y con un formato optimizado (embeddings int8) que reduce el consumo de recursos. Su relevancia actual radica en que permite tomar decisiones de enrutamiento en milisegundos con un coste computacional mínimo, lo que resulta útil en arquitecturas multi-modelo donde se quiere evitar invocar modelos grandes para peticiones sencillas.

La ficha se basa en la información disponible en la model card y en los metadatos de Hugging Face; los datos no especificados se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small podado a 11 capas, destilado de mmBERT-base) con siete cabezas de clasificación |
| Parametros totales | No disponible (el modelo base es mmBERT-small; el tamaño del repo es de 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en total (turno del usuario más resumen opcional de conversación; se usan los primeros 600 caracteres del resumen) |
| Tipos de cuantizacion | Embeddings int8 en el archivo ONNX `model.gq.onnx` (183 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | Multilingüe (el conjunto de evaluación cubre 22 idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.gq.onnx`) con tokenizador rápido (`tokenizer/tokenizer.json`) y metadatos en `meta.json` |

## Arquitectura y entrenamiento
El modelo parte de `jhu-clsp/mmBERT-small`, un encoder multilingüe de la familia mmBERT, y se poda a 11 capas. Se destila a partir de un profesor `mmBERT-base` afinado, y se le añaden siete cabezas de clasificación que producen las respuestas a las siete preguntas del enrutador. Las temperaturas de calibración por cabeza se almacenan en `meta.json`, lo que permite ajustar las probabilidades de salida de cada tarea de forma independiente.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se indica que el modelo se sirve como modelo de decisión compatible con Jev en la API de Decision Models, y que los pesos se publican bajo licencia MIT. La innovación principal es la combinación de un encoder pequeño y multilingüe con cabezas de clasificación calibradas para responder a siete preguntas en una sola pasada de CPU, con latencias del orden de decenas de milisegundos.

## Capacidades
- Clasificación de peticiones en nueve categorías: coding, agentic, math, knowledge, long_context, tool_use, design, summarisation y general.
- Estimación de dificultad en cinco niveles: trivial, easy, moderate, hard y frontier.
- Estimación de riesgo (stakes) en cuatro niveles: negligible, low, medium y high.
- Predicción binaria (probabilidad sí/no) de cuatro flags: `needs_tools`, `needs_vision`, `needs_long_context` y `follow_up`.
- Procesamiento multilingüe: el conjunto de evaluación cubre 22 idiomas.
- Inferencia en CPU con ONNX Runtime, sin necesidad de PyTorch ni de transformers.
- Integración con el enrutador automático de código abierto `auto-model-router` para seleccionar un modelo a partir de las etiquetas predichas.
- Soporte de API alojada (modelo `s1-llm-auto-router` en `https://api.decisionmodels.io/v1/systemone`) y ejecución local mediante `example.py`.

## Casos de uso
- Enrutamiento automático de peticiones en una plataforma multi-modelo: el modelo clasifica cada petición entrante (categoría, dificultad, riesgo y flags) y la política de enrutamiento elige el LLM más adecuado, evitando invocar modelos grandes para consultas triviales o de bajo riesgo.
- Reducción de costes en atención al cliente: al detectar peticiones de baja dificultad o bajo riesgo, se pueden dirigir a modelos pequeños o a respuestas predefinidas, reservando los modelos frontier para casos complejos.
- Detección previa de necesidades de herramientas o visión: el flag `needs_tools` o `needs_vision` permite decidir si la petición debe ir a un modelo con function calling o a un modelo multimodal, antes de ejecutar la inferencia principal.
- Gestión de conversaciones multi-turno: el flag `follow_up` y el resumen opcional de conversación permiten identificar si la petición depende del contexto previo y enrutarla a un modelo con ventana de contexto adecuada.
- Clasificación de solicitudes para pipelines de datos: las etiquetas de categoría y dificultad pueden alimentar sistemas de analítica, priorización o asignación de tareas a equipos humanos.
- Filtrado de peticiones que requieren contexto largo: el flag `needs_long_context` permite enviar solo esas peticiones a modelos con ventanas extensas, optimizando el uso de recursos.
- Evaluación y monitorización de tráfico: al ejecutarse en CPU con latencias de decenas de milisegundos, puede desplegarse como paso previo en pasarelas de API para registrar la distribución de tipos de petición sin añadir una carga significativa.

## Benchmarks y rendimiento

Conjunto de test retenido de n = 2.175 peticiones sintéticas en 22 idiomas, con etiquetas gold obtenidas por votación plural de hasta cinco LLM abiertos (media de 4,0 votos por fila). La "routing agreement" es la proporción de peticiones en las que la política de `auto-model-router` elige el mismo modelo con las etiquetas predichas que con las etiquetas gold (catálogo offline).

| Sistema | Categoría | Flags (media) | 7 exactas | Routing agreement | Latencia p50 |
|---|---|---|---|---|---|
| s1-llm-auto-router | 0,898 | 0,974 | 0,819 | 0,742 | 26 ms CPU (4 hilos, Xeon E5-2680 v4) |
| Jev 1.13 (alojado, TypeSafe) | 0,845 | 0,935 | 0,603 | 0,630 | 247 ms API |
| Winnow-12B (GPU pod propio) | 0,841 | 0,928 | 0,608 | 0,577 | 671 ms GPU |
| Weiche-395M fp16 | 0,784 | 0,903 | 0,553 | 0,622 | 499 ms CPU |

La model card menciona además una evaluación independiente de 100 peticiones etiquetadas a ciegas por Claude Opus (no usadas en entrenamiento), pero la tabla correspondiente aparece truncada en la información disponible, por lo que no se incluyen esos valores.

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en CPU; el archivo ONNX ocupa 183 MB y el repo completo 0,2 GB.
- GPU recomendadas: no se especifican; el modelo está diseñado para CPU.
- Cabe en cualquier CPU moderna: la model card reporta 14 ms p50 y 47 ms p99 en 4 núcleos fijados de un AMD EPYC 9555, y 26 ms p50 en 4 hilos de un Xeon E5-2680 v4.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), con tokenizador rápido de la librería `tokenizers`; también disponible como API alojada en `https://api.decisionmodels.io/v1/systemone` (unos 93 ms p50 de extremo a extremo, medido el 2 de octubre de 2026).
- Latencia y throughput: la latencia por decisión (las siete respuestas) es de aproximadamente 14 ms p50 / 47 ms p99 en el EPYC 9555 y 26 ms p50 en el Xeon E5-2680 v4; no se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Categoría | Routing agreement | Latencia p50 | Licencia / disponibilidad |
|---|---|---|---|---|---|
| s1-llm-auto-router | Clasificador ONNX (mmBERT-small podado) | 0,898 | 0,742 | 26 ms CPU | MIT, pesos en HF y API alojada |
| Jev 1.13 (TypeSafe) | Modelo de decisión alojado | 0,845 | 0,630 | 247 ms API | Solo API alojada |
| Winnow-12B | LLM de 12B en GPU | 0,841 | 0,577 | 671 ms GPU | No disponible |
| Weiche-395M fp16 | Modelo de 395M en CPU | 0,784 | 0,622 | 499 ms CPU | No disponible |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparados más allá de lo indicado en la tabla.

## Limitaciones y advertencias
- Las etiquetas gold del conjunto de evaluación provienen de la votación de hasta cinco LLM abiertos, por lo que reflejan el consenso de esos modelos y no una verdad absoluta; el autor de una petición nunca vota sobre ella.
- El modelo solo responde a las siete preguntas definidas y con los conjuntos de opciones exactos indicados; no es un modelo generativo general.
- La longitud de entrada está limitada a 512 tokens en total, y del resumen de conversación solo se usan los primeros 600 caracteres.
- No se detallan sesgos conocidos ni tasas de alucinación; al ser un clasificador, el riesgo principal es la clasificación errónea, no la generación de texto.
- La licencia MIT permite uso comercial, pero la API alojada tiene un precio de lanzamiento de 0,001 USD/EUR por millón de tokens de entrada (puede cambiar).
- No se especifican los datos de entrenamiento ni el proceso de destilación más allá de lo indicado, lo que limita la reproducibilidad completa.
- El rendimiento se ha medido en conjuntos sintéticos; el comportamiento en tráfico real puede diferir.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/decisionmodels/s1-llm-auto-router
- Documentación del modelo: https://decisionmodels.io/docs/s1-llm-auto-router
- Página de Decision Models: https://decisionmodels.io/
- Precios de la API: https://decisionmodels.io/pricing
- Repositorio del enrutador automático: https://github.com/fstandhartinger/auto-model-router
- Paper referenciado (arXiv:2509.06888): https://arxiv.org/abs/2509.06888
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
