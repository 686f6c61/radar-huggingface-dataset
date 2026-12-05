# dronefreak/OpenSTL-weather_uv10_phydnet_cos_ep50

## Resumen

OpenSTL-weather_uv10_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PhyDNet dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University (Tan et al., NeurIPS 2023 Datasets and Benchmarks Track). No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronostico meteorologico a corto plazo, concretamente en predecir las componentes u y v del viento a 10 metros sobre la superficie. El repositorio de Hugging Face es un espejo no oficial creado por el usuario dronefreak a partir de los pesos publicados en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL.

El modelo opera sobre rejillas de WeatherBench a resolucion de 5.625 grados (32 x 64 celdas), con 2 canales de entrada y una ventana de 12 fotogramas de entrada y 12 de salida (12 a 12 horas). La arquitectura PhyDNet separa la dinamica fisica conocida de las componentes residuales mediante un modulo de celdas de evolucion fisica (PhyCell) combinado con una red convolucional recurrente (ConvLSTM), lo que le permite modelar la evolucion temporal de campos atmosfericos.

Es relevante como referencia reproducible y ligera (3,09 millones de parametros segun la model card, 5,83 millones contados en el fichero safetensors) para experimentos de nowcasting meteorologico y como punto de partida para comparar metodos de prediccion espacio-temporal. Su utilidad practica esta acotada al benchmark WeatherBench y a la tarea concreta de viento a 10 m; no sustituye a los sistemas operativos de prediccion numerica del tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (PhyCell de dinamica fisica + ConvLSTM), reimplementacion de OpenSTL |
| Parametros totales | 3,09 M segun model card; 5.831.340 en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 12 fotogramas de entrada y 12 de salida (12 a 12 horas) |
| Tipos de cuantizacion | no disponible (no se han publicado variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de campos fisicos, no linguistico) |
| Licencia | Apache-2.0 (pesos de OpenSTL); los datos ERA5 tienen sus propios terminos |
| Formato de pesos | safetensors, .pth (PyTorch) y .log de entrenamiento |
| Resolucion de entrada | rejilla 32 x 64 (5.625 grados), 2 canales (u, v del viento a 10 m) |
| FLOPs | 36,8 G |
| FPS | 172 |

## Arquitectura y entrenamiento

PhyDNet combina un modulo de celdas de evolucion fisica (PhyCell) que impone una dinamica latente de tipo ecuacion en derivadas parciales, con una rama ConvLSTM que captura las componentes residuales no explicadas por la fisica. OpenSTL reimplementa este metodo y lo evalua de forma homogenea sobre varios benchmarks espacio-temporales. La entrada y la salida son tensores de forma 12 x 2 x 32 x 64 (12 pasos temporales, 2 canales, 32 x 64 de rejilla).

El entrenamiento se realizo durante 50 epocas con un scheduler de tasa de aprendizaje coseno sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reclasificado a resoluciones reducidas. No se documenta en la informacion disponible el numero total de tokens o muestras, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint se distribuye con un `config.json` que recoge los hiperparametros registrados en el log de entrenamiento, y el autor del espejo verifica una carga estricta y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de campos de viento a 10 m (componentes u y v) sobre rejilla de 5.625 grados.
- Pronostico determinista a 12 horas a partir de 12 horas de observaciones (ventana 12 a 12).
- Modelado de dinamica fisica latente mediante PhyCell, orientado a capturar evoluciones suaves y coherentes de campos atmosfericos.
- Inferencia rapida: 172 FPS y 36,8 GFLOPs por muestra segun la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues, de vision general, audio ni modo de razonamiento extendido.
- No es un modelo generativo de texto ni un agente; su salida es un tensor de prediccion.

## Casos de uso

