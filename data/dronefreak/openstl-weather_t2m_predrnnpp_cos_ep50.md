# dronefreak/OpenSTL-weather_t2m_predrnnpp_cos_ep50

## Resumen

OpenSTL-weather_t2m_predrnnpp_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PredRNN++ dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de nowcasting meteorologico: a partir de 12 fotogramas horarios de temperatura a 2 metros sobre el nivel del mar (t2m) en una rejilla global de 5.625 grados, predice los 12 fotogramas siguientes (12 a 12 horas). No es un modelo de lenguaje ni un transformer generativo de proposito general; es una red recurrente convolucional espacio-temporal especializada.

El checkpoint contiene 38.313.984 parametros y opera sobre tensores de forma 12 x 1 x 32 x 64 (tiempo, canal, latitud, longitud), lo que corresponde a una rejilla de 32 x 64 celdas. Fue entrenado durante 50 epocas con un schedule de learning rate coseno sobre datos de WeatherBench, que son reanalisis ERA5 remuestreados del Copernicus Climate Change Service.

Su relevancia es la de un artefacto de referencia reproducible: el repositorio es un espejo no oficial del peso original publicado en el release `weather-5-625-weights` de OpenSTL, con copia bit-identica en safetensors, configuracion registrada y un loader propio. Sirve como linea base para comparar metodos de prediccion espacio-temporal y para experimentar con modelos recurrentes en tareas climaticas de baja resolucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal convolucional con celdas ST-LSTM y cascada causal) |
| Parametros totales | 38.313.984 (38,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; ventana fija de 12 pasos temporales de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible; pesos en safetensors y .pth en precision de entrenamiento |
| Idiomas soportados | no aplica (modelo numerico de prediccion meteorologica, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que apila celdas ST-LSTM con una transicion vertical entre capas y una estructura de cascada causal que mitiga el desvanecimiento del gradiente en secuencias largas. Cada paso temporal procesa un tensor de 1 x 32 x 64 (canal unico de temperatura) mediante convoluciones, y la salida es una secuencia de 12 mapas de 32 x 64. El modelo consume 12 fotogramas de entrada en el rango [0, 1] y produce 12 fotogramas de salida de la misma forma.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench a resolucion de 5.625 grados, derivado del reanalisis ERA5. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split, ni si hubo etapas de ajuste fino adicionales. Los pesos son una reimplementacion de OpenSTL del metodo PredRNN++ original, no el codigo de los autores primigenios.

## Capacidades

- Prediccion de secuencias espacio-temporales de temperatura a 2 metros sobre una rejilla global de 32 x 64 celdas.
- Forecast determinista de 12 horas a partir de 12 horas de observaciones, con paso horario.
- Procesamiento de un canal fisico unico (t2m); no admite variables adicionales sin reentrenamiento.
- Inferencia en CPU verificada mediante forward pass estricto con OpenSTL v0.3.0.
- Carga reproducible mediante el loader `openstl_hub.py` incluido en el repositorio.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.

## Casos de uso

- Linea base de investigacion en prediccion espacio-temporal: util para comparar nuevos metodos (SimVP, ConvLSTM, SwinLSTM) contra un resultado de referencia publicado con MSE 1.634 y MAE 0.7883 en el mismo split.
- Nowcasting de temperatura a baja resolucion: genera mapas de t2m a 12 horas vista para experimentos de visualizacion y analisis de patrones sinpretender operatividad.
- Docencia en modelos recurrentes: la forma de entrada y salida (12 x 1 x 32 x 64) y los 38 M de parametros permiten ejecutar ejemplos completos en un portatil.
- Validacion de pipelines de datos climaticos: sirve para comprobar que el preprocesado de ERA5 y el remuestreo a 5.625 grados son correctos antes de escalar a modelos mayores.
- Pruebas de integracion en OpenSTL: el checkpoint y el loader permiten verificar instalaciones de la libreria y la compatibilidad de versiones de timm.
- Generacion de animaciones comparativas ground truth vs prediccion: el GIF incluido y la salida del modelo facilitan material divulgativo sobre limitaciones del forecast recurrente.
- Reproducibilidad de resultados: al ser copia bit-identica del peso oficial, permite auditar metricas publicadas sin depender de la descarga original.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo.

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 38,31 M | 413 G | 15 | 1.634 | 0.7883 | 1.278 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el checkpoint ocupa unos 0,15 GB y las activaciones para un batch de 1 son minimas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es mas que suficiente. A100 y H100 no aportan ventaja practica para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm <= 0.6.11; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 15 FPS reportados en la documentacion de OpenSTL; el forward pass en CPU esta verificado pero sin cifra de latencia publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (WeatherBench 5.625, t2m) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 38,31 M | 12 -> 12 pasos | 1.634 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, ConvLSTM, SwinLSTM) | no disponible en la informacion | 12 -> 12 pasos | no disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |
| PredRNN++ original (autores primigenios) | no disponible | no disponible | no disponible | no disponible | Publicacion original |

No se dispone en la informacion proporcionada de cifras comparativas de otros metodos sobre el mismo split, por lo que la comparativa cuantitativa queda limitada al propio resultado publicado.

## Limitaciones y advertencias

- Modelo determinista: no genera ensembles ni intervalos de incertidumbre, lo que limita su uso en prevision operativa.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64): no apta para prediccion regional o local.
- Canal unico de temperatura: no predice precipitacion, viento, presion ni otras variables sin reentrenamiento.
- Horizonte fijo de 12 horas: no admite ventanas arbitrarias sin cambios en la configuracion.
- Riesgo de deriva y suavizado en predicciones a partir de varios pasos, tipico de los modelos recurrentes.
- Los pesos son un espejo no oficial; el autor no esta afiliado a OpenSTL y las metricas no han sido re-evaluadas.
- Los datos de entrenamiento derivan de ERA5, cuyos terminos de licencia de Copernicus pueden restringir ciertos usos aunque el codigo sea Apache-2.0.
- No debe presentarse como sistema de alerta meteorologica: es un artefacto de investigacion y benchmark.
- Sin soporte de texto, tool calling ni agentes; no es un modelo de lenguaje pese a alojarse en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_predrnnpp_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
