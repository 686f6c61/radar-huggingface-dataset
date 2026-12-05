# dronefreak/OpenSTL-weather_r_mim_cos_ep50

## Resumen

OpenSTL-weather_r_mim_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea muy concreta: pronosticar 12 horas futuras de humedad relativa a partir de 12 horas de observaciones pasadas, sobre la rejilla de 5.625 grados de WeatherBench (32 x 64 celdas, un unico canal). No es un modelo de lenguaje ni un modelo fundacional: es una red convolucional recurrente especializada en forecasting meteorologico de corto plazo.

El checkpoint es un espejo no oficial del fichero `weather_r_mim_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL, convertido a safetensors con verificacion bit a bit. Cuenta con 37,75 millones de parametros, un coste de 109 GFLOPs por muestra y una tasa de 126 FPS segun la documentacion upstream. Su relevancia es la de servir como referencia reproducible y ligera para comparar metodos de prediccion espacio-temporal sobre datos ERA5 regrillados.

La ventana de contexto es fija y puramente temporal-espacial: 12 pasos de entrada y 12 de salida, sin soporte de texto ni de instrucciones. El modelo se distribuye bajo licencia Apache-2.0, aunque los datos de entrenamiento (ERA5) tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red espacio-temporal convolucional recurrente sobre rejilla 2D |
| Parametros totales | 37.748.736 (37,75 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 12 pasos temporales de entrada (12 h) y 12 de salida (12 h); tensor 12 x 1 x 32 x 64 |
| Tipos de cuantizacion | no disponible (solo pesos en float32 safetensors/pth) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs por muestra | 109 G |
| Resolucion espacial | 5.625 grados (32 x 64) |
| Canal | humedad relativa (`r`), 1 canal |
| Throughput reportado | 126 FPS |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es un modelo recurrente convolucional disenado para prediccion espacio-temporal. Mantiene estados de memoria que se actualizan a lo largo de los pasos temporales, combinando convoluciones espaciales con transiciones recurrentes para capturar dependencias de corto y largo plazo en la secuencia de mapas meteorologicos. La entrada es un tensor de forma 12 x 1 x 32 x 64 (12 pasos, 1 canal, 32 x 64 celdas) y la salida tiene la misma forma, prediciendo las 12 horas siguientes.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), que consiste en reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). MIM es la reimplementacion de OpenSTL de un metodo original de otro grupo, por lo que la autoria intelectual del algoritmo debe atribuirse tambien a sus autores originales.

## Capacidades

- Prediccion espacio-temporal de humedad relativa a 12 horas vista, sobre rejilla global de 5.625 grados.
- Pronostico determinista de un unico canal fisico (humedad relativa), no probabilista.
- Inferencia rapida: 126 FPS y 109 GFLOPs por muestra, apta para barridos de evaluacion a gran escala.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del canal meteorologico.

## Casos de uso

- Evaluacion comparativa de metodos espacio-temporales: sirve como baseline MIM reproducible sobre WeatherBench 5.625 grados para contrastar con PredRNN, SimVP, ConvLSTM y similares dentro del benchmark OpenSTL.
- Prototipado de pipelines de forecasting meteorologico: al ser ligero (37,75 M de parametros) y rapido (126 FPS), permite iterar sobre preprocesado de ERA5 y metricas sin grandes costes de computo.
- Generacion de pronosticos de humedad relativa a corto plazo: util en estudios de nowcasting de humedad para alimentar modelos de mayor resolucion o como entrada auxiliar en sistemas de prevision regional.
- Docencia e investigacion: ejemplo didactico de red recurrente convolucional aplicada a datos climaticos, con pesos publicos, config y loader incluidos.
- Validacion de infraestructura de despliegue: su reducido tamano permite probar pipelines de inferencia en CPU o GPU consumer antes de escalar a modelos mayores.
- Reproducibilidad de resultados publicados: el checkpoint permite recalcular las metricas reportadas (MSE 36.534, MAE 4.100, RMSE 6.044) y verificar la paridad con el `.pth` original.
- Integracion en experimentos de downscaling: las predicciones a 5.625 grados pueden servir como condicionamiento de modelos de superresolucion meteorologica.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 37,75 M | 109 G | 126 | 36.534 | 4.100 | 6.044 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros metodos sobre esta misma configuracion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en float32 (37,75 M de parametros, aproximadamente 150 MB) mas activaciones de un lote pequeno; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo, que esta limitado por overhead mas que por computo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), `openstl_hub.py` para carga desde Hugging Face; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: 126 FPS reportados; 109 GFLOPs por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 37,75 M | 12 -> 12 pasos | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face + release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | variable, no disponible en esta ficha | 12 -> 12 pasos | Misma tarea WeatherBench | Apache-2.0 | Repositorio OpenSTL |
| Modelos fundacionales meteorologicos (p. ej. GraphCast, Pangu-Weather) | cientos de millones a miles de millones | variable | Prediccion global multi-variable | variable | Publicaciones y pesos con condiciones propias |

No se dispone en la informacion proporcionada de cifras de parametros ni metricas de los metodos alternativos para una comparacion numerica rigurosa; la comparativa anterior es cualitativa.

## Limitaciones y advertencias

- Modelo de un unico canal y una unica variable (humedad relativa); no predice temperatura, viento, presion ni otras variables.
- Resolucion espacial gruesa (5.625 grados, 32 x 64 celdas); no apta para prevision regional de alta resolucion sin downscaling.
- Horizonte fijo de 12 horas; no admite ventanas de contexto arbitrarias ni pronosticos a mas largo plazo sin reentrenamiento.
- Pronostico determinista: no proporciona incertidumbre ni ensembles.
- Riesgo de deriva y acumulacion de error en predicciones autoregresivas si se encadenan pasos fuera del diseno original.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el publicador del espejo.
- Los datos de entrenamiento (ERA5) tienen su propia licencia (Copernicus Climate Change Service) que puede restringir ciertos usos, independientemente de la licencia Apache-2.0 del codigo y pesos.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones, tool calling ni agentes.
- Sin datos publicados sobre sesgos especificos; cabe esperar los sesgos inherentes a ERA5 y a la rejilla de baja resolucion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_mim_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
