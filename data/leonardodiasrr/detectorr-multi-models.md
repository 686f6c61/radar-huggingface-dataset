# LeonardoDiasRR/detectorr-multi-models

## Resumen

Detectorr Multi Models es un repositorio de artefactos de inferencia publicado por LeonardoDiasRR que contiene los pesos y compilaciones de tres detectores de objetos basados en Ultralytics YOLO26n, la variante nano de la familia YOLO26. El repositorio no entrena modelos nuevos: distribuye binarios ya entrenados (cuerpo, cara y matricula de vehiculo) en tres formatos distintos —PyTorch, TensorRT y ONNX— para el pipeline del proyecto detectorr-multi-dev. Su proposito es desacoplar los ficheros de pesos del codigo fuente del proyecto, de modo que el codigo los descargue directamente desde Hugging Face.

La relevancia practica esta en la combinacion de tres detectores especializados en un unico paquete con artefactos precompilados para cuatro arquitecturas de GPU (Turing sm_75, Ampere sm_86, Hopper sm_90 y Blackwell sm_120) y una exportacion ONNX con ejes dinamicos de batch y resolucion. Esto elimina el paso de compilacion de engines en produccion, que es dependiente de la version exacta de TensorRT y de la compute capability de la GPU.

El repositorio ocupa aproximadamente 0,2 GB, esta etiquetado como tarea `object-detection` y se distribuye bajo licencia AGPL-3.0 de Ultralytics. No es un modelo de lenguaje ni un modelo multimodal generativo: es un conjunto de detectores visuales de un solo paso, orientados a inferencia de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de un solo paso, Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 en ONNX; engines TensorRT compilados (precision exacta no especificada en la model card) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `.pt`, TensorRT `.engine`, ONNX `.onnx` |

Especificaciones adicionales:

| Parametro | Valor |
|---|---|
| Resolucion de exportacion ONNX | 960 px (`imgsz=960`), igual que en produccion |
| Opset ONNX | 12 |
| Version de Ultralytics usada para exportar | 8.4.215 |
| Version de ONNX Runtime validada | 1.32.0 |
| Version de TensorRT de los engines | 11.4.0.106 (tensorrt-cu13) |
| Version de PyTorch de los pesos | 2.12.1+cu130 |
| Ejes dinamicos ONNX | batch y altura/anchura |
| Paridad numerica ONNX vs PyTorch | diferencia absoluta maxima 1,5e-3 en FP32 (verificada a 960 y 640 px) |
| Verificacion de integridad | SHA-256 de los pesos base |
| Tamano del repositorio | 0,2 GB |
| Descargas | 358 |
| Fecha de creacion | 2026-11-16 |
| Ultima actualizacion | 2026-11-27 |

## Arquitectura y entrenamiento

Los tres modelos son instancias de YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, empleada aqui en tareas personalizadas: deteccion de cuerpo completo, deteccion de cara y reconocimiento de matricula. La model card no detalla la topologia interna, el numero de capas ni el dataset de entrenamiento; unicamente indica que los pesos base son modelos Ultralytics YOLO26n con tarea customizada. No se documentan tokens de entrenamiento, composicion del dataset, ni fases de RLHF o DPO, que no aplican a un detector de objetos.

La innovacion tecnica relevante del repositorio no esta en el entrenamiento sino en el empaquetado de inferencia. Se ofrecen engines TensorRT compilados especificamente para cada compute capability (sm_75, sm_86, sm_90, sm_120), lo que evita recompilar en destino pero impone una restriccion estricta: un `.engine` solo carga con la misma version de TensorRT con la que fue compilado y sobre la misma arquitectura de GPU. La exportacion ONNX se realizo con `model.export(format="onnx", imgsz=960, dynamic=True, simplify=True)`, con ejes de batch y resolucion dinamicos, y se valido numericamente contra PyTorch con una tolerancia de 1,5e-3 en FP32 tanto a 960 como a 640 px.

## Capacidades

- Deteccion de personas/cuerpo completo mediante `yolo26n`.
- Deteccion de caras mediante `yolo26n-face`.
- Deteccion y reconocimiento de matriculas de vehiculo mediante `yolo26n-license-plate`.
- Inferencia en tres runtimes: PyTorch (referencia), TensorRT (maximo rendimiento en GPU NVIDIA) y ONNX Runtime (portabilidad).
- Soporte de batch dinamico y resolucion variable en la exportacion ONNX.
- Ejecucion en GPU de arquitecturas Turing, Ampere, Hopper y Blackwell mediante engines precompilados.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente vision por computador.
- Capacidades multilingues: no aplica.

## Casos de uso

