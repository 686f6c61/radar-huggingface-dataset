# dronefreak/OpenSTL-taxibj_prednet_cos_ep50

## Resumen

OpenSTL-taxibj_prednet_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado sobre el conjunto de datos TaxiBJ de flujo de multitudes, publicado como espejo no oficial por el usuario dronefreak. El modelo original forma parte del benchmark OpenSTL (CAIRI AI Lab, Westlake University), presentado en el track Datasets and Benchmarks de NeurIPS 2023. La tarea es la prevision de video: recibe 4 fotogramas de entrada (2 canales, 32x32) y genera 4 fotogramas futuros de la misma forma.

Aunque el nombre del checkpoint lo etiqueta como PredNet, la propia model card advierte de que los pesos cargan estrictamente como una red SimVP, segun el log de entrenamiento original. Por tanto, debe tratarse con cautela la fila PredNet de la tabla de resultados de TaxiBJ. El checkpoint tiene 4,22 millones de parametros y fue entrenado durante 50 epocas con un scheduler OneCycle.

Es relevante como pieza reproducible de un benchmark academico: el autor anade una copia bit-exacta en safetensors, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`) que reconstruye el modelo y permite una carga estricta. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision especializado en series temporales de rejilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (red convolucional espaciotemporal; etiquetada PredNet en el nombre del checkpoint) |
| Parametros totales | 4.226.850 (4,22 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 → 4) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

Otros datos: forma de entrada 4 x 2 x 32 x 32, forma de salida 4 x 2 x 32 x 32; FLOPs 0,85 G; FPS 5031 (segun documentacion de OpenSTL, no re-medidos); entrenamiento de 50 epocas con OneCycle.

## Arquitectura y entrenamiento

El checkpoint corresponde a una red SimVP, un modelo convolucional puro para prediccion espaciotemporal que aprende la dinamica temporal mediante bloques de convolucion y atencion espacial, sin recurrencia explicita. La model card aclara que el log de entrenamiento registra `method: simvp` con `config_file: ../configs/taxibj/PredNet.py`, y que los pesos cargan estrictamente como SimVP, por lo que la etiqueta PredNet del nombre es enganosa.

El entrenamiento se realizo sobre TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de flujo de multitudes en rejilla de 32x32 con 2 canales, durante 50 epocas con un scheduler OneCycle. No se documentan en la informacion disponible detalles sobre el numero de tokens, composicion del dataset ni tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion practica del repositorio es la conversion a safetensors con verificacion bit-exacta y un cargador que reconstruye la configuracion desde el log.

## Capacidades

- Prediccion espaciotemporal de video: dado un tensor de 4 fotogramas (2 canales, 32x32), genera 4 fotogramas futuros de la misma forma.
- Prevision de flujo de multitudes y trafico sobre rejilla (TaxiBJ).
- Inferencia rapida en CPU: el autor verifico un forward pass en CPU con OpenSTL v0.3.0.
- Carga estricta reproducible mediante `openstl_hub.py` y `config.json`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Prevision de flujo de trafico urbano: el modelo predice la evolucion de la densidad de vehiculos en una rejilla de 32x32 a partir de 4 intervalos previos, util para simulaciones de movilidad y planificacion de rutas.
- Investigacion en prediccion espaciotemporal: sirve como linea base reproducible del benchmark OpenSTL para comparar metodos de forecasting sobre TaxiBJ con metricas estandar (MSE, MAE, SSIM, PSNR).
- Validacion de pipelines de conversion de pesos: el repositorio demuestra una conversion bit-exacta a safetensors con carga estricta, util como referencia para migrar checkpoints de PyTorch.
- Prototipado de sistemas de alerta temprana de congestion: al generar 4 fotogramas futuros, permite anticipar picos de ocupacion en zonas concretas de la rejilla.
- Docencia y experimentacion: su tamano reducido (4,22 M de parametros) y su inferencia en CPU lo hacen adecuado para practicas de aprendizaje profundo espaciotemporal sin GPU.
- Benchmarking de infraestructura: con 5031 FPS declarados y 0,85 GFLOPs, puede usarse para medir el rendimiento de frameworks de inferencia en tareas de vision de baja latencia.

## Benchmarks y rendimiento

Resultados declarados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 12,5M | 0,85G | 5031 | 0,3516 | 15,91 | 0,9828 | 39,29 |

Nota: la tabla declara 12,5M de parametros, mientras que el dato real de safetensors es de 4.226.850 parametros. Esta discrepancia, junto con la advertencia sobre la etiqueta PredNet, debe tenerse en cuenta al interpretar los resultados. No se han publicado en la informacion disponible comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060 o superior) ofrece margen sobrado.
- Cabe en GPU consumer: si, en todas las gamas actuales e incluso en iGPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 5031 FPS declarados en la documentacion de OpenSTL; no re-medidos en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_prednet_cos_ep50 (este) | 4,22 M | 4 → 4 fotogramas | Prediccion espaciotemporal TaxiBJ | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros checkpoints de OpenSTL (TaxiBJ) | variable | 4 → 4 fotogramas | Prediccion espaciotemporal TaxiBJ | Apache-2.0 | Release oficial `taxibj-weights` en GitHub |
| SimVP original (paper) | no disponible | no disponible | Prediccion espaciotemporal general | no disponible | Repositorio de los autores |

No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- La etiqueta PredNet del nombre es incorrecta: los pesos cargan estrictamente como SimVP, segun el log de entrenamiento. Los resultados de la fila PredNet de la tabla de TaxiBJ deben tratarse con cautela.
- Discrepancia entre los 12,5M de parametros declarados en la tabla de resultados y los 4.226.850 reales del safetensors.
- Modelo de vision especializado: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Ventana fija de 4 fotogramas de entrada y salida; no admite contextos variables.
- Entrenado exclusivamente sobre TaxiBJ; el rendimiento fuera de ese dominio (otras ciudades, otras resoluciones, otros canales) no esta validado.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las predicciones pueden divergir de la realidad sin senal de incertidumbre calibrada.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir algunos usos.
- Es un espejo no oficial sin afiliacion con los autores de OpenSTL; las metricas no fueron re-evaluadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_prednet_cos_ep50
- Repositorio del benchmark TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper TaxiBJ / ST-ResNet (AAAI 2017): no disponible en la informacion proporcionada
