# LamaDK/kokobot-ai-picture-check

## Resumen

Kokobot AI picture check es una conversión a ONNX con cuantización parcial a int8 del modelo Ateeqq/ai-vs-human-image-detector, publicado por el usuario LamaDK. Se trata de un clasificador de imágenes binario que distingue entre imágenes generadas por IA y fotografías humanas, empaquetado para inferencia ligera en servidores propios. El repositorio ocupa 0,2 GB y no incluye reentrenamiento: los pesos originales se convirtieron a formato ONNX y se cuantizaron parcialmente, manteniendo algunas capas en precisión completa.

El modelo resuelve una tarea acotada pero relevante en moderación de contenido y verificación de autenticidad: dado un tensor de píxeles de 224x224, devuelve dos logits correspondientes a las etiquetas `ai` y `hum`. Su uso previsto es la comprobación opcional de imágenes dentro de la plataforma Kokobot, ejecutada en servidor, y el propio autor advierte que el resultado es una pista, no una prueba.

La relevancia de esta ficha es limitada: no hay métricas publicadas, no hay información sobre el entrenamiento del modelo base y el repositorio no registra descargas ni interacciones. Es útil como ejemplo de despliegue ONNX int8 de un detector IA/humano, pero no como referencia de rendimiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes heredado del modelo base; presumiblemente ViT, sin confirmar) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | int8 parcial (algunas capas en precisión completa) sobre ONNX |
| Idiomas soportados | no disponible (no aplica a la tarea) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Ateeqq/ai-vs-human-image-detector. Por la tarea (clasificación de imágenes con entrada 224x224 y salida de dos logits) es compatible con un transformer de visión tipo ViT o un CNN, pero no hay confirmación en la información proporcionada. La conversión realizada por LamaDK consistió en exportar los pesos a ONNX y cuantizar parcialmente a int8, sin reentrenamiento ni ajuste fino posterior.

Tampoco se documentan los datos de entrenamiento del modelo original: número de imágenes, composición del dataset, posibles fases de RLHF o ajuste, ni el origen de las muestras etiquetadas como `ai` y `hum`. La única indicación técnica relevante es el preprocesado esperado: `pixel_values` en float32 con forma [N, 3, 224, 224] y escala -1..1, y una salida `logits` de forma [N, 2].

## Capacidades

- Clasificación binaria de imágenes en dos clases: `ai` (generada por IA) y `hum` (humana).
- Entrada fija de 224x224 píxeles en RGB, normalizada al rango -1..1.
- Inferencia por lotes (dimensión N en el tensor de entrada).
- Ejecución en ONNX Runtime, lo que permite despliegue en CPU sin dependencias de frameworks de deep learning completos.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo thinking ni de salidas explicativas: solo devuelve logits.

## Casos de uso

- Moderación de contenido en plataformas: filtrar imágenes sospechosas de ser generadas por IA antes de revisión humana, usando los logits como señal de priorización y no como decisión automática.
- Verificación de autenticidad en foros o redes: marcar publicaciones con una advertencia cuando la probabilidad de clase `ai` supera un umbral configurable.
- Detección de imágenes sintéticas en pipelines de datasets: descartar o etiquetar muestras generadas antes de entrenar otros modelos, con revisión manual de los casos límite.
- Integración en servidores propios con ONNX Runtime: el formato y la cuantización int8 parcial reducen el coste de cómputo en CPU, adecuado para servicios con tráfico moderado y sin GPU dedicada.
- Filtro previo en herramientas de periodismo o investigación: señalizar imágenes candidatas a verificación manual, teniendo en cuenta la advertencia del autor sobre arte, capturas de pantalla e imágenes comprimidas.
- Prototipado rápido de clasificadores IA/humano: servir como línea base ejecutable en entornos sin acceso a GPU ni a frameworks pesados, dado el tamaño reducido del repositorio (0,2 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión, recall, F1 ni comparaciones con el modelo base en formato original.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio completo ocupa 0,2 GB, por lo que la inferencia en GPU requeriría una fracción pequeña de memoria, presumiblemente por debajo de 1 GB.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT) podría ejecutarlo, pero no hay datos de rendimiento.
- GPU de consumo: es plausible que quepa en cualquier GPU de consumo moderna e incluso en CPU, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| LamaDK/kokobot-ai-picture-check | Clasificación IA/humano | no disponible | no aplica | Apache 2.0 | ONNX int8 parcial | Hugging Face, 0 descargas |
| Ateeqq/ai-vs-human-image-detector | Clasificación IA/humano | no disponible | no aplica | no disponible en esta ficha | no disponible | Hugging Face (modelo base) |
| Alternativas de detección IA/humano | Clasificación IA/humano | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar parámetros, rendimiento ni contexto con alternativas de la misma categoría.

## Limitaciones y advertencias

- El propio autor indica que el resultado es una pista, no una prueba: el modelo puede equivocarse.
- Los errores se concentran, según la model card, en arte, capturas de pantalla e imágenes comprimidas.
- No hay métricas publicadas que permitan estimar la tasa de falsos positivos y falsos negativos en producción.
- La cuantización int8 parcial puede degradar la precisión respecto al modelo base; no se documenta el impacto.
- No se especifican sesgos conocidos ni la composición del dataset de entrenamiento original.
- Licencia Apache 2.0, que permite uso comercial, pero el autor recuerda que la licencia original del modelo base se aplica a esta copia.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia de uso en producción ni de validación externa.
- No apto para decisiones automatizadas de alto impacto sin revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LamaDK/kokobot-ai-picture-check
- Modelo base: https://huggingface.co/Ateeqq/ai-vs-human-image-detector
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
