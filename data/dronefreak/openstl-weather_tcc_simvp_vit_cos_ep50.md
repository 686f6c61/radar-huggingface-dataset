# dronefreak/OpenSTL-weather_tcc_simvp_vit_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_vit_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) para el benchmark WeatherBench. Concretamente, predice la cobertura total de nubes (total cloud cover, tcc) a resolucion de 5.625 grados, tomando 12 fotogramas horarios de entrada y generando los 12 siguientes. No es un modelo de lenguaje: es un modelo de vision por video con arquitectura SimVP combinada con un backbone ViT, con 12,41 millones de parametros y una forma de tensor fija de 12 x 1 x 32 x 64 (tiempo x canal x latitud x longitud).

El modelo resuelve una tarea acotada de nowcasting meteorologico sobre rejillas ERA5 de baja resolucion. Su relevancia practica es la de un componente reproducible y ligero dentro de pipelines de investigacion en prediccion espacio-temporal: cabe en CPU, se ejecuta a cientos de fotogramas por segundo y sirve como linea base frente a modelos mas grandes como FourCastNet o Pangu-Weather. Este repositorio concreto es un mirror no oficial del checkpoint original `weather_tcc_simvp_vit_cos_ep50.pth`, publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL, con una copia bit-exacta en safetensors.

El checkpoint fue entrenado durante 50 epocas con un schedule de learning rate coseno. No es un modelo generativo de proposito general ni soporta instrucciones en lenguaje natural: la unica operacion disponible es `_predict(x, y)` sobre tensores normalizados en el rango [0, 1]. Cualquier uso fuera de la prediccion de cobertura nubosa en esta rejilla concreta requiere reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (SimVP-ViT) con backbone Vision Transformer |
| Parametros totales | 12.414.497 (12,41 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana temporal fija de 12 pasos de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; FP32 en safetensors) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos en el repo) |
| Forma de entrada | 12 x 1 x 32 x 64 (T x C x H x W), valores en [0, 1] |
| Forma de salida | 12 x 1 x 32 x 64 (T x C x H x W) |
| FLOPs | 7,99 G |
| FPS reportados | 432 |
| Tamano del repo | 0,1 GB |
| Framework | PyTorch, OpenSTL v0.3.0, timm <= 0.6.11 |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espacio-temporal que separa la extraccion de caracteristicas espaciales del modelado temporal. En esta variante, el encoder espacial es un Vision Transformer: cada fotograma de la secuencia de entrada se tokeniza en parches y se procesa con atencion, mientras que el modulo de transicion de SimVP se encarga de propagar la informacion entre pasos temporales y el decoder reconstruye los 12 fotogramas futuros. La variante "cos" del nombre hace referencia al schedule de learning rate coseno usado durante el entrenamiento, y "ep50" a las 50 epocas.

Los datos de entrenamiento proceden de WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y regrillado a 5.625 grados. La tarea es de prediccion determinista de cobertura nubosa total, un unico canal, por lo que el modelo no maneja variables atmosfericas multiples ni incorpora forzamiento fisico explicito. No se documenta en la informacion disponible el numero exacto de tokens o muestras de entrenamiento, ni si se aplicaron tecnicas de regularizacion adicionales mas alla del schedule coseno. La model card indica que las metricas publicadas provienen de la documentacion de OpenSTL y no han sido re-evaluadas en este mirror.

## Capacidades

- Prediccion espacio-temporal determinista de cobertura nubosa total sobre rejilla global de 32 x 64 celdas.
- Generacion de secuencias de 12 pasos horarios a partir de 12 pasos de contexto (horizonte de 12 horas).
- Inferencia en CPU y GPU; el forward pass estricto se ha verificado en CPU con OpenSTL v0.3.0.
- Carga mediante el loader `openstl_hub.py` incluido en el repo, que reconstruye la configuracion a partir del log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multilingues, de vision general, audio ni generacion de texto.
- No soporta instrucciones en lenguaje natural ni prompting: solo acepta tensores.

## Casos de uso

- Linea base en investigacion de prediccion meteorologica: sirve como referencia ligera (12,41 M de parametros, 7,99 G FLOPs) para comparar metodos espacio-temporales mas complejos sobre WeatherBench a 5.625 grados.
- Prototipado rapido de pipelines de nowcasting: al ejecutarse a 432 FPS y caber en CPU, permite iterar sobre preprocesado, normalizacion y metricas sin necesidad de GPU.
- Docencia y reproduccion de resultados: el repo incluye el `.pth` original, el log de entrenamiento y un loader que reconstruye los hiperparametros, lo que facilita reproducir el experimento de OpenSTL.
- Validacion de infraestructura de inferencia: util para probar integraciones con safetensors, versiones de timm y OpenSTL antes de desplegar modelos mayores.
- Analisis de sensibilidad de la cobertura nubosa: comparar predicciones del modelo con ERA5 en ventanas concretas para estudiar errores sistematicos en regiones tropicales o polares.
- Benchmarking de hardware: sus 7,99 G FLOPs y 432 FPS lo convierten en una carga de trabajo reproducible para medir throughput en distintas CPUs y GPUs.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 12,41 M | 7,99 G | 432 | 0,04778 | 0,15026 | 0,21859 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos de OpenSTL (PredRNN, ConvLSTM, PhyDNet, etc.) para esta misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para una sola muestra de inferencia (12,41 M de parametros, ~50 MB de pesos); el repo completo ocupa 0,1 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU.
- GPU recomendadas: no se requiere GPU dedicada; para lotes grandes o barridos de evaluacion, cualquier GPU con >= 4 GB es suficiente.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput reportado: 432 FPS en la configuracion de referencia de OpenSTL; la latencia concreta depende del hardware y no se detalla.
- Requisito de version: timm <= 0.6.11 y la rama OpenSTLv0.3.0 del repositorio de OpenSTL.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+ViT (este) | 12,41 M | 12 -> 12 pasos, 32 x 64 | tcc 5.625 grados | Apache-2.0 | HF (mirror) y GitHub OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, PhyDNet) | no disponible en la informacion | misma ventana 12 -> 12 | misma tarea | Apache-2.0 | GitHub OpenSTL |
| FourCastNet | no disponible en la informacion | no disponible | prediccion global multi-variable | no disponible | no disponible |
| Pangu-Weather | no disponible en la informacion | no disponible | prediccion global multi-variable | no disponible | no disponible |

No se dispone de datos verificados en la informacion proporcionada para establecer comparaciones cuantitativas con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo de un solo canal y una sola variable (cobertura nubosa total); no predice temperatura, presion, viento ni precipitacion.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64), insuficiente para aplicaciones operativas de prediccion regional.
- Horizonte fijo de 12 horas; no admite ventanas temporales distintas sin reentrenamiento.
- No acepta prompts ni instrucciones: cualquier uso requiere construir tensores con la forma y normalizacion exactas.
- Riesgo de error acumulado en predicciones de largo plazo dentro de la ventana de 12 pasos; las metricas publicadas (RMSE 0,21859) indican error no despreciable.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service), cuyo licenciamiento puede imponer restricciones adicionales al uso de derivados; la licencia Apache-2.0 del codigo no cubre los datos.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Dependencia estricta de versiones (OpenSTL v0.3.0, timm <= 0.6.11); versiones posteriores pueden romper la carga.
- Sin soporte documentado de cuantizacion ni de despliegue en runtimes de inferencia optimizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_vit_cos_ep50
- Repo agregado OpenSTL-WeatherBench en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
