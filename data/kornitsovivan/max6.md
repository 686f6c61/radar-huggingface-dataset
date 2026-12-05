# kornitsovivan/max6

## Resumen

`kornitsovivan/max6` es un detector de objetos publicado en Hugging Face por el usuario kornitsovivan, distribuido en formato ONNX y orientado a la inferencia en producción. El modelo detecta cuatro clases especificas de un dominio muy concreto: surtidores de combustible (petrol pump), mangueras de combustible (petrol hose), marquesinas o cubiertas de estacion de servicio (roof canopy) y paneles de precios (price board). Se trata, por tanto, de un modelo de vision por computador especializado en el reconocimiento de elementos de gasolineras o estaciones de servicio.

La informacion publicada es extremadamente escasa: la model card se limita a listar las clases, los ficheros incluidos (`weights.onnx`, `miner.py` y `chute_config.yml`) y la licencia. No se declara arquitectura base, numero de parametros, resolucion de entrada, ni datos de entrenamiento. El repositorio tiene un tamano registrado de 0.0 GB y cero descargas y likes en el momento de la consulta, lo que sugiere un modelo recien creado y sin validacion comunitaria.

Por su naturaleza (ONNX, object-detection, clases de dominio cerrado), el modelo esta pensado para integrarse en un pipeline de vision industrial o de analitica de retail energetico, no como un modelo de proposito general. Cualquier evaluacion rigurosa requerira inspeccionar directamente el grafo ONNX y el script `miner.py`, ya que la documentacion disponible no permite confirmar rendimiento ni calidad de deteccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de deteccion de objetos exportada a ONNX; la model card no especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye un unico fichero `weights.onnx` sin variantes declaradas |
| Idiomas soportados | no disponible (no aplica a deteccion de objetos; las clases estan en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna. El unico dato tecnico es que el modelo se distribuye como grafo ONNX, lo que permite ejecucion con ONNX Runtime, TensorRT o cualquier runtime compatible. El fichero `miner.py` expone una API de inferencia por lotes mediante `Miner(path).predict_batch(batch_images, offset, n_keypoints)`, lo que indica que el pipeline espera imagenes en lote y parametros de offset y numero de keypoints, posiblemente relacionados con la deteccion de puntos clave asociados a cada objeto (por ejemplo, extremos de mangueras o vertices de marquesinas).

No se declara el dataset de entrenamiento, el numero de imagenes, la resolucion de entrada, ni si hubo aumento de datos o fine-tuning desde un backbone preentrenado. Tampoco se documenta si el modelo predice cajas, keypoints o ambos. Toda esta informacion deberia obtenerse inspeccionando el grafo ONNX (entradas, salidas, operadores) y el codigo de `miner.py`.

## Capacidades

- Deteccion de objetos en cuatro clases de dominio cerrado: surtidor de combustible, manguera de combustible, marquesina y panel de precios.
- Inferencia por lotes mediante la API `predict_batch`, adecuada para procesar conjuntos de imagenes.
- Posible deteccion de keypoints por objeto, segun el parametro `n_keypoints` de la API (no confirmado en la documentacion).
- Exportacion a ONNX, lo que facilita el despliegue en CPU, GPU y aceleradores con ONNX Runtime o TensorRT.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se declara vision general, segmentacion, OCR ni clasificacion de imagenes completas.

## Casos de uso

- Inventario automatizado de estaciones de servicio: procesar imagenes de camaras o drones para contar surtidores y mangueras y detectar surtidores fuera de servicio, usando la API por lotes sobre capturas periodicas.
- Monitorizacion de precios en surtidor: detectar el panel de precios (price board) para posteriormente aplicar OCR y extraer los importes, integrando el detector como etapa previa en un pipeline de vision.
- Auditoria de mantenimiento de marquesinas: detectar la cubierta (roof canopy) y su estado en inspecciones fotograficas, facilitando el seguimiento de danos estructurales.
- Analitica de retail energetico: cruzar detecciones de surtidores y mangueras con datos de ventas para estimar utilizacion por punto de suministro.
- Control de calidad de imagen en aplicaciones moviles: validar que una foto enviada por un operario contiene los elementos esperados antes de aceptarla en un flujo de trabajo.
- Seguridad y cumplimiento: verificar la presencia y posicion de mangueras para detectar instalaciones incompletas o mal mantenidas en auditorias visuales.
- Prototipado rapido en edge: al ser ONNX, puede ejecutarse en dispositivos con ONNX Runtime sin necesidad de framework de deep learning completo, util para pruebas de concepto en campo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se declaran metricas de mAP, precision, recall, latencia ni throughput, ni comparaciones con otros detectores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano real del grafo ONNX, que no se declara.
- GPU recomendadas: no disponible; al ser un detector de objetos de dominio cerrado, es probable que quepa en GPUs consumer, pero no puede confirmarse sin conocer el numero de parametros.
- Compatibilidad con GPU consumer: no confirmada; el formato ONNX permite ejecucion en CPU y en GPUs NVIDIA/AMD via ONNX Runtime, pero el rendimiento real es desconocido.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, posiblemente OpenVINO; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos que permitan establecer una comparacion con otros detectores de objetos de dominio especifico.

## Limitaciones y advertencias

- Documentacion practicamente inexistente: no se declaran arquitectura, parametros, resolucion de entrada ni metricas, lo que impide evaluar su calidad antes de desplegarlo.
- Dominio muy restringido: solo detecta cuatro clases de gasolineras; no es un detector de proposito general y fallara en cualquier otro escenario.
- Riesgo de falsos positivos y negativos desconocido al no publicarse evaluacion.
- Posible sobreajuste al dataset de entrenamiento original, que no se documenta.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en servicios en red puede requerir liberar el codigo del servicio que lo integra. Revisar con asesoria legal antes de uso comercial.
- Cero descargas y likes: sin validacion por parte de la comunidad, lo que aumenta el riesgo de que el modelo no funcione como se espera.
- El repositorio figura con tamano de 0.0 GB, lo que puede indicar que los pesos no estan realmente disponibles o que el tamano no se ha calculado; conviene verificar la descarga antes de integrarlo.
- No se declaran sesgos, pero al ser un detector de un dominio visual concreto, puede tener sesgos de iluminacion, angulo de camara y geografia segun los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kornitsovivan/max6
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
