# Beagledata/Elips-Emo

## Resumen

Elips-Emo es un modelo de reconocimiento de expresiones faciales desarrollado por Beagledata mediante el ajuste fino del modelo vision-language Qwen3-VL-8B. Resuelve una tarea de clasificación de etiqueta única en ocho clases de emoción: Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness y Surprise. El modelo recibe una imagen facial como entrada visual y devuelve una de las ocho etiquetas.

El interés del modelo radica en su enfoque: en lugar de entrenar una red convolucional específica para reconocimiento de emociones, aprovecha las capacidades visuales de un modelo vision-language de 8.000 millones de parámetros y lo especializa mediante ajuste fino supervisado. Según los resultados publicados por el autor, Elips-Emo alcanza un Macro F1 de 0,6227 y un Macro Recall de 0,6349 sobre un conjunto de test de 800 imágenes, superando a modelos generalistas de mayor tamaño como GPT6.2, DeepSeek-V4.1-Flash y Qwen4 35B A3B en F1 y Recall macro.

La información pública disponible es limitada: no se especifican hiperparámetros de entrenamiento, composición del dataset, licencia ni idiomas soportados. El repositorio de Hugging Face figura con 0,0 GB, lo que sugiere que los pesos podrían no estar publicados en el momento de la consulta. Aun así, los resultados reportados lo sitúan como una alternativa competitiva y ligera frente a modelos generalistas en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (fine-tune de Qwen3-VL-8B) |
| Parametros totales | 8.000 millones (heredados de Qwen3-VL-8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |
| Tarea | Clasificacion de expresiones faciales, 8 clases |
| Clases | Anger, Contempt, Disgust, Fear, Happiness, Neutral, Sadness, Surprise |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

Elips-Emo parte de Qwen3-VL-8B, un modelo vision-language de tipo transformer con aproximadamente 8.000 millones de parámetros que combina un codificador visual con un decodificador de lenguaje. El ajuste fino se realiza sobre la tarea de clasificación de expresiones faciales en ocho clases, tomando la imagen facial como entrada visual y emitiendo una etiqueta de emoción como salida.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican hiperparámetros concretos (learning rate, batch size, número de épocas) ni la estrategia de congelación de capas. El autor indica únicamente que el flujo de trabajo consistió en preparar imágenes faciales etiquetadas, ajustar Qwen3-VL-8B, predecir etiquetas sobre el conjunto de test y calcular métricas de clasificación. El conjunto de evaluación contiene 100 imágenes por clase, 800 en total.

## Capacidades

- Clasificación de expresiones faciales en ocho categorías de emoción (etiqueta única).
- Procesamiento de imágenes faciales como entrada visual mediante el codificador del modelo base.
- Salida de una única etiqueta de emoción por imagen.
- Capacidades heredadas del modelo base Qwen3-VL-8B (generación de texto, razonamiento visual), aunque el ajuste fino está orientado a la clasificación.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso específico para esta variante.
- No se documentan capacidades multilingües, de audio ni modo thinking en la información disponible.

## Casos de uso

- Análisis de experiencia de cliente en retail: procesar imágenes de cámaras en tienda para estimar la distribución de emociones de los visitantes y correlacionarla con recorridos o productos, aprovechando la clasificación en ocho clases.
- Investigación en psicología y ciencias del comportamiento: etiquetar automáticamente conjuntos de imágenes faciales en estudios experimentales, con métricas macro reportadas que permiten estimar la fiabilidad del etiquetado.
- Moderación de contenido en plataformas: detectar expresiones asociadas a emociones negativas (Anger, Disgust, Fear) en imágenes subidas por usuarios para priorizar revisiones humanas.
- Automatización de encuestas de satisfacción con componente visual: complementar cuestionarios tradicionales analizando expresiones faciales capturadas en vídeo o foto durante la interacción con un producto o servicio.
- Evaluación de accesibilidad e interacción humano-máquina: medir la reacción emocional de usuarios ante interfaces o prototipos, usando la clasificación por imagen para agregar resultados por sesión.
- Investigación en visión por computador: servir como línea base especializada para comparar arquitecturas vision-language frente a CNN clásicas en reconocimiento de expresiones faciales, dado que el autor publica métricas por clase.
- Análisis de contenido audiovisual: extraer fotogramas de vídeo y clasificar la emoción dominante del hablante para resúmenes o indexación semántica.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre un conjunto de test de 800 imágenes (100 por clase). Se comparan cinco modelos.

| Metrica (Macro avg.) | GPT6.2 | DeepSeek-V4.1-Flash | Qwen4 35B A3B | Qwen3-VL-8B | Elips-Emo |
|---|---:|---:|---:|---:|---:|
| Precision | 0,6619 | 0,5520 | 0,5093 | 0,4424 | 0,6643 |
| Recall | 0,6406 | 0,5401 | 0,4901 | 0,4407 | 0,6349 |
| F1 | 0,6244 | 0,5164 | 0,4513 | 0,3762 | 0,6227 |

F1 por clase (Elips-Emo frente a los demás):

| Emocion | GPT6.2 | DeepSeek-V4.1-Flash | Qwen4 35B A3B | Qwen3-VL-8B | Elips-Emo |
|---|---:|---:|---:|---:|---:|
| Anger | 0,5641 | 0,3757 | 0,2892 | 0,1905 | 0,5405 |
| Contempt | 0,5266 | 0,3544 | 0,2692 | 0,1612 | 0,5225 |
| Disgust | 0,4503 | 0,2989 | 0,2410 | 0,1399 | 0,4421 |
| Fear | 0,4762 | 0,3731 | 0,2000 | 0,1043 | 0,5563 |
| Happiness | 1,0000 | 0,9901 | 0,9259 | 0,6883 | 0,9899 |
| Neutral | 0,6203 | 0,5595 | 0,4785 | 0,4010 | 0,6375 |
| Sadness | 0,5063 | 0,4959 | 0,4700 | 0,5915 | 0,6403 |
| Surprise | 0,8519 | 0,6834 | 0,7363 | 0,7330 | 0,6524 |

Observaciones: Elips-Emo lidera en Precision macro (0,6643) y en F1 de Fear (0,5563) y Sadness (0,6403), y queda muy cerca de GPT6.2 en F1 macro (0,6227 frente a 0,6244). Sin embargo, cae por debajo en Surprise (0,6524 frente a 0,8519 de GPT6.2) y en Recall de Anger (0,4000 frente a 0,5500). El ajuste fino mejora notablemente al modelo base Qwen3-VL-8B en todas las métricas macro.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base tiene 8.000 millones de parámetros. En FP16 se requieren aproximadamente 16 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, unos 8-9 GB; en 4 bits, unos 5-6 GB. Estas cifras son estimaciones a partir del tamaño del modelo base, no datos publicados para Elips-Emo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP16 con lotes grandes; L40S o RTX 6000 Ada para despliegues de producción con cuantización.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP16 con margen ajustado, y en RTX 3090/4080 con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp/Ollama (si se publican pesos en GGUF), o inferencia directa con Transformers. No se documenta compatibilidad específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Elips-Emo | 8B (base Qwen3-VL-8B) | no disponible | 0,6227 | no disponible | Repositorio HF (0,0 GB) |
| Qwen3-VL-8B (base) | 8B | no disponible | 0,3762 | no disponible | Disponible |
| GPT6.2 | no disponible | no disponible | 0,6244 | propietaria | API |
| DeepSeek-V4.1-Flash | no disponible | no disponible | 0,5164 | no disponible | API |
| Qwen4 35B A3B | 35B totales (MoE) | no disponible | 0,4513 | no disponible | Disponible |

Elips-Emo ofrece el mejor equilibrio entre tamaño (8B) y rendimiento en esta tarea concreta: iguala a GPT6.2 en F1 macro con un modelo mucho más pequeño y desplegable en hardware de consumo, y supera claramente a su modelo base.

## Limitaciones y advertencias

- El repositorio figura con 0,0 GB y 0 descargas; los pesos podrían no estar publicados o accesibles, lo que impediría su uso real.
- No se especifica licencia, por lo que no se puede garantizar el uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue en producción.
- El conjunto de evaluación es pequeño (800 imágenes, 100 por clase) y no se documenta su procedencia, diversidad demográfica ni condiciones de captura; el rendimiento puede no generalizar a otros dominios.
- El modelo clasifica emociones a partir de expresiones faciales, una tarea con sesgos culturales, de género y de edad conocidos en la literatura; no se documenta ningún análisis de sesgo.
- Riesgo de alucinación y de etiquetado erróneo en expresiones ambiguas o mixtas, dado que la tarea es de etiqueta única.
- No se documentan idiomas soportados ni comportamiento multilingüe.
- No se detallan hiperparámetros de entrenamiento ni composición del dataset, lo que dificulta la reproducibilidad.
- El uso de reconocimiento de emociones faciales está sujeto a regulación (RGPD, AI Act) en la Unión Europea; requiere base legal y evaluación de impacto.
- No se documentan limitaciones de contexto ni de resolución de imagen.

## Enlaces

- Hugging Face: https://huggingface.co/Beagledata/Elips-Emo
- Modelo base Qwen3-VL-8B: no disponible en la información proporcionada
- Paper o blog del autor: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
