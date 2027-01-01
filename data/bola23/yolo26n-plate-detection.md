# bola23/yolo26n-plate-detection

## Resumen

YOLO26n · Plate detection on vehicle crops es un modelo de deteccion de objetos derivado de la red nano YOLO26 de Ultralytics, ajustado por el autor Bola Maged (usuario bola23) para localizar matricula de vehiculos dentro de recortes de vehiculo. Devuelve cajas delimitadoras en coordenadas de pixel (`xyxy`) referidas al propio recorte, de modo que la caja final en el fotograma original se obtiene sumando el origen del recorte. Es un modelo de una sola clase (`plate`) pensado para operar como segunda etapa dentro de una cadena en la que primero se detecta el vehiculo y despues se localiza la matricula.

El checkpoint publicado es la cuarta iteracion (V4) de un ajuste fino iniciado desde un checkpoint de la ronda 1. Se entreno con 32.070 imagenes y se valido con 3.338, con inferencia a 640 px. Frente a la ronda 1, la V4 mejora el mAP50-95 en 2,55 puntos porcentuales sobre el mismo split de prueba, el mismo evaluador y el mismo tamano de entrada.

Su relevancia practica es acotada pero clara: es un detector muy pequeno, especializado y con umbral de propuesta bajo (0,20), util para pipelines de vision en produccion donde el coste por imagen importa, siempre que se asuma la licencia AGPL-3.0 y se combine con un detector de vehiculos previo. No es un modelo multimodal ni de lenguaje: no genera texto, no razona y no procesa idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (red nano de Ultralytics, extraccion de caracteristicas multiescala) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se documenta el checkpoint `.pt` en precision original; exportaciones a otros formatos no documentadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, fichero `plate-detector-v4.pt`) |

## Arquitectura y entrenamiento

La red es la variante nano de YOLO26, de Ultralytics: un detector convolutional que extrae caracteristicas a varias escalas y predice una unica clase, `plate`. La salida son cajas en formato `xyxy` relativas al recorte de vehiculo de entrada; para volver al fotograma completo hay que anadir el origen del recorte. No se especifica en la informacion disponible el numero de parametros de la red nano ni el numero de capas.

El ajuste fino parte de un checkpoint de la ronda 1 e inicializa desde pesos COCO. Se entreno con 32.070 imagenes y se valido con 3.338, con optimizador AdamW, tasa de aprendizaje inicial de 0,0003 y un epoch de warmup. El plan de entrenamiento preveia hasta 12 epochs con paciencia 4, batch 32 y semilla 42. La aumentacion empleo Mosaic 0,15, rotacion de ±3 grados y escala 0,25, y descarto el volteo horizontal, coherente con la asimetria posicional de las matriculas. La inferencia se realiza a 640 px con un umbral de confianza de 0,20 como suelo de propuesta. Tras eliminar metadatos, 708 tensores de estado coincidieron con el origen en el proceso de exportacion.

## Capacidades

- Deteccion de matricula de vehiculos en recortes de vehiculo: devuelve cajas `xyxy` y puntuaciones de confianza para la clase unica `plate`.
- Operacion a 640 px de entrada, con umbral de confianza configurable (el autor sugiere 0,20 como suelo de propuesta).
- Integracion nativa con la libreria `ultralytics` (probada con la version 8.4.231).
- Capacidad de actuar como segunda etapa en pipelines de deteccion en cascada: detector de vehiculos -> recorte -> detector de matricula.
- No soporta generacion de texto, codigo, matematicas, vision general ni tool calling: no existe componente linguistico.
- No hay modo de razonamiento, ni etiquetas think, ni capacidades de audio o agentes.

## Casos de uso

- Control de acceso en aparcamientos: se detecta el vehiculo con un modelo previo, se recorta su region y el YOLO26n devuelve la caja de la matricula para su posterior lectura con OCR. La precision del 98,10 % y el recall del 97,17 % documentados reducen los falsos negativos en barreras automaticas.
- Pipelines sobre fotogramas de trafico: al usar coordenadas relativas al recorte, el modelo se puede aplicar a la region de vehiculo de un fotograma de camara de carretera y sumar el origen del recorte para mapear la deteccion al fotograma completo, lo que permite gestionar trafico en tiempo real con un coste computacional bajo.
- Preprocesado de datos para OCR de matriculas: localizar la matricula antes de pasarla a un motor de lectura reduce drasticamente la superficie de entrada del OCR y mejora la tasa de acierto en imagenes de baja resolucion.
- Aplicaciones de auditoria y multas automaticas: el modelo sirve para marcar la region de interes en imagenes archivadas de camaras de vigilancia; la operacion a 640 px facilita el proceso por lotes sobre grandes volumenes.
- Procesado embebido o en el borde: al ser la variante nano de YOLO26, el modelo es candidato para dispositivos con recursos limitados, como camaras IP o mini-PCs con GPU integrada, donde un detector de mayor tamano no es viable.
- Catalogacion y busqueda de vehiculos: en una base de imagenes de flota, el modelo permite extraer la region de la matricula para anonimizacion previa a la publicacion de imagenes o para construir indices visuales.

