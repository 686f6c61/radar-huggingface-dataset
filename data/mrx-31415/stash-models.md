# mrx-31415/stash-models

## Resumen

`mrx-31415/stash-models` es un repositorio de modelos ONNX que sirven como dependencias de descarga para los plugins de la aplicación Stash (gestor de bibliotecas de vídeo para adultos): concretamente Stash Curator y Auto Seek, junto con su plugin Auto Cover. Cada plugin descarga sus ficheros en el primer uso desde este repositorio, que también aloja los binarios de ONNX Runtime que comparten. No es un modelo de lenguaje generativo, sino un paquete de modelos de visión por computador empaquetados para inferencia local.

El componente principal es `curator-visual-pecore-t-224-v1.onnx`, una exportación ONNX del image tower de Meta Perception Encoder PE-Core-T16-384 (vía `timm/PE-Core-T-16-384`), con pesos sin modificar, que produce un vector de 512 dimensiones por escena a partir de 12 fotogramas del sprite de la barra de desplazamiento. El repositorio incluye además modelos auxiliares para la selección automática de portadas: un picker basado en CLIP ViT-B/16 de LAION afinado con cabezas de puntuación, un segmentador DeepLabV3-MobileNetV3-Large de torchvision y una etapa de etiquetado de color determinista.

Su relevancia es práctica: muestra un patrón de distribución de modelos de visión cuantizados y fijados por SHA-256 para plugins de escritorio, con licencias heterogéneas por fichero y un tamaño total de repositorio de apenas 0,4 GB. El modelo base PE-Core-T16-384 está disponible en Hugging Face y pertenece a la familia Perception Encoder de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (image tower de PE-Core-T16-384); picker: CLIP ViT-B/16 con dos colas; segmentador: DeepLabV3-MobileNetV3-Large |
| Parametros totales | No disponible de forma explícita; el fichero ONNX principal pesa 27.065.251 bytes (float32) y el picker 217.138.116 bytes (fp16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de extracción de características de imagen) |
| Tipos de cuantizacion | No disponible como cuantización formal; el picker y el segmentador usan pesos fp16 calculados en float32; el modelo principal es float32 |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | Per-file: Apache-2.0 para el modelo PE-Core, MIT para el picker, BSD 3-Clause para el segmentador |
| Formato de pesos | ONNX (opset 17 en el modelo principal; fp16 en los auxiliares) |

## Arquitectura y entrenamiento

El modelo principal es el image tower de Perception Encoder PE-Core-T16-384 de Meta, exportado a ONNX sin modificar los pesos. El grafo incluye el preprocesado y el pooling: cada fotograma se estira a 224 × 224 con interpolación bilineal, se escala a [-1, 1], se embebe, se normaliza L2 y el vector de salida es la media de los embeddings de los N fotogramas, normalizada de nuevo. La entrada es `frames` (uint8 RGB, forma `[N, h, w, 3]` con N, h y w dinámicos) y la salida es `vector` (float32, forma `[512]`). Se optó por 224 px en lugar de los 384 px nativos porque, sobre fotogramas de 160 px de ancho, ambos resoluciones coincidían igual de bien con juicios humanos de similitud y 224 px consume aproximadamente una cuarta parte del tiempo. La exportación se realizó con open_clip 4.2.1 y PyTorch, y el grafo coincide con el modelo PyTorch con una similitud coseno de 1,0000 sobre fotogramas reales.

El picker de Auto Cover parte del image tower de CLIP ViT-B/16 (LAION-2B) y comparte el codificador hasta el bloque 8, donde se bifurca en dos colas: la original (tres bloques finales) alimenta cinco scorers de portada entrenados con semillas distintas, y una copia afinada como scorer de caras alimenta la salida `face`. Los scorers de portada aprendieron qué fotogramas de una escena se parecen a su portada publicada; la cola de caras se entrenó con valoraciones de calidad de un detector de caras; `pref` es un re-ranker logístico sobre el embedding de la cola de portada, ajustado con fotogramas marcados por una persona como buenas o malas portadas. Todo el entrenamiento se hizo con fotogramas de una biblioteca privada que no se distribuye. El segmentador de personas es DeepLabV3-MobileNetV3-Large de torchvision con pesos sin modificar (etiquetas COCO y VOC).

## Capacidades

