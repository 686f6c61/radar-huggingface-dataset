# ExclusiveMoviesOfficial/MR-EX-ASI-Convolutional-Classifier-arz

## Resumen

MR-EX-ASI-Convolutional-Classifier-arz es una red neuronal convolucional de 435 parámetros entrenada desde cero sobre imágenes sintéticas de 8x8 píxeles en escala de grises. Lo publica el usuario ExclusiveMoviesOfficial bajo el paraguas de "MR EX ASI", un conjunto de experimentos numerados que exploran implementaciones propias de componentes de aprendizaje automático en NumPy puro, sin frameworks de deep learning.

El interés del modelo no reside en su capacidad de visión, sino en su valor como demostración pedagógica y de verificación numérica: las pasadas forward y backward de convolución y max-pooling son adyuntos exactos implementados a mano (float64, im2col/col2im, enrutamiento arg-max) y comprobados frente a diferencias finitas centrales. Sobre esa base se añade una cabeza densa, máscaras ReLU y un optimizador Adam escritos por el autor para completar el entrenamiento extremo a extremo.

La tarea es deliberadamente trivial: clasificación de barras sintéticas horizontales, verticales y diagonales con ruido gaussiano 0.35. El propio autor advierte que la precisión del 99,5% en el conjunto de validación indica que el pipeline funciona, no que la red sea buena en visión. No es un modelo utilizable en producción ni comparable con modelos de clasificación de imágenes reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN secuencial: conv(1->4, 3x3, pad 1) -> ReLU -> maxpool 2 -> conv(4->8, 3x3, pad 1) -> ReLU -> maxpool 2 -> dense(32->3) |
| Parametros totales | 435 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 8x8x1) |
| Tipos de cuantizacion | no disponible (pesos en float64 NumPy) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Exclusive Movies Ltd. (license_name: exclusive-movies-ltd, license: other) |
| Formato de pesos | Archivo NumPy `.npz` sin objetos serializados con pickle (`W1`, `b1`, `W2`, `b2`, `W3`, `b3` y cadena `config`); 5.690 bytes |

## Arquitectura y entrenamiento

La red es una CNN pequeña con dos bloques convolucionales seguidos de una cabeza densa. El primer bloque aplica una convolución de 1 a 4 canales con kernel 3x3 y padding 1, seguida de ReLU y max-pooling 2x2; el segundo aplica una convolución de 4 a 8 canales con la misma configuración, ReLU y otro max-pooling 2x2. La salida aplanada de 32 elementos alimenta una capa densa de 32 a 3 clases. Los parámetros se reparten en `W1` (4,1,3,3), `b1` (4), `W2` (8,4,3,3), `b2` (8), `W3` (32,3) y `b3` (3), sumando 435 en total.

Las operaciones de convolución y pooling provienen del módulo `neural_networks/convolutional/finite_convolution_methods.py` (blob `6b33996e`), que implementa `conv2d_forward`, `conv2d_backward`, `max_pool2d_forward` y `max_pool2d_backward` como adyuntos exactos de correlación cruzada y pooling, verificados contra diferencias finitas centrales. El módulo original no incluye entrenador; el autor añadió la cabeza densa, las máscaras ReLU y el optimizador Adam.

El entrenamiento se realizó durante 2.000 pasos de Adam con batch 32, tasa de aprendizaje 0,01 y semilla 0, en 31,3 segundos sobre CPU usando únicamente NumPy. El conjunto de datos son 600 imágenes de entrenamiento y 200 de validación de 8x8 en un canal, generadas de forma determinista (hash SHA-256 `a2f45e4c7efbcaf71bdd317946a25cd766b33b0ef9f67bf00aaabe115b4236bf`), con barras horizontales, verticales y diagonales en posiciones aleatorias y ruido gaussiano de desviación 0,35.

## Capacidades

- Clasificación de imágenes sintéticas de 8x8 píxeles en escala de grises en tres clases (barra horizontal, vertical o diagonal).
- Inferencia en NumPy puro, sin dependencias de frameworks de deep learning.
- Gradientes analíticos exactos de convolución y max-pooling, verificados frente a diferencias finitas centrales, reutilizables como referencia numérica.
- Entrenamiento extremo a extremo reproducible con Adam sobre la implementación propia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento, visión general, audio ni otras modalidades más allá de la clasificación de imágenes 8x8.

## Casos de uso

