# mobilint/YOLOv8l-seg

## Resumen

YOLOv8l-seg es la variante grande (sufijo "l") del modelo de segmentacion de instancias YOLOv8 de Ultralytics, redistribuido y cuantizado por Mobilint para su acelerador hardware ARIES-RB. El repositorio no contiene los pesos originales en PyTorch, sino una version compilada en formato propietario MXQv7 junto con artefactos ONNX, pensada para ejecutarse en el toolchain de Mobilint.

El modelo resuelve el problema de deteccion y segmentacion simultanea de objetos: para cada instancia detectada en una imagen devuelve una mascara de segmentacion ademas de la caja delimitadora y la clase. Es relevante porque demuestra el flujo de cuantizacion de Mobilint sobre un modelo de referencia ampliamente usado, con una perdida de precision declarada de apenas el 0,39 % en mAP50-95 respecto al modelo base.

La informacion disponible es escasa: se trata de un artefacto de despliegue con una unica metrica publicada (mAP50-95 = 0,41402 sobre COCO val2017) y sin documentacion sobre el proceso de cuantizacion, el numero de parametros o los requisitos de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLOv8 (detector con cabeza de segmentacion de instancias); variante "l" (large) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (formato MXQv7 propietario; se desconoce el esquema numerico exacto) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | MXQv7 (formato propietario de Mobilint) y ONNX; tamano del repo 0,7 GB; fichero MXQ de 51.167.985 bytes |

## Arquitectura y entrenamiento

El modelo base es Ultralytics/YOLOv8, un detector de una sola etapa con arquitectura CNN (backbone con bloques C2f y cabeza desacoplada) al que se anade una rama de prediccion de mascaras para segmentacion de instancias. La variante "l" es la de mayor capacidad de la familia YOLOv8 estandar, por debajo de "x".

Mobilint no entrena el modelo desde cero: parte de los pesos de Ultralytics, los convierte a ONNX y los compila a su formato MXQv7 mediante su toolchain. La model card indica que el artefacto fue validado con la release 1.5.1 del toolchain (run `20261205T091501Z-e8e27906`, hash de toolchain `2ce0bc8a4676`) y que soporta cuatro modos de ejecucion en el core: `single`, `multi`, `global4` y `global8`. No se documenta el numero de tokens, la composicion del dataset de entrenamiento ni si hubo tecnicas de refinamiento posteriores; el entrenamiento original corresponde a Ultralytics sobre COCO y datasets adicionales no detallados aqui.

## Capacidades

- Segmentacion de instancias: devuelve mascara, caja delimitadora y clase para cada objeto detectado.
- Deteccion de objetos en imagen (clases COCO, 80 categorias en el protocolo de evaluacion declarado).
- Inferencia en cuatro modos de ejecucion del core ARIES-RB (`single`, `multi`, `global4`, `global8`), lo que permite ajustar el reparto de trabajo entre nucleos.
- Ejecucion en hardware acelerador de Mobilint mediante el formato MXQv7; tambien se distribuyen artefactos ONNX.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Segmentacion de objetos en lineas de inspeccion industrial: el modelo puede separar instancias individuales sobre imagenes de camara y generar mascaras para medir area, forma o defectos, aprovechando los modos `single`/`multi` del core ARIES-RB para repartir la carga entre aceleradores.
- Analisis de imagenes aereas o de satelite para conteo de vehiculos y edificios: la cabeza de segmentacion permite obtener la huella de cada instancia, no solo su caja, lo que mejora el conteo en escenas densas.
- Automatizacion de tareas de vision en edge: al estar compilado a MXQv7 para el acelerador ARIES-RB, es adecuado para dispositivos con restricciones de consumo y sin GPU de gran formato.
- Preprocesado para pipelines de analitica de video: generar mascaras por instancia y volcarlas a un sistema posterior de seguimiento o clasificacion.
- Prototipado de aplicaciones de segmentacion con ONNX: los artefactos ONNX permiten validar el modelo en entornos estandar antes de desplegar en el hardware de Mobilint.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la perdida de precision al compilar YOLOv8l-seg al formato MXQv7 (retencion declarada del 99,61 % en mAP50-95).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| mAP50-95 (mask) | 0,41402 | COCO val2017 (5000 muestras) | Release check 1.5.1, run `20261205T091501Z-e8e27906` |
| Retencion mAP50-95 | 99,61 % | COCO val2017 | Respecto al modelo base sin cuantizar |

No se han publicado en la informacion disponible resultados de mAP50, precision, recall, latencia ni throughput, ni comparativas con otras variantes de YOLOv8.

## Requisitos de hardware

- VRAM estimada: no disponible. El fichero MXQ ocupa 51,2 MB, pero no se indica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible. El artefacto esta orientado al acelerador ARIES-RB de Mobilint; no se documenta compatibilidad con GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: no disponible. Los artefactos ONNX podrian ejecutarse en GPU de consumo mediante runtime ONNX, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: toolchain y runtime de Mobilint para MXQv7; runtime ONNX para los artefactos ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mobilint/YOLOv8l-seg | no disponible | no aplica | mAP50-95 0,41402 (COCO val2017) | AGPL-3.0 | Hugging Face, formato MXQv7/ONNX |
| Ultralytics/YOLOv8l-seg (base) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / GitHub |
| Otras variantes YOLOv8-seg (n, s, m, x) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / GitHub |

No se dispone de datos suficientes para comparar con alternativas de segmentacion como Mask R-CNN o Segment Anything; no disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones legales antes de produccion.
- Artefacto de despliegue propietario: el formato MXQv7 solo es utilizable con el toolchain de Mobilint; sin ese hardware o runtime, el modelo practicamente no es ejecutable en su forma principal.
- Sin documentacion de cuantizacion: se desconoce el esquema numerico (INT8, FP16, mixto) y su impacto en escenas con objetos pequenos u oclusiones.
- Riesgo de alucinacion en vision: como todo detector, puede producir falsos positivos en clases COCO con apariencia similar y mascaras imprecisas en objetos parcialmente ocluidos.
- Evaluacion limitada: solo se publica mAP50-95 de mascara sobre COCO val2017; no hay datos de mAP de cajas, ni de dominios fuera de COCO.
- Sin soporte linguistico ni de texto: no es apto para tareas de NLP, agentes o tool calling.
- Repositorio con muy poca traccion (4 descargas, 0 likes) y actualizacion futura fechada en 2026: verificar la vigencia del artefacto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLOv8l-seg
- Repositorio de artefactos de Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/YOLOv8l_seg
- Codigo fuente de Ultralytics: https://github.com/ultralytics/ultralytics