- Nowcasting de viento a corto plazo: dado un campo de viento de las ultimas 12 horas, generar la prediccion de las siguientes 12 horas sobre la rejilla de 5.625 grados, util para experimentos de prediccion inmediata a baja resolucion.
- Baseline en investigacion de prediccion espacio-temporal: sirve como referencia ligera (3,09 M de parametros) contra la que comparar metodos mas pesados en estudios academicos sobre WeatherBench.
- Validacion de pipelines de datos ERA5: el modelo permite comprobar de extremo a extremo la carga, el preprocesado y la evaluacion de un flujo de entrenamiento meteorologico con OpenSTL.
- Docencia y prototipado: su tamano reducido y su inferencia en CPU permiten ejecutarlo en portatiles para demostrar conceptos de prediccion espacio-temporal y de modelos fisicos hibridos.
- Generacion de campos sinteticos controlados: puede emplearse para producir secuencias de viento plausibles en entornos de prueba de sistemas de asimilacion o de visualizacion.
- Evaluacion comparativa de arquitecturas: al estar integrado en OpenSTL, facilita comparaciones reproducibles con otros metodos (SimVP, PredRNN, ConvLSTM) bajo el mismo protocolo y las mismas metricas MSE, MAE y RMSE.
- Experimentos de downscaling o interpolacion: como componente de un pipeline mayor que combine la prediccion de baja resolucion con tecnicas de superresolucion.

## Benchmarks y rendimiento

Los resultados proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo.

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 3,09 M | 36,8 G | 172 | 16,798 | 2,9208 | 4,0986 |

No se dispone en la informacion proporcionada de resultados comparativos con otros metodos sobre esta misma tarea y configuracion, por lo que no se presentan cifras de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con precision FP32; el modelo tiene unos 5,8 M de parametros y tensores de entrada de 12 x 2 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 4090, A100 o H100 quedan muy sobredimensionadas para esta carga. Tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060 o iGPU con suficiente memoria compartida; el cuello de botella no es la memoria.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido en el repo; requiere OpenSTL v0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 172 FPS segun la model card, lo que equivale a unos 5,8 ms por muestra en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 3,09 M | 12 a 12 horas | Viento 10 m, WeatherBench 5.625 grados | Apache-2.0 | Hugging Face (espejo) y release de GitHub |
| OpenSTL SimVP | no disponible | 12 a 12 horas (misma config) | Prediccion espacio-temporal generica | Apache-2.0 | Repositorio OpenSTL |
| OpenSTL PredRNN | no disponible | 12 a 12 horas (misma config) | Prediccion espacio-temporal generica | Apache-2.0 | Repositorio OpenSTL |
| OpenSTL ConvLSTM | no disponible | 12 a 12 horas (misma config) | Prediccion espacio-temporal generica | Apache-2.0 | Repositorio OpenSTL |

Los metodos alternativos forman parte del mismo benchmark OpenSTL, por lo que comparten protocolo de evaluacion y formato de datos. No se dispone en la informacion proporcionada de sus recuentos de parametros ni de sus metricas concretas para esta tarea, por lo que se indican como no disponibles.

## Limitaciones y advertencias

- Modelo de dominio muy especifico: solo predice viento a 10 m sobre la rejilla de 5.625 grados de WeatherBench; no es extrapolable a otras variables ni resoluciones sin reentrenamiento.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- El recuento de parametros difiere entre la model card (3,09 M) y el fichero safetensors (5.831.340); conviene verificar cual corresponde al modelo efectivo antes de citarlo.
- Riesgo de alucinacion en sentido amplio: las predicciones son deterministas y pueden producir campos fisicamente inconsistentes fuera del regimen de entrenamiento (eventos extremos, regimenes poco representados en ERA5).
- Sesgos derivados de los datos: el modelo hereda los sesgos y las limitaciones de ERA5 y de la regridacion de WeatherBench, incluida la baja resolucion espacial.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos ERA5 derivados tienen sus propios terminos de Copernicus, que pueden restringir algunos usos.
- No apto para produccion operativa: no sustituye a sistemas de prediccion numerica del tiempo; su uso previsto es la investigacion y la comparacion de metodos.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- No se han publicado evaluaciones independientes ni re-mediciones de las metricas.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_uv10_phydnet_cos_ep50
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `weather-5-625-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones `vis-weather-5-625`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper de OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible como enlace en la informacion proporcionada
- Paper original de PhyDNet: no disponible como enlace en la informacion proporcionada
