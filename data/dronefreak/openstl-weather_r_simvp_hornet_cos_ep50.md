# dronefreak/OpenSTL-weather_r_simvp_hornet_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) para el benchmark WeatherBench. Concretamente, predice la humedad relativa a resolucion de 5.625 grados sobre la rejilla ERA5, tomando 12 fotogramas horarios de entrada y generando los 12 siguientes (12 a 12 horas). Este repositorio es un espejo no oficial del peso original `weather_r_simvp_hornet_cos_ep50.pth` publicado en el release `weather-5-625-weights` del proyecto OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional puro para forecasting de video, sin recurrencia ni atencion) con bloques HorNet como extractor de caracteristicas espaciales. Con 12,42 millones de parametros y una forma de tensor fija de 12 x 1 x 32 x 64, es un modelo muy compacto orientado a inferencia rapida (517 FPS reportados) y a servir como linea base reproducible en investigacion de prediccion meteorologica a corto plazo.

Su relevancia es fundamentalmente cientifica y de referencia: no es un modelo generativo de proposito general ni un LLM, sino un artefacto de benchmark para comparar metodos de aprendizaje predictivo espacio-temporal. Resulta util para investigadores que quieran reproducir resultados de OpenSTL sobre WeatherBench sin depender del formato `.pth` original, o para quienes necesiten integrar el checkpoint en pipelines que exijan safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con bloques HorNet |
| Parametros totales | 12.416.097 (12,42 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Dimension de entrada | 12 x 1 x 32 x 64 (T x C x H x W) |
| Dimension de salida | 12 x 1 x 32 x 64 (T x C x H x W) |
| FLOPs | 6,84 G |
| FPS | 517 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puramente convolucional que sustituye la recurrencia (LSTM/ConvLSTM) y la atencion por un unico encoder espacial seguido de un translator temporal y un decoder. En esta variante, los bloques de extraccion espacial son HorNet, que emplean convoluciones con producto de Hadamard recursivo (gnConv) para capturar interacciones de alto orden con coste cuadratico en lugar de la atencion global. El resultado es un modelo de 12,42 M de parametros y 6,84 GFLOPs por muestra, con una latencia muy baja (517 FPS segun la documentacion de OpenSTL, no re-medidos en este espejo).

El entrenamiento se realizo sobre WeatherBench (Rasp et al., JAMES 2020), un dataset de reanalisis ERA5 remuestreado a 5.625 grados, durante 50 epocas con un schedule de learning rate coseno. La tarea concreta es la prediccion de humedad relativa (`weather_r`) en una ventana de 12 a 12 horas. No hay informacion en la model card sobre el numero exacto de tokens, composicion detallada del dataset ni sobre si se aplico RLHF/DPO (no aplica en este dominio). El checkpoint es un espejo bit-identico del peso oficial; el autor del espejo anadio `config.json`, un loader (`openstl_hub.py`) y el GIF de comparacion, pero no re-evaluo las metricas.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a 5.625 grados de resolucion sobre rejilla ERA5.
- Forecasting determinista de 12 horas a partir de 12 horas de observaciones (ventana fija 12 a 12).
- Generacion de campos 2D (32 x 64) por fotograma horario, con un unico canal (humedad relativa).
- Inferencia rapida en CPU y GPU gracias a su tamano reducido (12,42 M de parametros, 6,84 GFLOPs).
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general ni audio; su unica modalidad es la prediccion de series espacio-temporales meteorologicas.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como linea base SimVP+HorNet para comparar nuevos metodos de prediccion espacio-temporal en WeatherBench sin depender del `.pth` original, gracias a la copia safetensors bit-exacta.
- Investigacion en prediccion meteorologica a corto plazo: permite evaluar tecnicas de forecasting determinista de humedad relativa a 12 horas sobre ERA5 con un coste computacional minimo (6,84 GFLOPs por muestra).
- Integracion en pipelines que exigen safetensors: entornos con restricciones de seguridad que prohiben `pickle` pueden cargar `model.safetensors` con `safetensors` o a traves de `openstl_hub.py`.
- Prototipado rapido en CPU: con 12,42 M de parametros y 517 FPS reportados, es viable ejecutar inferencia en portatiles o nodos sin GPU para validar ideas antes de escalar a modelos mayores.
- Docencia y divulgacion: el GIF de comparacion ground truth vs prediccion y la simplicidad arquitectonica lo hacen util para explicar forecasting espacio-temporal en cursos de deep learning.
- Generacion de campos sinteticos de humedad para data augmentation: los 12 fotogramas predichos pueden emplearse como datos aumentados en el entrenamiento de modelos downstream de clima o agricultura, siempre que se respeten los terminos de la licencia de ERA5.
- Comparativa de extractores espaciales: al usar HorNet en lugar de ConvNeXt o ViT, permite aislar el efecto del extractor en la calidad de la prediccion frente a otras variantes de SimVP del mismo release.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,42 M | 6,84 G | 517 | 32,081 | 3,826 | 5,664 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre la misma tarea (humedad relativa 5.625 grados, 12 a 12 horas) mas alla de los de la documentacion de OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (12,42 M de parametros, aproximadamente 50 MB de pesos, mas activaciones de la ventana 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problemas en RTX 3060, RTX 4090, A100, H100, T4 y similares.
- Cabe holgadamente en GPU consumer: si, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Despliegue: carga directa con PyTorch y OpenSTL v0.3.0 (`method._predict`), o a traves del loader `openstl_hub.py`. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a LLMs.
- Latencia y throughput: 517 FPS reportados por OpenSTL (no re-medidos); el forward pass en CPU esta verificado por el autor del espejo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 12,42 M | 12 a 12 horas, 32 x 64 | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes SimVP del release `weather-5-625-weights` | no disponible en la informacion | 12 a 12 horas | Distintas variables meteorologicas | Apache-2.0 | Release OpenSTL |
| Earthformer / Climax (referencias externas) | no disponible | no disponible | Forecasting meteorologico | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos cuantitativos de modelos alternativos sobre la misma tarea y metrica, por lo que la comparativa numerica se limita al resultado propio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Dominio muy restringido: solo predice humedad relativa a 5.625 grados sobre ERA5; no generaliza a otras variables, resoluciones ni rejillas sin reentrenamiento.
- Ventana fija: la entrada debe ser exactamente 12 x 1 x 32 x 64; no admite contextos variables ni predicciones mas alla de 12 horas.
- Riesgo de alucinacion en sentido meteorologico: como todo modelo determinista, puede producir campos fisicamente inconsistentes en regimenes extremos (tormentas, frentes) no bien representados en el entrenamiento.
- Metricas no re-evaluadas: los valores MSE, MAE y RMSE proceden de la documentacion de OpenSTL y no han sido verificados por el autor del espejo; la carga y el forward pass si estan verificados.
- Licencia del dato: aunque el codigo y los pesos son Apache-2.0, el entrenamiento usa ERA5 (Copernicus Climate Change Service), cuyos terminos pueden restringir usos comerciales o de redistribucion. Revisar la licencia de Copernicus antes de uso en produccion.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Sin soporte de cuantizacion documentado: no hay versiones GGUF, AWQ ni GPTQ publicadas; el despliegue se limita a PyTorch/OpenSTL.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_hornet_cos_ep50
- Repo agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
