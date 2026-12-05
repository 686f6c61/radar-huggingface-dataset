# dronefreak/OpenSTL-taxibj_simvp_convnext_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_convnext_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ de flujo de multitudes (crowd flow). Lo publica el usuario dronefreak como espejo no oficial del peso `taxibj_simvp_convnext_cos_ep50.pth` del release `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en NeurIPS 2023 Datasets and Benchmarks Track. No es un modelo de lenguaje: es un modelo de vision por computador para forecasting de video, es decir, predice los 4 frames futuros a partir de 4 frames observados.

El modelo combina la arquitectura SimVP (SimVP: Simplified Video Prediction, un encoder-decoder convolucional sin recurrencia) con un backbone ConvNeXt como extractor de caracteristicas espaciales. Con 7,84 millones de parametros y una entrada/salida de 4 x 2 x 32 x 32 (frames, canales, alto, ancho), esta disenado para series temporales de rejillas urbanas, no para texto ni para tareas generativas generales. Su relevancia es acotada: sirve como referencia reproducible de un baseline de OpenSTL para investigacion en prediccion de trafico y flujos espacio-temporales.

El checkpoint se distribuye en safetensors con verificacion bit a bit respecto al `.pth` original, incluye `config.json` con los hiperparametros registrados y un loader (`openstl_hub.py`) que reconstruye el modelo con carga estricta. La licencia es Apache-2.0, aunque los datos de entrenamiento (TaxiBJ) tienen sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvNeXt (encoder-decoder convolucional espacio-temporal) |
| Parametros totales | 7.843.554 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 frames de entrada y 4 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en punto flotante) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es un predictor de video no recurrente que aprende la dinamica temporal mediante capas convolucionales y operaciones de mezcla espacio-temporal, sin celdas LSTM ni mecanismos de atencion. En esta variante, el bloque de extraccion espacial se sustituye por ConvNeXt, lo que aporta un diseno moderno de convoluciones depthwise con normalizacion LayerNorm y activacion GELU. La entrada es un tensor de forma `(batch, 4, 2, 32, 32)` y la salida `(batch, 4, 2, 32, 32)`, correspondiente a 4 frames observados y 4 predichos con 2 canales (flujo de entrada y salida) sobre una rejilla de 32 x 32.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno. No se especifica en la informacion disponible el numero de tokens ni la composicion exacta del dataset mas alla de TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de flujos de multitudes en rejillas urbanas de Pekin. No consta uso de RLHF, DPO ni tecnicas de alineacion, dado que no es un modelo generativo de lenguaje. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de video a corto plazo: genera 4 frames futuros a partir de 4 frames de entrada en una rejilla de 32 x 32 con 2 canales.
- Forecasting espacio-temporal de flujos de multitudes y trafico urbano sobre rejillas.
- Inferencia rapida: 1918 FPS y 2,08 GFLOPs segun la documentacion de OpenSTL.
- Carga estricta y forward pass en CPU verificados con OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del forecasting de rejillas.

## Casos de uso

- Prediccion de flujo de trafico urbano: dado un historico de 4 mapas de densidad de 32 x 32, el modelo estima los 4 mapas siguientes para alimentar paneles de movilidad o simulaciones de demanda.
- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible de SimVP + ConvNeXt sobre TaxiBJ para comparar nuevas arquitecturas con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Reproduccion de experimentos de OpenSTL: el loader `openstl_hub.py` reconstruye el modelo desde el log y permite validar resultados publicados sin reentrenar.
- Prototipado de sistemas de gestion de multitudes: con 1918 FPS el modelo puede ejecutarse en tiempo real sobre rejillas pequenas para estimar ocupacion futura en recintos o zonas urbanas.
- Docencia y formacion: ejemplo compacto (7,84 M de parametros) de pipeline de forecasting con safetensors, config y script de carga.
- Integracion en pipelines de vision: como modulo de prediccion de corto plazo dentro de sistemas mayores de analisis de video o sensores de rejilla, siempre que la resolucion se adapte a 32 x 32.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 7,84M | 2,08G | 1918 | 0,3106 | 14,90 | 0,9845 | 39,76 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el checkpoint ocupa 0,1 GB y el modelo tiene 7,84 M de parametros.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1 GB de VRAM, e incluso en CPU (forward pass verificado en CPU con OpenSTL v0.3.0).
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` de OpenSTL v0.3.0; no consta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 1918 FPS y 2,08 GFLOPs por inferencia segun la documentacion de OpenSTL.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, dentro del propio benchmark OpenSTL existen otras variantes sobre TaxiBJ (por ejemplo, PredRNN, MIM, PhyDNet o Earthformer), pero no se aportan sus metricas en esta ficha.

| Modelo | Parametros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 7,84M | 4 -> 4 frames, 32 x 32 | Apache-2.0 | Hugging Face (espejo) |
| Otras variantes OpenSTL | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Alternativas fuera de OpenSTL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta conversacion.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ, con rejilla de 32 x 32 y 2 canales; no generaliza a otras resoluciones o dominios sin reentrenamiento.
- Ventana muy corta: solo predice 4 frames hacia adelante; no sirve para horizontes largos.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas en regimenes de trafico no vistos.
- Sesgos derivados de los datos de TaxiBJ (Pekin, periodo concreto); pueden no reflejar otras ciudades o patrones.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Para produccion, conviene validar el rendimiento en el dominio objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_convnext_cos_ep50
- Repo benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
