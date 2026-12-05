# dronefreak/OpenSTL-kth20_simvp_convmixer_one_ep100

## Resumen

OpenSTL-kth20_simvp_convmixer_one_ep100 es un checkpoint de prediccion video-espaciotemporal entrenado sobre el conjunto de datos KTH Actions. Implementa la arquitectura SimVP (Simplified Video Prediction) combinada con bloques ConvMixer, dentro del benchmark OpenSTL publicado en NeurIPS 2023 Datasets and Benchmarks Track. El modelo consume 10 fotogramas de entrada de 128x128 en escala de grises y predice los 20 fotogramas siguientes, es decir, una tarea de forecasting espacio-temporal de 10 a 20 frames.

El modelo es un espejo no oficial del checkpoint original `kth20_simvp_convmixer_one_ep100.pth` publicado por el CAIRI AI Lab de la Westlake University en el repositorio OpenSTL. El autor del espejo (dronefreak) ha convertido los pesos a safetensors, anadido un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`). Con 1,54 millones de parametros, es un modelo extremadamente ligero, orientado a investigacion y reproduccion de resultados, no a produccion general.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una linea base de prediccion de video concreta, con licencia Apache-2.0 en los pesos (aunque los datos de entrenamiento tienen sus propios terminos), y permite validar pipelines de OpenSTL sin depender de descargas de GitHub Releases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simplified Video Prediction) con bloques ConvMixer |
| Parametros totales | 1.540.161 (1,54 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de 10 fotogramas de 1x128x128) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 (pesos); datos KTH Actions con terminos propios, uso no comercial segun los autores del dataset |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un codificador-decodificador convolucional puro, sin atencion ni recurrencia, disenado para prediccion de video. El codificador comprime la dimension espacial y expande canales; el modulo de traduccion intermedio modela la dinamica temporal; el decodificador reconstruye los fotogramas futuros. En esta variante, los bloques internos son de tipo ConvMixer, que combinan convoluciones depthwise y pointwise para mezclar informacion espacial y de canales con un coste computacional bajo.

El checkpoint se entrena durante 100 epocas con un schedule OneCycle sobre KTH Actions, con una forma de entrada de 10 x 1 x 128 x 128 y salida de 20 x 1 x 128 x 128. El modelo reporta 18,3 GFLOPs y 175 FPS segun la documentacion de OpenSTL, aunque estas cifras no han sido re-medidas por el autor del espejo. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de lenguaje. La innovacion principal es la simplicidad arquitectonica: sin atencion, logra resultados competitivos en benchmarks de prediccion espacio-temporal a un coste muy reducido.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas en escala de grises de 128x128, genera los 20 fotogramas siguientes.
- Forecasting espacio-temporal de movimiento humano sobre escenas tipo KTH (caminar, correr, saludar, etc.).
- Inferencia en CPU y GPU de gama baja gracias a su tamano reducido (1,54 M de parametros).
- Integracion con el ecosistema OpenSTL para evaluacion estandarizada (MSE, MAE, SSIM, PSNR, LPIPS).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video en escala de grises.

## Casos de uso

- Reproduccion de resultados academicos: cargar el checkpoint con `openstl_hub.py` y verificar las metricas reportadas (MSE 47,31; SSIM 0,8993; PSNR 26,66) sobre KTH Actions para validar pipelines de investigacion.
- Linea base en experimentos de prediccion de video: comparar nuevas arquitecturas contra SimVP+ConvMixer con un coste computacional minimo y una referencia publica reproducible.
- Prototipado de sistemas de vigilancia o monitorizacion de movimiento: el modelo predice la evolucion de una secuencia de fotogramas en escala de grises, util para deteccion temprana de anomalias en video de baja resolucion.
- Docencia y formacion: ejemplo didactico de arquitectura convolucional sin atencion para tareas de forecasting espacio-temporal, con pesos ligeros y carga sencilla.
- Pruebas de integracion en pipelines de OpenSTL: verificar la compatibilidad de versiones (OpenSTL v0.3.0, timm <=0.6.11) y el flujo de carga estricta antes de desplegar modelos mayores.
- Investigacion en compresion de video: usar las predicciones como referencia para codificacion predictiva de fotogramas en escenarios de bajo ancho de banda.
- Benchmarking de hardware: al ser un modelo de 18,3 GFLOPs y 175 FPS, sirve para medir throughput de GPUs y CPUs en tareas de inferencia de video.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 1,5 M | 18,3 G | 175 | 47,31 | 446,1 | 0,8993 | 26,66 | 0,28149 |

No se han publicado comparaciones adicionales con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo pesa aproximadamente 6 MB en safetensors y procesa tensores de 10x1x128x128.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1650, RTX 3050, RTX 4090, A100 o H100; el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en cualquier GPU consumer e incluso en CPU sin problemas de latencia significativos.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 175 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_simvp_convmixer_one_ep100 | 1,54 M | 10x1x128x128 | Prediccion de video KTH | Apache-2.0 (datos con terminos propios) | Hugging Face (espejo no oficial) |
| Otros checkpoints OpenSTL (SimVP, PredRNN, etc.) | Variable | Variable | Prediccion espacio-temporal | Apache-2.0 | GitHub Releases de OpenSTL |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo de lenguaje ni un sistema generativo general; su uso esta limitado a prediccion de video en escala de grises de 128x128.
- Entrenado exclusivamente sobre KTH Actions, con posibles sesgos hacia escenas, iluminacion y tipos de movimiento presentes en ese dataset.
- Riesgo de degradacion fuera de distribucion: la prediccion a 20 fotogramas puede divergir rapidamente en escenas no representadas en KTH.
- Los datos de entrenamiento (KTH Actions) tienen terminos propios que restringen el uso comercial; verificar antes de cualquier despliegue productivo.
- Las metricas reportadas no han sido re-medidas por el autor del espejo; se toman de la documentacion de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores originales de OpenSTL.
- No soporta cuantizacion publicada ni formatos alternativos a PyTorch/safetensors.
- Requiere versiones concretas del entorno (OpenSTL v0.3.0, timm <=0.6.11) para carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_convmixer_one_ep100
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
