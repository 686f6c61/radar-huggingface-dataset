# lequangkydev/ai-calo-food-models

## Resumen

AI Calo Tracker food models es un repositorio de modelos de clasificación de imágenes de comida orientados a inferencia en dispositivo (on-device). Lo publica el usuario lequangkydev como artefacto de distribución de la aplicación AI Calo Tracker, que descarga estos ficheros para reconocer platos y estimar calorías. No se trata de un modelo entrenado desde cero por el autor, sino de un empaquetado de dos modelos de Google convertidos y adaptados: el clasificador AIY Food V1 (2.023 platos) y el codificador visual SigLIP 2 ViT-B/32.

El repositorio contiene tres ficheros: `food_general.tflite` (21 MB, clasificador de 2.023 clases), `food_clip.tflite` (96 MB, codificador de imagen SigLIP 2 convertido a LiteRT) y `food_clip_text.bin` (3 MB, embeddings de texto de las etiquetas de platos de la app). La combinación permite tanto clasificación cerrada como búsqueda por similitud imagen-texto mediante el espacio compartido de SigLIP 2.

Su relevancia es práctica: demuestra un patrón de despliegue móvil con verificación de integridad por SHA-256 y licencias permisivas (Apache 2.0) en ambos modelos de origen. El tamaño total del repo es de 0,1 GB y el pipeline declarado es image-classification.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos modelos: CNN clasificador (AIY Food V1) y transformer ViT (SigLIP 2 ViT-B/32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision; SigLIP 2 base patch32 con resolucion 256 px) |
| Tipos de cuantizacion | no disponible (ficheros ya convertidos a TFLite/LiteRT; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | no disponible (las etiquetas de texto de la app no se especifican) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite / LiteRT (`food_general.tflite`, `food_clip.tflite`) y binario de embeddings (`food_clip_text.bin`) |

## Arquitectura y entrenamiento

El repositorio agrupa dos componentes con arquitecturas distintas. `food_general.tflite` es el clasificador AIY Food V1 de Google, una red convolucional entrenada para clasificar 2.023 categorías de platos; se distribuye en formato TensorFlow Lite para ejecución en móvil. `food_clip.tflite` es el codificador de imagen de SigLIP 2 ViT-B/32 (variante base, patch 32, resolución 256) convertido a LiteRT; SigLIP 2 es una familia de modelos visión-lenguaje con entrenamiento SigLIP (pérdida sigmoide sobre pares imagen-texto) que produce embeddings alineados entre modalidades.

El tercer fichero, `food_clip_text.bin`, contiene los embeddings de texto precalculados de las etiquetas de platos de la aplicación, de modo que en el dispositivo solo se ejecuta el codificador de imagen y se compara contra esa matriz. No se aportan datos sobre el número de tokens, composición del dataset, ni si hubo RLHF o ajuste fino posterior; la model card solo indica los modelos de origen y sus licencias. La innovación destacable es de ingeniería de despliegue: conversión a LiteRT, embeddings de texto empaquetados y verificación de integridad por SHA-256 antes de usar cada fichero.

## Capacidades

- Clasificación cerrada de imágenes de comida en 2.023 categorías de platos mediante `food_general.tflite`.
- Clasificación abierta y búsqueda imagen-texto mediante similitud en el espacio de embeddings de SigLIP 2, comparando el embedding de la imagen con `food_clip_text.bin`.
- Reconocimiento de platos a partir de una sola imagen, sin necesidad de conexión (inferencia on-device).
- Extracción de embeddings de imagen reutilizables para tareas posteriores (búsqueda, agrupamiento, umbralado por similitud).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión general más allá de clasificación, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; dependen de las etiquetas de texto incluidas en la app, no documentadas.

## Casos de uso

- Registro dietético por foto: la app captura una imagen del plato, ejecuta `food_general.tflite` para obtener la categoría y estima calorías a partir de una tabla asociada; adecuado por su tamaño de 21 MB y latencia baja en móvil.
- Búsqueda de platos por similitud: se calcula el embedding de la imagen con `food_clip.tflite` y se compara con `food_clip_text.bin` para recuperar las etiquetas más cercanas; útil cuando el plato no está entre las 2.023 clases cerradas.
- Clasificación offline en entornos sin conectividad: al ejecutarse en dispositivo con TFLite/LiteRT, funciona en restaurantes, viajes o zonas rurales sin red.
- Etiquetado asistido de datasets de comida: usar los embeddings de SigLIP 2 para preetiquetar imágenes y revisar manualmente solo los casos de baja confianza, reduciendo el coste de anotación.
- Control de calidad en aplicaciones de nutrición: verificar la integridad de los ficheros con SHA-256 antes de la inferencia para evitar modelos corruptos o manipulados en la distribución.
- Prototipado de recomendadores gastronómicos: agrupar embeddings de imágenes de platos para construir clusters de cocinas o perfiles de usuario sin entrenamiento adicional.
- Filtrado previo en pipelines de visión: descartar imágenes que no contienen comida antes de enviarlas a modelos más costosos en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; son modelos TFLite/LiteRT pensados para CPU, GPU móvil o NPU. El clasificador ocupa 21 MB en disco y el codificador SigLIP 2, 96 MB, con huella de memoria en el orden de cientos de MB durante la inferencia.
- GPU recomendadas: no requiere GPU de escritorio; el objetivo son SoCs móviles (Android/iOS) con aceleración por delegados TFLite (GPU delegate, NNAPI, Core ML).
- Cabe en cualquier GPU consumer y en la mayoría de móviles actuales; también puede ejecutarse en CPU de escritorio para pruebas.
- Opciones de despliegue: TensorFlow Lite / LiteRT (intérprete y delegados), TensorFlow, y conversión a otros runtimes si se reexportan los modelos de origen. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases / salida | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI Calo Tracker food models (este repo) | CNN + ViT empaquetados en TFLite | 2.023 clases + embeddings SigLIP 2 | 21 MB + 96 MB + 3 MB | Apache 2.0 | Hugging Face |
| AIY Food V1 (Google) | CNN clasificador | 2.023 clases | ~21 MB | Apache 2.0 | Kaggle Models |
| SigLIP 2 ViT-B/32 (Google) | ViT vision-lenguaje | Embeddings imagen-texto | ~96 MB en LiteRT | Apache 2.0 | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ViT vision-lenguaje | Embeddings imagen-texto | ~150 MB | MIT (pesos) | Hugging Face |

La comparativa se limita a los modelos de origen, ya que no se dispone de datos de rendimiento del empaquetado ni de alternativas específicas de clasificación de comida con métricas publicadas en la información proporcionada.

## Limitaciones y advertencias

- No hay métricas de precisión, recall ni benchmarks publicados; no es posible evaluar su calidad frente a alternativas sin probarlo.
- El clasificador cerrado solo cubre 2.023 platos; platos regionales, recetas compuestas o presentaciones atípicas pueden quedar fuera o clasificarse erróneamente.
- La búsqueda por similitud con SigLIP 2 depende de la calidad y cobertura de las etiquetas de texto incluidas en `food_clip_text.bin`, que no se documentan.
- Sesgos conocidos: no documentados; los modelos de origen pueden reflejar desequilibrios de sus datasets de entrenamiento (cocinas sobrerrepresentadas, iluminación, ángulos de cámara).
- Riesgo de alucinación: en clasificación se traduce en falsos positivos con alta confianza; conviene umbralar y ofrecer corrección manual al usuario.
- Limitaciones de idioma: no disponibles; las etiquetas de texto determinan el idioma y no se especifica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene conservar avisos de atribución a Google y verificar las licencias de los datasets de origen si se redistribuye.
- Caveat de producción: la verificación SHA-256 es imprescindible; cualquier actualización de ficheros debe coordinarse con la app para no romper la comprobación de integridad.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en 2026-12-10; es un artefacto de distribución de una app, no un modelo mantenido como proyecto independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lequangkydev/ai-calo-food-models
- AIY Food V1 en Kaggle Models: https://www.kaggle.com/models/google/aiy/tensorFlow1/vision-classifier-food-v1
- SigLIP 2 base patch32 256 en Hugging Face: https://huggingface.co/google/siglip2-base-patch32-256
