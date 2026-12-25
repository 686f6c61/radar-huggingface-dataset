# kornia/keynet

## Resumen

kornia/keynet es el paquete de pesos preentrenados oficial del modelo Key.Net, un detector de puntos clave (keypoints) para visión por computador publicado originalmente en ICCV 2019 por Barroso-Laguna, Riba, Ponsa y Mikolajczyk. El repositorio lo distribuye el proyecto Kornia y se consume directamente desde la clase `kornia.feature.KeyNet` de la librería `kornia`, por lo que está pensado como componente reutilizable dentro de pipelines de procesamiento de imagen en PyTorch.

Key.Net no es un modelo de lenguaje ni un modelo fundacional: combina filtros hechos a mano (diferencia de gaussianas, DoG) con filtros aprendidos dentro de una CNN superficial y multi-escala, entrenada para maximizar la repetibilidad de las detecciones bajo transformaciones homográficas. Resuelve el problema de la detección de puntos de interés robusta frente a cambios de escala y perspectiva, con un coste computacional muy inferior al de detectores basados en redes profundas tipo SuperPoint.

Es relevante porque ofrece una alternativa ligera, entrenable y de licencia MIT para tareas de matching de imágenes, SLAM, estimación de homografías y registro de imágenes dentro del ecosistema Kornia. El repositorio contiene un único checkpoint (`keynet_pytorch.pth`); el tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face, lo que indica que no se ha publicado información sobre el número de parámetros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN superficial multi-escala con filtros aprendidos combinados con filtros DoG hechos a mano (detector de keypoints) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible; se distribuye como checkpoint PyTorch en coma flotante estándar |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`keynet_pytorch.pth`) |

## Arquitectura y entrenamiento

Key.Net es una red convolucional poco profunda que opera sobre una pirámide de imágenes multi-escala. En cada escala combina respuestas de filtros diferencia de gaussianas (DoG), calculados de forma determinista, con filtros convolucionales aprendidos de pequeño tamaño, y fusiona ambas señales mediante capas convolucionales ligeras para producir un mapa de respuesta de puntos clave. La salida es un mapa de respuesta del que se extraen los keypoints por supresión de no máximos.

El entrenamiento, descrito en el artículo de ICCV 2019, optimiza una función de pérdida de repetibilidad: se generan pares de imágenes relacionadas por transformaciones homográficas y se premia al detector por encontrar los mismos puntos en ambas vistas. No se ha publicado en la información disponible el número de tokens, la composición del dataset ni detalles sobre RLHF o DPO, ya que no son aplicables a un detector de keypoints. Tampoco consta información sobre innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Detección de puntos clave (keypoints) en imágenes, con respuesta robusta frente a cambios de escala gracias al procesamiento multi-escala.
- Repetibilidad bajo transformaciones homográficas (cambios de perspectiva) por diseño del objetivo de entrenamiento.
- Combinación de características aprendidas y filtros DoG clásicos, lo que reduce el coste de entrenamiento y de inferencia frente a detectores puramente aprendidos.
- Integración nativa con Kornia: se invoca mediante `kornia.feature.KeyNet` y se compone con el resto de operadores de la librería (descriptores, matching, geometría).
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling: es un modelo puramente de visión por computador.
- No dispone de modo thinking, visión generativa ni capacidades de audio.
- Capacidades multilingües: no aplica.

## Casos de uso

