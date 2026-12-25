# kornia/tfeat

## Resumen

TFeat es un descriptor local de parches (patch descriptor) de 128 dimensiones desarrollado originalmente por Balntas, Riba, Ponsa y Mikolajczyk y publicado en BMVC 2016. El repositorio `kornia/tfeat` de la organización Kornia distribuye los pesos preentrenados que consume la clase `kornia.feature.TFeat` de la librería Kornia, orientada a visión por computador differentiable en PyTorch.

El modelo resuelve un problema clásico de visión por computador: describir de forma discriminativa regiones locales de una imagen para tareas de correspondencia, registro y reconstrucción. Se trata de uno de los primeros descriptores aprendidos con CNN que superó a SIFT en benchmarks estándar de parches, lo que lo convierte en una referencia histórica y en una alternativa ligera frente a descriptores hand-crafted.

Su relevancia actual es práctica: al estar integrado en Kornia, los pesos pueden cargarse directamente en pipelines de PyTorch y combinarse con detectores como DoG, Harris o LoFTR-like matchers. El repositorio no almacena pesos en formato de pesos neuronales modernos (safetensors/GGUF), sino ficheros `.params` propios de Kornia, un detalle importante para el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN superficial de dos ramas (siamese/triplet network) de 3 capas convolucionales |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada por parches de 32×32 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | other (la licencia original del proyecto es BSD, según la model card) |
| Formato de pesos | ficheros propios `.params` de Kornia (`tfeat-*.params`) |

Adicionalmente, la dimensión del descriptor de salida es de 128 valores por parche y existen tres variantes de pesos según el dataset de entrenamiento: `tfeat-liberty.params`, `tfeat-notredame.params` y `tfeat-yosemite.params`.

## Arquitectura y entrenamiento

TFeat emplea una red convolucional superficial de dos ramas compartidas con tres capas convolucionales y capas totalmente conectadas finales que proyectan a un vector de 128 dimensiones. Cada rama procesa un parche de 32×32 píxeles en escala de grises. El entrenamiento utiliza triplet loss, de modo que pares positivos (parches de la misma región bajo transformaciones) quedan más cerca en el espacio de embeddings que pares negativos (regiones distintas).

Las tres variantes publicadas corresponden a entrenamiento sobre los datasets estándar de evaluación de parches: Liberty, Notre Dame y Yosemite (subsets de UBC Phototour). No se especifican en la información disponible el número de tokens (no aplica, es un modelo de visión), la composición exacta del dataset ni si hubo etapas adicionales de ajuste fino o minería de negativos. La innovación destacada en la model card es que fue uno de los primeros descriptores aprendidos que superó a SIFT en los benchmarks estándar de parches.

## Capacidades

