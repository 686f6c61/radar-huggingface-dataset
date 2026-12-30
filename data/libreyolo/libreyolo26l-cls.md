# LibreYOLO/LibreYOLO26l-cls

## Resumen

LibreYOLO26l-cls es el modelo grande (variante "l") de la familia LibreYOLO26 orientada a clasificación de imágenes, desarrollado por LibreYOLO y publicado en Hugging Face con licencia Apache 2.0. Clasifica imágenes de entrada de 224 x 224 píxeles en las 1.000 clases de ImageNet-1K y está pensado para escenarios de visión por computador en tiempo real.

El modelo se construye sobre un backbone HGNetv2 (partiendo de los pesos `hgnetv2_b4.ssld_stage2_ft_in1k` publicados por timm) y se afina sobre ImageNet-1K. Con 15,58 millones de parámetros y 5,5 GFLOPs, alcanza un 82,41 % de Top-1 en la validación de ImageNet-1K con una latencia de 1,02 ms en una GPU T4, lo que lo sitúa como la opción intermedia-alta de la gama: por encima de las variantes n, s y m, y por debajo de la xl (84,3 % Top-1).

Su relevancia actual radica en que ofrece un punto de equilibrio entre precisión y coste computacional bajo una licencia permisiva, integrado en la librería `libreyolo` (a partir de la versión 1.10.0) junto con el resto de tareas de la familia (detección, segmentación, pose, orientación y clasificación). El repositorio ocupa 0,1 GB y los pesos `LibreYOLO26l-cls.pt` pesan 62,8 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone HGNetv2 (CNN) para clasificación de imágenes; pesos iniciales `hgnetv2_b4.ssld_stage2_ft_in1k` de timm |
| Parametros totales | 15,58 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen de 224 x 224 píxeles) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (clasificación de imágenes; sin idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (`LibreYOLO26l-cls.pt`, 62,8 MB); librería `libreyolo` |
| FLOPs | 5,5 G |
| Resolucion de entrada | 224 x 224 |
| Clases | 1.000 (ImageNet-1K) |
| Latencia (T4) | 1,02 ms |

## Arquitectura y entrenamiento

LibreYOLO26l-cls es un clasificador de imágenes basado en una red convolucional con backbone HGNetv2. El proceso de entrenamiento documentado por el autor consta de dos pasos: se parte de los pesos `hgnetv2_b4.ssld_stage2_ft_in1k` publicados por timm (correspondientes a PaddleClas) y se afina el modelo sobre ImageNet-1K para obtener el clasificador final. La entrada es una imagen de 224 x 224 píxeles y la salida es una distribución sobre las 1.000 clases de ImageNet.

No se documentan en la información disponible detalles sobre el número de tokens o épocas, la composición exacta del dataset más allá de ImageNet-1K, ni el uso de técnicas como RLHF o DPO (no aplicables a un clasificador de imágenes). Tampoco se describe ninguna innovación técnica específica más allá del propio backbone HGNetv2 y la integración en la familia LibreYOLO26, que comparte arquitectura y metodología entre tareas (detección, segmentación, pose, orientación y clasificación).

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1K con entrada de 224 x 224 píxeles.
- Inferencia en tiempo real: 1,02 ms por imagen en una GPU T4 y 5,5 GFLOPs por inferencia.
- Integración con la librería `libreyolo` mediante la API `LibreYOLO("LibreYOLO26l-cls.pt")`, con opción de guardar resultados (`save=True`).
- Descarga automática de pesos en el primer uso.
- Forma parte de una familia de modelos con variantes de distintos tamaños (n, s, m, l, xl) y tareas (detección, segmentación, pose, orientación, clasificación, Objects365), lo que facilita desplegar un mismo ecosistema para varios pipelines de visión.
- No soporta tool calling, agentes, razonamiento multi-turno ni capacidades multilingües: es exclusivamente un modelo de visión para clasificación.

## Casos de uso

- Clasificación de imágenes en producción a alta velocidad: con 1,02 ms de latencia en T4 y 5,5 GFLOPs, el modelo puede procesar lotes grandes de imágenes en pipelines de servidor para etiquetado automático o enriquecimiento de catálogos.
- Moderación y filtrado de contenido visual: clasificar imágenes entrantes en las 1.000 categorías de ImageNet permite descartar o priorizar contenido antes de un análisis más profundo, con coste computacional bajo.
- Búsqueda y organización de bibliotecas de imágenes: generar etiquetas de clase para indexar grandes colecciones fotográficas y habilitar búsqueda por categoría o filtrado automático.
- Prototipado rápido de sistemas de visión: la API de `libreyolo` y la descarga automática de pesos permiten poner en marcha un clasificador funcional en pocas líneas de código para validar una idea antes de entrenar un modelo propio.
- Preetiquetado para anotación humana: usar las predicciones como etiquetas iniciales en flujos de anotación supervisada, reduciendo el tiempo de revisión manual.
- Selección de modelo en el borde (edge) frente a la variante xl: cuando la precisión de la xl (84,3 %) no es imprescindible, la variante l ofrece 82,4 % con 15,58 M de parámetros y 1,02 ms en T4, adecuada para dispositivos con recursos limitados.
- Clasificación dentro de un pipeline multimodal: usar el modelo como etapa de reconocimiento de objetos o escenas antes de pasar el resultado a un modelo de lenguaje o a un sistema de decisión.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Modelo | Top-1 (%) | Params (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,41 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

El dato oficial del model-index para LibreYOLO26l-cls es 82,41 % de Top-1 en ImageNet-1K val (marcado como `verified: false`). La tabla anterior muestra la comparación interna de la familia. No se han publicado en la información disponible resultados frente a modelos externos (ResNet, EfficientNet, ConvNeXt, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 62 MB de pesos más activaciones para entrada 224 x 224; en la práctica cabe en cualquier GPU consumer con varios GB de VRAM. No se dispone de cifras oficiales de VRAM para cuantizaciones (no disponibles).
- GPU recomendadas: el autor reporta latencias en T4 (1,02 ms). Por tamaño y FLOPs, el modelo es apto para GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como para GPUs de servidor (A100, H100) donde el rendimiento vendrá limitado por el throughput de lotes.
- Cabe en GPU consumer: sí, con 15,58 M de parámetros y 62,8 MB de pesos es viable en cualquier GPU consumer moderna e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: la vía documentada es la librería `libreyolo` (`pip install -U libreyolo`, API `LibreYOLO`). No se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este tipo de modelo). El formato de pesos es `.pt`.
- Latencia y throughput: 1,02 ms por imagen en T4 según el autor. El throughput en lote no está documentado (no disponible).

## Comparativa con modelos similares

| Modelo | Params (M) | Top-1 (%) | FLOPs (G) | Latencia T4 (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| LibreYOLO26l-cls | 15,58 | 82,41 | 5,5 | 1,02 | Apache 2.0 | Hugging Face (LibreYOLO) |
| LibreYOLO26m-cls | 7,55 | 79,9 | 2,3 | 0,63 | Apache 2.0 | Hugging Face (LibreYOLO) |
| LibreYOLO26xl-cls | 35,33 | 84,3 | 13,1 | 2,00 | Apache 2.0 | Hugging Face (LibreYOLO) |
| Modelos externos (ResNet, EfficientNet, ConvNeXt) | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la propia familia LibreYOLO26 porque la información proporcionada no incluye datos de benchmarks de modelos externos. Dentro de la familia, la variante l ocupa la posición intermedia-alta: duplica parámetros y FLOPs respecto a la m a cambio de +2,5 puntos de Top-1, y ofrece 2,4 puntos menos que la xl con menos de la mitad de parámetros.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgos en la información disponible; al entrenarse sobre ImageNet-1K hereda las limitaciones de clases y distribución de ese dataset.
- Riesgo de alucinación: un clasificador no genera texto, pero sí puede asignar con alta confianza una clase incorrecta en imágenes fuera de distribución o ambiguas; conviene calibrar umbrales en producción.
- Limitaciones de contexto o idioma: no aplica idioma (modelo de visión). La entrada está fijada a 224 x 224 píxeles y las clases se limitan a las 1.000 de ImageNet-1K; no reconoce categorías fuera de ese conjunto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; los créditos de trabajos previos figuran en el fichero `NOTICE` del repositorio.
- Caveat de producción: el resultado de 82,41 % Top-1 está marcado como `verified: false` en el model-index, es decir, es un dato declarado por el autor sin verificación independiente. La latencia de 1,02 ms corresponde a una GPU T4 y no debe extrapolarse sin medir en el hardware objetivo.
- No se documentan tipos de cuantización soportados ni integraciones con runtimes de inferencia distintos de `libreyolo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (libreyolo26): https://github.com/LibreYOLO/libreyolo26
- Documentación de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rápido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Colección de todos los modelos LibreYOLO26: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos base en timm: https://huggingface.co/timm/hgnetv2_b4.ssld_stage2_ft_in1k
- Dataset ImageNet-1K: https://huggingface.co/datasets/ILSVRC/imagenet-1k
- Cita (DOI): https://doi.org/10.5281/zenodo.25725781
