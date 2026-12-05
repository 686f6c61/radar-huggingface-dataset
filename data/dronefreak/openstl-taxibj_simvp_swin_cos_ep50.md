# dronefreak/OpenSTL-taxibj_simvp_swin_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_swin_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ, un benchmark de flujos de multitudes de taxis en Pekin representados como mapas de calor bidimensionales. El modelo combina la arquitectura SimVP (SimVP: Simplified Video Prediction) con un backbone Swin Transformer, y forma parte del benchmark OpenSTL publicado por el CAIRI AI Lab de la Westlake University en NeurIPS 2023 (Datasets and Benchmarks Track). No es un modelo de lenguaje: es un modelo de vision por computador especializado en forecasting de video y series espacio-temporales.

La tarea concreta es la prediccion de 4 fotogramas futuros a partir de 4 fotogramas observados, con entradas de forma 4 x 2 x 32 x 32 (tiempo, canales, alto, ancho). El modelo tiene 9,66 millones de parametros y consume 2,56 GFLOPs por inferencia, lo que lo situa en la categoria de modelos ligeros aptos para despliegue en tiempo real (1506 FPS reportados). Este repositorio es un espejo no oficial del checkpoint original `taxibj_simvp_swin_cos_ep50.pth` de la release `taxibj-weights` de OpenSTL, convertido a safetensors de forma bit-exacta.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigadores que trabajan en prediccion de trafico, movilidad urbana o forecasting espacio-temporal, y como ejemplo de integracion de pesos en formato safetensors con cargador propio (`openstl_hub.py`) para el ecosistema Hugging Face. No debe confundirse con un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + Swin Transformer (video prediction) |
| Parametros totales | 9.679.266 (9,66 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 fotogramas de entrada (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |
| FLOPs por inferencia | 2,56 G |
| FPS reportados | 1506 |
| Forma de entrada | 4 x 2 x 32 x 32 |
| Forma de salida | 4 x 2 x 32 x 32 |
| Epocas de entrenamiento | 50, con schedule coseno |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que sigue un esquema encoder-translator-decoder. El encoder comprime cada fotograma de entrada en una representacion latente; el translator modela la evolucion temporal en el espacio latente; y el decoder reconstruye los fotogramas futuros. En esta variante, el modulo de traduccion se sustituye por bloques Swin Transformer, que aportan atencion por ventanas desplazadas para capturar dependencias espaciales de largo alcance sin el coste cuadratico de la atencion global. El resultado es un modelo de 9,66 M de parametros y 2,56 GFLOPs, muy por debajo de alternativas como PredRNN o Earthformer.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre TaxiBJ, un dataset de flujos de multitudes de taxis en Pekin con resolucion de 32 x 32 y dos canales (entrada y salida de flujo). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017). No hay evidencia de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La innovacion tecnica destacable es la sustitucion del translator convolucional de SimVP por atencion Swin, que mejora la modelizacion de dependencias espaciales manteniendo un coste computacional bajo.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 observados en mapas de calor 32 x 32 con 2 canales.
- Forecasting espacio-temporal: modela la evolucion de densidades y flujos sobre rejillas bidimensionales.
- Prediccion de trafico y movilidad urbana: especializado en el dominio TaxiBJ (flujos de taxis en Pekin).
- Inferencia de alta velocidad: 1506 FPS reportados, adecuado para pipelines en tiempo real.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video 2D.

## Casos de uso

- Prediccion de flujo de trafico urbano: el modelo recibe los ultimos 4 mapas de densidad de vehiculos y predice los 4 siguientes, util para sistemas de gestion de trafico y planificacion de rutas en ciudades con sensores de rejilla.
- Planificacion de recursos de transporte: a partir de la prediccion de demanda de taxis por zona, los operadores pueden reposicionar flotas antes de que se produzcan picos, reduciendo tiempos de espera.
- Simulacion y gemelos digitales urbanos: el modelo puede alimentar simuladores de movilidad que necesitan forecasts rapidos (1506 FPS) para iterar sobre escenarios.
- Deteccion de anomalias en movilidad: comparando la prediccion con la observacion real se pueden identificar eventos atipicos (manifestaciones, cortes de calle, emergencias).
- Benchmarking de metodos espacio-temporales: sirve como baseline reproducible para comparar nuevas arquitecturas de video prediction sobre TaxiBJ con las mismas condiciones (MSE 0,3128, MAE 15,07).
- Investigacion en prediccion de video: por su tamano reducido (9,66 M) y su licencia Apache-2.0, es adecuado para experimentos academicos y para validar tecnicas de atencion eficiente en rejillas pequenas.
- Despliegue en dispositivos con recursos limitados: al caber en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequenos, puede integrarse en nodos edge de sensores urbanos.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch, cosine | 9,66 M | 2,56 G | 1506 | 0,3128 | 15,07 | 0,9847 | 39,65 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre TaxiBJ mas alla de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de tamano 1 (9,66 M de parametros, ~39 MB de pesos, mas activaciones de 4 x 2 x 32 x 32).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 pueden ejecutar el modelo con holgura.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1 GB de VRAM. Tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` proporcionado; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (son herramientas para modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: 1506 FPS reportados en las condiciones del benchmark de OpenSTL, lo que equivale a aproximadamente 0,66 ms por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MSE en TaxiBJ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + Swin (este) | 9,66 M | 4 x 2 x 32 x 32 | 0,3128 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (vanilla, translator convolucional) | ~7 M (segun variante) | 4 x 2 x 32 x 32 | no disponible en esta ficha | Apache-2.0 | OpenSTL |
| PredRNN / PredRNN++ | decenas de millones | 4 x 2 x 32 x 32 | no disponible en esta ficha | codigo abierto con terminos propios | repos originales |
| Earthformer | ~14 M (variante TaxiBJ) | 4 x 2 x 32 x 32 | no disponible en esta ficha | Apache-2.0 | repos originales |

No se dispone en la informacion proporcionada de los valores numericos de MSE de los metodos alternativos, por lo que la comparacion cuantitativa queda limitada al dato de este checkpoint.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujos de taxis en Pekin, rejilla 32 x 32). No generaliza a otras ciudades, resoluciones o dominios sin reentrenamiento.
- No es un modelo de lenguaje ni un modelo generativo de proposito general: no procesa texto, no responde preguntas y no soporta tool calling.
- Riesgo de alucinacion en sentido estricto no aplica, pero si existe riesgo de predicciones plausibles pero incorrectas en regimenes anomalos (eventos extremos, festivos, condiciones no vistas en entrenamiento).
- Limitacion de horizonte: solo predice 4 fotogramas hacia adelante; no es adecuado para forecasting de largo plazo.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir ciertos usos. El autor advierte explicitamente de ello.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL. Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion oficial.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11` para la carga estricta; versiones mas recientes pueden romper la compatibilidad.
- Sin cuantizaciones publicadas: no hay versiones GGUF, AWQ ni GPTQ, lo que limita su uso en frameworks de inferencia optimizados para LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_swin_cos_ep50
- Repositorio del benchmark TaxiBJ en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset TaxiBJ (referencia original, ST-ResNet, AAAI 2017): no disponible como enlace directo en la informacion proporcionada
