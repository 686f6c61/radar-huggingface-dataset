# dronefreak/OpenSTL-taxibj_convlstm_cos_ep50

## Resumen

OpenSTL-taxibj_convlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal basado en la arquitectura ConvLSTM, publicado como espejo no oficial dentro del proyecto OpenSTL (CAIRI AI Lab, Westlake University) y alojado en Hugging Face por el usuario dronefreak. No es un modelo de lenguaje: es un modelo de vision por computador especializado en predecir los siguientes fotogramas de una rejilla de flujo de trafico, entrenado sobre el conjunto de datos TaxiBJ (flujo de entrada y salida de pasajeros de taxi en Pekin). Concretamente, recibe 4 fotogramas de entrada de forma 2x32x32 y predice los 4 fotogramas siguientes.

El modelo resuelve el problema de forecasting espacio-temporal en rejillas: dada una secuencia corta de mapas de densidad, estimar la evolucion futura inmediata. Es relevante como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), que estandariza la evaluacion de metodos de prediccion espacio-temporal. Con 14,98 millones de parametros y un coste computacional de 20,74 GFLOPs, es un modelo pequeno y ligero, pensado para investigacion y prototipado mas que para produccion a gran escala.

La ficha corresponde a un checkpoint concreto (50 epocas, schedule coseno) de la implementacion ConvLSTM de OpenSTL, no a un modelo fundacional. Su interes practico esta en servir como linea base reproducible y como ejemplo de empaquetado en safetensors de pesos originalmente distribuidos en formato PyTorch (.pth).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (LSTM convolucional, re-implementacion de OpenSTL) |
| Parametros totales | 14.980.096 (14,98 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada fija de 4 fotogramas (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision de entrenamiento; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-exacta) y .pth original |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones densas de una LSTM clasica por convoluciones, de modo que el estado oculto mantiene estructura espacial y el modelo puede capturar dependencias locales en una rejilla. En esta configuracion, la entrada es un tensor de forma 4 x 2 x 32 x 32 (4 pasos temporales, 2 canales de flujo, rejilla de 32x32) y la salida es otro tensor de la misma forma con los 4 fotogramas siguientes. El checkpoint tiene 14,98 M de parametros y consume 20,74 GFLOPs por inferencia.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que registra flujos de entrada y salida de taxis en Pekin. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras, la composicion del dataset, ni si hubo tecnicas de refinamiento tipo RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint procede del release oficial `taxibj-weights` del repositorio OpenSTL y se ha reempaquetado en safetensors verificando una ida y vuelta bit-exacta, carga estricta y forward pass en CPU con OpenSTL v0.3.0. Las metricas no se han reevaluado en este espejo.

## Capacidades

- Prediccion de los 4 fotogramas siguientes de una rejilla de flujo de trafico a partir de 4 fotogramas observados.
- Modelado de dependencias espacio-temporales locales mediante convoluciones en el estado recurrente.
- Inferencia rapida: 815 FPS segun la documentacion de OpenSTL (no re-medido en este espejo).
- Integracion con el ecosistema OpenSTL mediante el loader `openstl_hub.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de texto.
- No tiene capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.
- No dispone de "thinking mode" ni etiquetas think.

## Casos de uso

- Prediccion de flujo de trafico urbano: dado un historico de 4 mapas de densidad de 32x32, estimar los 4 siguientes para alimentar paneles de movilidad o simulaciones de demanda de taxi.
- Linea base en investigacion de forecasting espacio-temporal: sirve como referencia ConvLSTM con metricas publicadas (MSE 0,3358, MAE 15,32) para comparar metodos nuevos dentro del benchmark OpenSTL.
- Prototipado rapido de modelos de prediccion de rejillas: su tamano (14,98 M de parametros) permite iterar en CPU o GPU de gama baja sin infraestructura dedicada.
- Validacion de pipelines de datos espacio-temporales: el forward pass en CPU documentado permite comprobar la integracion de datos de entrada y salida antes de escalar a modelos mayores.
- Educacion y docencia: ejemplo compacto y reproducible de una LSTM convolucional aplicada a series temporales de imagenes.
- Pruebas de empaquetado y despliegue: el repositorio demuestra el paso de .pth a safetensors con verificacion bit-exacta, util como plantilla para migrar otros checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el checkpoint de 50 epocas (no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 14,98 M | 20,74 G | 815 | 0,3358 | 15,32 | 0,9836 | 39,45 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints del mismo benchmark mas alla de estos valores.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en precision completa dado el tamano del modelo (14,98 M de parametros) y la rejilla de 32x32.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0, el loader `openstl_hub.py` y `safetensors`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 815 FPS segun la documentacion de OpenSTL; el forward pass en CPU esta verificado pero no se documenta su latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_convlstm_cos_ep50 | 14,98 M | 4 -> 4 fotogramas (2x32x32) | MSE 0,3358; MAE 15,32 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL sobre TaxiBJ (p. ej. PredRNN, SimVP) | no disponible en la informacion | 4 -> 4 fotogramas | no disponible en la informacion | Apache-2.0 (OpenSTL) | Repositorio OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible | no disponible | no disponible | no disponible | Paper original |

No se dispone en la informacion proporcionada de datos numericos de los metodos alternativos para una comparacion cuantitativa; la comparativa se limita a la disponibilidad y la licencia.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Entrenado exclusivamente sobre TaxiBJ (Pekin); su generalizacion a otras ciudades o rejillas distintas de 32x32 no esta documentada.
- Entrada y salida fijas de 4 x 2 x 32 x 32: no admite secuencias de longitud variable sin adaptacion.
- Riesgo de error acumulado en predicciones multi-paso mas alla de los 4 fotogramas previstos.
- Las metricas provienen de la documentacion de OpenSTL y no se han reevaluado en este espejo; pueden no coincidir con una evaluacion independiente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir algunos usos.
- ConvLSTM es una re-implementacion de OpenSTL de un metodo de otro grupo; deben citarse tambien los autores originales.
- Sin datos publicados sobre sesgos, calibracion o robustez fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_convlstm_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
