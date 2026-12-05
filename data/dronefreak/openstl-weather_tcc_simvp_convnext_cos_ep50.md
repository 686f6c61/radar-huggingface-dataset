# dronefreak/OpenSTL-weather_tcc_simvp_convnext_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_convnext_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. El modelo implementa la arquitectura SimVP (Simplified Video Prediction) con bloques ConvNeXt como extractor espacial, y esta especializado en pronosticar la cobertura nubosa total (total cloud cover, tcc) a una resolucion de 5.625 grados sobre la rejilla ERA5. Dado un tensor de entrada de 12 fotogramas (12 horas), predice los 12 fotogramas siguientes (12 horas), con forma 12 x 1 x 32 x 64 tanto en entrada como en salida.

Se trata de un modelo pequeno, de 10,09 millones de parametros y 5,66 GFLOPs, con un rendimiento medido de 689 FPS, lo que lo hace extremadamente ligero para inferencia en CPU o GPU de gama baja. No es un modelo de lenguaje: es un modelo de vision por video aplicado a meteorologia, por lo que su uso esta acotado a la prediccion de campos fisicos en rejilla.

Este repositorio es un espejo no oficial del peso original `weather_tcc_simvp_convnext_cos_ep50.pth` publicado en el release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un cargador (`openstl_hub.py`) y un `config.json` reconstruido a partir del log de entrenamiento. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5) tienen sus propias condiciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder/decoder ConvNeXt (video prediction espacio-temporal) |
| Parametros totales | 10.087.585 (10,09 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida (12 h a 12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo no linguistico) |
| Licencia | Apache-2.0 (pesos); datos ERA5 sujetos a licencia de Copernicus |
| Formato de pesos | safetensors y PyTorch .pth |
| Resolucion de entrada | 1 canal x 32 x 64 (rejilla 5.625 grados) |
| FLOPs | 5,66 G |
| FPS | 689 |
| Epocas de entrenamiento | 50 con schedule coseno |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes o de atencion compleja: consta de un encoder espacial, un traductor temporal (translator) y un decoder espacial. En esta variante, el encoder y el decoder emplean bloques ConvNeXt, lo que aporta convoluciones depthwise y normalizacion LayerNorm propias de esa familia. El modelo opera sobre tensores de 5 dimensiones (batch, tiempo, canal, alto, ancho) y produce una prediccion determinista de los siguientes 12 pasos temporales a partir de 12 observaciones.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench, un benchmark de pronostico meteorologico construido a partir de reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La variable objetivo es la cobertura nubosa total (tcc). No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o ajuste fino adicional; al tratarse de un modelo de regresion fisica, esos mecanismos no aplican.

## Capacidades

- Prediccion espacio-temporal determinista de la cobertura nubosa total a 12 horas vista, con rejilla de 5.625 grados.
- Generacion de secuencias de 12 fotogramas de salida a partir de 12 de entrada, con un solo paso hacia adelante.
- Inferencia muy rapida (689 FPS segun la documentacion de OpenSTL), adecuada para barridos masivos o ensembles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del campo meteorologico.
- Compatible con el ecosistema OpenSTL v0.3.0 y con el cargador incluido `openstl_hub.py`.

## Casos de uso

- Pronostico operativo de nubosidad a corto plazo: dado el estado observado de las ultimas 12 horas, el modelo produce las 12 horas siguientes de cobertura nubosa en rejilla, util para nowcasting en servicios meteorologicos con recursos limitados.
- Baselines de investigacion en prediccion espacio-temporal: sirve como referencia ligera (10,09 M de parametros) frente a modelos mas pesados en estudios comparativos de WeatherBench.
- Ensembles de bajo coste: por su velocidad (689 FPS) se pueden lanzar decenas o cientos de pasadas con perturbaciones de entrada para generar incertidumbre aproximada.
- Preprocesado para modelos de energia solar: la cobertura nubosa predicha alimenta pipelines de estimacion de irradiancia y generacion fotovoltaica a horizonte de 12 horas.
- Validacion de pipelines de datos ERA5: al ser un checkpoint oficial de OpenSTL, permite comprobar que un pipeline de ingesta y remuestreo a 5.625 grados funciona correctamente antes de escalar a modelos mayores.
- Educacion y prototipado en deep learning meteorologico: modelo pequeno que cabe en cualquier equipo y permite experimentar con SimVP y ConvNeXt sin infraestructura dedicada.
- Integracion en sistemas de alerta temprana: combinado con otras variables, la prediccion de nubosidad contribuye a la deteccion de condiciones de baja visibilidad o cambios bruscos de cobertura.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 10,09 M | 5,66 G | 689 | 0,04742 | 0,14867 | 0,21775 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints de la misma variable en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch pequeno, dado el tamano de 10,09 M de parametros y entradas de 12 x 1 x 32 x 64.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son suficientes. A100 o H100 solo tendrian sentido para batches muy grandes o ensembles masivos.
- Cabe en GPU de consumo y en CPU: el forward pass se ha verificado en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py`, o el propio framework OpenSTL. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 689 FPS segun la documentacion de OpenSTL; la latencia por muestra sera del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 10,09 M | 12 h a 12 h, 5.625 grados | tcc en WeatherBench | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros checkpoints OpenSTL WeatherBench (SimVP, PredRNN, etc.) | variable | 12 h a 12 h, 5.625 grados | distintas variables | Apache-2.0 | release `weather-5-625-weights` |
| Modelos de pronostico meteorologico de mayor escala (p. ej. Pangu-Weather, GraphCast) | cientos de millones a miles de millones | resoluciones y horizontes mayores | pronostico global multi-variable | variable | publicaciones y repositorios propios |

La comparacion cuantitativa con esos modelos de mayor escala no esta disponible en la informacion proporcionada; las diferencias de resolucion y variables objetivo hacen que no sean directamente comparables.

## Limitaciones y advertencias

- Modelo especializado en una unica variable (cobertura nubosa total) y una unica rejilla (5.625 grados); no es un modelo de proposito general.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas ni agentes.
- Riesgo de deriva en predicciones largas: la ventana es fija de 12 horas; no se documenta estabilidad mas alla de ese horizonte.
- Entrenado sobre ERA5, que es reanalisis y no observacion directa; los sesgos del reanalisis se heredan.
- La licencia Apache-2.0 cubre los pesos, pero los datos ERA5 tienen condiciones propias de Copernicus que pueden restringir usos derivados.
- Es un espejo no oficial: el autor del repositorio no esta afiliado a OpenSTL; los metadatos y el `config.json` se reconstruyeron a partir del log de entrenamiento.
- Las metricas no han sido re-evaluadas en este repositorio; proceden de la documentacion de OpenSTL.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de la distribucion de WeatherBench.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_convnext_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Repositorio espejo WeatherBench en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
