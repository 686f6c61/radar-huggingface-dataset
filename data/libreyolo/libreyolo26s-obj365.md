# LibreYOLO/LibreYOLO26s-obj365

## Resumen

LibreYOLO26s-obj365 es el detector de objetos de tamano "small" de la familia LibreYOLO26, preentrenado sobre el conjunto Objects365 v2 con sus 365 clases. Lo desarrolla LibreYOLO (autor del proyecto: Xuban Ceccon) y se distribuye como checkpoint de partida para ajuste fino (fine-tuning) sobre datos propios, no como detector listo para las 80 clases de COCO: para ese caso el autor remite a LibreYOLO26s, afinado desde este mismo modelo.

El modelo opera con entradas de 640 x 640 pixeles y requiere 9,30 millones de parametros y 28,1 GFLOPs por inferencia, lo que lo situa en el rango de deteccion en tiempo real sobre GPU de consumo. Su relevancia practica es doble: por un lado ofrece una linea de modelos Apache 2.0 (frente a licencias mas restrictivas en el ecosistema YOLO clasico) y, por otro, Objects365 v2 aporta 365 categorias y una cobertura de objetos mucho mas amplia que COCO, lo que lo convierte en una base de preentrenamiento mas rica para dominios especificos.

La ficha se publica en diciembre de 2026, con la libreria `libreyolo` (disponible desde la version 1.10.0) y pesos en formato `.pt` de 37,7 MB. El repo pesa 0,0 GB y las descargas registradas en el momento de la consulta son 185.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO de una etapa (familia LibreYOLO26) con backbone HGNetv2 |
| Parametros totales | 9,30 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 640 x 640 px |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch), 37,7 MB; SHA-256 `f1715a29c3c7e0352ae177a2680e7584239a88c8de515cc424bc194c45126f3b` |

Otros datos tecnicos: 28,1 GFLOPs, 365 clases (Objects365 v2), libreria `libreyolo` >= 1.10.0, pipeline `object-detection`.

## Arquitectura y entrenamiento

LibreYOLO26s-obj365 es un detector YOLO de una sola etapa con backbone HGNetv2. El backbone no se entrena desde cero: parte del checkpoint de Objects365 de D-FINE, `dfine_m_obj365.pth`, que a su vez arranca de pesos de PaddleClas entrenados en ImageNet. Sobre esa inicializacion, LibreYOLO entrena el detector completo sobre Objects365 v2 para producir este modelo. La resolucion de entrada es de 640 x 640 pixeles.

No se han detallado en la informacion disponible el numero de tokens/imagenes vistas, la composicion exacta del dataset, el numero de epocas, las recetas de aumento de datos ni si hubo etapas de destilacion o ajuste posteriores. Tampoco se describen innovaciones tecnicas especificas de la arquitectura LibreYOLO26 mas alla de la familia YOLO de una etapa y el backbone HGNetv2. El modelo esta pensado como checkpoint base de fine-tuning, y el propio autor indica que LibreYOLO26s (80 clases COCO) se obtuvo afinando desde este checkpoint.

## Capacidades

- Deteccion de objetos en tiempo real con 365 clases de Objects365 v2 sobre imagenes de 640 x 640 px.
- Salida de cajas delimitadoras (bounding boxes) con sus puntuaciones de confianza y etiquetas de clase.
- Preentrenamiento para ajuste fino en datasets propios con la API `model.train(data="dataset.yaml", epochs=100)` de la libreria `libreyolo`.
- Base para derivar modelos de la familia: el autor indica que LibreYOLO26s (COCO) se afinó desde este checkpoint.
- Familia LibreYOLO26 relacionada con tareas adicionales: segmentacion (mask mAP), pose (keypoint mAP), deteccion orientada/rotada (rotated mAP) y clasificacion (top-1), en tamanos n, s, m, l y xl.
- No soporta generacion de texto, razonamiento, tool calling, agentes, capacidades multilingues ni vision multimodal en el sentido de VLM: es un detector puro.

