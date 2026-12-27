# LibreYOLO/LibreYOLO26m-cls

## Resumen

LibreYOLO26m-cls es el modelo de tamano medio de la familia LibreYOLO26 orientado a clasificacion de imagenes, desarrollado por LibreYOLO. Clasifica imagenes de 224 x 224 pixeles en las 1.000 clases de ImageNet-1K y esta pensado para inferencia en tiempo real, con 7,55 millones de parametros y 2,3 GFLOPs. Su punto fuerte es la relacion precision-latencia: alcanza un 79,9 % de Top-1 en el conjunto de validacion de ImageNet-1K con solo 0,63 ms por imagen en una GPU T4.

El modelo forma parte de una familia completa (tareas de deteccion, segmentacion, pose, orientacion y clasificacion, en cinco escalas de n a xl), lo que permite reutilizar el mismo entorno de ejecucion para distintas tareas de vision por computador. Se distribuye con licencia Apache 2.0 y pesos unicos de 30,5 MB, y su libreria, `libreyolo`, esta disponible a partir de la version 1.10.0.

Su relevancia ahora es pragmatica: dentro del ecosistema YOLO no es habitual encontrar cabezas de clasificacion con pesos abiertos, bajo licencia permisiva y metricas de latencia publicadas por escala, lo que facilita integrar un clasificador rapido en pipelines de vision ya existentes sin salir del mismo framework.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional con backbone HGNetv2 (variante b2) y cabeza de clasificacion de 1.000 clases |
| Parametros totales | 7,55 M (7.550.000) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | No disponible (solo se publican pesos `.pt` en precision sin especificar) |
| Idiomas soportados | No disponible (las etiquetas de clase son de ImageNet-1K) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch / libreria libreyolo); tamano del archivo 30,5 MB |

## Arquitectura y entrenamiento

El modelo emplea un backbone HGNetv2 en configuracion b2, la variante publicada por timm como `hgnetv2_b2.ssld_stage2_ft_in1k` (pesos originales de PaddleClas), seguida de una cabeza de clasificacion para las 1.000 clases de ImageNet-1K. La entrada es de 224 x 224 pixeles. El coste computacional declarado es de 2,3 GFLOPs, lo que sitúa al modelo en la gama media de la familia: entre la variante `s` (3,21 M de parametros, 1,0 GFLOPs) y la `l` (15,58 M de parametros, 5,5 GFLOPs).

El proceso de entrenamiento documentado consta de dos pasos: se parte de los pesos de backbone HGNetv2 b2 preentrenados con el esquema SSLD sobre ImageNet-1K, y a continuacion se realiza un ajuste fino sobre ImageNet-1K para producir este modelo. No se documenta en la informacion disponible el numero de imagenes o tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de regularizacion especificas, aumentado de datos o supervision adicional. Tampoco se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al tratarse de un modelo puramente discriminativo.

## Capacidades

- Clasificacion de imagenes en las 1.000 clases de ImageNet-1K con entrada de 224 x 224 pixeles.
- Inferencia en tiempo real: 0,63 ms por imagen en una GPU T4, segun los datos del autor.
- Integracion nativa con la libreria `libreyolo` (`from libreyolo import LibreYOLO`), con descarga automatica de pesos en el primer uso.
- Capacidad de guardar resultados de prediccion en disco mediante el parametro `save=True` de la API.
- Pertenece a una familia con tareas adicionales (deteccion, segmentacion, pose, orientacion, Objects365) que comparten libreria y convenciones de uso.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, agents ni capacidades multimodales mas alla de la vision.

## Casos de uso

- Clasificacion de imagenes en produccion con requisitos de latencia estrictos: los 0,63 ms por imagen en T4 permiten procesar fotogramas de video a alta cadencia o lotes grandes de imagenes en pipelines de ingest.
- Filtrado y moderacion de contenido visual: clasificar imagenes entrantes en categorias conocidas de ImageNet antes de almacenarlas o reenviarlas a revisores humanos.
- Etiquetado automatico de conjuntos de datos: como preanotador rapido para construir datasets de clasificacion o para entrenar modelos mas pequenos con pseudoetiquetas.
- Triaje en aplicaciones de vision embebida: por su tamano de 7,55 M de parametros y 2,3 GFLOPs cabe en dispositivos con recursos limitados para tareas de reconocimiento generico de objetos y escenas.
- Verificacion previa en sistemas de seguridad y vigilancia: clasificar recortes de imagen extraidos de un detector de objetos para decidir si un objeto detectado pertenece a una clase de interes.
- Busqueda y organizacion de archivos multimedia: indexar una biblioteca de imagenes con etiquetas de ImageNet para busqueda por categoria o agrupacion automatica.
- Evaluacion comparativa de modelos de clasificacion: al pertenecer a una familia con cinco escalas y metricas publicadas, sirve como referencia de latencia y precision en entornos con GPU T4 o equivalentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la tabla de la model card (Top-1 sobre ImageNet-1K val, no verificados de forma independiente):

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| **LibreYOLO26m-cls** | **79,88 (79,9)** | **7,55** | **2,3** | **0,63** |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| LibreYOLO26xl-cls | 84,3 | 35,33 | 13,1 | 2,00 |

