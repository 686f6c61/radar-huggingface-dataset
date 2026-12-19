# imsobluu/thai-plate-detector

## Resumen

`imsobluu/thai-plate-detector` es un detector de objetos basado en YOLOv8, afinado para localizar matrículas de vehículos tailandesas en imágenes. Lo publica el usuario imsobluu en Hugging Face y se distribuye en formato ONNX con dos variantes de precisión: `plate-320-int8` (cuantización INT8) y `plate-320-fp32` (coma flotante de 32 bits), ambas con resolución de entrada de 320 píxeles según la nomenclatura de los checkpoints.

El modelo parte de los pesos Ultralytics/YOLOv8 y se ha reentrenado sobre el conjunto `keremberke/license-plate-object-detection`, con evaluación adicional sobre el corpus CMU Thailand License Plates v1. Su interés práctico radica en que ofrece un detector especializado, ligero (repositorio de 0,1 GB) y ejecutable en CPU mediante ONNX Runtime, lo que facilita su despliegue en sistemas de control de acceso, peajes o estacionamientos sin necesidad de GPU dedicada.

La licencia AGPL-3.0 y el origen Ultralytics condicionan su uso en productos propietarios, por lo que conviene revisar las obligaciones de copyleft antes de integrarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | INT8 y FP32 |
| Idiomas soportados | tailandés (etiqueta `th`); el modelo detecta matrículas, no procesa texto libre |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura YOLOv8 de Ultralytics, un detector de objetos de una sola etapa con backbone CSPDarknet, cuello PAN-FPN y cabeza de detección desacoplada. Se ha obtenido mediante fine-tuning de los pesos preentrenados `Ultralytics/YOLOv8` sobre el dataset `keremberke/license-plate-object-detection`, orientado a la detección de matrículas. La nomenclatura `plate-320` indica una resolución de entrada de 320×320 píxeles, coherente con un despliegue orientado a bajo coste computacional.

No se dispone de información sobre el número exacto de épocas, la composición detallada del dataset de entrenamiento, el uso de aumentos de datos ni si se aplicó algún esquema de destilación o poda adicional. La cuantización INT8 se ha generado presumiblemente mediante calibración post-entrenamiento, aunque el método concreto no se detalla en la información proporcionada. El modelo se exporta a ONNX para inferencia con ONNX Runtime, con soporte explícito para CPU.

## Capacidades

- Detección de matrículas de vehículos tailandesas como clase única de objeto.
- Salida en formato estándar de detección de objetos: cajas delimitadoras con puntuaciones de confianza.
- Inferencia en CPU mediante ONNX Runtime, sin requerir GPU.
- Dos variantes de precisión (INT8 y FP32) para ajustar el compromiso entre rendimiento y exactitud.
- Ejecución ligera (repositorio de 0,1 GB) apta para dispositivos con recursos limitados.
- No incluye reconocimiento óptico de caracteres (OCR): solo localiza la matrícula, no lee su contenido.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto.

## Casos de uso

- Control de acceso en estacionamientos: el modelo localiza la matrícula en la imagen captada por la cámara de entrada y devuelve la caja delimitadora, que después se recorta y se pasa a un OCR para identificar el vehículo. La variante INT8 permite ejecutarlo en un mini-PC o en un dispositivo embebido junto a la cámara.
- Peajes y vías de pago automático: integrado en un pipeline de visión que procesa fotogramas de la cámara de peaje, el detector aísla la matrícula tailandesa antes de la lectura, reduciendo el área de búsqueda del OCR y mejorando la tasa de acierto.
- Vigilancia de flotas y logística: en un sistema que registra la entrada y salida de camiones en un almacén, el modelo puede ejecutarse en CPU sobre imágenes capturadas por cámaras IP, con la variante FP32 si se prioriza la exactitud.
- Aplicaciones móviles de verificación de matrículas: gracias a su tamaño reducido y a la exportación ONNX, puede embeberse en apps que validen matrículas tailandesas en fotografías tomadas por el usuario.
- Análisis retrospectivo de grabaciones: procesamiento por lotes de vídeos de tráfico para extraer cajas de matrículas y construir un índice de vehículos, aprovechando que el modelo funciona en CPU y no requiere infraestructura GPU.
- Sistemas de aparcamiento inteligente en borde: despliegue en dispositivos como Raspberry Pi o Jetson con la variante INT8, donde el bajo consumo y la latencia reducida son críticos para procesar flujos de vídeo en tiempo real.
- Preprocesado para pipelines de OCR especializado: como primera etapa de un sistema mayor, el detector reduce la imagen a la región de la matrícula, lo que simplifica el trabajo de los modelos de reconocimiento de caracteres tailandeses.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Variante | Dataset | mAP@50 | mAP@75 | mAP@50-95 | AR@100 | Precision | Recall | F1 |
|---|---|---|---|---|---|---|---|---|
| plate-320-int8 | CMU Thailand License Plates v1 (valid) | 0,9993 | 0,9289 | 0,7946 | 0,8231 | 1,0000 | 0,9808 | 0,9903 |
| plate-320-int8 | CMU Thailand License Plates v1 (test) | 1,0000 | 1,0000 | 0,7595 | 0,8000 | 1,0000 | 1,0000 | 1,0000 |
| plate-320-int8 | Vehicle Registration Plates v1 (test, zero-shot) | 0,6896 | 0,3020 | 0,3340 | 0,4734 | 0,8588 | 0,5665 | 0,6827 |
| plate-320-int8 | AU Parking v4 (test, all, zero-shot) | 0,1155 | 0,0905 | 0,0769 | 0,0880 | 0,6692 | 0,1060 | 0,1829 |
| plate-320-fp32 | CMU Thailand License Plates v1 (valid) | 0,9993 | 0,9547 | 0,7961 | 0,8288 | 1,0000 | 0,9615 | 0,9804 |
| plate-320-fp32 | CMU Thailand License Plates v1 (test) | 1,0000 | 1,0000 | 0,7810 | 0,8000 | 1,0000 | 1,0000 | 1,0000 |

