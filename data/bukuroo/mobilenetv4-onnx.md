# bukuroo/MobileNetV4-ONNX

## Resumen

MobileNetV4-ONNX es una redistribución en formato ONNX del modelo MobileNetV4, una red neuronal convolucional (CNN) para visión por computador desarrollada originalmente por Google Research. El repositorio, publicado por el usuario bukuroo bajo licencia Apache 2.0, no introduce cambios en los grafos ni en los pesos: se limita a republicar los ficheros ONNX de precisión completa con la nomenclatura empleada por la herramienta ezonnx. La variante incluida es `conv-small-e2400-r224-in1k`, derivada del modelo de la librería timm y de la conversión oficial de onnx-community.

El interés de esta ficha es acotado: no se trata de un modelo de lenguaje ni de un modelo generativo, sino de un clasificador de imágenes de tipo CNN pensado para inferencia eficiente en dispositivos con recursos limitados. MobileNetV4 se presentó como una familia de arquitecturas que unifica bloques de convolución invertida y bloques tipo atención (Universal Inverted Bottleneck) para maximizar la relación precisión/coste computacional en hardware móvil.

No se dispone de información sobre parámetros concretos, contexto (no aplica, al ser un modelo de visión), idiomas ni datos de entrenamiento más allá de la identificación del checkpoint: entrada de 224x224 píxeles, entrenado sobre ImageNet-1k y con factor de expansión 2400 en el bloque convolucional. Cualquier dato no confirmado se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN MobileNetV4 (Universal Inverted Bottleneck), variante conv-small |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | no disponible (los ficheros publicados son de precisión completa) |
| Idiomas soportados | no aplica (clasificación de imágenes ImageNet-1k) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura corresponde a MobileNetV4 en su variante convolucional pequeña (`conv_small`), con factor de expansión 2400 y resolución de entrada 224x224. MobileNetV4, presentada por Google Research, introduce el bloque Universal Inverted Bottleneck (UIB), que unifica la convolución invertida clásica con variantes de atención espacial y permite ajustar la arquitectura mediante búsqueda neural automática. El resultado es una familia de modelos que compiten en la frontera de eficiencia (precisión frente a latencia) en CPU, GPU móvil y aceleradores de borde.

El checkpoint concreto procede de timm (`mobilenetv4_conv_small.e2400_r224_in1k`), entrenado sobre ImageNet-1k con 1000 clases. No se dispone en la información proporcionada de detalles sobre el número de tokens o épocas, composición exacta del dataset más allá de ImageNet-1k, ni sobre técnicas de ajuste fino o destilación empleadas. La republicación en ONNX no modifica los grafos ni los pesos; únicamente renombra los ficheros según la convención de ezonnx.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet-1k a resolución 224x224.
- Extracción de características visuales (embeddings) mediante la salida del penúltimo estrato, útil para tareas de recuperación o clasificación con cabezas personalizadas.
- Inferencia eficiente en CPU y dispositivos de borde gracias al diseño convolucional ligero.
- Ejecución en cualquier runtime compatible con ONNX: ONNX Runtime, OpenVINO, TensorRT (vía conversión), etc.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto.
- No incluye modo thinking, visión generativa ni audio.

## Casos de uso

- Clasificación de imágenes en el borde: el modelo puede desplegarse en dispositivos con poca memoria (móviles, Raspberry Pi, cámaras IP) para etiquetar fotogramas en tiempo real, ya que su diseño convolucional y su tamaño reducido permiten inferencia por debajo de decenas de milisegundos en CPU moderna.
- Filtrado y moderación de contenido visual: integrado en un pipeline ONNX Runtime, permite descartar o etiquetar imágenes antes de enviarlas a modelos más costosos, reduciendo el coste computacional global.
- Preetiquetado en flujos de anotación: generar etiquetas preliminares sobre grandes volúmenes de imágenes para que los anotadores humanos solo revisen y corrijan, acelerando la construcción de datasets.
- Extracción de embeddings para búsqueda visual: usar las activaciones intermedias como descriptores para indexar imágenes en un motor de búsqueda por similitud (FAISS, Milvus) en aplicaciones de catálogo o archivo.
- Control de calidad industrial: clasificación de defectos o categorías de producto en líneas de fabricación con hardware de bajo coste, donde un modelo CNN ligero en ONNX se ejecuta sobre CPU industrial sin GPU dedicada.
- Prototipado rápido en investigación: servir como baseline reproducible en formato ONNX para comparar técnicas de cuantización, poda o destilación sin depender de frameworks de entrenamiento concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de precisión (top-1/top-5 en ImageNet), latencia ni throughput para esta republicación concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo convolucional pequeño, es probable que quepa en menos de 1 GB, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponibles; el modelo está pensado para CPU y aceleradores de borde, aunque puede ejecutarse en cualquier GPU compatible con ONNX Runtime.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido típico de MobileNetV4 conv-small, pero sin confirmación oficial.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), OpenVINO, TensorRT tras conversión, ejecución en navegador vía ONNX Runtime Web.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MobileNetV4 conv-small (este repo) | no disponible | 224x224 | Apache 2.0 | ONNX | Clasificador ImageNet-1k, CNN ligera |
| MobileNetV3 | no disponible en esta ficha | 224x224 | Apache 2.0 | varios | Generación anterior, ampliamente desplegada |
| EfficientNet-B0 | no disponible en esta ficha | 224x224 | Apache 2.0 | varios | Alternativa CNN con mayor coste computacional |
| ResNet-50 | no disponible en esta ficha | 224x224 | Apache 2.0 | varios | Baseline clásico, mucho más pesado |

Los datos de parámetros y rendimiento de los modelos alternativos no se han verificado en la información disponible; la comparación es cualitativa.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto, audio ni secuencias; no debe evaluarse con métricas de LLM.
- Entrenado exclusivamente sobre ImageNet-1k: sesgos hacia las 1000 clases y la distribución de imágenes de ese dataset; puede fallar en dominios muy distintos (imágenes médicas, satelitales, etc.).
- Riesgo de clasificación errónea en imágenes ambiguas o fuera de distribución; no genera explicaciones ni probabilidades calibradas de forma garantizada.
- La republicación no incluye verificación adicional de los pesos; se confía en la integridad de los ficheros originales de onnx-community y timm.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datasets de entrenamiento subyacentes (ImageNet-1k tiene sus propias restricciones de uso).
- No hay garantía de soporte ni mantenimiento por parte del autor del repositorio (0 descargas, 0 likes en el momento de la consulta).
- El repositorio figura con tamaño 0.0 GB, lo que puede indicar que los pesos no están efectivamente alojados o que la medición no los refleja; conviene verificar la descarga antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bukuroo/MobileNetV4-ONNX
- ONNX original de onnx-community: https://huggingface.co/onnx-community/mobilenetv4_conv_small.e2400_r224_in1k
- Modelo timm de referencia: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Paper de MobileNetV4 (Google Research): no disponible en la información proporcionada.
- Repositorio de ezonnx: no disponible en la información proporcionada.
