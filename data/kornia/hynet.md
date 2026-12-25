# kornia/hynet

## Resumen

HyNet es un modelo de visión por computador desarrollado por Yurun Tian, Axel Barroso Laguna, Tony Ng, Vassileios Balntas y Krystian Mikolajczyk, publicado en NeurIPS 2020 y redistribuido en el ecosistema Kornia como `kornia/hynet`. Se trata de un descriptor local de parches (*patch descriptor*) de 128 dimensiones que sustituye la normalización por lotes (*batch normalisation*) por *Filter Response Normalisation* (FRN) y se entrena con una medida de similitud híbrida que combina distancia L2 y similitud coseno bajo una pérdida de margen de triplete (*triplet margin loss*).

El modelo resuelve el problema de la correspondencia de características locales en visión por computador: dado un parche de imagen, produce un vector de 128 dimensiones que permite emparejar puntos entre imágenes distintas, incluso con cambios de iluminación, escala o punto de vista. Es relevante porque las representaciones de descriptores locales aprendidos superan a los descriptores clásicos (SIFT, SURF) en tareas de *matching* y reconstrucción 3D, y su integración en Kornia permite usarlo directamente desde PyTorch dentro de pipelines diferenciables.

El repositorio de Hugging Face distribuye pesos preentrenados en tres variantes según el conjunto de datos de entrenamiento (Liberty, Notre Dame y Yosemite), pensados para su uso con la clase `kornia.feature.HyNet`. La información disponible sobre el modelo en el repositorio es limitada: no consta pipeline declarado, no se especifican idiomas (no es un modelo de lenguaje) y el tamaño del repositorio figura como 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de descriptores de parches (patch descriptor), con Filter Response Normalisation en lugar de batch normalisation |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de visión; sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pth` (`HyNet_LIB.pth`, `HyNet_ND.pth`, `HyNet_YOS.pth`) |

## Arquitectura y entrenamiento

HyNet es una red convolucional diseñada para extraer descriptores locales de parches de imagen. Su innovación arquitectónica principal es el reemplazo de la normalización por lotes por *Filter Response Normalisation* (FRN), que elimina la dependencia del tamaño de lote durante el entrenamiento y la inferencia. La salida es un descriptor de 128 dimensiones por parche.

El entrenamiento emplea una pérdida de margen de triplete (*triplet margin loss*) combinada con una medida de similitud híbrida que mezcla distancia L2 y similitud coseno. El modelo se preentrena sobre tres conjuntos de datos clásicos de evaluación de descriptores locales: Liberty, Notre Dame y Yosemite (los conjuntos del benchmark HPatches/Phototourism), dando lugar a los tres ficheros de pesos disponibles. No consta en la información proporcionada el número de tokens, la composición detallada del dataset ni si se aplicó RLHF/DPO (no aplica en un modelo de visión).

## Capacidades

- Extracción de descriptores locales de 128 dimensiones a partir de parches de imagen.
- Emparejamiento de puntos característicos entre imágenes (*feature matching*) para tareas de reconstrucción 3D, SLAM y *structure from motion*.
- Robustez ante cambios de iluminación, escala y punto de vista en el emparejamiento de parches (propósito declarado del diseño con FRN y medida híbrida).
- Integración directa en PyTorch mediante `kornia.feature.HyNet`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión de alto nivel, tool calling ni agentes.
- No dispone de soporte multilingüe (no es un modelo de lenguaje).

## Casos de uso

- Reconstrucción 3D a partir de imágenes (*structure from motion*): HyNet genera descriptores de 128 dimensiones por punto clave que se emparejan entre pares de imágenes para estimar la geometría epipolar y triangular la estructura de la escena.
- SLAM visual: el descriptor sirve para asociar puntos entre fotogramas consecutivos y cerrar bucles (*loop closure*) en sistemas de localización y mapeo simultáneos.
- Registro de imágenes médicas o satelitales: el emparejamiento de parches permite alinear imágenes de la misma zona capturadas con condiciones distintas.
- Panorámica y stitching de imágenes: los descriptores permiten encontrar correspondencias entre solapamientos para componer mosaicos.
- Pipelines diferenciables en PyTorch: al estar integrado en Kornia, el descriptor puede usarse dentro de grafos de computación con gradientes para tareas de aprendizaje con supervisión débil.
- Benchmarking de descriptores locales: los tres ficheros de pesos (Liberty, Notre Dame, Yosemite) permiten reproducir comparativas con descriptores clásicos y aprendidos en el estándar HPatches.
- Reconocimiento de objetos basado en correspondencias locales: útil en pipelines de verificación de instancias o recuperación de imágenes por puntos clave.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no consta el número de parámetros del modelo en la información proporcionada).
- GPU recomendadas: no disponible; al ser una red convolucional de descriptores de parches, es esperable que funcione en GPU de consumo, pero no se confirma en la información disponible.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: PyTorch con `kornia.feature.HyNet`; no consta soporte para vLLM, llama.cpp, Ollama ni TGI (son motores de modelos de lenguaje, no aplicables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HyNet (kornia/hynet) | no disponible | no aplica | no disponible | MIT | Pesos `.pth` en Hugging Face y repo original |
| SIFT (descriptor clásico) | no aplica | no aplica | no disponible | Patente histórica / implementaciones abiertas | Amplia (OpenCV, etc.) |
| SuperPoint (descriptor aprendido) | no disponible | no aplica | no disponible | no disponible | Disponible en repositorios de investigación |
| HardNet / HardNet++ (descriptor aprendido) | no disponible | no aplica | no disponible | no disponible | Disponible en repositorios de investigación |

Los datos de parámetros y rendimiento de los modelos alternativos no están en la información proporcionada; la comparativa se limita a la categoría y disponibilidad general.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al ser un modelo de visión entrenado en conjuntos de exterior (Liberty, Notre Dame, Yosemite), su generalización a dominios muy distintos (imágenes médicas, térmicas, infrarrojas) no está garantizada por los datos disponibles.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; en su lugar existe el riesgo de emparejamientos incorrectos (*outliers*) que deben filtrarse con RANSAC u otras técnicas geométricas.
- Limitaciones de contexto o idioma: no aplica; el modelo procesa parches de imagen y no tiene ventana de contexto de texto ni capacidades lingüísticas.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; se debe conservar el aviso de copyright y la licencia.
- Caveats para producción: el repositorio figura con 0 descargas y 0 likes y un tamaño de 0.0 GB, lo que sugiere que los pesos pueden no estar materializados en el repo o que la tarjeta está incompleta; conviene verificar que los ficheros `.pth` se descargan correctamente antes de integrarlo. No consta pipeline ni idiomas declarados. El modelo depende de la implementación de `kornia.feature.HyNet`, por lo que la versión de Kornia debe ser compatible con el formato de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/hynet
- Repositorio original: https://github.com/yuruntian/HyNet
- Documentación de Kornia (`HyNet`): https://kornia.readthedocs.io/en/latest/feature.html
- Paper (NeurIPS 2020): HyNet: Learning Local Descriptor with Hybrid Similarity Measure and Triplet Loss, Tian et al., NeurIPS 2020 (enlace directo no disponible en la información proporcionada).
