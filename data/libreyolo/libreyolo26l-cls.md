# LibreYOLO/LibreYOLO26l-cls

## Resumen

LibreYOLO26l-cls es el modelo de clasificación de imágenes de tamano grande (variante "l") de la familia LibreYOLO26, desarrollada por LibreYOLO y publicada bajo licencia Apache 2.0. Clasifica imágenes de entrada de 224 x 224 píxeles en las 1.000 clases de ImageNet-1K, con una precisión Top-1 declarada de 82,41 %. Emplea una arquitectura de red neuronal convolucional basada en el backbone HGNetv2 (variante b4) y se distribuye a través de la librería propia `libreyolo`, con un peso de 62,8 MB en formato `.pt`.

Su relevancia radica en que ofrece una alternativa de código abierto y licencia permisiva (Apache 2.0) para clasificación de imágenes en tiempo real, con un coste computacional muy bajo: 15,58 millones de parámetros, 5,5 GFLOPs y 1,02 ms por inferencia en una GPU NVIDIA T4. Forma parte de un ecosistema coherente de modelos LibreYOLO26 que cubre detección, segmentación, pose, orientación y clasificación en cinco escalas (n, s, m, l, xl), lo que facilita escalar entre precisión y latencia dentro de un mismo framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con backbone HGNetv2 (variante b4), tarea de clasificación |
| Parametros totales | 15,58 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (visión por computador; entrada de imagen 224 x 224 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión); etiquetas de clase en inglés derivadas de ImageNet-1K |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, 62,8 MB; SHA-256 `9a555779479436bdab3920a730ca164ca104dbc6d228ec6e39b9ec90b9301a4c`) |
| Coste computacional | 5,5 GFLOPs |
| Latencia de referencia | 1,02 ms en NVIDIA T4 |
| Entrada | Imagen RGB de 224 x 224 píxeles |
| Salida | 1.000 clases de ImageNet-1K |

## Arquitectura y entrenamiento

El modelo utiliza un backbone convolucional HGNetv2 en su variante `b4`, que parte de los pesos preentrenados `hgnetv2_b4.ssld_stage2_ft_in1k` de PaddleClas, tal y como los publica la librería `timm`. Sobre ese backbone se realizó un ajuste fino (fine-tuning) sobre ImageNet-1K para obtener el clasificador final. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión puramente supervisado. Tampoco se detalla el número de épocas, la estrategia de aumento de datos ni el esquema de optimización empleados en el ajuste fino.

La arquitectura es puramente convolucional, sin componentes de atención ni mecanismos MoE, lo que explica su bajo coste computacional (5,5 GFLOPs para 15,58 M de parámetros) y su idoneidad para inferencia en tiempo real. El modelo se distribuye con el paquete `libreyolo` (a partir de la versión 1.10.0), que expone una API de alto nivel (`LibreYOLO("LibreYOLO26l-cls.pt")`) y descarga los pesos en el primer uso. La metodología completa se documenta en el repositorio del paper de LibreYOLO26, aunque no se han encontrado detalles adicionales sobre el proceso de entrenamiento en la información disponible.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K con una única etiqueta predicha por imagen.
- Inferencia en tiempo real: 1,02 ms por imagen en NVIDIA T4, adecuada para pipelines de vídeo o procesamiento por lotes de alta tasa.
- Entrada de imagen fija de 224 x 224 píxeles; no soporta resoluciones arbitrarias sin reescalado previo.
- Integración con la librería `libreyolo`, con carga del modelo, inferencia y guardado de resultados (`save=True`) en una sola llamada.
- Compatibilidad con el ecosistema LibreYOLO26, que permite combinar este clasificador con modelos de detección, segmentación, pose y orientación de la misma familia.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni procesamiento de lenguaje natural: es exclusivamente un modelo de visión.
- No se documenta soporte multilingüe ni capacidades multimodales (audio, vídeo o texto).

## Casos de uso

