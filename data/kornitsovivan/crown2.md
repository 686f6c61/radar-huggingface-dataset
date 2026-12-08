# kornitsovivan/crown2

## Resumen

`kornitsovivan/crown2` es un detector de objetos publicado en Hugging Face por el usuario kornitsovivan, distribuido en formato ONNX y etiquetado con el pipeline `object-detection`. No se trata de un modelo de lenguaje ni de un modelo generativo: es una red neuronal especializada en localizar cuatro clases concretas de elementos presentes en estaciones de servicio (surtidores de combustible, mangueras, marquesina y panel de precios). Su relevancia es, por tanto, acotada a ese dominio vertical.

La model card es extremadamente escueta: se limita a listar las cuatro clases detectables y a describir los tres artefactos incluidos en el repositorio (`weights.onnx`, un script de inferencia `miner.py` y un fichero de configuración `chute_config.yml`). No se especifica la arquitectura interna, el tamaño del modelo, el número de parámetros, el conjunto de datos de entrenamiento ni los resultados de evaluación. El repositorio tiene un tamaño declarado de 0.0 GB, lo que sugiere un peso muy reducido o un fallo en el reporte del tamaño.

El modelo se publica bajo licencia AGPL-3.0, una licencia copyleft fuerte que impone obligaciones relevantes para uso en producción. No tiene descargas ni likes en el momento de la consulta, y no declara idiomas soportados (dato esperable en un detector de objetos, donde el concepto de idioma no aplica directamente). Creado y actualizado el mismo día (2026-12-08), parece un artefacto recién subido y sin documentación madura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de deteccion de objetos; el autor no especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX, potencialmente cuantizable a int8 mediante herramientas ONNX Runtime |
| Idiomas soportados | no disponible (no aplica a un detector de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`weights.onnx`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo. El autor no indica si se trata de una familia YOLO, Faster R-CNN, RetinaNet, DETR o cualquier otra. Tampoco se documenta el numero de parametros, la resolucion de entrada esperada, el numero de tokens de entrenamiento (concepto no aplicable) ni la composicion del dataset.

Lo unico conocido es la interfaz de inferencia expuesta en `miner.py`, que ofrece un metodo `Miner(path).predict_batch(batch_images, offset, n_keypoints)`. El parametro `n_keypoints` sugiere que el modelo puede devolver keypoints ademas de cajas delimitadoras, lo que apunta a una tarea de deteccion con estimacion de puntos clave (posiblemente para localizar extremos de mangueras o elementos estructurales). No se documenta si hubo aumento de datos, tecnicas de destilacion, ni fases de ajuste fino.

## Capacidades

- Deteccion de objetos en imagenes para cuatro clases cerradas: surtidor de combustible (petrol pump), manguera de combustible (petrol hose), marquesina (roof canopy) y panel de precios (price board).
- Inferencia por lotes mediante `predict_batch`, adecuada para procesar conjuntos de imagenes de forma eficiente.
- Posible salida de keypoints (el parametro `n_keypoints` lo sugiere), aunque no se documenta su semantica exacta.
- Ejecucion mediante ONNX Runtime, lo que facilita el despliegue en CPU, GPU y entornos embebidos.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision general.
- No soporta tool calling, function calling ni comportamiento agentico.
- No tiene capacidades multilingues (no aplica).
- No dispone de modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Inventario automatico de estaciones de servicio: procesar imagenes aereas o terrestres para contar surtidores y mangueras, y estimar la capacidad de la instalacion.
- Mantenimiento predictivo de marquesinas: detectar la presencia y estado aparente de la cubierta (roof canopy) en imagenes de inspeccion para priorizar revisiones estructurales.
- Monitorizacion de precios en surtidores: localizar el panel de precios (price board) como paso previo a un OCR que extraiga las cifras, integrando el detector en un pipeline de vision por computador.
- Verificacion de cumplimiento de imagen corporativa: comprobar en imagenes de campo que la marquesina y los paneles de precios estan presentes y correctamente ubicados segun el diseno de la marca.
- Automatizacion de auditorias de red de estaciones: procesar lotes de fotografias de cientos de estaciones con `predict_batch` para generar informes de activos detectados.
- Anotacion asistida de datasets: usar el detector como pre-etiquetador para acelerar la creacion de nuevos conjuntos de datos de estaciones de servicio, revisando manualmente las cajas propuestas.
- Despliegue en dispositivos de borde: al estar en ONNX, puede ejecutarse en GPUs de consumo o incluso en CPU dentro de un vehículo o camara IP de la estacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no conocerse el numero de parametros ni la resolucion de entrada, no puede estimarse con rigor.
- GPU recomendadas: no disponible. Cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) podria servir, pero se desconoce el minimo real.
- Cabe en GPU de consumo: probablemente si, dado el tamano declarado de 0.0 GB del repositorio, pero es una inferencia no confirmada por el autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO; el autor proporciona `miner.py` como script de inferencia y `chute_config.yml` como configuracion de servicio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El autor no identifica la familia arquitectonica del modelo, por lo que no es posible compararlo con alternativas concretas como YOLOv8, YOLOv11, Faster R-CNN o DETR en terminos de parametros, mAP o latencia. Tampoco se conocen modelos publicos equivalentes especializados en las mismas cuatro clases de estaciones de servicio.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kornitsovivan/crown2 | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Documentacion minima: la model card no describe arquitectura, entrenamiento, metricas ni limitaciones, lo que impide evaluar su calidad de forma objetiva.
- Dominio muy restringido: solo detecta cuatro clases; cualquier uso fuera de estaciones de servicio producira resultados no fiables.
- Riesgo de alucinacion en deteccion: como todo detector, puede generar falsos positivos y falsos negativos, especialmente con oclusiones, iluminacion adversa o angulos no vistos en entrenamiento.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes. El uso comercial en un servicio en red puede obligar a liberar el codigo fuente del servicio que lo integra; conviene revisar con asesoria legal antes de produccion.
- Sin datos de sesgo: se desconoce la distribucion del dataset de entrenamiento y si cubre geografias, condiciones climaticas o tipos de estacion diversos.
- Repositorio sin traccion: cero descargas y cero likes en el momento de la consulta, lo que reduce la probabilidad de que haya sido validado por la comunidad.
- Fecha de creacion futura (2026-12-08): el metadato indica una fecha posterior a la actual, lo que sugiere un posible error de publicacion o un repositorio de prueba; conviene verificar la integridad de los artefactos antes de usarlos.
- Sin garantias de mantenimiento: al ser un unico autor sin historial documentado, no hay compromiso de soporte ni actualizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kornitsovivan/crown2
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