- Verificación numérica de gradientes: usar las funciones `conv2d_backward` y `max_pool2d_backward` como oráculo de referencia en float64 para comprobar la corrección de implementaciones propias de convolución y pooling en frameworks o kernels personalizados.
- Material docente de retropropagación: ilustrar en un curso o taller cómo se derivan los adyuntos de correlación cruzada y max-pooling, y cómo se encadena un entrenamiento completo con Adam sin frameworks.
- Prueba de integración de un pipeline NumPy: validar que un flujo de carga de datos determinista, cálculo de gradientes, actualización de parámetros y evaluación en validación funciona de extremo a extremo en menos de un minuto de CPU.
- Referencia de tamaño mínimo: usar el checkpoint de 5.690 bytes como caso base para comparar costes de memoria, latencia y precisión frente a modelos mayores en experimentos controlados.
- Reproducción de experimentos de semilla única: servir como ejemplo de protocolo de reproducibilidad (hash de datos, hash del checkpoint, una sola semilla) para auditorías de resultados.
- Prototipado de tareas de clasificación de formas sintéticas: validar rápidamente un generador de datos de barras con ruido antes de escalar a un conjunto real.

## Benchmarks y rendimiento

| Metrica | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Entropia cruzada media en validacion | 1,3945901076650329 | 0,022778463055757578 |
| Precision en validacion | 32% | 99,5% |

Entropía cruzada de entrenamiento: de 1,259 a 6e-05 a lo largo de 2.000 pasos de Adam (batch 32, lr 0,01, semilla 0, 31,3 s en CPU). El conjunto de validación son 200 imágenes que nunca entran en el cálculo de gradientes. El autor indica explícitamente que estos números no son comparables con otras filas del mismo repositorio de experimentos, que miden bits por byte, error cuadrático medio, entropía cruzada de tokens enmascarados u otras métricas según la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el checkpoint ocupa 5.690 bytes en `.npz` y los tensores son float64 de dimensiones máximas (8,4,3,3), por lo que cabe en cualquier CPU moderna.
- GPU recomendadas: no se requiere GPU; el entrenamiento completo se ejecutó en 31,3 segundos sobre CPU con NumPy.
- Cabe en cualquier GPU de consumo y en cualquier GPU de centro de datos, aunque no aporta ventaja alguna sobre CPU.
- Opciones de despliegue: carga directa con `numpy.load` sobre el archivo `.npz`; no hay soporte para vLLM, llama.cpp, Ollama, TGI ni servidores de inferencia de modelos de lenguaje.
- Latencia y throughput: no disponibles como métricas publicadas; por el tamaño (435 parámetros) la inferencia es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MR-EX-ASI-Convolutional-Classifier-arz | 435 | Imagen 8x8x1 | 99,5% en validación sintética (200 imágenes) | Exclusive Movies Ltd. | Hugging Face, 0 descargas, 0 likes |
| LeNet-5 clasico | ~60.000 | Imagen 28x28 o 32x32 | Depende del dataset (MNIST ~99%) | Historica, sin restricciones claras | Implementaciones multiples |
| CNN de juguete tipo tutorial (PyTorch/TF) | ~1.000-10.000 | Imagen 28x28 | Variable segun dataset | Segun framework | Repositorios de tutoriales |

No se han publicado resultados de benchmarks comparativos en la informacion disponible. El autor señala que este modelo no es comparable con otras filas de su propio repositorio de experimentos, ya que cada una mide una tarea y una métrica distintas.

## Limitaciones y advertencias

- No es un resultado de visión: el autor advierte que las imágenes son formas separables sintéticas de 8x8 con 435 parámetros y que la precisión del 99,5% representa un techo alcanzado, no un margen de rendimiento.
- El módulo original no incluye entrenador; la cabeza densa, las máscaras ReLU y el optimizador Adam son aportaciones del autor, por lo que la reproducibilidad depende de ese código no publicado en la model card.
- Un solo experimento: semilla 0, un único generador sintético y una única partición de datos. No hay validación cruzada ni múltiples semillas.
- No se ejecutó ninguna prueba de aceptación para esta fila del repositorio de experimentos.
- La licencia "Exclusive Movies Ltd." es una licencia personalizada (`license: other`) cuyo texto completo no está incluido en la información proporcionada; debe consultarse en el enlace de licencia antes de cualquier uso, especialmente comercial.
- El formato de pesos es un archivo `.npz` sin pickle, seguro de cargar, pero sin soporte en herramientas estándar de despliegue de modelos.
- No apto para producción ni para tareas de clasificación de imágenes reales: la entrada está fijada a 8x8 en un canal y las clases son formas sintéticas.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto); el riesgo relevante es interpretar la precisión como una medida de calidad de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/MR-EX-ASI-Convolutional-Classifier-arz
- Perfil del autor y enlace de licencia: https://huggingface.co/ExclusiveMoviesOfficial
