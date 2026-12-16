# mobilint/YOLO26l_pose

## Resumen

YOLO26l_pose es un modelo de deteccion de puntos clave (keypoint detection) para estimacion de pose, publicado por Mobilint a partir del modelo base Ultralytics/YOLO26. Se distribuye en formato ONNX y MXQ, orientado a la aceleradora Aries-RB de Mobilint, con modos de ejecucion single, multi, global4 y global8. Es un modelo de vision por computador, no de lenguaje, por lo que no tiene parametros de contexto, idiomas ni capacidades de generacion de texto.

La relevancia de esta ficha radica en que es una version cuantizada del modelo YOLO26 de Ultralytics adaptada al hardware de Mobilint. Segun la model card, la evaluacion de release 1.5.1 sobre COCO (5000 muestras, val2017) alcanza un mAP50-95 de 0,68781 en la tarea de keypoint detection, con una retencion del 98,99 % respecto al modelo de referencia. El fichero MXQ ocupa 31.697.095 bytes (aproximadamente 30,2 MiB).

La licencia es AGPL-3.0, heredada del modelo base, lo que condiciona su uso en productos comerciales cerrados. El repositorio de Hugging Face tiene un tamano de 0,0 GB y no incluye informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision YOLO26, tarea keypoint-detection) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | variante asym-min16; formato MXQv7 |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX y MXQ (MXQv7); tamano del MXQ 31.697.095 bytes |
| Modos de ejecucion soportados | single, multi, global4, global8 |
| Hardware objetivo | Aries-RB (Mobilint) |
| Pipeline | keypoint-detection |
| Libreria | mobilint |
| Modelo base | Ultralytics/YOLO26 (relacion: quantized) |
| SHA-256 del MXQ | c52d087d6c99f46bf921bc1241dd12efc4c42aeab26f39238f9545342f4031b2 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la model card. El modelo deriva de Ultralytics/YOLO26, un detector de objetos de la familia YOLO, y esta especializado en la tarea de keypoint-detection (estimacion de pose). La variante publicada por Mobilint es una version cuantizada (variante asym-min16) compilada a formato MXQv7 para ejecutarse sobre la aceleradora Aries-RB.

Tampoco se detallan los datos de entrenamiento, el numero de tokens o imagenes, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o destilacion. La unica informacion de evaluacion disponible es la del release check 1.5.1, ejecutado con el toolchain 2ce0bc8a4676 sobre el conjunto COCO val2017 (5000 muestras), con protocolo coco/coco-keypoint-map@1 y un mAP50-95 de 0,68781. La retencion respecto al modelo de referencia es del 98,99 % en mAP50-95.

## Capacidades

- Deteccion de puntos clave (keypoints) sobre imagenes para estimacion de pose humana o de objetos, segun la tarea keypoint-detection del pipeline.
- Ejecucion en cuatro modos de compilacion: single, multi, global4 y global8, orientados a distintos esquemas de procesamiento en la aceleradora Aries-RB.
- Inferencia optimizada para el hardware Aries-RB de Mobilint mediante el formato MXQv7.
- Exportacion en ONNX, lo que permite integracion en pipelines de vision fuera del ecosistema Mobilint.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.
- No se documentan capacidades de vision adicionales como segmentacion, deteccion de objetos generica o clasificacion.

## Casos de uso

- Analisis de movimiento deportivo: el modelo detecta keypoints en fotogramas de video para calcular angulos articulares y trayectorias; su mAP50-95 de 0,68781 en COCO keypoint lo hace adecuado para aplicaciones de biomecanica no critica.
- Control de calidad ergonomico en entornos industriales: se puede desplegar en la aceleradora Aries-RB para monitorizar posturas de operarios en tiempo real y emitir alertas cuando se detectan posturas de riesgo.
- Animacion y captura de movimiento: los keypoints extraidos por el modelo sirven como entrada para rigging o retargeting en pipelines de animacion 3D, usando el modo single o multi segun el numero de personas por fotograma.
- Sistemas de interaccion persona-maquina: deteccion de gestos y posturas para interfaces sin contacto en kioscos o entornos sanitarios, aprovechando la exportacion ONNX para integrarse en aplicaciones existentes.
- Monitorizacion de aforo y comportamiento en espacios publicos: el modo multi permite procesar varias personas por imagen, util para analisis de ocupacion y deteccion de caidas.
- Prototipado en investigacion de vision por computador: al estar disponible en ONNX y con evaluacion reproducible sobre COCO val2017, sirve como baseline cuantizado para comparar tecnicas de estimacion de pose.
- Despliegue en dispositivos edge con Aries-RB: el formato MXQv7 y los modos global4/global8 estan pensados para ejecucion eficiente en el acelerador de Mobilint en escenarios de borde.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Protocolo |
|---|---|---|---|
| mAP50-95 | 0,68781 | COCO val2017 (5000 muestras) | coco/coco-keypoint-map@1 |
| Retencion mAP50-95 | 98,99 % | COCO val2017 | respecto al modelo de referencia |
| Release check | 1.5.1 | run 20261205T091500Z-fc9d64ef | toolchain 2ce0bc8a4676 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (por ejemplo, AP por tipo de keypoint, latencia o throughput) ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El fichero MXQ ocupa 31.697.095 bytes (aproximadamente 30,2 MiB), lo que sugiere un modelo compacto, pero no se especifica el consumo de memoria en ejecucion.
- GPU recomendadas: no disponible para GPU genericas. El hardware objetivo declarado es la aceleradora Aries-RB de Mobilint.
- Compatibilidad con GPU consumer: no confirmada. Al existir exportacion ONNX, podria ejecutarse en GPU consumer mediante runtimes ONNX, pero no hay datos de rendimiento ni de compatibilidad verificada.
- Opciones de despliegue: runtime de Mobilint (libreria `mobilint`) para el formato MXQ; ONNX Runtime u otros runtimes ONNX para el formato ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26l_pose (Mobilint) | no disponible | no aplica | mAP50-95 0,68781 en COCO keypoint | AGPL-3.0 | Hugging Face, ONNX y MXQ |
| Ultralytics/YOLO26 (modelo base) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics |
| Otros modelos de estimacion de pose (p. ej. familias YOLO-pose) | no disponible | no aplica | no disponible en la informacion | variable | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas. El unico punto de comparacion documentado es el modelo base Ultralytics/YOLO26, frente al cual la version cuantizada retiene el 98,99 % del mAP50-95.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial en productos cerrados; cualquier distribucion o servicio en red puede requerir liberar el codigo fuente bajo la misma licencia.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y keypoints mal localizados en poses atipicas, oclusiones o imagenes de baja resolucion.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto.
- El rendimiento reportado (mAP50-95 0,68781) corresponde a una unica evaluacion sobre COCO val2017; no hay datos sobre robustez en dominios distintos (iluminacion, resolucion, dominios medicos o industriales).
- La variante cuantizada asym-min16 puede degradar la precision en casos limite frente al modelo de referencia, aunque la retencion global sea del 98,99 %.
- El soporte de los modos single, multi, global4 y global8 esta vinculado al toolchain y al hardware Aries-RB; el comportamiento fuera de ese ecosistema no esta documentado.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan sesgos conocidos del modelo; al entrenarse sobre COCO, es previsible un sesgo hacia escenas y poses presentes en ese dataset.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/YOLO26l_pose
- Repositorio de modelos Mobilint (arxiv): https://github.com/mobilint/mblt-model-arxiv/tree/main/models/pose_estimation/YOLO26l_pose
- Ultralytics (modelo base): https://github.com/ultralytics/ultralytics
