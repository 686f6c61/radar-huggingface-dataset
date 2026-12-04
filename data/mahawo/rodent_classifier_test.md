# MaHaWo/rodent_classifier_test

## Resumen

rodent-classifier-yolo-m-224 es un clasificador de imagenes basado en la arquitectura YOLO26 en su variante de clasificacion (yolo26m-cls), exportado a ONNX por el usuario MaHaWo. Su proposito declarado es actuar como modelo de prueba dentro del pipeline sentinel-rat-ml-pipeline: recibe un recorte (crop) de un animal detectado previamente y lo asigna a una de 20 clases taxonomicas, que incluyen roedores (Mus musculus, Rattus norvegicus, Rattus rattus), mustelidos y otros mamiferos, aves, serpientes y hasta una clase "Car" no animal.

El modelo es un clasificador de imagenes de 224 x 224 pixeles con salida softmax de 20 clases, entrenado durante 60 epocas (mejor epoca 56) a partir del checkpoint preentrenado yolo26m-cls.pt con Ultralytics 8.4.102. No se documentan los datos de entrenamiento ni el desglose del dataset, lo que junto con la etiqueta "test model" de la model card limita seriamente su uso mas alla de la validacion de infraestructura.

Es relevante ahora unicamente como referencia tecnica de integracion: muestra el formato de empaquetado (ONNX opset 20 + config.yaml de serving) que el pipeline espera, y ofrece metricas de validacion (top-1 0.89176, top-5 0.98901) que sirven como linea base, aunque no son resultados de test independientes. No es un modelo para produccion ni para decisiones ecologicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 variante clasificacion (yolo26m-cls), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 224 x 224) |
| Tipos de cuantizacion | no disponible (solo se distribuye el grafo ONNX en float32) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 20), tensor de entrada `images` float32 [1, 3, 224, 224], salida `output0` float32 [1, 20] |

## Arquitectura y entrenamiento

La arquitectura corresponde a la tarea de clasificacion de Ultralytics YOLO26 en tamano "m" (medium), es decir, una red convolucional de clasificacion de imagenes, no un detector. El grafo exportado termina en una capa softmax que produce directamente probabilidades sobre las 20 clases. El preprocesado es fijo: redimensionar el lado corto a 224, recorte central a 224 x 224 y escalado de pixeles a [0, 1]; el recorte central descarta los extremos del lado largo en imagenes no cuadradas.

El entrenamiento parte del checkpoint preentrenado yolo26m-cls.pt, con Ultralytics 8.4.102, 60 epocas con paciencia de early stopping de 20, batch y optimizador automaticos y semilla 0 determinista. La composicion del dataset de entrenamiento no esta documentada. No se menciona RLHF, DPO ni tecnicas de alineacion, algo esperable en un clasificador visual. Tampoco se documenta calibracion de las probabilidades (la model card indica explicitamente "Calibration: None"), por lo que las salidas softmax no deben interpretarse como probabilidades calibradas.

## Capacidades

- Clasificacion de imagenes en 20 clases taxonomicas fijas (roedores, aves, serpientes, mamiferos y una clase "Car").
- Entrada de imagen RGB con preprocesado determinista (resize + center crop + escalado a [0, 1]).
- Salida de distribucion de probabilidad sobre las 20 clases mediante softmax.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la clasificacion.
- No existe clase "unknown" ni "empty": siempre asigna probabilidad a una de las 20 clases.

## Casos de uso

- Validacion de infraestructura del pipeline: el caso de uso declarado es probar sentinel-rat-ml-pipeline de extremo a extremo, verificando que el contrato de entrada/salida (tensor `images` [1, 3, 224, 224] y `output0` [1, 20]) y el config.yaml de serving se respetan correctamente.
- Pruebas de integracion ONNX Runtime: sirve para validar el despliegue de grafos ONNX opset 20 en el runtime objetivo antes de sustituirlo por un modelo entrenado con datos reales.
- Clasificacion de recortes en trampas camara (camera-trap) en fase de prototipo: dado un crop de animal detectado por un detector previo, el modelo asigna una de las 20 especies, util para probar el flujo deteccion-clasificacion sin depender de un modelo definitivo.
- Filtrado de falsos positivos en deteccion: la clase "Car" permite comprobar si el pipeline descarta correctamente recortes que no son animales, aunque el modelo no ofrece clase "unknown".
- Benchmark interno de latencia: al ser un ONNX de clasificacion a 224 x 224, permite medir throughput y latencia del hardware objetivo con una carga realista y ligera.
- Docencia y ejemplos de despliegue: util como ejemplo minimo de modelo ONNX con manifiesto de serving para demostrar el formato de empaquetado (model.onnx + config.yaml) en talleres o documentacion interna.

## Benchmarks y rendimiento

Metricas del checkpoint exportado (mejor epoca, 56 de 60) sobre el split de validacion usado durante el entrenamiento. El propio autor advierte que el split de validacion se uso para seleccionar el checkpoint, por lo que no son resultados de test independientes.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 0.89176 |
| Top-5 accuracy | 0.98901 |
| Validation loss | 0.47456 |

No se han publicado resultados de benchmarks frente a modelos comparables en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision al no documentarse el numero de parametros; para un clasificador YOLO26 de tamano "m" a 224 x 224 en float32, la huella es del orden de cientos de MB, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime (CUDA o CPU) deberia poder ejecutar el grafo.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano reducido del grafo, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (principal, dado el formato), y en general cualquier runtime compatible con ONNX opset 20; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador visual).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros clasificadores de camera-trap comparables (por ejemplo, variantes de YOLO-cls o clasificadores de especies) con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo de prueba (test model) no validado para decisiones ecologicas, de control de plagas o de seguridad, incluida la identificacion de serpientes venenosas.
- No se documentan los datos de entrenamiento, por lo que se desconocen sesgos de dataset, desbalance de clases y cobertura geografica o de iluminacion.
- Las metricas de validacion no son independientes: el split de validacion se uso para seleccionar el checkpoint.
- No existe clase "unknown" ni "empty": cualquier entrada recibe una de las 20 etiquetas, lo que provoca clasificaciones forzadas en imagenes fuera de distribucion.
- Fuera de alcance: especies no incluidas en la lista de 20 clases, angulos de camara que no permitan ver rasgos de cara o cabeza, e identificacion o seguimiento de individuos.
- Sin calibracion de probabilidades: las salidas softmax no deben usarse como confianza calibrada en umbrales de produccion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software que lo integre y se distribuya o exponga por red; revisar compatibilidad antes de uso comercial.
- El preprocesado con recorte central descarta informacion del lado largo de imagenes no cuadradas, lo que puede degradar la clasificacion en crops alargados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MaHaWo/rodent_classifier_test
- Ultralytics (framework de entrenamiento y exportacion): https://github.com/ultralytics/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios del pipeline sentinel-rat-ml-pipeline ni demos adicionales.
