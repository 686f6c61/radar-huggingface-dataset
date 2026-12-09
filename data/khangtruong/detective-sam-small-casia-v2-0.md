# KhangTruong/Detective-SAM-small-Casia-v2.0

## Resumen

Detective-SAM-small-Casia-v2.0 es un modelo de segmentación de imágenes orientado a la detección y localización de imágenes sintéticas generadas por difusión. Lo publica el usuario KhangTruong en Hugging Face bajo licencia Apache 2.0 y se distribuye como checkpoints de PyTorch para la librería `sid-unet`, una implementación propia del autor (SID-UNet) en lugar de un transformer generativo convencional. El modelo no genera texto: su salida es una máscara de segmentación que marca las regiones de una imagen que el modelo considera artificiales.

El repositorio se organiza con un sistema de versionado propio (`v1` como versión activa) y herramientas CLI asociadas (`sid-pull`, `sid-train`, `sid-push`) para descargar, reanudar el entrenamiento y publicar nuevos checkpoints. El mejor resultado de validación registrado es 0,2734 en la época 8, sobre un total de 8 épocas de entrenamiento, un valor bajo que sugiere que el modelo está en una fase temprana de desarrollo y no debe considerarse listo para producción.

La relevancia actual del proyecto reside en el problema que aborda: la detección forense de imágenes generadas por modelos de difusión, un área con creciente demanda para verificación de contenido, moderación de plataformas y análisis de autenticidad documental. No obstante, la información publicada es muy limitada: no se detallan la arquitectura interna, el volumen ni la composición del dataset de entrenamiento, los idiomas, ni benchmarks frente a alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SID-UNet (U-Net para segmentación, implementación `sid-unet`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` en precisión original) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`: `checkpoint_best.pt`, `checkpoint_latest.pt`, `checkpoint_periodic.pt`) |
| Tarea | Segmentación de imágenes (`image-segmentation`) |
| Dominio | Detección de imágenes sintéticas / generadas por difusión |
| Tamaño del repositorio | 1,4 GB |
| Versión activa | `v1` (mejor score de validación 0,2734 en época 8) |
| Épocas de entrenamiento | 8 |

## Arquitectura y entrenamiento

La arquitectura declarada es SID-UNet, una variante de U-Net para segmentación de imágenes empaquetada en la librería `sid-unet` del propio autor. Se trata, por tanto, de una red convolucional encoder-decoder con conexiones skip, especializada en producir mapas de segmentación píxel a píxel, y no de un transformer generativo. No se especifica el número de parámetros, la profundidad del encoder, el backbone utilizado ni la resolución de entrada.

En cuanto al entrenamiento, la model card solo indica que se completaron 8 épocas y que el mejor checkpoint se obtuvo en la época 8 con una métrica de validación de 0,2734. No se documentan el número de imágenes de entrenamiento, la procedencia o composición del dataset (aunque el nombre "Casia" sugiere vínculo con el conjunto CASIA), si se aplicó aumento de datos, ni si hubo ajuste fino desde otro checkpoint. Tampoco se describe ninguna innovación técnica específica más allá del uso de SID-UNet para la tarea de detección de imágenes sintéticas.

## Capacidades

- Segmentación de imágenes: genera máscaras que delimitan regiones sospechosas de ser sintéticas o generadas por difusión.
- Detección de imágenes artificiales: clasificación a nivel de píxel orientada a distinguir contenido real de contenido generado.
- Salida densa por píxel: adecuada para localizar zonas manipuladas, no solo para clasificar la imagen completa.
- Integración con el ecosistema `sid-unet`: descarga, reanudación de entrenamiento y publicación de checkpoints mediante CLI.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje).
- No dispone de modo thinking, visión multimodal general, audio ni otras capacidades especiales.

## Casos de uso