- Moderación de contenido en plataformas de imágenes: clasificar automáticamente cada imagen subida en una de las 1.000 categorías de ImageNet para enrutarla a revisión humana o aplicar políticas por categoría, con 1,02 ms por imagen en T4 para absorber picos de tráfico.
- Etiquetado masivo de datasets: preclasificar millones de imágenes antes de un etiquetado fino o de un entrenamiento supervisado, reduciendo el coste de anotación manual al filtrar por clase.
- Clasificación en tiempo real en sistemas de visión embebida: con 5,5 GFLOPs y 15,58 M de parámetros, el modelo cabe en GPUs de borde y en tarjetas consumer para tareas de inspección o control de calidad en línea de producción.
- Búsqueda y organización de bibliotecas de imágenes: generar etiquetas de clase para un catálogo fotográfico y habilitar filtros o búsquedas por categoría sin coste de inferencia apreciable.
- Pipeline de preprocesado en sistemas de detección: usar la etiqueta de clase como señal previa para seleccionar el modelo de detección o segmentación adecuado dentro de la familia LibreYOLO26, evitando ejecutar detectores innecesarios.
- Clasificación de productos en comercio electrónico: asignar categorías ImageNet a imágenes de catálogo como paso inicial de una taxonomía propia, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones.
- Prototipado rápido en investigación: punto de partida con pesos preentrenados y permiso de uso comercial para experimentos de clasificación con fine-tuning sobre dominios específicos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la validación de ImageNet-1K:

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| **LibreYOLO26l-cls** | **82,4** | **15,58** | **5,5** | **1,02** |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

El dato oficial del model-index para LibreYOLO26l-cls es Top-1 = 82,41 % en ImageNet-1K val (no verificado). No se han publicado resultados de benchmarks frente a modelos de otras familias en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 15,58 M de parámetros y 62,8 MB de pesos en precisión nativa, la huella es inferior a 1 GB en la mayoría de configuraciones.
- GPU de referencia del autor: NVIDIA T4, con 1,02 ms por inferencia.
- Cabe en GPU consumer: sí, por su reducido tamano (62,8 MB de pesos) es apto para tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas con soporte CUDA.
- Opciones de despliegue: la librería oficial `libreyolo` (versión 1.10.0 o superior). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje ni distribuirse en GGUF.
- Latencia y throughput: 1,02 ms por imagen en T4 según el autor; no se proporcionan cifras de throughput por lotes ni latencias en otras GPU.

## Comparativa con modelos similares

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | Latencia T4 (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 | Apache 2.0 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 | Apache 2.0 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 | Apache 2.0 |

No se dispone de datos en la información proporcionada para comparar frente a clasificadores de otras familias (por ejemplo, modelos de `timm` o clasificadores tipo ResNet o ConvNeXt); por tanto, la comparativa se limita a las variantes de la propia familia LibreYOLO26. Frente a la variante `m`, el modelo `l` gana 2,5 puntos de Top-1 a cambio de duplicar los parámetros y multiplicar por 2,4 los FLOPs; frente a la `xl`, pierde 1,9 puntos de Top-1 pero reduce a la mitad los parámetros y casi a la mitad la latencia.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre ImageNet-1K, hereda los sesgos de ese dataset en cuanto a distribución de clases, sesgos geográficos y de representación; no se documenta un análisis de sesgo específico.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificación errónea cuando la imagen no pertenece a ninguna de las 1.000 clases de ImageNet-1K, ya que el modelo siempre asigna una etiqueta.
- Limitación de dominio: el modelo solo reconoce las 1.000 clases de ImageNet-1K; no es un clasificador de propósito general ni admite clases personalizadas sin reentrenamiento o fine-tuning.
- Resolución fija de entrada (224 x 224 píxeles): imágenes con detalles finos o resoluciones muy superiores pueden perder información relevante al reescalarse.
- Restricciones de licencia: los pesos se publican bajo Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las obligaciones estándar de la licencia; las créditos de trabajos previos se recogen en el fichero NOTICE.
- Caveat de producción: los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`) en el model-index; conviene reproducirlos en el entorno objetivo antes de fijar expectativas de precisión o latencia.
- Dependencia de la librería `libreyolo` (a partir de 1.10.0) para la carga y la inferencia; no se documentan formatos alternativos de exportación (ONNX, TensorRT, CoreML) en la información disponible.
- No se especifican requisitos de cuantización ni compatibilidad con formatos GGUF u ONNX; cualquier optimización de despliegue distinta de la ruta oficial queda fuera de lo documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentación de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido: https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de modelos en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos preentrenados del backbone HGNetv2: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
- Dataset de referencia ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
