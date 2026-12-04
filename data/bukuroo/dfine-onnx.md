# bukuroo/DFINE-ONNX

## Resumen

DFINE-ONNX es un repositorio de conversión a formato ONNX de la familia de modelos D-FINE (Detection with Fine-grained Distribution Refinement), una arquitectura de detección de objetos en tiempo real desarrollada originalmente por el grupo de investigación de la Universidad de Ciencia y Tecnología de China (USTC). Este repositorio concreto, publicado por el usuario bukuroo, no introduce cambios en los grafos ni en los pesos: se limita a republicar los ficheros ONNX ya existentes de onnx-community bajo una nomenclatura compatible con la herramienta ezonnx, manteniendo intactos los grafos ONNX y los pesos originales.

El modelo resuelve la tarea de detección de objetos en imágenes, no la generación de texto. Se distribuye en cuatro variantes de tamaño (s, m, l, x) entrenadas sobre el conjunto de datos Objects365, lo que implica un vocabulario de 365 categorías de objetos cotidianos. Es relevante para desarrolladores que necesitan desplegar detección de objetos en producción con licencia permisiva (Apache 2.0) y formato ONNX, lo que facilita su integración en runtimes de inferencia como ONNX Runtime, TensorRT o navegadores mediante WebGPU/WASM.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica, al ser un modelo de visión) ni los idiomas soportados en la información proporcionada. El tamaño del repositorio es de 0,5 GB, lo que da una idea aproximada del peso agregado de las cuatro variantes en precisión completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en transformer con refinamiento de distribución fine-grained); variantes s, m, l, x |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen ficheros ONNX en precisión completa) |
| Idiomas soportados | no disponible (modelo de visión; las etiquetas de clase están en inglés por el dataset Objects365) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos y pesos sin modificar respecto a onnx-community) |

## Arquitectura y entrenamiento

D-FINE es un detector de objetos que combina un backbone y un decoder basado en transformer con una técnica de refinamiento de distribución fine-grained. La innovación principal del trabajo original (publicado por el equipo de USTC) es la formulación de las predicciones de localización como distribuciones de probabilidad que se refinan iterativamente, en lugar de regresar directamente coordenadas, lo que mejora la precisión en los bordes de los objetos. Las cuatro variantes (s, m, l, x) escalan la capacidad del backbone y del decoder.

Los pesos publicados en este repositorio corresponden a modelos entrenados sobre Objects365, un dataset de 365 categorías con aproximadamente 2 millones de imágenes anotadas. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento (no aplica), la composición del dataset más allá de Objects365, ni si se aplicaron técnicas de RLHF/DPO (no aplica a un detector). El repositorio es una republicación: los grafos ONNX y los pesos son idénticos a los de onnx-community; solo cambian los nombres de fichero para compatibilidad con ezonnx.

## Capacidades