- Matching de imágenes y emparejamiento de características: detectar keypoints con Key.Net en dos imágenes y alimentar un matcher como `kornia.feature.LoFTR` o un matcher de descriptores clásico; la repetibilidad bajo homografías reduce outliers antes del RANSAC.
- Estimación de homografías y registro de imágenes: en aplicaciones de stitching de panorámicas o alineación de documentos escaneados, los keypoints detectados por Key.Net sirven de entrada a `kornia.geometry.find_homography_dlt` para calcular la transformación entre vistas.
- SLAM y odometría visual: al ser un detector ligero y de coste bajo frente a SuperPoint, es adecuado para sistemas con presupuesto computacional limitado en los que se extraen keypoints en cada fotograma para seguimiento de características.
- Realidad aumentada y seguimiento de marcadores naturales: detección de puntos de interés estables en planos texturizados para anclar contenido virtual y recalcular la pose de la cámara con transformaciones homográficas.
- Pipelines de visión industrial y control de calidad: localización de puntos característicos en piezas para alinear imágenes de inspección con plantillas de referencia, aprovechando la invariancia a escala del detector.
- Investigación en visión por computador: punto de partida reproducible y de licencia MIT para comparar detectores de keypoints (Harris, DoG, SuperPoint, Key.Net) dentro del mismo entorno de evaluación, usando Kornia como marco común.
- Preprocesado para tareas de reconstrucción 3D: extracción de keypoints en colecciones de imágenes para construir correspondencias iniciales antes de la triangulación o el bundle adjustment.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una CNN superficial de filtros pequeños, la huella de memoria es reducida y el cuello de botella es el tamaño de la imagen de entrada y el número de escalas.
- GPU recomendadas: no disponible; por su naturaleza ligera, debería ejecutarse sin problemas en GPUs de consumo como RTX 3060 o superiores, y en GPUs de datacenter como A100 o H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con suficiente memoria para una imagen de tamaño habitual; no se dispone de cifras concretas.
- Opciones de despliegue: PyTorch nativo a través de Kornia, exportación a TorchScript/ONNX en caso de necesitar despliegue fuera de Python; no consta soporte oficial en vLLM, llama.cpp, Ollama, TGI, ya que estos formatos están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kornia/keynet | Detector de keypoints CNN + DoG | No disponible | No aplica | MIT | Público en Hugging Face y GitHub (axelBarroso/Key.Net-Pytorch) |
| SuperPoint (referencia de la categoría) | Detector y descriptor CNN profundo | No disponible en la información proporcionada | No aplica | No verificada en esta ficha | No verificada en la información proporcionada |
| SIFT / DoG clásico | Detector hecho a mano | No aplica (sin parámetros aprendidos) | No aplica | Implementaciones con licencias variadas | Amplia (OpenCV, Kornia) |

Los datos de SuperPoint y SIFT se incluyen como contextualización de la categoría y no provienen de la información de búsqueda, por lo que no deben tomarse como cifras verificadas de esta ficha.

## Limitaciones y advertencias

- Es un detector de keypoints, no un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- No se han publicado métricas de rendimiento en la información disponible, por lo que no es posible comparar su precisión frente a SuperPoint o SIFT sin ejecutar evaluaciones propias.
- La repeatability está optimizada para transformaciones homográficas; el comportamiento frente a cambios de iluminación severos, desenfoque o dominios muy distintos al de entrenamiento no está documentado en la información disponible.
- Licencia MIT: permite uso comercial y modificación, pero conviene revisar la atribución exigida por MIT y la citación académica del artículo ICCV 2019.
- La model card advierte que estos pesos son los utilizados por `kornia.feature.KeyNet`, por lo que cambios de versión de Kornia pueden afectar a la compatibilidad del formato del checkpoint.
- Al ser un modelo de visión, no tiene sesgos lingüísticos ni riesgo de alucinación textual; sí puede heredar sesgos del dataset de imágenes usado en el entrenamiento, no detallado en la información disponible.
- No se distribuyen ficheros de cuantización GGUF/ONNX ni otros formatos; solo el checkpoint PyTorch indicado.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/keynet
- Repositorio original: https://github.com/axelBarroso/Key.Net-Pytorch
- Documentación de Kornia para `KeyNet`: https://kornia.readthedocs.io/en/latest/feature.html
- Artículo (ICCV 2019): Barroso-Laguna, Riba, Ponsa y Mikolajczyk, "Key.Net: Keypoint Detection by Handcrafted and Learned CNN Filters" (enlace del artículo no incluido en la información proporcionada)