## Casos de uso

- Fine-tuning para deteccion de categorias de dominio especifico: al estar preentrenado sobre 365 clases de Objects365 v2 (mucho mas amplias que las 80 de COCO), sirve de punto de partida para entrenar detectores de inventario, equipamiento industrial o productos con pocas imagenes etiquetadas, reduciendo el coste de anotacion.
- Vigilancia y control de accesos: con 28,1 GFLOPs y 9,30 M de parametros cabe en GPU de consumo, lo que permite procesar varios flujos de video a resolucion 640 x 640 en tiempo real tras afinar con las clases de interes.
- Inspeccion visual en linea de fabricacion: el modelo puede afinarse para detectar defectos o componentes, y su tamano reducido permite desplegarlo en estaciones de borde junto a la camara.
- Deteccion en vehiculos y robots (ADAS, reparto autonomo, drones): la baja huella de computo (9,30 M de parametros) y la licencia Apache 2.0 facilitan la integracion en sistemas embebidos y productos comerciales.
- Analisis de imagen en comercio minorista: deteccion de productos y elementos de tienda tras ajuste fino; la base de 365 clases de Objects365 ahorra el entrenamiento de representaciones visuales generales.
- Automatizacion de anotacion y preetiquetado de datasets: usar el modelo para generar cajas candidatas sobre imagenes nuevas antes de la revision humana, acelerando la construccion de datasets de entrenamiento propios.
- Pipeline de investigacion comparativa de detectores: como checkpoint reproducible (SHA-256 publicado, pesos abiertos, Apache 2.0) para comparar estrategias de preentrenamiento Objects365 frente a COCO en el mismo presupuesto de computo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre Objects365 v2 val. El autor advierte de que estas puntuaciones no son comparables con las de COCO.

| Modelo | Box mAP 50:95 | Box mAP 50 | Parametros (M) | FLOPs (G) |
|---|---:|---:|---:|---:|
| LibreYOLO26n-obj365 | 21,7 | 30,6 | 3,46 | 9,1 |
| **LibreYOLO26s-obj365** | **30,83** | **41,0** | **9,30** | **28,1** |
| LibreYOLO26m-obj365 | 32,9 | 43,1 | 12,53 | 39,6 |
| LibreYOLO26l-obj365 | 37,5 | 48,4 | 31,67 | 96,4 |
| LibreYOLO26xl-obj365 | 40,6 | 51,6 | 55,50 | 175,3 |

El valor de 30,83 en Box mAP 50:95 es el que aparece en el `model-index` de la model card; la tabla del README lo redondea a 30,8. No se han publicado otros resultados de benchmarks (por ejemplo MMLU, HumanEval o GSM8K no son aplicables a un detector) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion. Con 9,30 M de parametros en FP32 (~37 MB de pesos) y entradas de 640 x 640, el consumo dominante es de activaciones; es un modelo que cabe con holgura en cualquier GPU de consumo actual.
- GPU recomendadas: no se especifican en la informacion disponible. Por volumen de computo (28,1 GFLOPs por imagen) el modelo esta disenado para ejecucion en tiempo real en GPU de gama media y de consumo (categorias tipo RTX 3060/4060 o superiores) y tambien en aceleradores de borde; para entrenamiento a gran escala serian preferibles A100/H100 o similares, aunque el autor no publica cifras.
- GPU de consumo: si cabe; no hay datos oficiales de que modelos concretos estan soportados ni de latencias medidas.
- Opciones de despliegue: la libreria oficial `libreyolo` (ejecucion con `LibreYOLO("LibreYOLO26s-obj365.pt")` y entrenamiento con `model.train(...)`). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Metrica Objects365 v2 | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LibreYOLO26s-obj365 | 9,30 M (28,1 GFLOPs) | 640 x 640 | Box mAP 50:95 30,83 | Apache 2.0 | Hugging Face, libreria `libreyolo` |
| LibreYOLO26n-obj365 | 3,46 M (9,1 GFLOPs) | 640 x 640 | Box mAP 50:95 21,7 | Apache 2.0 | Hugging Face |
| LibreYOLO26m-obj365 | 12,53 M (39,6 GFLOPs) | 640 x 640 | Box mAP 50:95 32,9 | Apache 2.0 | Hugging Face |
| LibreYOLO26l-obj365 | 31,67 M (96,4 GFLOPs) | 640 x 640 | Box mAP 50:95 37,5 | Apache 2.0 | Hugging Face |
| D-FINE (`dfine_m_obj365.pth`) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (Peterande/D-FINE) |
| Otros detectores preentrenados en Objects365 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a la propia familia LibreYOLO26, para la que si hay datos publicos comparables en la misma metrica y dataset. No hay en la informacion disponible resultados de otros detectores (por ejemplo, modelos YOLO de terceros u otros preentrenamientos Objects365) medidos sobre Objects365 v2 val, de modo que no se incluyen cifras.