Las métricas de precisión, recall y F1 se calculan con umbral de confianza superior a 0,05. El rendimiento cae de forma notable en evaluaciones zero-shot sobre datasets externos (Vehicle Registration Plates v1 y AU Parking v4), lo que indica una especialización fuerte en matrículas tailandesas y una capacidad de generalización limitada a otros dominios.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repositorio (0,1 GB) y la resolución de entrada de 320×320, el modelo es muy ligero y puede ejecutarse íntegramente en memoria de sistema.
- GPU recomendadas: no requiere GPU; cualquier GPU con soporte ONNX Runtime (CUDA o TensorRT) aceleraría la inferencia, pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, con amplio margen; también en CPU y en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU); compatible con frameworks que consumen ONNX, como OpenCV DNN o TensorRT tras conversión. No se mencionan despliegues nativos con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| imsobluu/thai-plate-detector | YOLOv8 afinado, ONNX INT8/FP32 | 320×320 (según nomenclatura) | mAP@50 0,9993 en valid tailandés; 0,6896 zero-shot en Vehicle Registration Plates v1 | AGPL-3.0 | Hugging Face |
| Ultralytics/YOLOv8 (base) | Detector genérico de objetos | Configurable (640 por defecto en la familia) | No especializado en matrículas; no disponible en la información | AGPL-3.0 | Ultralytics / Hugging Face |
| keremberke/license-plate-object-detection | Dataset de matrículas (no modelo) | no aplica | no aplica | no disponible | Hugging Face |

No se dispone de datos de otros detectores especializados en matrículas tailandesas en la información proporcionada, por lo que la comparativa se limita al modelo base YOLOv8 y al dataset de referencia.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está afinado para matrículas tailandesas; su rendimiento zero-shot en datasets externos cae drásticamente (mAP@50 de 0,1155 en AU Parking v4), por lo que no debe usarse como detector genérico de matrículas de otros países sin reentrenamiento.
- No realiza OCR: solo devuelve cajas delimitadoras; la lectura de caracteres requiere un modelo adicional.
- Riesgo de falsos positivos y negativos en condiciones de iluminación adversa, oclusión, ángulos extremos o baja resolución, no cuantificado en la información disponible.
- Sesgos: el entrenamiento se basa en un único dataset (`keremberke/license-plate-object-detection`) y la evaluación principal en CMU Thailand License Plates v1; la distribución de vehículos, tipos de matrícula y condiciones de captura puede no representar todos los escenarios reales.
- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial y a la distribución de productos derivados; además, los pesos base de Ultralytics/YOLOv8 están sujetos a la misma licencia, lo que refuerza estas restricciones.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden de ficheros del repositorio del autor, no de una evaluación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no existe validación comunitaria significativa.
- No se documentan requisitos de hardware, latencias ni throughput, por lo que el despliegue en producción requiere una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/imsobluu/thai-plate-detector
- Resultados de accuracy (repositorio del autor): https://github.com/imsobluu/thai-plate-detector/blob/main/benchmarks/results/accuracy.json
- Resultados externos (repositorio del autor): https://github.com/imsobluu/thai-plate-detector/blob/main/benchmarks/results/external.json
- Dataset de entrenamiento: https://huggingface.co/datasets/keremberke/license-plate-object-detection
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Repositorio del autor: https://github.com/imsobluu/thai-plate-detector
