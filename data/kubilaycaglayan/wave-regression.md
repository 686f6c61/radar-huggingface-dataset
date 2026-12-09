# kubilaycaglayan/wave-regression

## Resumen

Wave Regression es un modelo de regresion de imagen que estima la "ondulosidad visual relativa" del agua del mar en una fotografia. Devuelve una puntuacion continua entre 0 (aspecto calmado) y 1 (aspecto agitado), basada en valoraciones manuales. No estima altura fisica de ola, no asigna categoria de estado del mar y no constituye una medida de seguridad. Lo desarrolla kubilaycaglayan y se publica bajo licencia MIT.

Tecnicamente es un EfficientNet-B0 con backbone congelado preentrenado en ImageNet y una cabeza de regresion sigmoide entrenada, exportado a ONNX para inferencia en CPU mediante ONNX Runtime. Se acompana de un segmentador SegFormer-B0 (tambien ONNX, en FP16 via MIGraphX) que genera una mascara de agua, y de un contrato de preprocesado estricto (fast-v2.2) que debe respetarse para obtener resultados validos.

La version actual es la v23 (epoch 12), entrenada sobre 300 imagenes de entrenamiento, 64 de validacion y 64 de test, con un MAE de validacion de 0,0938 y RMSE de 0,1165. El conjunto de test no se evaluo para esta version. El modelo es relevante como ejemplo de pipeline de vision por computador de extremo a extremo (segmentacion + seleccion de region + regresion) empaquetado como artefactos ONNX reproducibles, aunque su alcance y validacion son muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (backbone ImageNet congelado) + cabeza de regresion sigmoide; segmentador auxiliar SegFormer-B0 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 en el regresor ONNX; FP16 en el segmentador via MIGraphX |
| Idiomas soportados | en (metadatos del repositorio; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX (`regressor-fast-v2.2.onnx`, `segformer-b0-step1-448.onnx`); checkpoint PyTorch legacy (`.ckpt`) |

## Arquitectura y entrenamiento

El regresor es un EfficientNet-B0 con backbone congelado (pesos ImageNet) y una cabeza de regresion con activacion sigmoide que produce una puntuacion en [0, 1]. El pipeline completo incluye un SegFormer-B0 que segmenta el agua en la imagen de entrada a 448x448, una proyeccion de la mascara a 224x224 con interpolacion nearest-exact de OpenCV, y un selector de region rectangular que prioriza la retencion del 35% inferior del agua detectada, penaliza el padding negro proyectado y exige una cobertura de agua suficiente. El recorte se mapea a la foto original orientada, se redimensiona con Lanczos4, se centra en un lienzo negro de 224x224, se enmascaran los pixeles no acuaticos y se codifica como JPEG calidad 95 con submuestreo 4:4:4 antes de normalizar con media y desviacion tipica de ImageNet.

El entrenamiento corresponde a la ejecucion v23, con seleccion de la epoch 12 como mejor checkpoint por MAE de validacion. El split snapshot es `20261123T152827864312Z` con 300 fotos de entrenamiento, 64 de validacion y 64 de test. Las etiquetas fueron asignadas por una sola persona sobre una coleccion pequena de fotos, mayoritariamente desde puntos de vista costeros recurrentes. No se documenta uso de RLHF, DPO ni tecnicas de alineacion (no aplica a una tarea de regresion). La exportacion a ONNX se verifico contra el checkpoint PyTorch en ocho imagenes de validacion con tamanos de lote 1 y 8, con una diferencia absoluta maxima de puntuacion de 0,00000218. Los helpers `inference.py`, `model.py` y `preprocessing.py` incluidos en el repositorio son legacy de la v19 y no sirven para inferencia de la v23 sobre fotos crudas.

## Capacidades

- Regresion de imagen: estima una puntuacion continua de ondulosidad visual del agua entre 0 y 1.
- Segmentacion de agua: el SegFormer-B0 auxiliar produce una mascara de agua usada para el recorte.
- Preprocesado robusto a orientacion EXIF y a formatos JPEG, PNG, HEIC y HEIF.
- Seleccion automatica de region de interes centrada en la parte inferior del agua detectada.
- Inferencia en CPU mediante ONNX Runtime para el regresor.
- Inferencia acelerada en FP16 con MIGraphX (ROCm) para el segmentador.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues; no procesa texto.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Monitorizacion costera experimental: procesar una secuencia de fotos de una camara fija en un punto recurrente y registrar la evolucion de la puntuacion de ondulosidad a lo largo del dia, aprovechando que el modelo fue entrenado con vistas costeras recurrentes.
- Filtrado de imagenes en un archivo fotografico: descartar o priorizar fotos de mar segun su aspecto calmado o agitado para curación de colecciones, usando la puntuacion como criterio de ordenacion.
- Etiquetado asistido en proyectos de vision: generar puntuaciones preliminares que un anotador humano revise, reduciendo el coste de construir un dataset propio de ondulosidad.
- Educacion y prototipado de pipelines de vision: servir como ejemplo funcional de cadena segmentacion + seleccion de region + regresion con artefactos ONNX y contrato de preprocesado reproducible.
- Investigacion sobre subjetividad visual: estudiar la correlacion entre la puntuacion del modelo y valoraciones humanas en condiciones controladas, siempre con validacion local previa.
- Integracion en aplicaciones de demostracion: incrustar el regresor ONNX en una app de escritorio o servicio ligero de CPU para mostrar una estimacion orientativa del estado visual del agua, con avisos claros de que no es una medida de seguridad.
- Comparacion de condiciones de iluminacion y camara: analizar como varia la puntuacion ante cambios de luz o angulo en una misma localizacion, como ejercicio de analisis de sensibilidad del modelo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| MAE de validacion (v23) | 0,0938 |
| RMSE de validacion (v23) | 0,1165 |
| MAE de test (held-out) | no evaluado para v23 |
| Diferencia maxima ONNX vs PyTorch (8 imagenes, lotes 1 y 8) | 0,00000218 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K ni equivalentes de vision) en la informacion disponible. Las metricas de validacion entre distintos split snapshots no son directamente comparables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la arquitectura EfficientNet-B0, el regresor es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con soporte ONNX Runtime; el segmentador esta pensado para MIGraphX FP16 sobre ROCm (GPU AMD), y el regresor funciona en CPU.
- Cabe en GPU consumer: si, con margen amplio; tambien funciona solo en CPU para el regresor.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), MIGraphX para el segmentador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El runtime de referencia requiere el entorno Python 3.12 con MIGraphX/ROCm del proyecto de desarrollo.

