# dronefreak/OpenSTL-kth20_predrnnv2_one_ep100

## Resumen

OpenSTL-kth20_predrnnv2_one_ep100 es un checkpoint de prediccion de video espacio-temporal entrenado sobre el conjunto de datos KTH Actions, publicado como espejo no oficial del release `kth20-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). Implementa el metodo PredRNN.V2 dentro del benchmark OpenSTL, presentado en NeurIPS 2023 Datasets and Benchmarks Track. El modelo no es un LLM: es una red neuronal espacio-temporal que, dadas 10 imagenes consecutivas de 128x128 en escala de grises, predice los 20 fotogramas siguientes.

El checkpoint contiene 23,58 millones de parametros y se distribuye en formato safetensors con una copia bit-identica del `.pth` original. Su relevancia es acotada: sirve como referencia reproducible para investigacion en forecasting espacio-temporal y como baseline dentro de la suite OpenSTL, no como modelo de produccion general. La model card indica que las metricas provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

El modelo se entrenó durante 100 epocas con schedule OneCycle sobre KTH Actions, un dataset de accciones humanas (caminar, correr, saludar, etc.) grabado en video. La licencia del codigo y los pesos es Apache-2.0, pero los terminos del dataset KTH restringen el uso comercial de los pesos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espacio-temporal con memoria dual, reimplementada en OpenSTL) |
| Parametros totales | 23.584.768 (23,58 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo); dataset KTH con terminos propios |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada | tensor (batch, 10, 1, 128, 128), valores en [0, 1] |
| Salida | tensor (batch, 20, 1, 128, 128) |
| FLOPs | 2815,0 G |
| FPS (referencia) | 7 |
| Epocas de entrenamiento | 100, schedule OneCycle |

## Arquitectura y entrenamiento

PredRNN.V2 es una red recurrente espacio-temporal que combina celdas LSTM con un modulo de memoria espacial compartida entre capas (spatiotemporal LSTM), disenado para modelar dependencias de corto y largo plazo en secuencias de video. OpenSTL reimplementa el metodo original de Wang et al. dentro de un framework unificado de benchmarking, con celdas convolucionales que operan sobre mapas de 128x128.

El entrenamiento se realizo durante 100 epocas con scheduler OneCycle sobre KTH Actions, un dataset de 2004 (Schüldt, Laptev y Caputo, ICPR 2004) con seis clases de acciones humanas. No se documenta en la informacion disponible el numero exacto de tokens o fotogramas vistos, la composicion detallada del split ni si hubo tecnicas de regularizacion adicionales mas alla del schedule. La tarea es prediccion determinista de 10 a 20 fotogramas, sin decodificacion especulativa ni mecanismos de atencion lineal.

## Capacidades

- Prediccion de video espacio-temporal: genera 20 fotogramas futuros a partir de 10 observados en escala de grises a 128x128.
- Forecasting de movimiento humano: modela continuidad de movimiento en secuencias de acciones como caminar, correr, saludar o aplaudir.
- Inferencia determinista: produce una unica prediccion por entrada, sin muestreo estocastico documentado.
- Carga estricta en OpenSTL v0.3.0: compatible con el loader `openstl_hub.py` incluido y con forward pass en CPU verificado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual y de regresion de fotogramas.

## Casos de uso

- Baseline de investigacion en prediccion de video: util para comparar nuevos metodos espacio-temporales contra PredRNN.V2 en el benchmark KTH con la misma configuracion 10 a 20.
- Reproducibilidad de experimentos: el checkpoint bit-identico y el `config.json` con hiperparametros registrados permiten replicar resultados de OpenSTL sin depender del release original en GitHub.
- Deteccion de anomalias en video de vigilancia: comparar fotogramas predichos con los reales para senalar desviaciones de movimiento en secuencias monocromas de baja resolucion.
- Prototipado de sistemas de forecasting de movimiento: integracion en pipelines de investigacion que necesiten un modelo ligero (23,58 M de parametros) para generar continuaciones de secuencias.
- Docencia y formacion: ejemplo didactico de redes recurrentes espacio-temporales con pesos publicos y licencia permisiva para cursos de vision por computador.
- Evaluacion de tecnicas de compresion o cuantizacion: al ser un modelo pequeno, sirve como banco de pruebas para medir el impacto de la cuantizacion en metricas SSIM/PSNR.
- Generacion de interpolacion temporal controlada: usar los 20 fotogramas predichos como continuacion de una secuencia corta en tareas de analisis de movimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 23,6 M | 2815,0 G | 7 | 39,57 | 368,8 | 0,9099 | 28,01 | 0,21478 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split mas alla de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 para un batch de 1 (23,58 M de parametros mas activaciones de 10x1x128x128 y 20x1x128x128); no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU, segun la verificacion de forward pass indicada en la model card.
- Cabe en GPU consumer: si, con margen amplio, incluidas GPUs de gama baja y portatiles.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `openstl_hub.py` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 7 FPS de referencia segun la model card; no se especifica el hardware usado para esa medicion.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos (ConvLSTM, SimVP, PredRNN, MIM, etc.) sobre el mismo split KTH 10 a 20 con los que establecer una comparativa numerica fiable. La comparativa cualitativa seria:

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN.V2 (este) | 23,58 M | 10 x 1 x 128 x 128 | Prediccion 10 a 20 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL | no disponible | no disponible | Prediccion espacio-temporal | Apache-2.0 | Repo OpenSTL |
| Alternativas fuera de OpenSTL | no disponible | no disponible | Prediccion de video | variable | no disponible |

## Limitaciones y advertencias

- Modelo de vision, no linguistico: no procesa texto ni mantiene conversaciones; cualquier uso como LLM es invalido.
- Entrada fija y de baja resolucion: solo acepta 10 fotogramas de 128x128 en un canal; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Entrenado exclusivamente en KTH Actions: generaliza mal fuera de acciones humanas monocromas y de ese dominio.
- Metricas no re-medidas: los valores de MSE, MAE, SSIM, PSNR y LPIPS provienen de la documentacion de OpenSTL y no han sido verificados por el autor del espejo.
- Restricciones de licencia: aunque los pesos son Apache-2.0, el dataset KTH tiene terminos propios que limitan el uso comercial; hay que revisarlos antes de cualquier despliegue productivo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarlo los autores originales.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero fisicamente incorrectos, especialmente en secuencias largas.
- Sin soporte documentado de cuantizacion ni de despliegue en runtimes de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_predrnnv2_one_ep100
- Repo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (arXiv 2306.11249): https://arxiv.org/abs/2306.11249
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
