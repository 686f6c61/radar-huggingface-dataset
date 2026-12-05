# dronefreak/OpenSTL-kitticaltech_mim_one_ep100

## Resumen

OpenSTL-kitticaltech_mim_one_ep100 es un checkpoint de prediccion espacio-temporal de video basado en el metodo MIM (Memory In Memory), reimplementado dentro del framework OpenSTL y publicado como espejo no oficial por el usuario dronefreak. El modelo resuelve una tarea concreta: dado un historial de 10 fotogramas consecutivos de video, predecir el siguiente fotograma (10 a 1) en el escenario de transferencia KITTI a Caltech Pedestrian del benchmark OpenSTL. No es un modelo de lenguaje ni un modelo generativo multimodal; es un modelo de vision por computador para forecasting de video.

El checkpoint original procede de la release `kitti-weights` del repositorio OpenSTL del CAIRI AI Lab (Westlake University), presentado en el paper de NeurIPS 2023 Datasets and Benchmarks Track. Este repositorio anade un volcado identico en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`) para facilitar su uso con OpenSTL v0.3.0.

Con 49,16 millones de parametros, una entrada de 10x3x128x160 y una salida de 1x3x128x160, el modelo es ligero y esta pensado para experimentacion en prediccion de video y conduccion autonoma. Su relevancia es acotada: sirve como referencia reproducible de un baseline MIM dentro del benchmark OpenSTL, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), reimplementacion en OpenSTL; red recurrente/convolucional espacio-temporal para prediccion de video |
| Parametros totales | 49.160.192 (49,16 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 10 fotogramas de 3x128x160) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

El modelo implementa el metodo MIM (Memory In Memory), un enfoque de prediccion espacio-temporal de video que combina modulos de memoria con operaciones convolucionales para modelar la evolucion temporal de fotogramas. En OpenSTL, MIM se reimplementa como un metodo mas dentro de su suite de benchmarks, con una interfaz comun de entrada/salida: `pre_seq_length=10` fotogramas observados y `aft_seq_length=1` fotograma predicho, ambos de resolucion 3x128x160.

El entrenamiento se realizo durante 100 epocas con un scheduler OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evaluo en Caltech Pedestrian (Dollar et al., CVPR 2009), configuracion estandar del benchmark KittiCaltech de OpenSTL. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens, composicion del dataset ni uso de RLHF/DPO (no aplica a este tipo de modelo). El checkpoint es un espejo bit a bit del `.pth` original de la release `kitti-weights`, verificado con carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera el siguiente fotograma a partir de 10 fotogramas de entrada.
- Forecasting espacio-temporal en escenarios de conduccion y peatones (KITTI, Caltech Pedestrian).
- Modelado de movimiento y continuidad temporal en secuencias de video de baja resolucion (128x160).
- Inferencia en CPU y GPU (verificada en CPU con OpenSTL v0.3.0).
- Integracion con el ecosistema OpenSTL mediante el loader `openstl_hub.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del procesamiento de video.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline MIM reproducible para comparar metodos espacio-temporales en el benchmark OpenSTL KittiCaltech.
- Reproduccion de resultados academicos: validar las metricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS) del checkpoint original en experimentos propios.
- Desarrollo de sistemas de conduccion autonoma: prototipar modulos de prediccion de la escena inmediata siguiente a partir de camaras de baja resolucion, util para deteccion temprana de obstaculos o peatones.
- Vigilancia y analisis de trafico: estimar el siguiente fotograma en secuencias de camaras fijas para tareas de seguimiento o deteccion de anomalias.
- Evaluacion de pipelines de despliegue: probar integraciones con OpenSTL, PyTorch y safetensors en entornos de investigacion antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo practico de prediccion espacio-temporal con un modelo ligero (49 M de parametros) que cabe en hardware modesto.
- Benchmarking de hardware: medir throughput y latencia (39 FPS reportados) en distintas GPUs para tareas de vision.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 49,2 M | 1858 G | 39 | 125,1 | 1464,0 | 0,9409 | 28,10 | 0,06353 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 49,16 M de parametros en FP32 los pesos ocupan aproximadamente 200 MB, por lo que la huella es muy reducida.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM deberia ser suficiente; no se documentan recomendaciones oficiales.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer (GTX 1060 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, carga via `openstl_hub.py` y `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 39 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 49,16 M | 10x3x128x160 | MSE 125,1; SSIM 0,9409; PSNR 28,10 | Apache-2.0 (datos KITTI con terminos no comerciales) | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. SimVP, PredRNN, ConvLSTM) | no disponible en la informacion | misma configuracion KittiCaltech | no disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de datos numericos de modelos alternativos para una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Modelo especializado en prediccion de video: no procesa texto ni sirve para tareas de lenguaje, razonamiento o codigo.
- Resolucion de entrada fija y baja (128x160): no apto para video de alta definicion sin reentrenamiento o adaptacion.
- Horizonte de prediccion de un solo fotograma: no soporta forecasting multi-paso de forma nativa.
- Los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0, no comercial; aunque los pesos se distribuyan como Apache-2.0, el uso comercial debe revisarse con cuidado.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Posible sesgo hacia escenas de conduccion urbana y peatones del dataset KITTI/Caltech; el rendimiento puede degradarse en dominios distintos.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir predicciones plausibles pero incorrectas en escenas complejas o con oclusiones.
- Sin descargas ni likes en el momento de la consulta: ecosistema de usuarios practicamente inexistente, lo que limita el soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_mim_one_ep100
- Repositorio benchmark: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