- Control de acceso y analitica de aforo: el detector de cuerpo `yolo26n` permite contar personas en tiempo real sobre streams de camara; al ser un modelo nano, encaja en despliegues de borde con latencia baja.
- Reconocimiento de matriculas en aparcamientos o peajes: `yolo26n-license-plate` localiza la placa y el pipeline del proyecto se encarga del OCR posterior; la exportacion ONNX a 960 px mantiene detalle suficiente para placas pequenas.
- Deteccion de caras para desenfoque automatico (privacidad): `yolo26n-face` permite localizar rostros antes de aplicar blur en pipelines de publicacion de video o datasets.
- Procesamiento por lotes offline: la exportacion ONNX con eje de batch dinamico permite procesar lotes de imagenes de tamano variable sin recompilar el grafo.
- Despliegue en flotas heterogeneas de GPU: los engines para sm_75, sm_86, sm_90 y sm_120 permiten servir el mismo modelo en estaciones con RTX 2080, RTX 3060, GPU Hopper y RTX 50xx sin recompilar en cada nodo.
- Integracion en servicios Python existentes: los pesos `.pt` funcionan directamente con la libreria `ultralytics`, lo que simplifica prototipado y validacion antes de pasar a TensorRT.
- Validacion de paridad entre runtimes: los artefactos ONNX y PyTorch permiten comprobar que la salida del engine TensorRT coincide con la referencia dentro de tolerancia en un pipeline de CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la paridad numerica de la exportacion ONNX frente a PyTorch (diferencia absoluta maxima de 1,5e-3 en FP32 a 960 y 640 px), no metricas de precision (mAP) ni de latencia.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; al tratarse de la variante nano de YOLO26, el consumo es reducido y cabe holgadamente en GPU de consumo, pero no se aportan cifras.
- GPU con engine TensorRT precompilado: Turing sm_75 (por ejemplo RTX 2080 Super), Ampere sm_86 (por ejemplo RTX 3060), Hopper sm_90 y Blackwell sm_120 (por ejemplo RTX 50xx).
- GPU sin engine precompilado: es necesario recompilar el `.engine` con TensorRT 11.4.0.106 sobre la misma compute capability, o usar la ruta ONNX/PyTorch.
- Cabe en GPU de consumo: si, segun las arquitecturas cubiertas por los engines (Turing, Ampere y Blackwell de gama consumer).
- Opciones de despliegue: Ultralytics (PyTorch), TensorRT 11.4.0.106, ONNX Runtime 1.32.0. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a deteccion de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Detectorr Multi Models (YOLO26n) | no disponible | no aplica | Deteccion de cuerpo, cara y matricula | AGPL-3.0 | Hugging Face, 358 descargas |
| Ultralytics YOLO26 (modelo base) | no disponible | no aplica | Deteccion de objetos general | AGPL-3.0 | Repositorio Ultralytics |
| YOLOv8n (Ultralytics) | no disponible | no aplica | Deteccion de objetos general | AGPL-3.0 | Repositorio Ultralytics |
| Alternativas de deteccion de caras/matriculas especializadas | no disponible | no aplica | Deteccion de dominio especifico | variable | variable |

La comparacion cuantitativa (mAP, latencia) no esta disponible porque la model card no publica metricas. La diferencia principal frente a los modelos base de Ultralytics es el empaquetado: Detectorr Multi Models anade pesos ya ajustados a cara y matricula, engines TensorRT por arquitectura y exportacion ONNX validada numericamente.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en un servicio en red obliga a liberar el codigo fuente bajo la misma licencia, salvo licencia comercial separada de Ultralytics. Es una restriccion relevante para produccion.
- Los engines TensorRT solo cargan con la version exacta de TensorRT (11.4.0.106) y la misma compute capability; un cambio de driver, version de TensorRT o GPU invalida el artefacto.
- No se publican metricas de precision (mAP) ni de latencia, por lo que no es posible evaluar la calidad del detector sin pruebas propias.
- La model card no documenta el dataset de entrenamiento de las tareas de cara y matricula, lo que impide evaluar sesgos demograficos, de iluminacion o de geografia de matriculas.
- Riesgo de falsos positivos y negativos en condiciones adversas (oclusion, baja resolucion, angulos extremos) no cuantificado.
- El reconocimiento de matriculas se limita a la deteccion de la placa; el OCR es responsabilidad del pipeline externo.
- El repositorio esta en portugues y no incluye documentacion de uso mas alla de los comandos de descarga.
- No hay garantia de mantenimiento: el proyecto tiene 0 likes y un unico autor, con ultima actualizacion en noviembre de 2026.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LeonardoDiasRR/detectorr-multi-models
- Repositorio de Ultralytics (licencia y codigo): https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
