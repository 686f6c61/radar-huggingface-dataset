# dronefreak/OpenSTL-fmnist_e3dlstm_one_ep200

## Resumen

OpenSTL-fmnist_e3dlstm_one_ep200 es un checkpoint de prediccion espaciotemporal entrenado con el framework OpenSTL sobre el benchmark sintetico Moving Fashion-MNIST. Implementa el metodo E3D-LSTM, una variante de LSTM con puertas 3D que combina convoluciones espaciales y recurrencia temporal para predecir los siguientes fotogramas de una secuencia de video. El modelo toma 10 fotogramas de entrada de 64x64 en escala de grises y genera 10 fotogramas futuros, con 51,35 millones de parametros y un coste de 298,9 GFLOPs por inferencia.

No es un modelo de lenguaje ni un modelo generativo de proposito general: es un artefacto de investigacion para benchmarking de aprendizaje predictivo espaciotemporal. Lo publica el usuario dronefreak como espejo no oficial del checkpoint original `fmnist_e3dlstm_one_ep200.pth` de la release `mfmnist-weights` del repositorio OpenSTL del CAIRI AI Lab (Westlake University). La copia en safetensors es bit-identica al `.pth` original y se ha verificado con carga estricta y forward en CPU con OpenSTL v0.3.0.

Su relevancia es acotada: sirve como referencia reproducible para comparar metodos de prediccion de video (E3D-LSTM, SimVP, PredRNN, etc.) dentro del ecosistema OpenSTL, y como ejemplo de empaquetado de pesos en safetensors con loader propio. No esta pensado para despliegue en produccion ni para tareas fuera del benchmark Moving Fashion-MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (LSTM con puertas 3D y convoluciones espaciales, reimplementacion en OpenSTL) |
| Parametros totales | 51.347.456 (51,35 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada x 1 canal x 64 x 64 pixeles |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision/video, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos) |
| FLOPs por inferencia | 298,9 G |
| FPS medido | 18 |
| Salida | 10 fotogramas x 1 canal x 64 x 64 pixeles |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM es una celda recurrente que incorpora convoluciones 3D en las puertas de un LSTM para capturar dependencias espaciotemporales conjuntamente. En la implementacion de OpenSTL, el modelo procesa secuencias de 10 fotogramas de 64x64 en un solo canal y produce una prediccion autoregresiva de otros 10 fotogramas. La arquitectura es puramente recurrente-convolucional, sin mecanismos de atencion ni componentes transformer.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que los digitos de ropa se desplazan por el plano de la imagen. No se documenta en la informacion disponible el numero de tokens (fotogramas) vistos, la composicion exacta del dataset ni si hubo tecnicas de refinamiento tipo RLHF (no aplicables en este dominio). La model card indica que las metricas provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes.
- Forecasting espaciotemporal en secuencias sinteticas de 64x64 en escala de grises.
- Reconstruccion de trayectorias de objetos en movimiento (en el dominio Moving Fashion-MNIST).
- Inferencia en CPU y GPU mediante PyTorch (forward verificado en CPU con OpenSTL v0.3.0).
- Carga estricta de pesos desde safetensors o `.pth` con el loader `openstl_hub.py` incluido.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video sintetico.

## Casos de uso

- Benchmarking de metodos de prediccion de video: usar el checkpoint como linea base E3D-LSTM para comparar MSE, MAE, SSIM y PSNR frente a otros metodos de OpenSTL (SimVP, PredRNN, ConvLSTM) sobre Moving Fashion-MNIST con la misma particion 10 a 10.
- Reproducibilidad de experimentos academicos: cargar los pesos bit-identicos al release original para verificar resultados publicados sin depender de la release de GitHub.
- Docencia en aprendizaje espaciotemporal: ilustrar el funcionamiento de un LSTM con puertas 3D sobre un dataset sintetico pequeno (0,4 GB) que cabe en cualquier equipo.
- Pruebas de integracion de pipelines de inferencia: validar el flujo de carga safetensors + forward con OpenSTL v0.3.0 en entornos CI antes de escalar a modelos mayores.
- Desarrollo de sistemas de prediccion de movimiento en dominios controlados: servir de punto de partida conceptual para tareas de forecasting sobre secuencias de imagenes de bajo coste computacional (298,9 GFLOPs, 18 FPS).
- Generacion de visualizaciones comparativas ground truth vs prediccion: el repo incluye el GIF de referencia para inspeccion cualitativa del comportamiento del modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 51,0 M | 298,9 G | 18 | 35,35 | 110,09 | 0,8722 | 21,27 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos en este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (51,35 M de parametros, ~205 MB de pesos mas activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, GTX 1660, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` facilita la carga desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput medido: 18 FPS segun la documentacion de OpenSTL. Latencia por inferencia no disponible de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | MSE (Moving FMNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| E3D-LSTM (este checkpoint) | 51,35 M | 10 a 10, 64x64 | 35,35 | Apache-2.0 | Hugging Face (espejo) + release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM) | no disponible en la informacion proporcionada | 10 a 10, 64x64 | no disponible en la informacion proporcionada | Apache-2.0 (OpenSTL) | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de otros metodos sobre el mismo benchmark para completar la tabla con rigor.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona sobre secuencias sinteticas tipo Moving Fashion-MNIST de 64x64 en escala de grises; no generaliza a video real ni a otras resoluciones.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni conversacion.
- Riesgo de deriva acumulada en predicciones autoregresivas de 10 pasos, comun en modelos recurrentes de video.
- Calidad limitada: MSE de 35,35 y MAE de 110,09 sobre pixeles en [0,1] indican predicciones borrosas; SSIM 0,8722 y PSNR 21,27 confirman que la reconstruccion es aproximada.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL; los creditos corresponden al CAIRI AI Lab y a los autores originales de E3D-LSTM.
- Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion de OpenSTL.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (Fashion-MNIST derivado) tienen sus propios terminos que pueden restringir ciertos usos.
- Requiere la version OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta de pesos.
- No apto para produccion en tareas reales de vision; su valor es exclusivamente de investigacion y benchmarking.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_e3dlstm_one_ep200
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