- Extracción de descriptores locales de 128 dimensiones para parches de 32×32 píxeles en escala de grises.
- Correspondencia de características entre imágenes (feature matching) mediante similitud de descriptores.
- Integración nativa en Kornia como `kornia.feature.TFeat`, lo que permite usarlo dentro de grafos computacionales de PyTorch (diferenciable extremo a extremo si se requiere).
- Combinable con detectores de características (Harris, DoG, SimDet, etc.) para pipelines de detección y descripción.
- Base para tareas de registro de imágenes, estructura por movimiento (SfM), SLAM y reconstrucción 3D.
- No soporta tool calling, agentes, generación de texto, multimodal ni razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Registro de imágenes médicas o satelitales: emparejar puntos de interés entre pares de imágenes mediante similitud de descriptores de 128 dimensiones y estimar una homografía o transformación afín con RANSAC.
- Estabilización y seguimiento en vídeo: extraer parches clave en cada fotograma y emparejarlos con el fotograma anterior para estimar ego-movimiento en pipelines de SLAM ligero.
- Reconstrucción 3D por fotogrametría: servir como descriptor de parches en un pipeline SfM clásico (detección con DoG, descripción con TFeat, matching y triangulación), alcanzando tiempos de ejecución bajos gracias a su red superficial.
- Realidad aumentada basada en marcadores naturales: identificar puntos de una escena de referencia en el vídeo en tiempo real usando menos cómputo que SIFT o descriptores aprendidos más profundos.
- Benchmark y docencia en visión por computador: usarlo como baseline reproducible de descriptores aprendidos frente a SIFT, SURF o ORB en ejercicios con Kornia.
- Detección de copias y duplicados de imágenes: comparar un conjunto de imágenes mediante numerosos pares de parches y decidir similitud global por número de correspondencias inliers.
- Segmentación guiada por correspondencias: propagar máscaras entre imágenes aprovechando los puntos emparejados por el descriptor.
- Preprocesado para modelos mayores: generar pares de correspondencias como entrada de modelos de estimación geométrica (Essential Matrix, homografía) dentro de Kornia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente señala que TFeat fue uno de los primeros descriptores aprendidos que superó a SIFT en benchmarks estándar de parches, sin incluir tablas numéricas de mAP ni curvas FPR/FN.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repo es de 0.0 GB (inferior a 1 MB), por lo que los pesos ocupan del orden de kilobytes. La memoria necesaria en GPU la determina el tamaño del lote de parches, no el modelo; con lotes de decenas de miles de parches la VRAM sigue siendo reducida (decenas o centenas de MB).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (T4, A10, A100, H100) o incluso GPUs muy modestas, dado que la red tiene 3 capas convolucionales. La inferencia en CPU es viable para volúmenes moderados de parches.
- Caben en GPU de consumo: sí, incluidas GTX 10xx, RTX 2060, RTX 3050, RTX 4090 y GPUs integradas de portátiles con soporte CUDA o incluso en CPU.
- Opciones de despliegue: `kornia` (PyTorch) es la vía principal; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (que no aplican a este tipo de modelo). Exportación a ONNX o TorchScript es plausible pero no está documentada en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Descripción | Parámetros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TFeat (kornia/tfeat) | Descriptor aprendido de parches | 128 dim, CNN de 3 capas | no disponible | other (original BSD) | Hugging Face + Kornia |
| SIFT | Descriptor hand-crafted | 128 dim, basado en histogramas de gradientes | no aplica | patente histórica (ahora expirada) | OpenCV, scikit-image |
| SuperPoint | Detector + descriptor aprendido | 256 dim, red encoder-decoder | no disponible | no comercial (según versión original) | Repositorios de investigación |
| HardNet | Descriptor aprendido moderno | 128 dim, CNN más profunda que TFeat | no disponible | MIT/no comercial según variante | Hugging Face, repositorios de autores |
| R2D2 / DISK | Detectores + descriptores aprendidos | 128 dim, redes más profundas | no disponible | investigación | GitHub, Hugging Face |

TFeat destaca frente a los descriptores profundos modernos por su tamaño mínimo y velocidad, a costa de un rendimiento inferior en benchmarks contemporáneos. Frente a SIFT, supone una alternativa aprendida sin depender de implementaciones externas y sin las restricciones históricas de patente.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible. Al entrenarse sobre Liberty, Notre Dame y Yosemite, el descriptor puede rendir peor en dominios muy alejados (imágenes médicas, térmicas, satelitales de otra resolución) que los datasets de entrenamiento.
- Riesgo de alucinación: no aplica en sentido clásico (no genera texto), pero sí existe el riesgo equivalente de falsos emparejamientos (outliers), que debe filtrarse con RANSAC u otros métodos geométricos.
- Contexto: TFeat es un descriptor local; no captura contexto global. Para tareas de descripción de imagen completa necesita combinarse con agregación (BoW, VLAD, pooling).
- Idioma: no aplica, no es un modelo de lenguaje.
- Restricciones de licencia: la model card indica `license: other` mientras que el repositorio original declara BSD. Antes de un uso comercial conviene verificar la licencia efectiva en el repositorio original (`vbalnt/tfeat`) y la licencia de Kornia; la ficha no puede garantizar los términos exactos.
- Caveat para producción: los pesos se distribuyen como ficheros `.params` propios de Kornia, no en formatos estándar como safetensors o GGUF. Esto limita su uso fuera del ecosistema Kornia/PyTorch y complica pipelines de despliegue estándar.
- Entrada fija: los parches deben preprocesarse a 32×32 píxeles en escala de grises; no se menciona soporte a otros tamaños ni a imágenes RGB directas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: las métricas de uso son bajas, lo que sugiere un uso principalmente vía Kornia y no directo desde Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/kornia/tfeat
- Repositorio original: https://github.com/vbalnt/tfeat
- Documentación de Kornia para TFeat: https://kornia.readthedocs.io/en/latest/feature.html
- Paper original (BMVC 2016): Learning local feature descriptors with triplets and shallow convolutional neural networks (Balntas, Riba, Ponsa, Mikolajczyk)
- Librería Kornia: https://github.com/kornia/kornia