- Extracción de embeddings de imagen de 512 dimensiones por escena, agregando N fotogramas mediante media y normalización L2.
- Comparación de similitud visual entre escenas mediante producto escalar de los vectores resultantes.
- Puntuación de portadas: cinco scorers independientes (`scores`, N × 5), estadísticas de píxel para el etiquetado (`stats`, N × 58), rango de valores para descartar fotogramas negros y fundidos (`range`), calidad de cara (`face`) y puntuación de preferencia (`pref`).
- Segmentación de personas por píxel (`person`, N × H × W) con mapas de resize construidos por el plugin.
- Medición de nitidez mediante la varianza del laplaciano sobre una copia en gris de 640 px de ancho, restringida a la región de persona dilatada.
- Generación de miniaturas en gris de 64 × 36 con media cero y longitud unidad (`small`).
- Etiquetado de color determinista (niveles, balance de blancos) sin red neuronal.
- Entrada de posición temporal en el picker (`pos`, N × 3: fracción de la duración del vídeo, su cuadrado y un indicador de estar en los primeros 30 segundos).
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Búsqueda de escenas visualmente similares en una biblioteca local: el modelo principal genera un vector de 512 dimensiones por escena a partir de 12 fotogramas y permite recuperar escenas parecidas ordenando por producto escalar, sin necesidad de GPU dedicada.
- Deduplicación y agrupación de contenido: al comparar los vectores de todas las escenas de la biblioteca se pueden detectar duplicados o secuencias relacionadas, útil para reorganizar colecciones grandes.
- Selección automática de portada: el picker puntúa cada fotograma candidato con cinco scorers y una puntuación de preferencia, y el plugin elige el fotograma con mejor puntuación estandarizada dentro de la escena.
- Refinado de portada por nitidez: el segmentador calcula la varianza del laplaciano sobre la región de persona y el plugin sustituye el fotograma elegido por un vecino dentro de 1,5 s que sea el mismo momento y esté más nítido.
- Encuadre de portada basado en la persona: el mapa `person` por píxel se pasa a la etapa de etiquetado para centrar y ajustar el color del fotograma final.
- Descartado de fotogramas inválidos: la salida `range` permite omitir fotogramas negros y fundidos antes de puntuar, evitando portadas oscuras o vacías.
- Integración en pipelines de plugins de escritorio: los ficheros se fijan a un commit del repositorio y se verifican con SHA-256, lo que permite distribución reproducible y sin dependencia de servicios en la nube.
- Procesado por lotes en CPU: al ser grafos ONNX con formas dinámicas y tamaños de fichero reducidos (27 MB el principal, 22 MB el segmentador), son aptos para ejecutarse en equipos sin GPU usando ONNX Runtime 1.17 o posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobación de fidelidad de la exportación: el grafo ONNX coincide con el modelo PyTorch original con una similitud coseno de 1,0000 sobre fotogramas reales. También indica que la resolución de 224 px tarda aproximadamente una cuarta parte que 384 px sobre fotogramas de 160 px de ancho, sin cifras absolutas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Por tamaño de fichero, el modelo principal (27 MB en float32) y el segmentador (22 MB en fp16) caben holgadamente en cualquier GPU consumer; el picker (217 MB en fp16) también.
- GPU recomendadas: no se especifican; el diseño está orientado a ejecución local en CPU mediante ONNX Runtime 1.17 o posterior, y cualquier GPU con soporte de ONNX Runtime (CUDA o DirectML) es suficiente.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 1-2 GB de VRAM libre, incluidas GTX 1050, RTX 3050 o superiores.
- Opciones de despliegue: ONNX Runtime 1.17 o posterior (los plugins incluyen sus propios builds en `runtime/`), con ejecución en CPU o GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la única referencia es la reducción de tiempo de aproximadamente 4× al pasar de 384 px a 224 px.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mrx-31415/stash-models` (PE-Core-T16-384 exportado) | No disponible (27 MB ONNX float32) | No aplica | Similitud coseno 1,0000 frente al original | Apache-2.0 (PE-Core), MIT (picker), BSD 3-Clause (segmentador) | Hugging Face, 0 descargas, 0 likes |
| `facebook/PE-Core-T16-384` | No disponible en la información | No aplica | Modelo original de referencia | Apache-2.0 | Hugging Face (modelo base) |
| `timm/PE-Core-T-16-384` | No disponible en la información | No aplica | Pesos equivalentes vía timm | Apache-2.0 | Hugging Face |
| CLIP ViT-B/16 (LAION-2B) | No disponible en la información | No aplica | Base del picker, afinado con scorers propios | MIT (según la model card del picker) | open_clip / LAION |

La comparativa se limita a los modelos base citados en la propia model card; no hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- El repositorio no es un modelo único: agrupa varios ficheros con licencias distintas (Apache-2.0, MIT, BSD 3-Clause) y una licencia global "other" con nombre "per-file"; es obligatorio revisar la licencia de cada fichero antes de reutilizarlo.
- Los scorers de portada, la cola de caras y el re-ranker `pref` se entrenaron con fotogramas de una biblioteca privada que no se distribuye, por lo que su comportamiento fuera de ese dominio no está documentado.
- El modelo principal se ejecuta a 224 px en lugar de los 384 px nativos; la model card justifica la decisión con fotogramas de 160 px de ancho, pero no hay evaluación a otras resoluciones.
- El picker espera la plaza central de 448 × 448 del fotograma con el lado corto escalado a 448; entradas con otra geometría requieren preprocesado externo.
- El segmentador usa etiquetas COCO y VOC de torchvision sin afinado, por lo que su precisión en dominios distintos al de entrenamiento original no está garantizada.
- No hay información sobre sesgos, idiomas ni evaluación de robustez; al ser modelos de imagen, no aplican capacidades lingüísticas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia pública de uso ni de mantenimiento más allá de los plugins del autor.
- Los plugins fijan cada fichero a un commit y verifican su SHA-256; cualquier actualización de los modelos requiere actualizar los hashes en los plugins.
- La etapa de etiquetado de color es un pipeline fijo sin red neuronal; su descripción en la model card está truncada en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mrx-31415/stash-models
- Modelo base PE-Core-T16-384: https://huggingface.co/facebook/PE-Core-T16-384
- Pesos vía timm: https://huggingface.co/timm/PE-Core-T-16-384
- Stash (aplicación): https://github.com/stashapp/stash
- Plugin Stash Curator: https://github.com/mrx-31415/stash-curator
- Plugin Auto Seek: https://github.com/mrx-31415/stash-auto-seek
- DeepLabV3 en torchvision: https://pytorch.org/vision/stable/models/deeplabv3.html
- Licencias por fichero: https://huggingface.co/mrx-31415/stash-models/blob/main/README.md#licences
