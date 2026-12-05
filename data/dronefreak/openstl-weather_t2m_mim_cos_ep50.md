# dronefreak/OpenSTL-weather_t2m_mim_cos_ep50

## Resumen

OpenSTL-weather_t2m_mim_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de nowcasting meteorologico: predecir la temperatura a 2 metros sobre la superficie (t2m) a partir de 12 horas de observaciones, generando las 12 horas siguientes, sobre la malla de WeatherBench a resolucion de 5.625 grados (32 x 64 celdas).

Se trata de un modelo pequeno y especializado, de 37,75 millones de parametros, con una entrada y salida de 12 x 1 x 32 x 64. No es un modelo de lenguaje ni un modelo fundacional: es una red neuronal convolucional recurrente para forecasting de campos fisicos sobre rejilla. Su relevancia practica esta en ser una pieza reproducible y ligera para experimentar con prediccion meteorologica a corto plazo, comparar metodos espacio-temporales y servir de linea base frente a modelos mas grandes de emulacion de ERA5.

Este repositorio es un espejo no oficial del checkpoint original `weather_t2m_mim_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio GitHub de OpenSTL, con una copia en safetensors verificada como bit-exacta. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5 via WeatherBench) tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red espacio-temporal de tipo convolucional recurrente con memorias, implementada en OpenSTL |
| Parametros totales | 37.748.736 (37,75 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 pasos temporales (12 x 1 x 32 x 64) y salida de 12 pasos |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo numerico de campos meteorologicos, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`weather_t2m_mim_cos_ep50.pth`) |

## Arquitectura y entrenamiento

El modelo implementa MIM (Memory In Memory), un metodo de prediccion espacio-temporal que combina bloques convolucionales con mecanismos de memoria para modelar la evolucion de campos sobre rejilla. En OpenSTL se reimplementa como un modelo de video-prediction adaptado a datos climaticos: recibe una secuencia de 12 mapas de temperatura normalizados en [0, 1] y produce los 12 mapas siguientes con la misma forma. La resolucion espacial es de 5.625 grados, lo que da una rejilla de 32 x 64 celdas y una unica variable (t2m).

El entrenamiento se realizo durante 50 epocas con un scheduler coseno sobre WeatherBench, el benchmark de prediccion meteorologica construido a partir de reanalisis ERA5 del Copernicus Climate Change Service (Rasp et al., JAMES 2020). La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de la fuente WeatherBench, ni si hubo tecnicas de ajuste fino adicionales. El checkpoint es un espejo del release oficial de OpenSTL, con round trip bit-exacto verificado, carga estricta y forward pass en CPU comprobado con OpenSTL v0.3.0; las metricas no se re-evaluaron.

## Capacidades

- Prediccion espacio-temporal de temperatura a 2 metros sobre la malla WeatherBench 5.625 grados, con horizonte de 12 horas a partir de 12 horas de observaciones.
- Generacion de secuencias de campos fisicos sobre rejilla (12 x 1 x 32 x 64 de entrada y salida).
- Inferencia determinista y ligera: 109 GFLOPs por muestra y 126 FPS segun la documentacion de OpenSTL.
- Integracion con el ecosistema OpenSTL para entrenamiento, evaluacion y comparacion con otros metodos (SimVP, PredRNN, ConvLSTM, etc.).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Linea base de nowcasting meteorologico: usar el modelo como referencia reproducible para comparar metodos espacio-temporales en la tarea t2m 12 a 12 horas sobre WeatherBench 5.625 grados, con metricas MSE, MAE y RMSE ya publicadas.
- Experimentacion academica en prediccion espacio-temporal: sirve para estudiar el comportamiento de MIM frente a arquitecturas convolucionales o recurrentes en un dataset estandar y de bajo coste computacional.
- Prototipado de pipelines de emulacion climatica: integrar el checkpoint en un flujo de evaluacion de OpenSTL para validar preprocesado, normalizacion y postprocesado de campos ERA5 antes de escalar a modelos mayores.
- Educacion y divulgacion: el tamano reducido (37,75 M de parametros) y la inferencia en CPU permiten demostrar conceptos de forecasting sobre rejilla en cursos o talleres sin infraestructura GPU.
- Generacion de visualizaciones comparativas: producir animaciones de ground truth frente a prediccion (como el GIF incluido) para comunicar el rendimiento de metodos de prediccion climatica.
- Pruebas de integracion en produccion de codigo de investigacion: verificar la carga estricta de pesos, la compatibilidad con OpenSTL v0.3.0 y el forward pass antes de desplegar variantes entrenadas con mas datos o mayor resolucion.
- Benchmarking de eficiencia: medir latencia y throughput (126 FPS documentados) en distintas GPU para decidir si un metodo es viable en un sistema de alerta temprana a baja resolucion.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos en este repositorio. Configuracion de 50 epocas.

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epoch | 37,75 M | 109 G | 126 | 1,784 | 0,8716 | 1,336 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos en esta misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,75 M de parametros en fp32 el peso ocupa unos 150 MB, y el forward pass con batch 1 y entrada 12 x 1 x 32 x 64 requiere pocos cientos de MB adicionales. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. Tambien funciona en CPU, como verifica la model card.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 126 FPS y 109 GFLOPs por muestra segun la documentacion de OpenSTL; la latencia real dependera del hardware y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM weather t2m 5.625 (este) | 37,75 M | 12 -> 12 pasos, 32 x 64 | Prediccion t2m WeatherBench | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | Variable, no disponible en la informacion | Misma ventana 12 -> 12 en WeatherBench | Misma tarea | Apache-2.0 | Release `weather-5-625-weights` de OpenSTL |
| Modelos de emulacion ERA5 de mayor escala (p. ej. FourCastNet, Pangu-Weather) | Cientos de millones a miles de millones, no detallado aqui | Resolucion global distinta | Prediccion meteorologica global | Variable | Repositorios propios |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los demas metodos de OpenSTL comparten benchmark y protocolo de evaluacion, por lo que son los comparadores mas directos.

## Limitaciones y advertencias

- Modelo altamente especializado: solo predice t2m a 5.625 grados y con horizonte de 12 horas; no es extrapolable a otras variables, resoluciones o plazos sin reentrenamiento.
- Resolucion espacial gruesa (32 x 64 celdas): inadecuado para prediccion operativa de alta resolucion.
- Riesgo de deriva y acumulacion de error en horizontes largos, comun en modelos autoregresivos espacio-temporales; el horizonte validado es de 12 horas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Los datos de entrenamiento derivan de ERA5 (Copernicus Climate Change Service) a traves de WeatherBench; su licencia puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se re-evaluaron en este repositorio.
- MIM es una reimplementacion de OpenSTL de un metodo de otro grupo; deben citarse tanto OpenSTL como el paper original de MIM.
- Sin datos publicados sobre sesgos, robustez frente a eventos extremos ni evaluacion fuera de la distribucion de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_mim_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