Nota: el valor exacto del model-index es 79,88 % de Top-1; la model card lo redondea a 79,9 %. No se han publicado resultados de benchmarks adicionales (por ejemplo, Top-5, FLOPs en otros formatos o evaluaciones con cuantizacion) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 7,55 M de parametros en precision de 32 bits, el modelo ocupa del orden de decenas de MB en memoria, por lo que la VRAM necesaria es minima (dominada por el tamano de lote y las activaciones intermedias).
- GPU recomendadas: el autor publica la latencia medida en NVIDIA T4 (0,63 ms por imagen), lo que confirma compatibilidad con GPUs de gama media de centro de datos.
- Cabida en GPU de consumo: no se publica la latencia en GPUs de consumo, pero por tamano de modelo (7,55 M de parametros, 2,3 GFLOPs) es razonable esperar que quepa con holgura en cualquier GPU de consumo moderna y en muchos aceleradores embebidos; no hay datos que lo confirmen en la informacion disponible.
- Opciones de despliegue: la via documentada es la libreria `libreyolo` (`pip install -U libreyolo`, `LibreYOLO("LibreYOLO26m-cls.pt")`). No se documentan en la informacion disponible formatos de exportacion alternativos como ONNX, TensorRT, GGUF, vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 0,63 ms por imagen en T4 segun el autor; no se publican cifras de throughput (imagenes por segundo) ni de latencia con cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Top-1 ImageNet (%) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| LibreYOLO26m-cls | 7,55 | 79,88 | Apache 2.0 | Hugging Face (LibreYOLO) |
| LibreYOLO26s-cls | 3,21 | 75,4 | Apache 2.0 | Hugging Face (LibreYOLO) |
| LibreYOLO26l-cls | 15,58 | 82,4 | Apache 2.0 | Hugging Face (LibreYOLO) |
| Backbone hgnetv2_b2 (timm) | No disponible | No disponible | No disponible | Hugging Face (timm) |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de clasificacion de terceros (por ejemplo, ni datos de referencia de arquitecturas clasicas tipo ResNet o EfficientNet, ni metricas de latencia en el mismo hardware); cualquier comparacion cuantitativa con modelos ajenos a la familia LibreYOLO26 seria una extrapolacion y no se incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no se documenta ninguna evaluacion de sesgos; el modelo se entrena sobre ImageNet-1K, cuyas categorias y distribucion poblacional condicionan la salida. No se aportan datos sobre rendimiento diferencial por demografia, tipo de imagen o dominio.
- Riesgo de alucinacion: al ser un clasificador discriminativo, no genera texto libre ni contenido factual, por lo que el riesgo de alucinacion se limita a clasificaciones erroneas con alta confianza, especialmente sobre imagenes fuera de dominio.
- Limitacion de idioma y dominio: no aplica el concepto de idioma; la salida se restringe a las 1.000 clases de ImageNet-1K con etiquetas en los pesos originales. Las clases fuera de esa ontologia no se representan.
- Resolucion de entrada fija de 224 x 224 pixeles; no se documenta soporte para resoluciones superiores ni para tareas de deteccion o segmentacion (existen modelos separados en la familia para esas tareas).
- Restricciones de licencia: Apache 2.0 permisiva; se recomienda revisar el archivo `NOTICE` del repositorio por atribuciones de trabajo previo (backbone HGNetv2/PaddleClas y pesos de timm).
- Caveat en produccion: los resultados de benchmarks del model-index estan marcados como `verified: false`; no han sido verificados de forma independiente. El modelo tiene muy pocas descargas y ningun "me gusta" en Hugging Face, y el repositorio se ha publicado recientemente (24 de diciembre de 2026), por lo que la evidencia de uso en produccion es escasa.
- No se documentan formatos de exportacion alternativos ni cuantizaciones soportadas de forma oficial, lo que puede limitar el despliegue en entornos distintos de la libreria `libreyolo`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26m-cls
- Repositorio principal de LibreYOLO en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper y resultados de LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos del backbone base en timm: https://huggingface.co/timm/hgnetv2_b2.ssld_stage2_ft_in1k
- Asset de presentacion del modelo: https://huggingface.co/datasets/LibreYOLO/LibreYOLO26-assets/resolve/main/banner-LibreYOLO26m-cls.png