## Comparativa con modelos similares

| Modelo | Tarea | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Wave Regression (v23) | Regresion de ondulosidad visual del agua | EfficientNet-B0 + cabeza sigmoide, con SegFormer-B0 auxiliar | no disponible | no aplica | MIT | Hugging Face (ONNX) |
| EfficientNet-B0 (ImageNet) | Clasificacion de imagenes generica | EfficientNet-B0 | ~5,3 M (referencia publica) | no aplica | Apache 2.0 (referencia) | Amplia (varias fuentes) |
| SegFormer-B0 | Segmentacion semantica | Transformer jerarquico | ~3,7 M (referencia publica) | no aplica | NVIDIA Source Code License (referencia) | Amplia |

No se dispone de modelos comparables especificos de regresion de ondulosidad del agua en la informacion proporcionada. Los datos de parametros de EfficientNet-B0 y SegFormer-B0 son referencias publicas de sus arquitecturas base, no del modelo aqui descrito.

## Limitaciones y advertencias

- Las etiquetas las asigno una sola persona sobre una coleccion pequena de fotos, mayoritariamente desde puntos de vista costeros recurrentes; el rendimiento en otras localizaciones, angulos, camaras e iluminacion es desconocido.
- La puntuacion es subjetiva y no equivale a altura fisica de ola ni a categoria de estado del mar.
- No debe usarse para navegacion, natacion, surf, avisos de seguridad ni estimacion de altura de ola.
- El conjunto de test no se evaluo para la v23, por lo que no hay estimacion de generalizacion fuera de validacion.
- El preprocesado es estricto: redimensionar una foto cruda directamente a 224x224 y pasarla al regresor produce resultados invalidos. Es obligatorio seguir el contrato fast-v2.2.
- El selector de region falla si no encuentra un recorte fiable de agua inferior; el pipeline debe manejar ese caso.
- Los helpers incluidos en el repositorio (`inference.py`, `model.py`, `preprocessing.py`) son legacy de la v19 y no son validos para la v23.
- El runtime de referencia exige un entorno Python 3.12 con MIGraphX/ROCm; la portabilidad a otros entornos no esta documentada.
- Licencia MIT: permite uso comercial, pero el autor indica que el proyecto es para aprendizaje y experimentacion; la ausencia de validacion externa desaconseja su uso en produccion sin evaluacion propia.
- Riesgo de alucinacion en el sentido de puntuaciones poco fiables fuera de la distribucion de entrenamiento (otras costas, condiciones extremas, fotos no marinas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kubilaycaglayan/wave-regression
- Repositorio de desarrollo: https://github.com/kubilaycaglayan/wave-regression-model
- Servidor MIGraphX de referencia (Step 7): https://github.com/kubilaycaglayan/wave-regression-model/blob/main/scripts_pipeline/step_7_i_migraphx_server.py
- Punto de entrada de prediccion: https://github.com/kubilaycaglayan/wave-regression-model/blob/main/scripts_pipeline/step_7_a_predict.py
