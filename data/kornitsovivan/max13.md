# kornitsovivan/max13

## Resumen

`kornitsovivan/max13` es un modelo de deteccion de objetos publicado en Hugging Face por el usuario kornitsovivan, orientado especificamente a la deteccion de elementos de estaciones de servicio: surtidores de combustible (petrol pump), mangueras (petrol hose), marquesinas (roof canopy) y paneles de precios (price board). El repositorio contiene unicamente un fichero de pesos en formato ONNX, un script de inferencia en Python (`miner.py`) y un fichero de configuracion de despliegue (`chute_config.yml`), lo que indica un modelo empaquetado para servir en produccion mas que para entrenamiento o investigacion abierta.

La informacion disponible es extremadamente limitada: no se publica arquitectura base, numero de parametros, resolucion de entrada, tamano del dataset de entrenamiento ni resultados de evaluacion. El repositorio tiene un tamano de 0.0 GB reportado y cero descargas y likes en el momento de la consulta, lo que sugiere un modelo de uso privado o muy reciente. La licencia AGPL-3.0 es relevante porque impone obligaciones copyleft fuertes si se expone el modelo como servicio en red.

Por tanto, esta ficha se limita a documentar lo que el autor declara explicitamente y marca como "no disponible" todo aquello que no consta en la model card. No debe interpretarse como una evaluacion tecnica del rendimiento del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de deteccion de objetos exportada a ONNX; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye directamente en ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; las clases estan etiquetadas en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |
| Clases detectadas | petrol pump, petrol hose, roof canopy, price board |
| Entrada de inferencia | lotes de imagenes via `Miner(path).predict_batch(batch_images, offset, n_keypoints)` |
| Ficheros del repo | `weights.onnx`, `miner.py`, `chute_config.yml` |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna. El unico dato tecnico es que el modelo se distribuye como grafo ONNX, lo que permite inferencia portable en CPU, GPU y aceleradores compatibles con ONNX Runtime. El script `miner.py` expone una clase `Miner` con un metodo `predict_batch(batch_images, offset, n_keypoints)`, lo que sugiere un pipeline de deteccion por lotes con parametros de desplazamiento y numero de keypoints; esto es coherente con un detector de objetos por keypoints o con post-procesado configurable, pero el autor no lo detalla.

No consta el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de aumento de datos, destilacion o ajuste fino. Tampoco se documenta si el modelo parte de un backbone preentrenado (por ejemplo, un detector tipo YOLO, DETR o similar) ni si se realizo validacion cruzada. El fichero `chute_config.yml` parece describir la imagen de servicio para despliegue, pero su contenido no se ha publicado en la model card.

## Capacidades

- Deteccion de objetos en imagenes para cuatro clases especificas de estaciones de servicio: surtidores, mangueras, marquesinas y paneles de precios.
- Inferencia por lotes mediante `predict_batch`, adecuada para procesar flujos de imagenes de camaras o lotes de ficheros.
- Salida con keypoints o puntos de referencia configurables mediante el parametro `n_keypoints` (segun la firma del metodo).
- Despliegue portable via ONNX Runtime en multiples plataformas.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues.

## Casos de uso

- Monitorizacion de precios en estaciones de servicio: el modelo detecta el panel de precios (price board) para que un pipeline OCR posterior extraiga los importes y se comparen entre estaciones.
- Inventario automatico de surtidores y mangueras: a partir de imagenes de camaras fijas, el detector localiza cada surtidor y su manguera para verificar que no falta ningun elemento o que no hay mangueras sueltas.
- Control de estado de la marquesina: deteccion de la cubierta (roof canopy) para inspeccion visual de danos, suciedad o deformaciones en revisiones periodicas.
- Automatizacion de auditorias de imagen de marca: verificacion de que cada estacion cumple con la disposicion esperada de surtidores, marquesina y panel de precios en fotos enviadas por operarios.
- Analitica de ocupacion: conteo de surtidores visibles en imagenes de camaras para estimar la capacidad operativa de una estacion en distintos momentos del dia.
- Preprocesado para sistemas de vision en estaciones: usar las detecciones como regiones de interes para tareas posteriores (OCR de precios, segmentacion de mangueras, deteccion de vertidos).
- Integracion en pipelines de inspeccion con ONNX Runtime: al ser un grafo ONNX, puede ejecutarse en el mismo servicio que otros modelos de vision sin depender de frameworks de deep learning completos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no conocerse el numero de parametros ni la resolucion de entrada, no puede estimarse con rigor.
- GPU recomendadas: no disponible. Al ser un modelo ONNX, puede ejecutarse en CPU y en GPU compatibles con ONNX Runtime (CUDA, TensorRT, DirectML), pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probable en principio por el formato ONNX y el tamano reportado del repositorio (0.0 GB), pero no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), y el propio script `miner.py` con la clase `Miner`. El fichero `chute_config.yml` sugiere un despliegue tipo servicio, pero no se detalla la plataforma.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se ha publicado informacion suficiente (arquitectura, parametros, rendimiento) para comparar este modelo con alternativas de deteccion de objetos como YOLO, DETR o RT-DETR. La unica comparacion posible es a nivel de licencia y formato: la AGPL-3.0 es mas restrictiva que las licencias Apache-2.0 o MIT habituales en detectores open source, y el formato ONNX facilita el despliegue pero no el reentrenamiento.

## Limitaciones y advertencias

- Informacion tecnica minima: no se documentan arquitectura, parametros, dataset ni metricas, lo que impide evaluar su calidad antes de usarlo en produccion.
- Dominio muy restringido: solo detecta cuatro clases de estaciones de servicio; no es un detector de objetos de proposito general.
- Riesgo de alucinacion o falsos positivos: no se han publicado curvas precision-recall ni umbrales recomendados, por lo que la calibracion queda a cargo del integrador.
- Sesgos desconocidos: al no conocerse la composicion del dataset, no puede evaluarse el sesgo geografico, de iluminacion, de clima o de tipo de estacion.
- Licencia AGPL-3.0: si el modelo se ofrece como servicio en red, la AGPL obliga a liberar el codigo fuente del servicio que lo utiliza; esto puede ser incompatible con productos propietarios.
- Sin garantias de mantenimiento: cero descargas y likes, repositorio de 0.0 GB y sin documentacion adicional; el soporte del autor no esta garantizado.
- Sin informacion sobre idiomas ni textos: aunque las clases estan en ingles, el modelo no procesa texto; cualquier tarea de OCR o lectura de precios requiere un componente adicional.
- Advertencia de produccion: antes de desplegarlo, conviene validar el modelo con un conjunto propio de imagenes del dominio objetivo y fijar umbrales de confianza empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kornitsovivan/max13
