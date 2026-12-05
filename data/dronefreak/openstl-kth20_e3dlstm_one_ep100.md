# dronefreak/OpenSTL-kth20_e3dlstm_one_ep100

## Resumen

OpenSTL-kth20_e3dlstm_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado con el metodo E3D-LSTM dentro del benchmark OpenSTL. No es un modelo de lenguaje: es una red neuronal convolucional recurrente que, a partir de 10 fotogramas consecutivos de 128x128 pixeles en escala de grises (1 canal), predice los 20 fotogramas siguientes. Lo publica el usuario dronefreak como espejo no oficial de los pesos originales del release `kth20-weights` del repositorio OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023.

El modelo resuelve el problema de video prediction / spatiotemporal forecasting sobre el dataset KTH Actions (Schuldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de acciones humanas como caminar, correr, saludar o aplaudir. Con 53,51 millones de parametros y un coste de 217,0 GFLOPs por inferencia, es un modelo ligero pensado como referencia de benchmarking y como base para experimentos de forecasting visual, no para despliegue comercial de producto.

Su relevancia actual es acotada: sirve a investigadores que replican resultados de OpenSTL o que necesitan un baseline reproducible de E3D-LSTM en KTH con carga directa desde Hugging Face mediante safetensors. La model card advierte explicitamente de que los pesos son un espejo no oficial y de que el dataset de entrenamiento tiene terminos propios que pueden restringir el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (reimplementacion en OpenSTL; convolucional 3D + LSTM con memoria de corto plazo) |
| Parametros totales | 53.510.144 (53,51 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas (10 x 1 x 128 x 128) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (modelo visual, no linguistico) |
| Licencia | Apache-2.0 (pesos); dataset KTH Actions con terminos propios, gratuito solo para uso no comercial |
| Formato de pesos | safetensors (copia bit-identica sin prefijo DDP `module.`) y .pth original |
| Salida | 20 x 1 x 128 x 128 (20 fotogramas predichos) |
| FLOPs por inferencia | 217,0 G |
| FPS reportado | 17 |
| Entrenamiento | 100 epocas, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM combina convoluciones 3D para extraer caracteristicas espacio-temporales con celdas LSTM que mantienen memoria a corto plazo sobre la dimension temporal, lo que permite modelar dependencias entre fotogramas pasados y futuros. En OpenSTL se reimplementa esta arquitectura como metodo de referencia dentro de un framework unificado de entrenamiento y evaluacion de prediccion espacio-temporal. La entrada es un tensor de forma (batch, 10, 1, 128, 128) con valores en [0, 1] y la salida es (batch, 20, 1, 128, 128).

El entrenamiento se realizo sobre KTH Actions durante 100 epocas con schedule OneCycle. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de la referencia al conjunto KTH, ni menciona tecnicas de RLHF, DPO ni decodificacion especulativa (no aplicables a este tipo de modelo). El checkpoint publicado se reconstruyo a partir del log de entrenamiento (`kth20_e3dlstm_one_ep100.log`) y se verifico con carga estricta y forward en CPU usando OpenSTL v0.3.0; las metricas no se re-evaluaron.

## Capacidades

- Prediccion de video a partir de 10 fotogramas de entrada, generando 20 fotogramas futuros de 128x128 en escala de grises.
- Forecasting espacio-temporal de secuencias de movimiento humano (acciones del dataset KTH: caminar, correr, saltar, saludar, aplaudir, boxing).
- Reconstruccion aproximada de la evolucion visual de una escena a corto plazo (20 pasos temporales).
- Inferencia en CPU y GPU mediante PyTorch, con carga directa desde Hugging Face a traves del helper `openstl_hub.py`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision semantica, audio ni otras capacidades multimodales mas alla del video en escala de grises.

## Casos de uso

- Benchmarking de metodos de video prediction: sirve como baseline reproducible de E3D-LSTM sobre KTH para comparar con otros metodos de OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) bajo la misma metrica (MSE, MAE, SSIM, PSNR, LPIPS).
- Investigacion en forecasting espacio-temporal: permite estudiar la capacidad de un modelo convolucional-recurrente para extrapolar movimiento humano a corto plazo con 10 fotogramas de contexto.
- Reproduccion de resultados academicos: al ser una copia bit-identica del release oficial, facilita la validacion de experimentos publicados sin depender de la descarga del .pth original.
- Prototipado de sistemas de prediccion de movimiento en video de vigilancia o analisis deportivo, siempre que se respeten los terminos no comerciales del dataset KTH.
- Generacion de datos sinteticos de movimiento humano para aumento de dataset en tareas de vision por computador, con las limitaciones de resolucion (128x128) y color (escala de grises).
- Docencia y formacion: ejemplo didactico de pipeline completo de entrenamiento, evaluacion y publicacion de un modelo de prediccion de video con safetensors y Hugging Face Hub.
- Pruebas de integracion de OpenSTL v0.3.0: el helper `openstl_hub.py` permite verificar la carga estricta del checkpoint y el forward en CPU como test de regresion.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 53,5 M | 217,0 G | 17 | 136,40 | 892,7 | 0,8153 | 21,78 | 0,48358 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 53,5 M de parametros y entradas de 10 x 1 x 128 x 128, el modelo cabe holgadamente en cualquier GPU consumer con 4 GB o mas, e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 no suponen cuello de botella por memoria, aunque el throughput vendra limitado por el coste de las convoluciones 3D y las celdas LSTM.
- Cabe en GPU consumer: si, en practicamente todas las GPU con soporte CUDA y al menos 4 GB de VRAM.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; carga via `huggingface_hub` y `safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 17 FPS reportados en la documentacion de OpenSTL para este checkpoint; no se especifica el hardware de medida.
- Almacenamiento: repo de 0,4 GB, incluyendo pesos en dos formatos y el GIF de visualizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_e3dlstm_one_ep100 | 53,5 M | 10 fotogramas 128x128 | Video prediction KTH | Apache-2.0 (pesos); dataset no comercial | Hugging Face (espejo no oficial) |
| Otros metodos de OpenSTL (SimVP, PredRNN, ConvLSTM) | no disponible en la informacion | misma configuracion KTH 10->20 | Video prediction KTH | Apache-2.0 (framework) | Release oficial `kth20-weights` en GitHub |
| E3D-LSTM original (paper de los autores del metodo) | no disponible en la informacion | no disponible | Video prediction | no disponible | Repositorio de los autores originales |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto y rendimiento con alternativas fuera del ecosistema OpenSTL.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde al CAIRI AI Lab (Westlake University) y a los autores originales de E3D-LSTM.
- El dataset KTH Actions es gratuito solo para uso no comercial segun sus autores; cualquier uso comercial de estos pesos debe revisar esos terminos ademas de la licencia Apache-2.0.
- Resolucion limitada a 128x128 en escala de grises y horizonte de prediccion de solo 20 fotogramas; no es adecuado para video en color de alta resolucion ni para predicciones a largo plazo.
- Entrenado exclusivamente sobre acciones humanas de KTH; el rendimiento fuera de ese dominio (escenas naturales, trafico, satelite, etc.) no esta caracterizado y probablemente sera pobre.
- Riesgo de desenfoque y deriva acumulativa en predicciones a partir de los primeros fotogramas, comportamiento tipico de los modelos de video prediction con MSE como objetivo.
- Metricas no re-evaluadas por el publicador del espejo; los valores de la tabla proceden de la documentacion de OpenSTL.
- Sin soporte documentado de cuantizacion ni de runtimes optimizados; el despliegue requiere el stack PyTorch + OpenSTL v0.3.0 + `timm<=0.6.11`.
- No apto para tareas de NLP, agentes, tool calling ni generacion de texto.
- El checkpoint se publico en 2026-12-05 segun los metadatos del repo; verificar la integridad de los ficheros (SHA-256) antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_e3dlstm_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `kth20-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
