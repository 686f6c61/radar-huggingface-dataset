# dronefreak/OpenSTL-kth20_simvp_moga_one_ep100

## Resumen

OpenSTL-kth20_simvp_moga_one_ep100 es un checkpoint de prediccion video-espaciotemporal entrenado sobre el conjunto de datos KTH Actions. No es un modelo de lenguaje: es un modelo de vision por computador que, dadas 10 fotogramas consecutivos de un video en escala de grises de 128x128 pixeles, predice los 20 fotogramas siguientes. La arquitectura combina SimVP (un predictor espaciotemporal basado en redes convolucionales) con un codificador MogaNet como extractor de caracteristicas, y forma parte del benchmark OpenSTL publicado en NeurIPS 2023 (Datasets and Benchmarks Track).

El modelo lo publica el usuario dronefreak como espejo no oficial de los pesos originales liberados por el CAIRI AI Lab de la Westlake University en el repositorio OpenSTL. El checkpoint cuenta con 15,64 millones de parametros, ocupa unos 0,1 GB en el repositorio y se distribuye bajo licencia Apache-2.0. La tarea concreta es la prediccion de movimiento humano en el benchmark KTH (10 frames de entrada, 20 de salida), con un coste computacional de 76,7 GFLOPs por muestra.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigacion en prediccion de video y como componente preentrenado para tareas de forecasting espaciotemporal en dominios con movimiento humano controlado. No es un modelo generativo de proposito general ni soporta texto, codigo o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + MogaNet (CNN espaciotemporal) |
| Parametros totales | 15.644.007 (15,64 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 frames de 1x128x128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un codificador que comprime cada fotograma a una representacion latente, un modulo de traduccion temporal en el espacio latente y un decodificador que reconstruye los fotogramas futuros. En esta variante el extractor de caracteristicas espaciales es MogaNet, una red convolucional con modulos de agregacion multiorden. La entrada es un tensor de forma (batch, 10, 1, 128, 128) con valores en [0, 1] y la salida es (batch, 20, 1, 128, 128). El checkpoint se entreno durante 100 epocas con un schedule OneCycle sobre el conjunto KTH Actions.

Los datos de entrenamiento son KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), un dataset de video en escala de grises con seis clases de acciones humanas (andar, correr, saltar, etc.). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, mas alla del benchmark estandar 10->20 frames. No hay RLHF, DPO ni ajuste por preferencias: es un modelo puramente supervisado con perdida de reconstruccion (MSE/MAE sobre pixeles). La innovacion tecnica destacable es la combinacion SimVP + MogaNet dentro del framework OpenSTL, que unifica la evaluacion de metodos de prediccion espaciotemporal bajo un mismo protocolo.

## Capacidades

- Prediccion de fotogramas futuros de video: dado un clip de 10 frames en escala de grises de 128x128, genera los 20 frames siguientes.
- Forecasting espaciotemporal en dominios de movimiento humano (KTH Actions).
- Reconstruccion de secuencias de video con metricas de calidad de imagen (MSE, MAE, SSIM, PSNR, LPIPS).
- Inferencia por lotes en CPU y GPU mediante PyTorch y el loader `openstl_hub.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general (solo video de bajo nivel), audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible del benchmark OpenSTL para comparar metodos de forecasting espaciotemporal con las mismas metricas (MSE 42,98; SSIM 0,9065; PSNR 27,16).
- Deteccion de anomalias en secuencias de movimiento: comparando la prediccion del modelo con los frames reales se puede medir la desviacion y marcar eventos anomalos en videos de vigilancia o monitorizacion.
- Preentrenamiento de componentes para tareas de accion humana: el codificador MogaNet puede reutilizarse como extractor de caracteristicas en pipelines de reconocimiento de acciones.
- Prototipado de sistemas de compresion de video predictiva: el modelo permite evaluar la calidad de la prediccion de frames para esquemas de codificacion diferencial.
- Docencia y divulgacion: ejemplo ligero (15,6 M parametros) para explicar arquitecturas SimVP y el framework OpenSTL sin necesidad de GPU de gama alta.
- Validacion de pipelines de inferencia: el checkpoint permite verificar la integracion de OpenSTL v0.3.0, safetensors y PyTorch en entornos de CI antes de escalar a modelos mayores.
- Experimentos de transferencia: ajuste fino sobre datasets propios de video en escala de grises con movimiento acotado, partiendo de los pesos preentrenados en KTH.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 15,6 M | 76,7 G | 48 | 42,98 | 418,7 | 0,9065 | 27,16 | 0,25146 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark OpenSTL (p. ej. PredRNN, ConvLSTM, PhyDNet). No se inventan cifras adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un lote de una muestra (15,6 M parametros en fp32 ~ 62 MB de pesos, mas activaciones de 10x1x128x128 y 20x1x128x128).
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer de los ultimos diez anos, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 48 FPS reportados en la model card para el setting de 100 epocas (medidos en el entorno original de OpenSTL, no re-verificados).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MogaNet (este) | 15,64 M | 10 -> 20 frames, 1x128x128 | 10 frames | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (OpenSTL) | no disponible en la informacion | 10 -> 20 frames | 10 frames | Apache-2.0 | GitHub OpenSTL |
| PredRNN / ConvLSTM (OpenSTL) | no disponible en la informacion | 10 -> 20 frames | 10 frames | Apache-2.0 | GitHub OpenSTL |
| PhyDNet (OpenSTL) | no disponible en la informacion | 10 -> 20 frames | 10 frames | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros ni de rendimiento de las alternativas, por lo que la comparacion cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no responde preguntas y no sirve como asistente conversacional.
- Dominio muy restringido: entrenado solo en KTH Actions (escala de grises, 128x128, movimiento humano controlado); el rendimiento fuera de ese dominio no esta garantizado.
- Sin datos de sesgo documentados: no se han publicado analisis de sesgo, pero el dataset KTH tiene una composicion demografica limitada que puede reflejarse en las predicciones.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir frames plausibles pero incorrectos en secuencias largas o con movimiento no visto.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (KTH Actions) tienen terminos propios que el autor original describe como de uso no comercial; conviene revisarlos antes de cualquier uso comercial.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta de pesos.
- Sin soporte de cuantizacion: no hay variantes GGUF, AWQ ni GPTQ publicadas; el despliegue se limita a PyTorch en fp32/fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_moga_one_ep100
- Dataset KTH Actions (espejo): https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