## Benchmarks y rendimiento

Los resultados publicados son resumenes de validacion sobre 3.573 imagenes de prueba con 3.243 matriculas anotadas, evaluadas con el validador de Ultralytics a 640 px:

| Metrica | Ronda 1 | V4 |
| --- | ---: | ---: |
| Precision | 97,66 % | 98,10 % |
| Recall | 95,29 % | 97,17 % |
| mAP50 | 97,87 % | 98,63 % |
| mAP50-95 | 74,26 % | 76,81 % |

La mejora de mAP50-95 es de 2,55 puntos porcentuales. El autor advierte de que las filas de precision y recall no son medidas al corte fijo de 0,20 empleado en el ejemplo, y de que no existe una linea base comparable con el modelo COCO, ya que este carece de clase de matricula y no se puede obtener una AP equiparable sin una cabeza especifica de la tarea.

## Requisitos de hardware

- VRAM estimada: no disponible. No se publican cifras de memoria para el checkpoint `plate-detector-v4.pt`; por su condicion de red nano, se espera un consumo bajo, pero no hay datos confirmados.
- GPU recomendadas: no disponible. No se documenta hardware de referencia ni pruebas en GPU concretas.
- Cabe en GPU de consumo: no disponible de forma explicita; el modelo es la variante nano de YOLO26, lo que sugiere viabilidad en GPU de consumo, pero no hay medicion publicada que lo confirme.
- Opciones de despliegue: carga mediante la libreria `ultralytics` (version 8.4.231 probada). No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni otros formatos, ni soporte en vLLM, llama.cpp, Ollama o TGI (estas herramientas no aplican a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bola23/yolo26n-plate-detection (V4) | no disponible | imagen de 640 px, 1 clase | mAP50 98,63 %, mAP50-95 76,81 % (validacion propia) | AGPL-3.0 | Hugging Face, 155 descargas, 1 like |
| YOLO26n base (Ultralytics) | no disponible | imagen de 640 px, 80 clases COCO | no disponible | AGPL-3.0 | repositorio oficial de Ultralytics |
| Modelos de deteccion de matriculas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la ficha es con la ronda 1 del propio ajuste (ver tabla de benchmarks), no con modelos ajenos. No se dispone de datos de benchmarks de YOLO26n base ni de otros detectores de matriculas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y falsos positivos conocidos por el autor: las rejillas (grilles) y los soportes de matricula vacios pueden producir detecciones falsas.
- Dominio de aplicacion restringido: el modelo espera recortes de vehiculo como entrada, no imagenes completas de escena; usarlo directamente sobre una escena general no esta validado.
- Las cifras de precision y recall provienen de validacion y no de mediciones a un umbral fijo; el umbral operativo debe calibrarse por aplicacion.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de detecciones espurias en regiones con textura similar a una matricula.
- Licencia AGPL-3.0: impone obligaciones de codigo fuente correspondiente en caso de distribucion o servicio en red; revisar los terminos de Ultralytics. Los derechos de la inicializacion COCO y de los datos de entrenamiento no estan cubiertos por esta concesion.
- Antes de redistribuir, comprobar las permisos especificos de las imagenes de entrenamiento y de los componentes de terceros.
- El checkpoint debe verificarse con su SHA-256 antes de cargarlo: `0849f46b1af5de46351fc62b65854a2f4e66690be3b6e74ff2d5786c7d067007`.
- Uso comercial: permitido solo cumpliendo AGPL-3.0 y las condiciones de Ultralytics; no hay licencia comercial independiente publicada por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bola23/yolo26n-plate-detection
- Ficheros y versiones: https://huggingface.co/bola23/yolo26n-plate-detection/tree/main
- Licencia del modelo: https://huggingface.co/bola23/yolo26n-plate-detection/blob/main/LICENSE.md
- Documentacion de YOLO26 de Ultralytics: https://docs.ultralytics.com/models/yolo26/
- Texto de la licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
- Terminos de licencia de Ultralytics: https://www.ultralytics.com/license
- Diagrama de arquitectura: https://huggingface.co/bola23/yolo26n-plate-detection/resolve/main/assets/architecture.svg
- Grafica de resultados: https://huggingface.co/bola23/yolo26n-plate-detection/resolve/main/assets/results.svg
