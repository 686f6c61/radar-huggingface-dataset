# LibreYOLO/LibreYOLO26xl-cls

## Resumen

LibreYOLO26xl-cls es el modelo de mayor tamano de la familia LibreYOLO26 especializada en clasificacion de imagenes. Lo desarrolla LibreYOLO (con Xuban Ceccon como autor en la citacion) y reconoce las 1.000 clases de ImageNet-1K a partir de entradas de 224 x 224 pixeles. Forma parte de una familia que cubre deteccion, segmentacion, pose, orientacion y clasificacion, con una API unificada mediante la libreria `libreyolo`.

Se trata de una red convolucional de tipo YOLO con backbone HGNetv2, con 35,33 millones de parametros y 13,1 GFLOPs por imagen. En la validacion de ImageNet-1K declara un 84,3 % de Top-1 y un tiempo de inferencia de 2,00 ms en una GPU T4, lo que lo situa como la variante de maxima precision de su escala dentro de la familia.

Su relevancia practica radica en que ofrece pesos abiertos bajo licencia Apache 2.0 con un coste computacional bajo para clasificacion en tiempo real, sin depender de frameworks cerrados. Aunque el modelo se creo el 24 de diciembre de 2026, ya dispone de integracion en `libreyolo` desde la version 1.10.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO con backbone HGNetv2 |
| Parametros totales | 35,33 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), fichero `LibreYOLO26xl-cls.pt` de 142,2 MB |
| Tarea | Clasificacion de imagenes (1.000 clases de ImageNet-1K) |
| Entrada | Imagen 224 x 224 pixeles |
| FLOPs | 13,1 GFLOPs |
| Latencia | 2,00 ms en GPU T4 |
| Tamano del repositorio | 0,1 GB |
| Libreria | `libreyolo` (requiere version 1.10.0 o superior) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura convolucional de la familia YOLO orientada a clasificacion, con un backbone HGNetv2. No hay componente de atencion ni de estado recurrente documentado en la informacion disponible; la inferencia se realiza en un unico paso directo sobre la imagen de entrada de 224 x 224. El modelo cuenta con 35,33 millones de parametros y un coste de 13,1 GFLOPs, valores que lo convierten en la malla mas grande de la serie de clasificacion.

El entrenamiento parte de los pesos `hgnetv2_b5.ssld_stage2_ft_in1k` de PaddleClas, publicados por `timm`, y se afina sobre ImageNet-1K (ILSVRC/imagenet-1k) para obtener el clasificador final. No se detalla en la informacion disponible el numero de tokens o imagenes vistas, la composicion exacta del dataset mas alla de ImageNet-1K, ni si se aplicaron tecnicas de RLHF/DPO (improcedente en clasificacion) u otras tecnicas de refinamiento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet-1K con entrada de 224 x 224 pixeles.
- Reconocimiento de imagen orientado a tiempo real (2,00 ms por imagen en T4).
- Inferencia directa desde Python mediante `from libreyolo import LibreYOLO`, con descarga automatica de pesos en el primer uso.
- Forma parte de una familia con variantes de deteccion, segmentacion, pose, orientacion y clasificacion que comparten API y escala de mallas (n, s, m, l, xl).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision por lenguaje natural ni audio en la informacion disponible.

## Casos de uso

- Inspeccion visual en linea de produccion: clasificar productos o componentes en cinta transportadora con 2,00 ms por imagen en T4, lo que permite procesar miles de imagenes por segundo en una sola GPU y detectar categorias defectuosas.
- Clasificacion de imagenes medicas o biologicas en preprocesado: usar el modelo como filtro de primer nivel para asignar imagenes a categorias amplias antes de modelos especializados, aprovechando su licencia Apache 2.0 para integrarlo en pipelines internos.
- Moderacion de contenido basada en imagen: clasificar en tiempo real las categorias relevantes de ImageNet en flujos de subida de usuarios; su latencia en T4 (2,00 ms) permite aplicar la clasificacion sincronamente antes de aceptar el contenido.
- Etiquetado automatico de conjuntos de datos propios: inicializar anotaciones con las clases de ImageNet-1K y revision humana posterior, reduciendo el coste de anotacion en proyectos de vision.
- Sistemas embebidos y de borde con GPU: con 13,1 GFLOPs y 35,33 millones de parametros, la variante xl puede ejecutarse en placas con aceleracion grafica (Jetson, GPUs de borde) para clasificacion en camaras de vigilancia, drones o robots moviles.
- Recuperacion y organizacion de catalogos de imagenes: clasificar archivos historicos por categoria para construir indices de busqueda visual o taxonomias automaticas, apoyandose en la integracion con la libreria `libreyolo` y el formato `.pt` obtenido de Hugging Face.
- Comparativa interna de arquitecturas de clasificacion: usar las cinco escalas de la serie (n a xl) como referencia para seleccionar el equilibrio entre precision y latencia, con la tabla oficial de Top-1 frente a latencia en T4 publicada en la model card.