- Verificación de autenticidad de imágenes en plataformas de contenido: el modelo puede producir una máscara que señale las regiones de una imagen candidatas a haber sido generadas por difusión, como paso previo a una revisión humana.
- Moderación de contenido sintético: integrado en un pipeline de subida de imágenes, permitiría marcar automáticamente archivos sospechosos para su revisión, aunque el bajo score de validación exige tratar la salida como indicio y no como veredicto.
- Análisis forense de documentos e imágenes periodísticas: útil para localizar visualmente qué partes de una imagen han podido ser sintetizadas, apoyando al analista con un mapa de calor de segmentación.
- Investigación académica sobre detección de deepfakes y difusión: sirve como checkpoint de partida para fine-tuning con `sid-train` sobre datasets propios, dado que el repositorio incluye configuración y scripts de reanudación.
- Construcción de datasets etiquetados: las máscaras generadas pueden usarse para preetiquetar imágenes y acelerar la anotación manual en proyectos de detección de contenido sintético.
- Prototipado de sistemas de cadena de custodia digital: combinado con metadatos y otras señales, el modelo aporta una capa de evidencia visual sobre la posible manipulación de una imagen.
- Desarrollo de herramientas de verificación para redes sociales o marketplaces: para señalar imágenes de producto o perfiles potencialmente generados por IA.

## Benchmarks y rendimiento

La model card solo publica la métrica de validación del mejor checkpoint. No se detallan los benchmarks empleados ni comparaciones con otros modelos.

| Metrica | Valor | Epoca |
|---|---|---|
| Mejor score de validación | 0,2734 | 8 |
| Epocas totales de entrenamiento | 8 | - |

No se han publicado resultados de benchmarks estándar (mIoU, F1, AUC, precisión/recall) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al ser un U-Net de segmentación y no un LLM, los requisitos dependen de la resolución de entrada y del tamaño real del modelo, que no se especifica. El repositorio ocupa 1,4 GB, lo que da una cota superior aproximada del tamaño de los checkpoints.
- GPU recomendadas: no disponibles. Para un U-Net de segmentación de tamaño moderado, una GPU consumer tipo RTX 3060/4070 o superior sería suficiente en la mayoría de escenarios, pero no hay confirmación del autor.
- Compatibilidad con GPU consumer: probable por la naturaleza del modelo (U-Net), aunque no confirmada.
- Opciones de despliegue: el ecosistema propio `sid-unet` (CLI `sid-pull`, `sid-train`, `sid-push`) y PyTorch estándar. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones suficientes para establecer una comparativa rigurosa con alternativas de detección de imágenes sintéticas (por ejemplo, clasificadores tipo CNNDetection, UniversalFakeDetect o enfoques basados en DIRE). La información publicada no permite comparar parámetros, contexto ni rendimiento.

| Modelo | Tarea | Parametros | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| Detective-SAM-small-Casia-v2.0 | Segmentación de imágenes sintéticas | no disponible | Apache 2.0 | Score validación 0,2734 |
| Alternativas de detección de difusión | Detección/clasificación | no disponible | variable | no disponible en esta ficha |

## Limitaciones y advertencias

- El mejor score de validación (0,2734) es bajo y el entrenamiento solo cubrió 8 épocas, lo que sugiere un modelo en fase temprana y no validado para producción.
- No se documenta el dataset de entrenamiento ni su composición, por lo que se desconoce el sesgo hacia generadores concretos (Stable Diffusion, Midjourney, DALL·E, etc.) y su capacidad de generalización.
- Riesgo elevado de falsos positivos y negativos en imágenes reales con características atípicas; la salida debe tratarse como indicio, nunca como prueba definitiva.
- No hay información sobre sesgos demográficos, culturales o de contenido del dataset.
- No se detallan limitaciones de resolución, formato de imagen ni preprocesado requerido.
- Licencia Apache 2.0 permite uso comercial, pero al no haber validación pública de rendimiento, su uso en producción con fines de moderación o forense conlleva riesgo reputacional y legal.
- El sistema de versionado (`v1`) y las herramientas CLI propias implican dependencia del ecosistema `sid-unet`, lo que puede dificultar la integración en stacks estándar.
- No hay garantías de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KhangTruong/Detective-SAM-small-Casia-v2.0
- Repositorio del autor en Hugging Face: https://huggingface.co/KhangTruong
- Documentación de la librería `sid-unet`: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demo o Space asociado: no disponible en la información proporcionada
