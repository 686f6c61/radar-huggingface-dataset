# gustavolinoia/homer-bart-cnn-classifier

## Resumen

Homer-bart-cnn-classifier es un clasificador de imágenes binario desarrollado por Gustavo Lino, estudiante de Tecnología en IA en FIAP, como proyecto de la asignatura de Redes Neuronales y Deep Learning. El modelo distingue entre imágenes de los personajes Homer y Bart Simpson, y su interés principal no reside en la capacidad del clasificador en sí, sino en que documenta una comparación sistemática de tres aproximaciones de visión por computador sobre un dataset muy reducido.

El repositorio contiene tres variantes: una CNN simple de dos capas convolucionales, una CNN mejorada con data augmentation, dropout y una tercera convolución, y una tercera aproximación basada en transfer learning con MobileNetV2 congelado. La mejor accuracy en test reportada es del 89,04 %, alcanzada tanto por el modelo B como por el modelo C, mientras que el modelo A se queda en 87,67 %.

Se trata de un modelo experimental de ámbito académico, con un dataset de solo 196 imágenes de entrenamiento y 73 de test, entrenado en Google Colab con GPU T4. No es un modelo de propósito general ni está pensado para producción: su valor es didáctico y reproducible, y ejemplifica los problemas típicos de overfitting y evaluación estadística en datasets pequeños. La licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN (2-3 capas Conv2D + Dense) y transfer learning con MobileNetV2 congelado |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | portugués (documentación); el modelo no procesa texto |
| Licencia | MIT |
| Formato de pesos | no disponible (entrenado con TensorFlow/Keras; no se especifica artefacto publicado) |

## Arquitectura y entrenamiento

El proyecto compara tres arquitecturas convolucionales sobre el mismo pipeline de preprocesamiento: redimensionado a 224x224, normalización de píxeles dividiendo por 255 y batches de 32 imágenes. El modelo A es una CNN simple con dos capas Conv2D y capas densas. El modelo B añade data augmentation, dropout de 0,5 y una tercera capa convolucional de 64 filtros. El modelo C emplea transfer learning con MobileNetV2 congelado durante 10 épocas, aprovechando características preentrenadas en ImageNet.

El dataset se organiza en `training_set` y `test_set`, con subcarpetas `bart` y `homer`: 118 imágenes de Bart y 78 de Homer para entrenamiento, y 42 de Bart y 31 de Homer para test. No se especifica el número de tokens ni composición de dataset adicional, al tratarse de un problema de clasificación de imágenes. No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un clasificador visual. El autor documenta explícitamente que el modelo A alcanzó el 100 % de accuracy en entrenamiento pero no en test, señal de overfitting, y que el data augmentation y el dropout del modelo B mejoraron la generalización.

## Capacidades

- Clasificación binaria de imágenes: distingue entre Homer y Bart Simpson.
- Entrada de imagen de 224x224 píxeles con normalización por 255.
- Entrenamiento con data augmentation y dropout en la variante B.
- Extracción de características mediante MobileNetV2 congelado en la variante C.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Docencia en visión por computador: el repositorio sirve como ejemplo reproducible de comparación entre CNN simple, CNN regularizada y transfer learning, con resultados y análisis de overfitting documentados.
- Prototipado de clasificadores de imágenes con datasets pequeños: muestra cómo abordar un problema de clasificación binaria con menos de 200 imágenes de entrenamiento y qué técnicas de regularización aplicar.
- Base para experimentos de transfer learning: la variante C con MobileNetV2 congelado puede servir de punto de partida para adaptar el pipeline a otras categorías visuales.
- Referencia de evaluación estadística: el autor advierte que con solo 73 imágenes de test las diferencias de 1-2 puntos porcentuales no son concluyentes, lo que lo convierte en un caso útil para enseñar buenas prácticas de evaluación.
- Pruebas de robustez ante dominio desplazado: el autor documenta que el modelo falla en imágenes descargadas de internet fuera del estilo del dataset, útil para ilustrar el problema de generalización.
- Ejercicio de despliegue en Colab: el notebook está pensado para ejecutarse en Google Colab con GPU T4, lo que facilita su uso en talleres y cursos sin infraestructura propia.

## Benchmarks y rendimiento

| Modelo | Descripción | Accuracy en test |
|---|---|---|
| A | CNN simple (2 Conv2D + Dense) | 87,67 % |
| B | CNN + data augmentation + dropout 0,5 + 3ª convolución (64 filtros) | 89,04 % |
| C | Transfer learning con MobileNetV2 congelado (10 épocas) | 89,04 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, algo esperable dado que se trata de un clasificador de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del modelo (MobileNetV2 congelado y CNNs pequeñas) es previsible que quepa en cualquier GPU consumer, pero no se aporta cifra concreta.
- GPU recomendadas: el autor entrenó en Google Colab con GPU T4.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM, aunque no se especifica.
- Opciones de despliegue: TensorFlow/Keras; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un clasificador de imágenes).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de clasificación de imágenes ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- Dataset muy reducido: 196 imágenes de entrenamiento y 73 de test, lo que hace que las diferencias de 1-2 puntos porcentuales no sean estadísticamente concluyentes, tal como advierte el propio autor.
- Overfitting documentado: el modelo A alcanza el 100 % de accuracy en entrenamiento pero rinde peor en test.
- Mala generalización fuera del dominio: el autor indica que los modelos fallan en imágenes descargadas de internet que no siguen el estilo del dataset.
- El dataset no está incluido en el repositorio, por lo que la reproducibilidad depende de que el usuario aporte sus propias imágenes con la estructura de carpetas esperada.
- No es un modelo de propósito general: solo clasifica dos personajes concretos y no procesa texto, audio ni otras modalidades.
- Licencia MIT: permite uso comercial y modificación, pero al ser un proyecto académico no hay garantías de mantenimiento ni soporte.
- No se especifican sesgos conocidos más allá de los derivados del dataset y del dominio visual limitado.

## Enlaces

- Hugging Face: https://huggingface.co/gustavolinoia/homer-bart-cnn-classifier
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
