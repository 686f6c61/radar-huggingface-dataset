# dronefreak/OpenSTL-human_convlstm_cos_ep50

## Resumen

OpenSTL-human_convlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal de video basado en la arquitectura ConvLSTM, publicado como espejo no oficial de los pesos originales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision que, dadas 4 imagenes consecutivas de 3 canales y 256x256 pixeles, predice los 4 fotogramas siguientes. Se ha entrenado sobre el conjunto de datos Human3.6M, un corpus de captura de movimiento humano con secuencias de video de personas en entornos controlados.

El modelo tiene 15,5 millones de parametros, un tamano muy contenido que lo hace apto para experimentacion en GPU de consumo. Su relevancia es principalmente academica y de investigacion: sirve como linea base reproducible para comparar metodos de forecasting espacio-temporal y para estudiar la evolucion de la prediccion de movimiento humano. La ventana de contexto es fija de 4 fotogramas de entrada y 4 de salida, sin soporte de texto ni de instrucciones.

El checkpoint se distribuye en formato safetensors con copia bit-identica del .pth original, bajo licencia Apache-2.0, aunque los terminos del dataset Human3.6M pueden restringir ciertos usos. El autor del espejo no esta afiliado a los autores originales de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red convolucional recurrente espacio-temporal) |
| Parametros totales | 15.497.216 (15,50 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (dataset Human3.6M con licencia academica propia) |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

ConvLSTM combina convoluciones 2D con celdas LSTM para modelar dependencias espaciales y temporales de forma conjunta. Cada celda recurrente sustituye las operaciones matriciales densas de un LSTM clasico por convoluciones, lo que permite preservar la estructura espacial de los fotogramas a lo largo del tiempo. El modelo recibe una secuencia de 4 fotogramas RGB de 256x256 y genera una prediccion autoregresiva de los 4 siguientes, con 347,0 FLOPs por inferencia segun la documentacion de OpenSTL.

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno, sobre el conjunto Human3.6M (Ionescu et al., TPAMI 2014). No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o secuencias de entrenamiento, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La implementacion es la reimplementacion de ConvLSTM incluida en OpenSTL v0.3.0, y el checkpoint se corresponde con el release `human-weights` del repositorio original.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas observados.
- Forecasting espacio-temporal de movimiento humano en secuencias de 256x256.
- Modelado de dependencias temporales mediante recurrencia convolucional.
- Inferencia en CPU y GPU (verificada una pasada forward en CPU con OpenSTL v0.3.0).
- Carga estricta y reproducible mediante el script `openstl_hub.py` incluido en el repo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Linea base en investigacion de prediccion de video: util para comparar nuevos metodos de forecasting espacio-temporal contra un resultado reproducible con MSE, MAE, SSIM, PSNR y LPIPS publicados.
- Prediccion de movimiento humano en entornos controlados: permite anticipar la pose o el desplazamiento de una persona en los 4 fotogramas siguientes, util en estudios de biomecanica o animacion.
- Prototipado de sistemas de vigilancia o analitica de video: con 15,5 M de parametros y 52 FPS, puede integrarse en pipelines de baja latencia para anticipar trayectorias en escenas con personas.
- Educacion y docencia: ejemplo compacto y bien documentado de arquitectura ConvLSTM para cursos de deep learning aplicado a series temporales de imagenes.
- Generacion de datos sinteticos de movimiento: los fotogramas predichos pueden servir para aumentar datasets de motion capture en tareas de data augmentation.
- Investigacion en compresion de video: la prediccion de fotogramas futuros es una pieza clasica en codificadores predictivos; el modelo sirve como modulo de referencia.
- Reproducibilidad de benchmarks: el espejo bit-identico permite validar resultados de OpenSTL sin depender del release original de GitHub.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 15,5 M | 347,0 | 52 | 125,5 | 1566,7 | 0,9813 | 33,40 | 0,03557 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints de OpenSTL ni con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para una sola muestra (4 x 3 x 256 x 256 de entrada y salida), dado el reducido tamano de 15,5 M de parametros.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia puntual (verificada una pasada forward en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, script `openstl_hub.py` para carga desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput: 52 FPS segun la documentacion de OpenSTL. La latencia concreta por muestra no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 15,5 M | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (PredRNN, SimVP, etc.) | no disponible | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Repo OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible | variable | Prediccion espacio-temporal | no disponible | Implementaciones varias |

No se dispone en la informacion proporcionada de una comparativa numerica con alternativas concretas de la misma categoria mas alla de la propia familia OpenSTL.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto ni instrucciones, por lo que no debe evaluarse como modelo de lenguaje.
- Entrenado exclusivamente sobre Human3.6M: el dominio esta limitado a escenas con personas en entornos controlados; el rendimiento fuera de ese dominio es incierto.
- Ventana fija de 4 fotogramas de entrada y 4 de salida, sin flexibilidad de contexto largo.
- Riesgo de acumulacion de error en predicciones autoregresivas mas alla de los 4 fotogramas previstos.
- Sesgos heredados del dataset Human3.6M (composicion demografica, condiciones de captura, iluminacion y camaras concretas).
- Licencia Apache-2.0 para los pesos, pero los terminos de Human3.6M (licencia academica tras registro) pueden restringir el uso comercial; deben revisarse antes de cualquier despliegue en produccion.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y los metadatos no han sido re-evaluados; las metricas provienen de la documentacion original.
- ConvLSTM es una reimplementacion de un metodo de otro grupo, por lo que conviene citar tambien el paper original de ConvLSTM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_convlstm_cos_ep50
- Repo del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
