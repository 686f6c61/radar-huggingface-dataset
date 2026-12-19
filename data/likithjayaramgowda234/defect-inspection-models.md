# likithjayaramgowda234/defect-inspection-models

## Resumen

`defect-inspection-models` es un repositorio de seis modelos ONNX para inspeccion de defectos superficiales en entornos industriales, publicado por Likith Jayaram Gowda como parte de su tesis de master *Computer Vision and Deep Learning for Real-Time Quality Inspection in Manufacturing*. Incluye, para cada uno de tres conjuntos de datos publicos (NEU-DET, DAGM y KSDD2), un detector YOLOv8n y un clasificador MobileNetV3-Large.

El problema que aborda es la deteccion y clasificacion automatica de defectos en superficies de acero laminado en caliente (NEU-DET) y superficies sinteticas texturizadas (DAGM), con pesos ya exportados a formato ONNX para despliegue sencillo en entornos de inferencia ligeros. Todos los modelos son de tamano reducido (entre 12 y 17 MB por archivo), lo que facilita su ejecucion en CPU o GPU de gama baja.

El autor indica explicitamente que el uso previsto es unicamente demostrativo y educativo, y que no debe emplearse en inspeccion de produccion, decisiones de calidad ni usos de seguridad. La licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector) y MobileNetV3-Large (clasificador), exportados a ONNX |
| Parametros totales | no disponible (pesos: 12,3 MB por detector YOLOv8n; 17,1 MB por clasificador MobileNetV3-Large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | FP32 (los clasificadores llevan el sufijo `fp32_sanitized`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio contiene dos familias de modelos. Los detectores emplean YOLOv8n, un detector de objetos de una etapa con backbone convolucional ligero, entrenados para localizar defectos mediante cajas delimitadoras. Los clasificadores emplean MobileNetV3-Large, una red convolucional eficiente disenada para inferencia en dispositivos con recursos limitados, entrenados para asignar una clase de defecto a una imagen o recorte.

Los modelos se entrenaron sobre tres conjuntos de datos publicos: NEU-DET (tiras de acero laminado en caliente, cinco clases de defecto tras preprocesado), DAGM 2007 (superficies texturizadas sinteticas, clasificacion binaria defectuosa/no defectuosa) y KSDD2. No se documenta en la informacion disponible el numero de tokens, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO (no aplicables a modelos de vision). Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de defectos superficiales mediante cajas delimitadoras (YOLOv8n) en imagenes de NEU-DET, DAGM y KSDD2.
- Clasificacion de tipo de defecto (MobileNetV3-Large) en imagenes completas o recortes.
- En NEU-DET: deteccion de cinco clases (`crazing`, `inclusion`, `patches`, `pitted_surface`, `rolled_in_scale`); la clase `scratched` se excluyo en el preprocesado.
- En DAGM: deteccion de una unica clase `defect` y clasificacion binaria `defective` / `non_defective`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Demostracion educativa de pipelines de vision por computador: los modelos permiten ilustrar el flujo completo de deteccion y clasificacion de defectos con pesos ONNX ligeros en un cuaderno o script de ejemplo.
- Prototipado rapido de sistemas de inspeccion: un desarrollador puede integrar los detectores YOLOv8n en una aplicacion de escritorio o web para validar la viabilidad de un caso de uso antes de entrenar modelos propios.
- Evaluacion comparativa de arquitecturas ligeras: los pesos permiten comparar el rendimiento de YOLOv8n frente a MobileNetV3-Large en tareas de deteccion y clasificacion sobre los mismos conjuntos de datos.
- Benchmarking de motores de inferencia ONNX: los archivos sirven para medir latencia y throughput de ONNX Runtime, OpenVINO o TensorRT en hardware variado.
- Docencia en vision industrial: los modelos y sus metricas documentadas (mAP, precision, recall, accuracy) son utiles como material de clase para explicar metricas de deteccion y clasificacion.
- Pruebas de integracion en pipelines de control de calidad simulados: aunque no aptos para produccion, permiten validar la logica de integracion (entrada de imagen, salida de cajas y etiquetas) en un entorno de pruebas.

## Benchmarks y rendimiento

Resultados publicados en la model card para los conjuntos de prueba indicados:

| Modelo / tarea | Conjunto | Imagenes/muestras | mAP@50 | mAP@50-95 | Precision | Recall | Accuracy | Macro-F1 |
|---|---|---|---|---|---|---|---|---|
| Detector NEU-DET (ONNX) | NEU-DET test | 233 | 0,7209 | 0,3957 | 0,6336 | 0,7187 | no aplica | no aplica |
| Detector NEU-DET (PyTorch) | NEU-DET test | 233 | 0,7235 | 0,4000 | 0,6336 | 0,7187 | no aplica | no aplica |
| Clasificador NEU-DET (PyTorch) | NEU-DET test | 805 | no aplica | no aplica | no aplica | no aplica | 0,9863 | 0,9857 |
| Clasificador NEU-DET (ONNX) | NEU-DET test | 805 | no aplica | no aplica | no aplica | no aplica | 0,9863 | no disponible |
| Detector DAGM (ONNX) | DAGM test | 766 | 0,9959 | 0,6284 | 0,9641 | 1,0000 | no aplica | no aplica |
| Detector DAGM (PyTorch) | DAGM test | 766 | 0,9910 | 0,6363 | 0,9641 | 1,0000 | no aplica | no aplica |
| Clasificador DAGM (PyTorch) | DAGM test | 766 | no aplica | no aplica | no aplica | no aplica | 0,9634 | 0,9159 |

Los detectores ONNX se evaluaron con confianza 0,001, IoU 0,7 e entrada de 672x672. No se han publicado resultados de benchmarks para KSDD2 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB por modelo en FP32, dado el tamano de los pesos (12,3 MB por detector, 17,1 MB por clasificador) y la entrada de 672x672 en los detectores.
- GPU recomendadas: no se especifican; cualquier GPU consumer con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente. Tambien es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, con amplio margen, en practicamente cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime, OpenVINO, TensorRT, DirectML; no se documentan integraciones con vLLM, llama.cpp u Ollama (no aplicables a modelos de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| defect-inspection-models (YOLOv8n + MobileNetV3-Large) | no disponible (pesos de 12-17 MB) | no aplica | mAP@50 0,72 en NEU-DET; 0,996 en DAGM; accuracy 0,986 en NEU-DET | AGPL-3.0 | Hugging Face (ONNX) |
| YOLOv8n estandar (Ultralytics) | 3,2 M (referencia) | no aplica | no disponible en la informacion | AGPL-3.0 | Ultralytics / Hugging Face |
| MobileNetV3-Large estandar | 5,5 M (referencia) | no aplica | no disponible en la informacion | Apache 2.0 (referencia) | torchvision / ONNX Model Zoo |

Los datos de los modelos de referencia estandar no se han obtenido de la informacion proporcionada; se indican como contexto orientativo. No se dispone de comparativas directas publicadas por el autor.

## Limitaciones y advertencias

- Uso previsto unicamente demostrativo y educativo; el autor prohibe explicitamente su uso en inspeccion de produccion, decisiones de calidad o usos de seguridad.
- En NEU-DET solo se cubren cinco de las seis clases originales; `scratched` se excluyo en el preprocesado.
- La accuracy del clasificador NEU-DET se midio sobre muestras correlacionadas (recortes de las mismas imagenes), lo que puede sobreestimar el rendimiento real.
- Se detectaron cinco recortes de prueba casi duplicados en NEU-DET; sin ellos la accuracy del clasificador baja de 0,9863 a 0,9862. El detector no se reevaluo.
- En DAGM, los tamanos de entrenamiento y validacion del detector no se registraron, y los tamanos reales son menores que los reportados por el cuaderno de preprocesado.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en deteccion y clasificacion, con precision de 0,6336 en NEU-DET.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red; debe revisarse antes de cualquier uso comercial.
- No se documentan sesgos conocidos ni limitaciones de idioma (no es un modelo de lenguaje).

## Enlaces

- Hugging Face: https://huggingface.co/likithjayaramgowda234/defect-inspection-models
- Codigo fuente, demo y tesis: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/README.md
- Errata del proyecto: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/docs/ERRATA.md
- Resultados de validacion ONNX (YOLO): https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/yolo_onnx_validation.csv
- Resultados de deteccion: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/accuracy_detection.csv
- Resultados de clasificacion: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/accuracy_classification.csv
- Comprobacion de preprocesado de la demo: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/demo_preprocessing_check.csv
- Reevaluacion limpia de NEU-DET: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/neu_det_clean_rescore.csv
- Tamanos de particiones: https://github.com/likithjayaramgowda/Thesis/blob/portfolio/results/corrected/model_split_sizes.csv
