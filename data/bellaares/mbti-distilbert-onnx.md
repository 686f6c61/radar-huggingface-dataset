# bellaares/mbti-distilbert-onnx

## Resumen

MBTI DistilBERT (ONNX) es un modelo de clasificación de texto derivado de `distilbert-base-uncased`, ajustado por el usuario bellaares para predecir las cuatro dimensiones del indicador de tipos psicológicos MBTI (I/E, N/S, T/F, J/P). El modelo se distribuye en formato ONNX y está empaquetado para su uso con Transformers.js, lo que permite ejecutarlo directamente en el navegador o en Node.js sin backend de Python. Forma parte de un proyecto de curso (etiqueta `course-project`) asociado al sitio "Between the Lines".

La arquitectura subyacente es DistilBERT, una versión destilada de BERT-base con aproximadamente 66 millones de parámetros y una ventana de contexto de 512 tokens. El modelo produce cuatro salidas independientes con activación sigmoide (multi-label), una por cada letra del tipo MBTI, en lugar de una única clasificación entre 16 clases. Se entrenó con el conocido dataset de MBTI de Kaggle, en el que los nombres de los tipos fueron enmascarados durante el entrenamiento para evitar filtraciones.

La relevancia de este modelo es limitada y muy específica: sirve como ejemplo didáctico de fine-tuning ligero, exportación a ONNX y despliegue en el cliente, no como herramienta de evaluación psicológica. El propio autor advierte en la model card que el MBTI es científicamente controvertido y que el modelo no debe usarse con fines de evaluación psicológica real. Con 25 descargas y sin likes, es un artefacto de nicho dentro del ecosistema Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, 6 capas, destilado de BERT-base) |
| Parametros totales | no disponible (DistilBERT-base: ~66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredado de distilbert-base-uncased) |
| Tipos de cuantizacion | ONNX (exportacion del modelo base; no se detallan variantes int8/fp16) |
| Idiomas soportados | no disponible (modelo base entrenado principalmente en ingles) |
| Licencia | no disponible |
| Formato de pesos | ONNX (repo de 0,1 GB), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `distilbert-base-uncased`, un transformer encoder de 6 capas y ~66 millones de parámetros obtenido por destilación de BERT-base. La cabeza de clasificación se sustituye por cuatro salidas independientes con activación sigmoide, una por eje MBTI: `I` (introversion frente a extraversion), `N` (intuicion frente a sensing), `T` (thinking frente a feeling) y `J` (judging frente a percepcion). Cada salida representa la probabilidad de la letra correspondiente, y la decisión final se toma aplicando umbrales por eje definidos en `config.json`: `{'I': 0.5, 'N': 0.46, 'T': 0.5, 'J': 0.56}`.

El entrenamiento se realizó sobre el dataset de MBTI de Kaggle, con los nombres de los tipos enmascarados para evitar que el modelo aprendiera a copiar etiquetas literales. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco probables en un modelo de clasificación de este tamaño). La exportación a ONNX y el empaquetado para Transformers.js son la innovación técnica destacable desde el punto de vista de despliegue, no desde el punto de vista del modelado.

## Capacidades

- Clasificación multi-label de texto en cuatro ejes MBTI (I/E, N/S, T/F, J/P) con probabilidades por eje.
- Predicción de tipo MBTI completo (16 combinaciones) mediante umbrales por eje configurables.
- Inferencia en el navegador o en Node.js gracias al formato ONNX y a Transformers.js.
- Ejecución ligera en CPU sin necesidad de GPU, adecuada para demos web interactivas.
- Capacidades multilingües: no documentadas; el modelo base está entrenado principalmente en inglés y el dataset de Kaggle es en inglés.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Demo educativa de clasificación de personalidad en el navegador: el modelo puede cargarse con Transformers.js y ejecutar inferencia directamente en el cliente, sin backend, para mostrar cómo funciona un pipeline de clasificación ONNX en una web estática.
- Proyecto de curso o portafolio: sirve como ejemplo completo de fine-tuning de DistilBERT, exportación a ONNX y publicación en Hugging Face, útil para quienes aprenden el ciclo de vida de un modelo.
- Análisis exploratorio de textos en inglés: dado un corpus de textos autobiográficos o de redes sociales en inglés, el modelo puede generar puntuaciones por eje MBTI como señal aproximada para estudios exploratorios, siempre con validación humana.
- Prototipado rápido de interfaces de clasificación: al ser un modelo de 0,1 GB y ejecutable en CPU, permite iterar sobre UX de clasificación sin infraestructura de GPU.
- Filtrado o etiquetado preliminar en pipelines de investigación sobre personalidad y lenguaje: puede usarse como primer paso para seleccionar subconjuntos de datos que luego se anoten manualmente.
- Pruebas de integración de Transformers.js en aplicaciones web: sirve para validar el flujo de carga de modelos ONNX, gestión de tokens y post-procesado de logits en un entorno JavaScript.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son:

| Metrica | Valor |
|---|---|
| F1 macro medio (test, nivel de usuario, umbral ajustado) | 0,704 |
| Precision de tipo completo (16 tipos) | 39,9 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. No se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el repo completo ocupa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1050, RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y en dispositivos móviles vía ONNX Runtime / Transformers.js.
- Opciones de despliegue: Transformers.js (navegador y Node.js), ONNX Runtime, y potencialmente llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no son adecuados para este tipo de modelo de clasificación.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño (~66 M de parámetros) se espera latencia de milisegundos en CPU moderna para secuencias cortas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bellaares/mbti-distilbert-onnx | ~66 M (DistilBERT) | 512 | Clasificacion MBTI multi-label | no disponible | Hugging Face (25 descargas) |
| distilbert-base-uncased | ~66 M | 512 | Modelo base (MLM) | Apache 2.0 (modelo base) | Hugging Face (muy popular) |
| bert-base-uncased | ~110 M | 512 | Modelo base (MLM) | Apache 2.0 | Hugging Face (muy popular) |
| Modelos de clasificacion de personalidad MBTI en HF | variable | variable | Clasificacion MBTI | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas específicas de clasificación MBTI en la información proporcionada. La comparación con los modelos base es estructural, no de rendimiento en la tarea.

## Limitaciones y advertencias

- El propio autor advierte que el MBTI es científicamente controvertido y que el modelo no debe usarse para evaluación psicológica.
- La precisión de tipo completo es del 39,9 %, muy lejos de un uso fiable; el F1 macro de 0,704 en el mejor de los casos indica un rendimiento moderado por eje.
- Riesgo de alucinación y de sobreinterpretación: al ser un clasificador, no "alucina" texto, pero puede producir puntuaciones con apariencia de certeza sobre textos ambiguos o fuera de dominio.
- El modelo base está entrenado principalmente en inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Dataset de Kaggle con posibles sesgos demográficos y de estilo de escritura; los resultados pueden no generalizar a otros dominios.
- Ventana de contexto de 512 tokens: textos más largos se truncan, lo que puede degradar la clasificación.
- Proyecto de curso con 25 descargas y sin mantenimiento documentado; no hay garantías de soporte ni de actualizaciones.
- No apto para decisiones sobre personas (selección de personal, diagnósticos, perfilado) bajo ninguna circunstancia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bellaares/mbti-distilbert-onnx
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset MBTI de Kaggle: no disponible en la información proporcionada (referenciado en la model card sin enlace directo)
- Sitio "Between the Lines": no disponible en la información proporcionada (mencionado en la model card sin URL)
