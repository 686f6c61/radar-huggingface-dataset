# mobilint/GELANm

## Resumen

GELANm es un modelo de deteccion de objetos derivado de YOLOv9 (concretamente de la variante `merve/yolov9` publicada en Hugging Face) y distribuido por Mobilint como un artefacto cuantizado en su formato propietario MXQv7, pensado para ejecutarse sobre el acelerador Aries-RB. El repositorio, de tan solo 0,3 GB, no contiene pesos en safetensors ni GGUF, sino un unico binario MXQ de 26.849.235 bytes junto con metadatos de verificacion de la release 1.5.1 de su toolchain.

El modelo resuelve el problema de deteccion de objetos en imagenes (bounding boxes sobre las 80 categorias de COCO) con un enfoque de despliegue en hardware de borde: la cuantizacion y compilacion se realizan mediante la libreria `mobilint`, y el artefacto admite cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`) que corresponden a distintas estrategias de reparto de la inferencia entre los nucleos del acelerador.

Su relevancia actual es acotada pero concreta: es un ejemplo reproducible de pipeline de cuantizacion post-entrenamiento verificable, con metricas de retencion documentadas (99,62 % de retencion de mAP frente al modelo de referencia) y hashes de anotaciones y de lista de muestras, lo que permite auditar la evaluacion. Esta pensado para quienes despliegan vision por computador en NPU Aries-RB, no para inferencia generica en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9 (familia GELAN, red de deteccion de una etapa); artefacto compilado a MXQv7 para Aries-RB |
| Parametros totales | no disponible (la model card no declara el recuento de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Cuantizacion propia del toolchain Mobilint materializada en MXQv7; no se detallan esquemas (INT8, INT4, etc.) en la informacion disponible |
| Idiomas soportados | no disponible (etiquetas independientes del idioma) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (binario unico de 26.849.235 bytes); no se publican safetensors, ONNX ni GGUF en el repo |
| Modelo base | merve/yolov9 (relacion: quantized) |
| Pipeline | object-detection |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| SHA-256 del artefacto | ab774ff8cbd5545c57b81c9113642dec4f38f59ff6c755bc34619fa251777eda |
| Version de toolchain / release | Release 1.5.1, run 20261205T091500Z-4aea43b6, toolchain 2ce0bc8a4676 |
| Variante | vision-preset-reeval-p1 |
| Tamano del repositorio | 0,3 GB |
| Descargas / likes | 32 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv9, un detector de objetos de una etapa que introduce el bloque GELAN (Generalized Efficient Layer Aggregation Network) y el mecanismo PGI (Programmable Gradient Information) para mitigar la perdida de informacion en la propagacion de gradientes. El modelo del que deriva esta ficha es la reproduccion `merve/yolov9` alojada en Hugging Face, y GELANm es el resultado de compilar y cuantizar ese modelo con el toolchain de Mobilint hasta el formato MXQv7.

No se dispone de informacion sobre el numero de tokens de entrenamiento (no aplica en un detector), la composicion del dataset de entrenamiento ni si hubo etapas de ajuste fino adicionales. Lo que si documenta la model card es el protocolo de evaluacion: 5000 muestras del conjunto `coco/val2017/all` con el protocolo `coco/coco-bbox-map@1`, junto con los SHA-256 de las anotaciones (`f861ac04...`) y de la lista de muestras (`9914f742...`), lo que hace la evaluacion reproducible. El proceso de conversion cuantiza el modelo base y conserva el 99,6192 % del mAP50-95, es decir, una degradacion inferior al 0,4 % atribuible a la cuantizacion y compilacion.

## Capacidades

- Deteccion de objetos en imagenes con salida de bounding boxes sobre las 80 categorias del conjunto COCO.
- Inferencia sobre el acelerador Aries-RB de Mobilint mediante la libreria `mobilint`.
- Cuatro modos de ejecucion configurables: `single`, `multi`, `global4` y `global8`, orientados a distintos niveles de paralelismo en el dispositivo.
- Esquema de compilacion `inference_scheme: all`, que cubre todos los modos declarados.
- Verificacion de integridad criptografica del artefacto mediante SHA-256 publicado.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes, capacidades multilingues ni vision-lenguaje: es exclusivamente un detector de cajas.

## Casos de uso

- Despliegue en borde con Aries-RB: el formato MXQv7 esta compilado especificamente para ese acelerador, por lo que es la ruta natural para ejecutar deteccion de objetos en dispositivos con NPU Aries-RB sin pasar por runtime de GPU.
- Control de calidad en linea de produccion: deteccion de defectos o piezas fuera de posicion sobre imagenes de camara industrial, con el modo `multi` para procesar varias camaras o flujos en paralelo sobre un mismo dispositivo.
- Analisis de video en vigilancia y aforo: conteo y localizacion de personas y vehiculos (clases COCO) sobre fotogramas, eligiendo `global4` o `global8` segun el numero de flujos y la latencia objetivo.
- Sistemas de robotica movil: deteccion de obstaculos y objetos de interes a bordo de un robot alimentado por Aries-RB, usando el modo `single` cuando el presupuesto de latencia es estricto y solo hay una fuente de imagen.
- Retail y analitica de estanterias: localizacion de productos y deteccion de huecos, aprovechando que el artefacto es de 26,8 MB y puede convivir en memoria con otros modelos del mismo dispositivo.
- Pipeline de validacion de cuantizacion: usar GELANm como referencia para comparar la retencion de mAP de nuevas versiones del toolchain o de otros esquemas de cuantizacion, dado que la model card publica el protocolo, los hashes de datos y el resultado exacto (0,50752).
- Aplicaciones de drones o camaras IP con computo limitado: inferencia de deteccion a bordo con un modelo derivado de YOLOv9 que mantiene casi intacta la precision del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto / protocolo | Observaciones |
|---|---|---|---|
| mAP@[0.50:0.95] | 0,50752 | COCO val2017, 5000 muestras, `coco/coco-bbox-map@1` | Release check 1.5.1, run 20261205T091500Z-4aea43b6, toolchain 2ce0bc8a4676 |
| Retencion de mAP50-95 | 99,6192 % | Frente al modelo base merve/yolov9 | Perdida inferior al 0,4 % por cuantizacion y compilacion |
| mAP50 | no disponible | - | No se publica en la informacion proporcionada |
| Latencia / throughput | no disponible | - | No se publican mediciones |

No se han publicado resultados de benchmarks adicionales (mAP50, latencia, throughput, consumo) ni comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware

- El modelo no esta pensado para ejecutarse en GPU: el unico artefacto publicado es un binario MXQv7 compilado para el acelerador Aries-RB de Mobilint.
- VRAM estimada para inferencia: no disponible. El artefacto ocupa 26.849.235 bytes (aproximadamente 25,6 MiB) en almacenamiento, pero no se documenta el consumo de memoria del runtime en el dispositivo.
- GPU recomendadas: no aplica; no se distribuyen pesos en formatos ejecutables por CUDA (safetensors, GGUF u ONNX).
- Compatibilidad con GPU de consumo: no disponible, al no existir artefacto estandar para esas plataformas.
- Opciones de despliegue: libreria `mobilint` sobre Aries-RB. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que ademas no son runtimes adecuados para un detector de objetos.
- Latencia y throughput estimados: no disponible; la model card no publica mediciones por modo (`single`, `multi`, `global4`, `global8`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GELANm (esta ficha) | no disponible | Imagenes; mAP50-95 0,50752 en COCO val2017 | Cuantizado para Aries-RB, retencion 99,62 % | GPL-3.0 | Hugging Face (MXQv7) y GitHub de Mobilint |
| merve/yolov9 (modelo base) | no disponible | Imagenes | Referencia de la que deriva GELANm | no disponible en la informacion proporcionada | Hugging Face |
| YOLOv9 oficial (WongKinYiu/yolov9) | no disponible | Imagenes | Resultados publicados en el repositorio original | GPL-3.0 | GitHub |
| Otros detectores COCO (p. ej. familia YOLO de Ultralytics) | no disponible | Imagenes | No disponible en la informacion proporcionada | no disponible | No disponible |

La comparacion cuantitativa con alternativas no puede completarse con los datos disponibles: la model card solo publica el mAP50-95 de GELANm y el porcentaje de retencion frente a su modelo base, sin cifras absolutas del base ni de terceros.

## Limitaciones y advertencias

- Licencia GPL-3.0: el uso comercial es posible, pero impone obligaciones de copyleft (distribucion del codigo fuente de obras derivadas bajo la misma licencia). Conviene revisar el impacto antes de integrarlo en producto propietario.
- Dependencia total del hardware Aries-RB y de la libreria `mobilint`: el artefacto MXQv7 no es portable a GPU ni a CPU sin volver a compilar desde el modelo base.
- No se publican pesos en safetensors, ONNX ni GGUF, lo que impide inspeccionar la red, reentrenarla o convertirla a otros runtimes con herramientas estandar.
- No se documenta el esquema de cuantizacion (precision por capa, calibracion, posible cuantizacion de activaciones), lo que limita el analisis de por que se pierde el 0,38 % de mAP.
- Riesgo de falsos positivos y negativos propio de los detectores de una etapa, especialmente en objetos pequenos y escenas con oclusion; agravado por la cuantizacion, aunque la retencion reportada es alta.
- Sesgos heredados del modelo base `merve/yolov9` y del conjunto COCO, sin analisis de sesgo publicado en la model card.
- La evaluacion se limita a COCO val2017 (5000 muestras); no hay datos de dominio industrial, medico, satelital ni de condiciones adversas de iluminacion.
- Ausencia de informacion sobre latencia, consumo energetico y temperatura: no es posible dimensionar un despliegue en produccion solo con los datos publicados.
- El modelo no procesa texto ni lenguaje natural; cualquier descripcion de escenas o respuesta a preguntas requiere un componente adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mobilint/GELANm
- Repositorio del modelo base YOLOv9 (WongKinYiu): https://github.com/WongKinYiu/yolov9
- Carpeta de archivo de la release GELANm (mblt-model-arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/GELANm
- Modelo base en Hugging Face: https://huggingface.co/merve/yolov9
- Organizacion Mobilint en Hugging Face: https://huggingface.co/mobilint
