# bamnlp/emotionhub-xlmr-base-full-gersti-not-specified

## Resumen

GerSti (not-specified) es un clasificador de emociones multietiqueta en alemán desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se construye mediante fine-tuning del modelo base FacebookAI/xlm-roberta-base sobre el corpus GerSti, un conjunto de titulares de noticias en alemán anotados con estímulos emocionales (Doan Dang, Oberländer y Klinger, 2021). El modelo resuelve la tarea de asignar una o varias emociones a un texto corto, devolviendo una probabilidad independiente por etiqueta tras aplicar una sigmoide sobre los logits.

La relevancia del modelo radica en su enfoque multietiqueta con umbrales calibrados por clase, lo que permite detectar emociones coexistentes (por ejemplo, miedo y sorpresa) en lugar de forzar una única categoría. El conjunto de etiquetas combina las emociones compartidas del proyecto (anger, disgust, fear, joy, sadness, surprise, shame_guilt, none) con etiquetas propias del corpus GerSti (hope, other), lo que lo hace útil para análisis de discurso emocional en titulares periodísticos.

Con 278 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia eficiente en CPU o GPU modesta. Su licencia CC BY 4.0 facilita el uso comercial con atribución, aunque su alcance lingüístico se limita al alemán y su validación macro-F1 de 0,377 indica un rendimiento moderado que conviene contextualizar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.051.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; admite cuantización estándar de transformers/ONNX) |
| Idiomas soportados | de (alemán) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float16) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 12 capas y 278 millones de parámetros preentrenado de forma multilingüe sobre datos de CommonCrawl. Sobre esa base se añade una cabeza de clasificación lineal con una salida por etiqueta y se aplica una función sigmoide para obtener probabilidades independientes, configurando el problema como clasificación multietiqueta en lugar de softmax multiclase.

El fine-tuning se realizó sobre el corpus GerSti (Doan Dang, Oberländer y Klinger, 2021), centrado en la detección de estímulos emocionales en titulares de noticias alemanas, con semilla 13. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, algo esperable en un modelo de clasificación. La innovación destacable es el uso de umbrales por etiqueta ajustados (anger 0,60; disgust 0,50; fear 0,60; joy 0,35; sadness 0,45; surprise 0,40; shame_guilt 0,50; none 0,25; hope 0,50; other 0,10), almacenados en `card.json`, que permiten calibrar la sensibilidad de cada emoción de forma independiente.

## Capacidades

- Clasificación multietiqueta de emociones en textos en alemán: devuelve una probabilidad por cada una de las 10 etiquetas (anger, disgust, fear, joy, sadness, surprise, shame_guilt, none, hope, other).
- Detección de emociones coexistentes gracias al esquema sigmoide con umbrales independientes.
- Fallback al argmax cuando ninguna etiqueta supera su umbral, garantizando al menos una predicción.
- Procesamiento de textos cortos y medianos (titulares, frases, párrafos breves) con truncamiento a 256 tokens en el ejemplo oficial.
- Integración con la librería transformers y con text-embeddings-inference (tag `endpoints_compatible`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador puro.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el fine-tuning y la validación se restringen al alemán.

## Casos de uso

- Análisis de titulares periodísticos: el modelo fue entrenado específicamente sobre titulares de noticias alemanas, por lo que puede etiquetar automáticamente la carga emocional de cabeceras en medios y detectar patrones de sesgo editorial a lo largo del tiempo.
- Monitorización de reputación de marca: procesar menciones y reseñas en alemán para clasificar emociones predominantes (ira, alegría, miedo) y priorizar alertas cuando la probabilidad de anger o disgust supera sus umbrales.
- Moderación de comunidades: filtrar comentarios con alta probabilidad de shame_guilt u otras emociones negativas para revisión humana, aprovechando la salida multietiqueta para no perder matices.
- Investigación en psicología y lingüística computacional: anotar corpus de texto alemán con emociones múltiples para estudios de discurso, usando los umbrales calibrados como parámetro configurable del análisis.
- Análisis de opiniones de clientes: clasificar feedback en alemán por emoción para enrutar tickets hacia equipos especializados (por ejemplo, quejas con fear o anger a atención prioritaria).
- Enriquecimiento de pipelines de datos: generar características emocionales para modelos downstream de recomendación de contenidos o segmentación de audiencias en medios germanoparlantes.
- Detección de esperanza (hope) en discurso público: al incluir una etiqueta específica poco común en otros modelos, resulta útil para análisis de campañas, discursos políticos o comunicación institucional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,377 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El único dato de rendimiento reportado es el macro-F1 de validación de 0,377, que debe interpretarse con cautela dado el desequilibrio típico de las tareas multietiqueta con etiquetas poco frecuentes (hope, other).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamaño del repo), alrededor de 1,1 GB en float32. Con cuantización a int8 se puede reducir por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, T4 o superiores son suficientes. Para lotes grandes, A100 o H100 aportan throughput adicional pero no son necesarias.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4090) e incluso en CPU para inferencia por lotes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (soporte nativo por el tag `endpoints_compatible`), ONNX Runtime, y exportación a llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no están orientados a clasificación, aunque TGI podría adaptarse.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU moderna y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-gersti-not-specified | 278 M | 512 | de | Clasificación multietiqueta de emociones | CC BY 4.0 |
| FacebookAI/xlm-roberta-base | 278 M | 512 | multilingüe | Modelo base (no clasificador) | MIT |
| Modelos de la familia emotionanalysis.de (BamNLP) | no disponible | no disponible | de | Clasificación de emociones | no disponible |

No se dispone de información sobre benchmarks comparativos con otros clasificadores de emociones en alemán en la documentación proporcionada. La comparación con el modelo base es directa en arquitectura y tamaño, pero no en tarea. Para alternativas específicas de clasificación emocional en alemán (por ejemplo, variantes de GermEval o modelos de la propia familia emotionanalysis.de) no hay datos de rendimiento disponibles en esta ficha.

## Limitaciones y advertencias

- Rendimiento moderado: un macro-F1 de validación de 0,377 indica que la clasificación precisa, especialmente en etiquetas minoritarias como hope u other, es limitada. No debe usarse como única fuente de decisión en aplicaciones sensibles.
- Sesgo de dominio: entrenado sobre titulares de noticias alemanas (GerSti), por lo que su rendimiento puede degradarse en otros géneros textuales (conversación, literatura, redes sociales).
- Cobertura lingüística restringida al alemán: aunque el modelo base es multilingüe, el fine-tuning no garantiza un comportamiento fiable en otros idiomas.
- Riesgo de falsos positivos y negativos por el esquema de umbrales: los umbrales están calibrados para el corpus de validación y pueden no transferirse a otros dominios sin recalibración.
- Etiquetas solapadas conceptualmente (shame_guilt, other, none) pueden generar ambigüedad en la anotación y en las predicciones.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los papers de los corpus de entrenamiento (Doan Dang, Oberländer y Klinger, 2021).
- El modelo no genera texto ni razona: cualquier uso que requiera explicaciones o justificaciones de la emoción detectada necesita capas adicionales.
- Fecha de creación del repositorio (2026-11-24) y bajo número de descargas (2) sugieren poca validación comunitaria; conviene evaluar en el dominio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-gersti-not-specified
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus de entrenamiento: Doan Dang, Oberländer y Klinger (2021), "Emotion Stimulus Detection in German News Headlines", KONVENS.