## Limitaciones y advertencias

- Las puntuaciones de Objects365 v2 no son comparables con las de COCO; no deben usarse para extrapolar rendimiento en las 80 clases de COCO. Para ese caso el autor recomienda LibreYOLO26s, afinado desde este checkpoint.
- El modelo es un checkpoint de partida para fine-tuning: sin ajuste, su utilidad para clases distintas de las 365 de Objects365 v2 es limitada.
- Los resultados de mAP estan declarados por el autor y no verificados de forma independiente.
- No hay datos sobre sesgos, calidad por clase, rendimiento en imagenes de baja luz, oclusiones o categorias poco representadas en Objects365 v2; no se documentan analisis de robustez.
- No se ofrece informacion sobre cuantizacion, exportacion a formatos de despliegue (ONNX, TensorRT) ni metricas de latencia, lo que anade trabajo de integracion para entornos de produccion.
- La licencia Apache 2.0 permite uso comercial y modificacion, siempre que se conserven avisos de licencia y NOTICE con las atribuciones de los trabajos base; en la informacion disponible aparece solo como "Apache 2.0", por lo que conviene revisar el NOTICE del repositorio para las condiciones de atribucion exactas.
- El peso del checkpoint es de solo 37,7 MB, pero el repo indicado tiene un tamano de 0,0 GB; verificar la integridad del archivo frente al SHA-256 publicado al desplegar en produccion.
- No se especifica la version exacta de la libreria `libreyolo` recomendada para cada funcionalidad mas alla de "disponible desde 1.10.0".

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreYOLO26s-obj365
- Repositorio principal en GitHub: https://github.com/LibreYOLO/libreyolo
- Repositorio del paper/proyecto LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Documentacion de LibreYOLO26: https://www.libreyolo.com/docs/models/libreyolo26
- Notebook de inicio rapido (Colab): https://colab.research.google.com/github/LibreYOLO/libreyolo26/blob/main/notebooks/quickstart.ipynb
- Coleccion de todos los modelos LibreYOLO26 en Hugging Face: https://huggingface.co/collections/LibreYOLO/libreyolo26-6b2d1d32b6c4721f06db6f80
- Modelo 80 clases COCO (afinado desde este checkpoint): https://huggingface.co/LibreYOLO/LibreYOLO26s
- Modelos de la misma familia en Objects365: https://huggingface.co/LibreYOLO/LibreYOLO26n-obj365 , https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365 , https://huggingface.co/LibreYOLO/LibreYOLO26l-obj365 , https://huggingface.co/LibreYOLO/LibreYOLO26xl-obj365
- Checkpoint base D-FINE Objects365: https://huggingface.co/Peterande/D-FINE/blob/main/dfine_m_obj365.pth
- DOI del proyecto LibreYOLO26 (Zenodo): https://doi.org/10.5281/zenodo.25725781