## Benchmarks y rendimiento

Resultados declarados por el autor (el campo `verified` es `false` en el model-index). Top-1 sobre ImageNet-1K y comportamiento de la familia LibreYOLO26-cls:

| Modelo | Top-1 (%) | Parametros (M) | FLOPs (G) | T4 (ms) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-cls | 73,4 | 2,87 | 0,6 | 0,34 |
| LibreYOLO26s-cls | 75,4 | 3,21 | 1,0 | 0,39 |
| LibreYOLO26m-cls | 79,9 | 7,55 | 2,3 | 0,63 |
| LibreYOLO26l-cls | 82,4 | 15,58 | 5,5 | 1,02 |
| **LibreYOLO26xl-cls** | **84,3** | **35,33** | **13,1** | **2,00** |

Las cifras son de validacion sobre ImageNet-1K (ILSVRC/imagenet-1k) y no estan verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 35,33 M de parametros en `.pt` (142,2 MB en pesos de media, probablemente FP16/BF16), el modelo cabe holgadamente en GPU con 2 GB o mas de VRAM; a FP32 ocuparia aproximadamente 141 MB solo en pesos.
- GPU recomendadas: se reporta latencia de 2,00 ms en NVIDIA T4, por lo que una T4 es suficiente. GPUs de gama alta (A100, H100, RTX 4090) implican latencias previsiblemente menores, aunque no se han publicado cifras concretas.
- Cabida en GPU de consumo: si, cualquier GPU de consumo actual (por ejemplo RTX 3060 o superiores) puede alojar los 142,2 MB de pesos; la latencia exacta no esta documentada.
- Opciones de despliegue: `libreyolo` (API oficial de Python), con carga directa del fichero `LibreYOLO26xl-cls.pt`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un clasificador convolucional). Se publica un notebook de inicio rapido en Colab.
- Latencia y throughput: 2,00 ms por imagen en T4 (la model card menciona 2,00 ms; el resto de mallas van de 0,34 ms a 1,02 ms). El throughput no se publica de forma directa, pero a 2,00 ms por imagen el techo teorico en una T4 ronda las 500 imagenes por segundo por lote, segun el batching efectivo.

## Comparativa con modelos similares

No se proporcionan datos de modelos de referencia en la informacion disponible, por lo que la comparacion externa se limita a la familia LibreYOLO26-cls documentada:

| Modelo | Parametros (M) | Top-1 (%) | Latencia T4 (ms) | Licencia |
|---|---:|---:|---:|---|
| LibreYOLO26n-cls | 2,87 | 73,4 | 0,34 | Apache 2.0 |
| LibreYOLO26l-cls | 15,58 | 82,4 | 1,02 | Apache 2.0 |
| **LibreYOLO26xl-cls** | **35,33** | **84,3** | **2,00** | **Apache 2.0** |

No hay comparativa con ResNet, EfficientNet u otras familias de clasificacion en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo cubre las 1.000 clases de ImageNet-1K; cualquier categoria fuera de ese vocabulario se asignara a una clase cercana, con riesgo de error.
- La entrada esta fijada a 224 x 224 pixeles, lo que reduce la informacion disponible en imagenes de alta resolucion con detalles pequenos.
- La precision reportada (84,3 % Top-1) es un resultado declarado por el autor y no verificado de forma independiente; cabe esperar variaciones en dominios distintos de ImageNet.
- No hay informacion sobre sesgos por grupo demografico, iluminacion, oclusion ni distribucion del dominio de entrenamiento; el rendimiento puede degradarse en entornos de produccion distintos de las imagenes web de ImageNet.
- No se documenta calibracion de confianza ni umbral de rechazo; en produccion conviene validar con un conjunto propio antes de usar las etiquetas como verdaderas.
- La licencia Apache 2.0 permite uso comercial, pero el NOTICE incluye creditos a trabajos de terceros (PaddleClas, `timm`, HGNetv2) cuyos terminos deben revisarse antes de redistribuir.
- No se documentan tipos de cuantizacion ni formatos optimizados (ONNX, TensorRT, GGUF), de modo que una cuantizacion a INT8 requeriria conversion manual y validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26xl-cls
- Repositorio GitHub de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper (LibreYOLO26): https://github.com/LibreYOLO/libreyolo26
- Documentacion de modelos LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Pesos base HGNetv2 en `timm`: https://huggingface.co/timm/hgnetv2_b5.ssld_stage2_ft_in1k
- Dataset: ILSVRC/imagenet-1k
- Cita: DOI 10.5281/zenodo.25725781
