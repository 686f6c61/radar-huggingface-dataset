# dronefreak/OpenSTL-kitticaltech_predrnn_one_ep100

## Resumen

OpenSTL PredRNN para KITTI → Caltech Pedestrian es un checkpoint de prediccion de video espacio-temporal entrenado sobre el benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). El modelo implementa PredRNN, una arquitectura recurrente con memoria espacio-temporal desacoplada, y se ha entrenado para predecir 1 fotograma futuro a partir de 10 fotogramas de observacion, con resolucion de 128x160 pixeles y 3 canales RGB. Lo publica el usuario `dronefreak` como espejo no oficial de los pesos `kitticaltech_predrnn_one_ep100.pth` de la release `kitti-weights` del repositorio oficial de OpenSTL (CAIRI AI Lab, Westlake University).

El modelo no es un LLM ni un modelo de lenguaje: es un modelo de vision por computador orientado a forecasting espacio-temporal, con 23,75 millones de parametros y un coste computacional de 1216 GFLOPs por inferencia. Resulta relevante para investigadores que quieran reproducir resultados del benchmark OpenSTL sin tener que reentrenar, y para quienes necesiten una linea base de prediccion de video en escenarios de conduccion y peatones.

La ficha describe un checkpoint de investigacion con licencia Apache-2.0, aunque los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0, lo que restringe el uso comercial de los pesos derivados. El repo incluye `model.safetensors`, el `.pth` original, el log de entrenamiento, un `config.json` con hiperparametros y un script `openstl_hub.py` para cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (recurrente espacio-temporal con memoria desacoplada, reimplementacion en OpenSTL) |
| Parametros totales | 23.748.608 (23,75 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 10 fotogramas (10 x 3 x 128 x 160) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI raw bajo CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

PredRNN es una red neuronal recurrente espacio-temporal que mantiene dos estados de memoria: una memoria temporal clasica y una memoria espacial que se actualiza de forma desacoplada entre capas. En la implementacion de OpenSTL, el modelo procesa secuencias de 10 fotogramas RGB de 128x160 y produce 1 fotograma futuro de la misma resolucion. El checkpoint tiene 23,75 M de parametros y consume 1216 GFLOPs por inferencia segun los datos del autor.

El entrenamiento se realizo durante 100 epocas con un schedule OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evaluo sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF o DPO (no aplicables a un modelo de vision). La innovacion tecnica principal es la memoria espacio-temporal desacoplada de PredRNN y su integracion en el framework OpenSTL, que unifica la evaluacion de metodos de prediccion espacio-temporal.

## Capacidades

- Prediccion de video: genera 1 fotograma futuro a partir de 10 fotogramas RGB de 128x160.
- Forecasting espacio-temporal en escenarios de conduccion y peatones (KITTI, Caltech Pedestrian).
- Inferencia en CPU y GPU con PyTorch (validada una pasada forward en CPU con OpenSTL v0.3.0).
- Carga estricta desde safetensors con bit-exactitud respecto al .pth original.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video.

## Casos de uso

- Prediccion de trayectorias de peatones: el modelo puede anticipar el siguiente fotograma en escenas de Caltech Pedestrian, util para sistemas de asistencia a la conduccion que necesiten estimar movimiento a corto plazo.
- Linea base en investigacion de prediccion de video: sirve como referencia reproducible para comparar nuevos metodos de forecasting espacio-temporal sobre el benchmark KITTI → Caltech.
- Validacion de pipelines de OpenSTL: el script `openstl_hub.py` permite cargar el modelo con carga estricta, util para verificar la integridad de pesos en entornos de investigacion.
- Experimentos de ablacion: al estar el log de entrenamiento incluido, se pueden reproducir hiperparametros y comparar variantes de PredRNN.
- Prototipado de sistemas de vigilancia: prediccion de movimiento en secuencias de video de baja resolucion (128x160) para deteccion temprana de eventos.
- Docencia y formacion: ejemplo practico de modelo recurrente espacio-temporal con pesos abiertos y licencia permisiva para uso academico.
- Pruebas de despliegue en CPU: al validarse una pasada forward en CPU, sirve para entornos sin GPU en tareas de inferencia por lotes pequenos.

## Benchmarks y rendimiento

Resultados publicados por el autor (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 23,7 M | 1216 G | 17 | 130,4 | 1525,5 | 0,9374 | 27,81 | 0,07395 |

No se han publicado resultados comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en fp32 (23,75 M de parametros); el cuello de botella es la activacion de la secuencia de 10 fotogramas a 128x160.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 17 FPS segun los datos del autor; Inferencia en CPU validada pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,75 M | 10 → 1 fotograma, 128x160 | MSE 130,4; SSIM 0,9374; PSNR 27,81 | Apache-2.0 (datos NC) | Hugging Face |
| Otros metodos OpenSTL (p. ej. SimVP, ConvLSTM) | no disponible | no disponible | no disponible en esta ficha | Apache-2.0 | Repo OpenSTL |
| PredRNN original (Wang et al.) | no disponible | no disponible | no disponible | no disponible | Paper original |

No se dispone de datos comparativos detallados de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision: no genera texto ni mantiene conversaciones; no es un LLM.
- Resolucion fija de 128x160 y ventana fija de 10 fotogramas de entrada; no admite otras configuraciones sin reentrenar.
- Entrenado sobre KITTI raw, con licencia CC BY-NC-SA 3.0: el uso comercial de los pesos derivados puede estar restringido; verificar terminos antes de produccion.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir predicciones plausibles pero incorrectas en escenas no vistas.
- Sesgos de dominio: entrenado en escenas de conduccion y peatones; el rendimiento fuera de ese dominio no esta garantizado.
- Es un espejo no oficial: no afiliado ni respaldado por los autores de OpenSTL; cambios o retirada a peticion de los autores.
- Metricas no re-medidas: los resultados proceden de la documentacion de OpenSTL, no de una reevaluacion independiente.
- Sin soporte documentado para cuantizacion ni para frameworks de serving de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_predrnn_one_ep100
- Repo benchmark: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL: https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
