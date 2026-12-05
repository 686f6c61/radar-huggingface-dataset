# dronefreak/OpenSTL-taxibj_phydnet_cos_ep50

## Resumen

OpenSTL-taxibj_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PhyDNet dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve un problema concreto de prevision de flujo de multitudes sobre la ciudad de TaxiBJ: recibe 4 fotogramas de entrada con 2 canales (flujo de entrada y de salida) en rejillas de 32x32 y predice los 4 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general; es un modelo de vision por video de proposito especifico para series espacio-temporales.

El checkpoint que nos ocupa es un espejo no oficial del archivo original `taxibj_phydnet_cos_ep50.pth` publicado en la release `taxibj-weights` del repositorio OpenSTL. El autor del repo (dronefreak) anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`) para facilitar su uso desde Hugging Face Hub. La model card indica 3,09 M de parametros, mientras que el recuento real del safetensors asciende a 5.831.340 parametros; la discrepancia probablemente se debe a que el recuento de la card excluye parametros no entrenables o buffers.

La relevancia de esta ficha es acotada pero clara: sirve como referencia reproducible para quien quiera evaluar o reutilizar un baseline de prediccion espacio-temporal en trafico, con licencia Apache-2.0 y sin dependencia de pesos propietarios. Entrenado durante 50 epocas con schedule coseno, el modelo reporta MSE 0.3622, MAE 15.53, SSIM 0.9828 y PSNR 39.46 sobre TaxiBJ en la configuracion 4 a 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (red espacio-temporal con descomposicion en dinamica fisica y residual; implementacion de OpenSTL) |
| Parametros totales | 5.831.340 (safetensors); la model card declara 3,09 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada y 4 de salida |
| Tipos de cuantizacion | no disponible (entrenado y publicado en FP32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada | tensor `4 x 2 x 32 x 32` (T, C, H, W), valores en [0, 1] |
| Salida | tensor `4 x 2 x 32 x 32` (T, C, H, W) |
| FLOPs | 5,60 G |
| FPS | 982 |
| Dataset de entrenamiento | TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017) |
| Epocas de entrenamiento | 50 con schedule coseno |

## Arquitectura y entrenamiento

PhyDNet es una red neuronal recurrente espacio-temporal que descompone la dinamica de la serie en dos ramas: una rama fisica que modela la evolucion mediante celdas recurrentes con memoria de dinamica (PhyCell) y una rama residual convolucional que captura los patrones no explicados por el modelo fisico. La implementacion incluida en OpenSTL reproduce este esquema sobre tensores de 32x32 con 2 canales, con una ventana fija de 4 fotogramas de observacion y 4 de prediccion. El checkpoint se entreno durante 50 epocas con un schedule de learning rate coseno sobre el conjunto TaxiBJ de flujo de multitudes en la ciudad de Pekin.

No se dispone de informacion detallada sobre el numero exacto de tokens o muestras procesadas, la composicion exacta del dataset mas alla de su origen TaxiBJ, ni sobre el uso de tecnicas de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion tecnica principal es la citada descomposicion fisica-residual, que permite al modelo capturar tanto la dinamica de adveccion del flujo como las desviaciones locales. El checkpoint se distribuye con hiperparametros registrados en `config.json`, generado a partir del log de entrenamiento, y el autor verifica una carga estricta y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de flujo de multitudes en rejillas de 32x32 con 2 canales (flujo de entrada y de salida).
- Pronostico de 4 fotogramas futuros a partir de 4 fotogramas observados (configuracion 4 a 4).
- Modelado de dinamicas fisicas mediante la rama PhyCell y de residuos mediante la rama convolucional.
- Inferencia rapida: 982 FPS y 5,60 G FLOPs segun la documentacion de OpenSTL.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo de razonamiento explicito, vision general, audio ni otras modalidades fuera de la serie espacio-temporal.
- Integrable con el ecosistema OpenSTL para evaluacion comparativa con otros metodos del benchmark.

## Casos de uso

- Prediccion de flujo de trafico urbano: el modelo recibe 4 mapas de flujo de 32x32 y devuelve los 4 siguientes, lo que permite anticipar la evolucion del trafico en una rejilla urbana con horizonte corto y bajo coste computacional.
- Benchmarking de metodos espacio-temporales: sirve como baseline PhyDNet reproducible en TaxiBJ para comparar con ST-ResNet, ConvLSTM, PredRNN y otros metodos incluidos en OpenSTL.
- Prototipado de sistemas de gestion de multitudes: util para simulaciones de aforo en eventos o estaciones, donde la prediccion a corto plazo de la densidad de personas permite activar protocolos de control.
- Investigacion en modelos fisicos informados: la separacion entre dinamica fisica y residual facilita estudios sobre la contribucion de cada rama a la prediccion final.
- Educacion y docencia: ejemplo compacto (pocos millones de parametros) para ensenar prediccion espacio-temporal, carga de checkpoints y evaluacion con MSE, MAE, SSIM y PSNR.
- Integracion en pipelines de investigacion con OpenSTL: el cargador `openstl_hub.py` permite reconstruir el modelo desde el log y ejecutar inferencia en CPU sin necesidad de GPU.
- Generacion de visualizaciones comparativas: el GIF incluido en el repo ilustra ground truth frente a prediccion, util para comunicacion cientifica y demos.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 3,09 M | 5,60 G | 982 | 0,3622 | 15,53 | 0,9828 | 39,46 |

No se han publicado en la informacion disponible resultados comparativos adicionales con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 dado el tamano del modelo (5,83 M de parametros) y la forma de entrada (4 x 2 x 32 x 32).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. No requiere GPU de centro de datos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso puede ejecutarse en CPU.
- Opciones de despliegue: inferencia directa con PyTorch y OpenSTL v0.3.0; el cargador `openstl_hub.py` facilita la carga desde Hugging Face Hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 982 FPS segun la documentacion de OpenSTL, lo que equivale a aproximadamente 1 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (TaxiBJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 5,83 M (safetensors) | 4 a 4 fotogramas, 32x32, 2 canales | 0,3622 | Apache-2.0 | Hugging Face y release OpenSTL |
| Otros metodos OpenSTL (ConvLSTM, PredRNN, SimVP, etc.) | no disponible en la informacion proporcionada | misma configuracion 4 a 4 | no disponible en la informacion proporcionada | Apache-2.0 (OpenSTL) | release OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible | no disponible | no disponible | no disponible | publicacion original |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice flujo de multitudes en rejillas de 32x32 con 2 canales; no es reutilizable para otras tareas sin reentrenamiento.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite contextos variables ni horizontes largos sin cambios en la arquitectura.
- Entrenado exclusivamente sobre TaxiBJ (Pekin); el rendimiento en otras ciudades o dominios no esta validado y probablemente degrade.
- La model card advierte de que los datos de entrenamiento tienen sus propias condiciones, que pueden restringir algunos usos aunque el codigo y los pesos sean Apache-2.0.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a los autores de PhyDNet; las metricas no han sido re-evaluadas, solo se verifico la carga estricta y el forward en CPU.
- Discrepancia entre el recuento de parametros de la card (3,09 M) y el safetensors (5,83 M); conviene verificar el recuento real antes de citar cifras.
- No dispone de capacidades de texto, razonamiento, codigo ni agentes; no debe presentarse como un modelo de lenguaje.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de predicciones fisicamente implausibles en regimenes de trafico no vistos durante el entrenamiento.
- No se han publicado analisis de sesgos ni evaluaciones de robustez fuera del benchmark original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_phydnet_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017): referencia citada en la model card, sin URL directa en la informacion proporcionada.
