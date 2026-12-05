# dronefreak/OpenSTL-human_simvp_swin_cos_ep50

## Resumen

OpenSTL-human_simvp_swin_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M. Implementa la combinacion SimVP + Swin dentro del framework OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal publicado en la track de Datasets and Benchmarks de NeurIPS 2023 por el CAIRI AI Lab de la Westlake University. El modelo no es un modelo de lenguaje: es un predictor de fotogramas futuros que, dadas 4 imagenes consecutivas de 3 canales y 256x256 pixeles, genera los 4 fotogramas siguientes.

El repositorio es un espejo no oficial del checkpoint original `human_simvp_swin_cos_ep50.pth` publicado en la release `human-weights` del repositorio GitHub de OpenSTL. El autor del espejo anade una copia en safetensors bit-identica, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`) que reconstruye el modelo desde el log de entrenamiento y realiza una carga estricta. El checkpoint original y el log no se han modificado.

Con 38,83 millones de parametros (39.089.475 segun el recuento de safetensors) y un coste de 188,0 FLOPs por muestra, el modelo esta pensado para investigacion en forecasting de movimiento humano y para servir como referencia reproducible del benchmark OpenSTL. Su relevancia es metodologica: permite verificar resultados del paper sin reentrenar, aunque su licencia Apache-2.0 no elimina las restricciones que impone la licencia academica del dataset Human3.6M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + Swin (predictor espacio-temporal convolucional con bloques Swin Transformer) |
| Parametros totales | 38,83 M (39.089.475 segun safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones para este checkpoint) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Entrada / salida | 4 x 3 x 256 x 256 → 4 x 3 x 256 x 256 |
| FLOPs | 188,0 |
| FPS | 28 |
| Framework | OpenSTL v0.3.0, PyTorch, timm <= 0.6.11 |
| Dataset de entrenamiento | Human3.6M |
| Epocas | 50, schedule coseno |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que combina un encoder convolucional para extraer representaciones espaciales por fotograma con un modulo de traduccion temporal que modela la evolucion entre frames, y un decoder que reconstruye los fotogramas futuros. En esta variante, el modulo de traduccion incorpora bloques Swin Transformer, que aportan atencion por ventanas desplazadas para capturar dependencias de mayor alcance dentro del volumen espacio-temporal. La entrada y la salida son tensores de 4 fotogramas RGB de 256x256, lo que fija una ventana de observacion y prediccion de 4 → 4 frames.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre Human3.6M, un dataset de captura de movimiento humano con videos multi-vista y anotaciones 3D. No se documenta en la informacion disponible el numero exacto de tokens o muestras procesadas, la composicion detallada del split ni si hubo tecnicas de regularizacion adicionales. El checkpoint incluido corresponde al estado final de esas 50 epocas; no se ha reentrenado ni re-evaluado en el espejo, y las metricas reportadas provienen de la documentacion de OpenSTL.

## Capacidades

- Prediccion de video a corto plazo: genera los 4 fotogramas siguientes a partir de 4 fotogramas observados, con resolucion de 256x256 y 3 canales RGB.
- Forecasting de movimiento humano: especializado en secuencias de Human3.6M, por lo que modela posturas y dinamica corporal en ese dominio.
- Reconstruccion espacio-temporal: produce predicciones densas por pixel, evaluables con MSE, MAE, SSIM, PSNR y LPIPS.
- Inferencia por lotes: el cargador admite tensores de forma (B, 4, 3, 256, 256) y devuelve (B, 4, 3, 256, 256).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni modo thinking: es un modelo puramente visual y deterministico.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU comprobado por el autor del espejo.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: cargar el checkpoint con `load_openstl` y ejecutar `_predict` sobre el split de test de Human3.6M para verificar las metricas publicadas (MSE 133,2, SSIM 0,9799) sin reentrenar. Es el uso principal del repositorio.
- Baseline en investigacion de prediccion de video: servir como referencia SimVP + Swin frente a nuevas arquitecturas (predrnn, convlstm, phyDnet, etc.) evaluadas en el mismo protocolo 4 → 4 y mismo dataset.
- Estudio de forecasting de movimiento humano: analizar como el modelo extrapola posturas a partir de cuatro frames, util en biomecanica o animacion por computador dentro del dominio Human3.6M.
- Desarrollo de pipelines de evaluacion: integrar el cargador y el forward pass en scripts de comparacion de metricas MSE/MAE/SSIM/PSNR/LPIPS para experimentos propios.
- Prototipado de interpolacion y extrapolacion temporal: usar la salida de 4 frames como componente en tareas de suavizado o generacion de secuencias intermedias, siempre dentro de las condiciones del dataset.
- Docencia y divulgacion: ejemplo reproducible de un modelo espacio-temporal con Swin en PyTorch, con pesos en safetensors y carga estricta documentada.
- Pruebas de integracion de OpenSTL: validar la version 0.3.0 del framework y la compatibilidad con timm <= 0.6.11 en entornos nuevos.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en el espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epocas | 38,8 M | 188,0 | 28 | 133,2 | 1599,7 | 0,9799 | 33,16 | 0,03766 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark (predrnn, convlstm, phyDnet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 38,83 M de parametros y entradas de 4 x 3 x 256 x 256, el checkpoint en fp32 ocupa aproximadamente 150 MB y la inferencia por lotes pequenos cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequenos; A100, H100, RTX 4090, RTX 3090 o superiores para lotes grandes o evaluacion completa del split.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060, RTX 3060 y similares con VRAM suficiente para el lote elegido.
- Despliegue: no esta pensado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). Se ejecuta con PyTorch y OpenSTL v0.3.0, instalando `timm<=0.6.11`, `huggingface_hub` y `safetensors`.
- Latencia y throughput: 28 FPS segun la documentacion de OpenSTL; no se detalla la GPU empleada para esa medida.
- Forward pass en CPU verificado por el autor del espejo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_simvp_swin_cos_ep50 | 38,83 M | 4 → 4 frames, 256x256 | Human3.6M | Apache-2.0 (pesos); dataset con licencia academica | Hugging Face (espejo) y release GitHub OpenSTL |
| Otros checkpoints OpenSTL (SimVP, predrnn, convlstm, phyDnet, etc.) | variable | 4 → 4 frames en Human3.6M y otros | Human3.6M y otros | Apache-2.0 | Release `human-weights` de OpenSTL |
| Modelos de prediccion de video genericos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos detallados de alternativas fuera del ecosistema OpenSTL en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio restringido: entrenado exclusivamente en Human3.6M; no se garantiza su comportamiento en otros datasets, escenas o resoluciones distintas de 256x256.
- Ventana fija: solo acepta 4 fotogramas de entrada y predice 4; no admite contexto variable ni secuencias mas largas sin adaptacion.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de NLP.
- Metricas no re-evaluadas: los valores de MSE, MAE, SSIM, PSNR y LPIPS provienen de la documentacion de OpenSTL y no se han recalculado en el espejo.
- Licencia del dataset: Human3.6M se distribuye bajo licencia academica tras registro; sus terminos pueden restringir usos comerciales de modelos entrenados con el, aunque los pesos sean Apache-2.0.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Riesgo de sobreajuste al benchmark: al ser un checkpoint de 50 epocas sobre un unico dataset, su generalizacion fuera de ese dominio no esta documentada.
- Sin cuantizaciones publicadas: no hay versiones GGUF, ONNX ni int8 documentadas; el despliegue requiere PyTorch y la version concreta de OpenSTL.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y timm <= 0.6.11; versiones mas recientes pueden romper la carga estricta.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo demografico ni de equidad en las predicciones de movimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_swin_cos_ep50
- Repositorio benchmark Human3.6M del mismo autor: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
