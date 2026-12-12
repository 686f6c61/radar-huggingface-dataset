# Enkindleimpor/waste-mobilenetv3-large-fourclass-prototype

## Resumen

El modelo `waste-mobilenetv3-large-fourclass-prototype` es un clasificador de imágenes experimental desarrollado por el usuario Enkindleimpor, diseñado para distinguir entre cuatro categorías de residuos: `dry` (seco), `ewaste` (residuo electrónico), `wet` (húmedo) y `otherwaste` (otros residuos). Se trata de un fine-tuning de la arquitectura MobileNetV3-Large, inicializado a partir del modelo base `manojgup/waste-mobilenetv3-large-b9281378fe-291126` con permiso del autor original, en el que únicamente se ha reentrenado una nueva cabeza clasificadora de cuatro salidas.

El modelo tiene 4.231.556 parámetros totales y está empaquetado en formato safetensors bajo la librería transformers con la etiqueta `timm_wrapper`. Su relevancia es limitada: se trata de un prototipo explícitamente marcado como "NOT ROBOT-READY" por el propio autor, entrenado con solo 61 imágenes aprobadas y con un conjunto de validación agrupado de 9 imágenes. No debe considerarse un sistema listo para producción ni para clasificación automática de residuos.

La ficha describe un artefacto de investigación de alcance muy restringido. Cualquier evaluación de su utilidad debe partir de la premisa de que todas las predicciones requieren revisión manual y de que el modelo no ha sido validado en condiciones de cámara de robot ni en detección de objetos desconocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (CNN, wrapper de timm) con cabeza clasificadora de 4 salidas |
| Parametros totales | 4.231.556 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imágenes) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | image-classification |
| Modelo base | manojgup/waste-mobilenetv3-large-b9281378fe-291126 (commit 98ef9579396f0154fca673619ef79d82916b1ab2) |
| Clases de salida | dry, ewaste, wet, otherwaste |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV3-Large, una red neuronal convolucional diseñada para inferencia eficiente en dispositivos con recursos limitados, envuelta mediante el wrapper de timm para su uso con transformers. El modelo parte de los pesos del modelo base `manojgup/waste-mobilenetv3-large-b9281378fe-291126` y solo se ha reentrenado una nueva cabeza clasificadora de cuatro salidas; el resto de la red conserva los pesos originales.

El entrenamiento se realizó con un conjunto extremadamente reducido: 61 imágenes aprobadas, distribuidas en 24 de `dry`, 12 de `ewaste`, 17 de `wet` y 8 de `otherwaste`. Los ejemplos de `otherwaste` incluyen cristal roto, pañales, envoltorios sucios, envases de medicamentos y mascarillas sucias; los objetos no identificados se excluyeron en lugar de etiquetarse erróneamente como `otherwaste`. No se documenta el uso de RLHF, DPO ni técnicas de aumento de datos. El autor indica que el conjunto de validación agrupado (grouped holdout) dio 7 aciertos de 9, con solo 2 imágenes de prueba de `otherwaste`, y remite a `training_report.json` para métricas por clase, baseline y límites de agrupación.

## Capacidades

- Clasificación de imágenes en cuatro categorías de residuos: `dry`, `ewaste`, `wet` y `otherwaste`.
- Salida de etiqueta predicha (`label`) junto con puntuaciones softmax, que el autor advierte que no están calibradas.
- Campo `needs_review` fijado siempre a verdadero y `automatic_sorting_enabled` fijado a falso, como salvaguarda de diseño.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras modalidades.
- Requiere el script `waste_inference.py` y el preprocesado incluidos en el repositorio; no debe usarse un pipeline de transformers sin personalizar.

## Casos de uso

- Prototipo de investigación sobre clasificación de residuos: sirve como punto de partida para experimentar con la arquitectura MobileNetV3-Large en tareas de clasificación de cuatro clases, siempre con revisión manual de cada predicción.
- Docencia y demostración de fine-tuning: permite ilustrar el flujo de reentrenamiento de una cabeza clasificadora sobre un modelo base preentrenado con un conjunto de datos mínimo.
- Evaluación de pipelines de preprocesado: el script `waste_inference.py` y su preprocesado asociado pueden usarse para comparar variantes de preprocesado de imagen en un contexto controlado.
- Generación de etiquetas asistidas con revisión humana: en un flujo donde un operario confirma o corrige cada salida, el modelo puede priorizar imágenes candidatas para revisión, nunca para clasificación automática.
- Estudio de calibración de confianza: dado que el autor señala que las puntuaciones softmax no están calibradas, el modelo puede emplearse para analizar la relación entre confianza y acierto en conjuntos pequeños.
- Base para ampliación del dataset: los errores observados en el holdout agrupado pueden guiar la recolección de más imágenes de `otherwaste` y de condiciones de cámara reales antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado es el del holdout agrupado: 7 aciertos de 9 imágenes, con solo 2 imágenes de prueba de la clase `otherwaste`. El autor remite a `training_report.json` para métricas por clase, baseline y límites de agrupación, pero dichos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 4,23 millones de parámetros en precisión completa (fp32) el peso ronda los 17 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB de VRAM libre, incluidas GTX 1050, RTX 3050, RTX 4090 y similares; también es viable en CPU.
- Opciones de despliegue: transformers con el script `waste_inference.py` incluido; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de clasificación de residuos, y el autor no ofrece comparaciones con alternativas. El único punto de referencia es el modelo base `manojgup/waste-mobilenetv3-large-b9281378fe-291126`, del que este modelo hereda la mayor parte de los pesos y al que solo añade una cabeza de cuatro clases.

## Limitaciones y advertencias

- El autor marca explícitamente el modelo como "NOT ROBOT-READY": todas las predicciones requieren revisión manual.
- Entrenado con solo 61 imágenes aprobadas y validado con 9, con solo 2 ejemplos de `otherwaste`; no hay evidencia de detección fiable de objetos desconocidos.
- No validado en condiciones de cámara de robot; el rendimiento en captura real puede diferir sustancialmente del holdout.
- Las puntuaciones softmax no están calibradas y no se han validado umbrales de rechazo por confianza.
- `needs_review` es siempre verdadero y `automatic_sorting_enabled` siempre falso; el modelo no está pensado para clasificación automática.
- Debe usarse el script `waste_inference.py` y su preprocesado; un pipeline de transformers sin personalizar puede dar resultados incorrectos.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Riesgo de sesgo y alucinación no cuantificado; el conjunto de entrenamiento es demasiado pequeño para estimar sesgos por clase o por condiciones de iluminación.
- Las baterías y las lámparas CFL permanecen en la clase `ewaste` según la política del reto, pero siguen requiriendo manipulación especial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enkindleimpor/waste-mobilenetv3-large-fourclass-prototype
- Modelo base: https://huggingface.co/manojgup/waste-mobilenetv3-large-b9281378fe-291126
- Commit del modelo base referenciado: 98ef9579396f0154fca673619ef79d82916b1ab2