- Detección de objetos en imágenes: identifica y localiza instancias de 365 categorías de Objects365 (personas, vehículos, animales, utensilios, etc.) con cajas delimitadoras y puntuaciones de confianza.
- Inferencia en formato ONNX: compatible con ONNX Runtime, TensorRT, OpenVINO y otros runtimes que acepten grafos ONNX.
- Despliegue en navegador: al ser ONNX, puede ejecutarse con onnxruntime-web (WebGPU/WASM) sin backend de Python.
- Cuatro escalas de modelo (s, m, l, x) que permiten ajustar el compromiso entre latencia y precisión.
- No soporta tool calling, function calling, agentes, razonamiento multi-step ni generación de texto: es exclusivamente un modelo de visión por computador.
- No dispone de modo thinking, visión generativa, audio ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Moderación de contenido visual en plataformas: el modelo detecta objetos y personas en imágenes subidas por usuarios para aplicar políticas de contenido; las variantes s y m ofrecen baja latencia para procesar flujos continuos.
- Analítica de vídeo en tiempo real: integrado en un pipeline con ONNX Runtime y un decoder de vídeo, permite contar vehículos o peatones en cámaras de tráfico; la variante l o x se usa cuando la precisión es crítica.
- Automatización de inventario en retail: detección de productos en estanterías a partir de fotografías; Objects365 incluye categorías de utensilios y objetos cotidianos que cubren parte del vocabulario retail.
- Preprocesado para sistemas de OCR o reconocimiento de matrículas: el detector localiza vehículos o regiones de interés antes de pasar la imagen recortada a un modelo especializado.
- Robótica y vehículos autónomos ligeros: detección de obstáculos en tiempo real sobre hardware embebido, gracias al formato ONNX y a la posibilidad de ejecutar con TensorRT o OpenVINO.
- Etiquetado asistido de datasets: uso del modelo para pre-anotar imágenes y acelerar el trabajo de anotación humana; las cajas y clases predichas se revisan y corrigen.
- Aplicaciones web sin backend: despliegue con onnxruntime-web en el navegador para detección de objetos en fotos del usuario, sin enviar imágenes a un servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo pesa 0,5 GB, por lo que cada variante individual en precisión completa ocupa una fracción de ese tamaño (orientativamente entre decenas y pocos cientos de MB según la escala s/m/l/x).
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del repositorio, es plausible que las variantes s y m quepan en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090), pero este dato no está confirmado.
- Cabe en GPU de consumo: probable para las variantes s y m; no confirmado para l y x.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO, onnxruntime-web (WebGPU/WASM), y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Dataset | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DFINE-ONNX (este repo) | Detector D-FINE (s, m, l, x) | Objects365 | Apache 2.0 | ONNX | Hugging Face |
| onnx-community/dfine_*_obj365-ONNX | Detector D-FINE (s, m, l, x) | Objects365 | Apache 2.0 | ONNX | Hugging Face |
| ustc-community/dfine_*_obj365 | Detector D-FINE (s, m, l, x) | Objects365 | Apache 2.0 | PyTorch (safetensors) | Hugging Face |

No se dispone de datos de benchmarks ni de parámetros para comparar el rendimiento frente a alternativas como YOLO u otros detectores; la comparativa se limita a la procedencia y el formato de distribución.

## Limitaciones y advertencias

- Es un modelo de detección de objetos, no un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- El vocabulario está limitado a las 365 categorías de Objects365; objetos fuera de ese conjunto no se detectarán correctamente.
- No se dispone de información sobre sesgos del dataset Objects365 en esta ficha; como todo dataset de imágenes, puede presentar desequilibrios geográficos y culturales.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier detector; no se han publicado métricas de precisión (mAP) en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del dataset Objects365 para el entrenamiento original (no incluida en esta información).
- El repositorio es una republicación sin cambios; la responsabilidad del mantenimiento recae en el autor original (USTC) y en onnx-community.
- No se especifican requisitos de preprocesado (normalización, resolución de entrada) en la información proporcionada; es necesario consultar la model card original o el código de ezonnx.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bukuroo/DFINE-ONNX
- ONNX original variante s: https://huggingface.co/onnx-community/dfine_s_obj365-ONNX/tree/a61e4cdfe4f9d3188a305d91e37dbf38688ffbb8
- ONNX original variante m: https://huggingface.co/onnx-community/dfine_m_obj365-ONNX/tree/f78e69849ffb6dfacbc648b61a11b3af83a06204
- ONNX original variante l: https://huggingface.co/onnx-community/dfine_l_obj365-ONNX/tree/32323e9a0c74b22803a2ad5b315a8fed61801e6a
- ONNX original variante x: https://huggingface.co/onnx-community/dfine_x_obj365-ONNX/tree/8b0ccdfc94d2a405acaaeceade13b6d2b4fccd16
- Modelo upstream variante s: https://huggingface.co/ustc-community/dfine_s_obj365
- Modelo upstream variante m: https://huggingface.co/ustc-community/dfine_m_obj365
- Modelo upstream variante l: https://huggingface.co/ustc-community/dfine_l_obj365
- Modelo upstream variante x: https://huggingface.co/ustc-community/dfine_x_obj365
