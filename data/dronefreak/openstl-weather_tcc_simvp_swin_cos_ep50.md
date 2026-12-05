# dronefreak/OpenSTL-weather_tcc_simvp_swin_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_swin_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado para pronosticar la cobertura nubosa total (total cloud cover, TCC) a partir de datos de reanalisis ERA5 regrillados al benchmark WeatherBench a resolucion de 5.625 grados. El modelo predice las 12 horas siguientes a partir de 12 horas de observaciones, con una forma de entrada y salida de 12 x 1 x 32 x 64 (tiempo x canal x latitud x longitud). Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en NeurIPS 2023 Datasets and Benchmarks Track.

La arquitectura combina SimVP (un modelo de prediccion de video basado en un encoder-decodificador convolucional con un traductor intermedio) con bloques Swin Transformer como extractor de caracteristicas espaciales. El checkpoint tiene 12,42 millones de parametros, 6,88 GFLOPs y alcanza 581 FPS en la configuracion reportada. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual de los LLM, sino que opera sobre tensores de campos meteorologicos.

Este repositorio es un espejo no oficial del fichero `weather_tcc_simvp_swin_cos_ep50.pth` de la release `weather-5-625-weights` del proyecto OpenSTL, convertido a safetensors de forma bit-exacta. Su relevancia es practica: facilita la carga del checkpoint desde Hugging Face con un loader incluido (`openstl_hub.py`) y lo integra en el ecosistema de pesos safetensors, sin reentrenamiento ni reevaluacion de metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloques Swin Transformer (encoder-decodificador convolucional + traductor Swin) para prediccion espacio-temporal |
| Parametros totales | 12.452.449 (12,42 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada fija de 12 pasos temporales (12 horas) y salida de 12 pasos (12 horas) |
| Tipos de cuantizacion | no disponible (checkpoint en precision original, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no aplica (modelo de campos meteorologicos, no de texto) |
| Licencia | Apache-2.0 (los datos ERA5 tienen su propia licencia de Copernicus) |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`weather_tcc_simvp_swin_cos_ep50.pth`) |
| Entrada / salida | 12 x 1 x 32 x 64 en, 12 x 1 x 32 x 64 out (T x C x H x W) |
| FLOPs | 6,88 G |
| FPS | 581 |
| Benchmark | WeatherBench 5.625 grados, total cloud cover, 12 h a 12 h |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que sustituye los modulos recurrentes por un encoder convolucional, un traductor y un decodificador. En esta variante, el traductor incorpora bloques Swin Transformer que modelan dependencias espaciales de largo alcance sobre los mapas de caracteristicas, lo que permite capturar patrones atmosfericos globales a la resolucion del benchmark. La entrada es un tensor de 12 pasos temporales con un unico canal (cobertura nubosa) en una rejilla de 32 x 64 celdas (latitud x longitud), y la salida replica la misma forma para los 12 pasos siguientes.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench (Rasp et al., JAMES 2020), derivado de reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de refinamiento tipo RLHF (no aplicables a este dominio). La innovacion principal es el uso de atencion tipo Swin dentro del traductor de SimVP para mejorar la modelizacion espacial manteniendo un coste computacional bajo (6,88 GFLOPs).

## Capacidades

- Prediccion espacio-temporal de cobertura nubosa total a 5.625 grados de resolucion, con horizonte de 12 horas a partir de 12 horas de observaciones.
- Modelizacion de patrones atmosfericos globales mediante atencion Swin en el traductor.
- Inferencia rapida: 581 FPS en la configuracion reportada, adecuada para barridos de evaluacion a gran escala.
- Carga estricta y forward pass en CPU verificados con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de regresion sobre tensores, no un LLM.
- No tiene capacidades multilingues, de vision general, audio ni modo thinking.
- No procesa texto ni instrucciones en lenguaje natural.

## Casos de uso

- Evaluacion de modelos de prediccion meteorologica: sirve como baseline SimVP+Swin en el benchmark WeatherBench para comparar arquitecturas espacio-temporales sobre la variable TCC a 5.625 grados.
- Investigacion en prediccion espacio-temporal: permite reproducir el resultado reportado (MSE 0,04639, MAE 0,14729, RMSE 0,21539) sin reentrenar, cargando el checkpoint con el loader incluido.
- Prototipado de pipelines de nowcasting nuboso: con 581 FPS se pueden generar predicciones de 12 horas para muchos casos en poco tiempo, util para explorar tecnicas de post-proceso o ensembles.
- Docencia y formacion: ejemplo compacto (12,42 M de parametros) de como combinar SimVP con Swin para prediccion de video, facil de ejecutar en CPU o GPU modesta.
- Benchmarking de hardware: por su bajo coste (6,88 GFLOPs) sirve para medir throughput de frameworks de inferencia en tareas de regresion tensorial.
- Base para fine-tuning en otras variables ERA5: la arquitectura y el loader permiten adaptar el modelo a otras variables atmosfericas con reentrenamiento, aunque el checkpoint publicado solo cubre TCC.
- Integracion en sistemas de analisis climatico: como componente de un pipeline mayor que combine varias variables y modelos para estudios de sensibilidad.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,42 M | 6,88 G | 581 | 0,04639 | 0,14729 | 0,21539 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre la misma variable y resolucion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,42 M de parametros el checkpoint ocupa del orden de 50 MB en fp32 y menos de 25 MB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU para inferencia puntual.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares; tambien en iGPU y CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` facilita la carga desde Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 581 FPS reportados en la configuracion de evaluacion de OpenSTL; el hardware exacto no se especifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+Swin (este) | 12,42 M | 12 h a 12 h, 5.625 grados | MSE 0,04639, MAE 0,14729, RMSE 0,21539 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros checkpoints OpenSTL WeatherBench (p. ej. variantes SimVP, ConvLSTM, PredRNN) | no disponible en la informacion | mismo benchmark | no disponible en la informacion | Apache-2.0 | release `weather-5-625-weights` de OpenSTL |
| Modelos de prediccion meteorologica de mayor resolucion (p. ej. GraphCast, Pangu-Weather) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de mayor escala no es directa porque operan a resoluciones y variables distintas; la informacion disponible no permite una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Es un espejo no oficial: el autor del repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han reevaluado.
- Solo predice cobertura nubosa total (un canal) a 5.625 grados; no es un modelo meteorologico general ni multicanal.
- Horizonte fijo de 12 horas; no admite ventanas de contexto variables ni predicciones de mayor plazo sin reentrenamiento.
- Resolucion espacial gruesa (32 x 64 celdas), insuficiente para aplicaciones operativas de alta resolucion.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de degradacion fuera de la distribucion de entrenamiento (regimenes climaticos extremos, periodos no representados).
- No debe interpretarse como sistema de alerta meteorologica: es una herramienta de investigacion y benchmarking.
- No hay garantia de soporte ni mantenimiento del espejo; para produccion conviene usar la release oficial de OpenSTL.
- No dispone de cuantizaciones publicadas ni integraciones con servidores de inferencia habituales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_swin_cos_ep50
- Repositorio agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- WeatherBench (Rasp et al., JAMES 2020): no disponible en la informacion proporcionada
- Paper original de Swin Transformer: no disponible en la informacion proporcionada
