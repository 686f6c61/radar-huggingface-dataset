# dronefreak/OpenSTL-weather_t2m_simvp_gsta_cos_ep50

## Resumen

OpenSTL-weather_t2m_simvp_gsta_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark WeatherBench a resolucion de 5.625 grados para la variable temperatura a 2 metros (t2m). El modelo toma 12 fotogramas de entrada (12 horas de observaciones horarias) y predice los 12 fotogramas siguientes, es decir, un horizonte de 12 a 12 horas. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del proyecto OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023.

Se trata de un modelo pequeno (12,76 millones de parametros, 7,01 GFLOPs por muestra) que combina la arquitectura SimVP, un traductor convolucional puro de video, con el modulo de atencion espacial gSTA. No es un modelo de lenguaje: es un modelo de vision por computador orientado a series temporales de rejilla geografica, con entrada y salida de forma 12 x 1 x 32 x 64.

Este repositorio es un espejo no oficial del checkpoint oficial `weather_t2m_simvp_gsta_cos_ep50.pth` de la release `weather-5-625-weights` de OpenSTL, convertido a safetensors de forma bit-exacta y con un cargador propio. Es relevante para quien quiera reproducir resultados de prediccion meteorologica a corto plazo sin depender del formato PyTorch original y con una verificacion de integridad documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (traductor convolucional espacio-temporal) + modulo de atencion gSTA |
| Parametros totales | 12.767.009 (12,76 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y pth en precision original) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

Otros datos tecnicos: forma de entrada 12 x 1 x 32 x 64, forma de salida 12 x 1 x 32 x 64; 7,01 GFLOPs; 504 FPS; entrenamiento de 50 epocas con schedule coseno; tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

SimVP es un traductor de video que prescinde de mecanismos recurrentes y de atencion global: codifica cada fotograma con un encoder convolucional, modela la evolucion temporal en un espacio latente de baja resolucion mediante bloques convolucionales y decodifica de vuelta a la resolucion espacial. Sobre esta base, la variante gSTA incorpora un modulo de atencion espacial con sesgo temporal (gated Spatio-Temporal Attention) que mejora la captura de dependencias a largo plazo entre fotogramas sin recurrir a un transformer completo. El resultado es un modelo muy ligero (12,76 M de parametros) y rapido (504 FPS), adecuado para inferencia sobre rejillas de 32 x 64.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el dataset WeatherBench, que consiste en reanalisis ERA5 del Copernicus Climate Change Service remuestreado a 5.625 grados. La tarea concreta es la prediccion de temperatura a 2 metros con ventana 12 a 12 horas. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de la fuente ERA5, ni si se aplicaron tecnicas de RLHF o DPO (no procede en un modelo de regresion meteorologica).

## Capacidades

- Prediccion espacio-temporal de la temperatura a 2 metros sobre una rejilla global de 32 x 64 celdas (resolucion 5.625 grados).
- Pronostico a corto plazo con horizonte de 12 horas a partir de 12 horas de observaciones horarias.
- Modelado de dependencias espaciales y temporales mediante convoluciones y atencion gSTA.
- Inferencia muy rapida: 504 FPS segun la documentacion de OpenSTL.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de rejillas.

## Casos de uso

- Pronostico meteorologico a corto plazo: dado un cubo de 12 horas de temperatura a 2 metros en rejilla 32 x 64, el modelo genera las 12 horas siguientes, util para nowcasting operativo de bajo coste computacional.
- Downscaling y asimilacion en pipelines de investigacion: sirve como bloque de prediccion rapido dentro de experimentos de reanalisis o de comparacion de metodos espacio-temporales sobre WeatherBench.
- Benchmarking de modelos espacio-temporales: al ser un checkpoint oficial de OpenSTL, permite reproducir la linea base SimVP + gSTA frente a otros metodos (ConvLSTM, PredRNN, Earthformer, etc.) con las mismas metricas MSE, MAE y RMSE.
- Prototipado en entornos con recursos limitados: sus 12,76 M de parametros y 7,01 GFLOPs permiten ejecutarlo en CPU o en una GPU consumer para validar ideas antes de escalar a modelos mayores.
- Educacion y docencia: ejemplo compacto y reproducible de prediccion espacio-temporal con convoluciones y atencion, con cargador incluido y verificacion bit-exacta.
- Generacion de visualizaciones comparativas: el repositorio incluye un GIF de ground truth frente a prediccion que facilita la comunicacion de resultados en articulos o presentaciones.
- Integracion en servicios de analisis climatico: como modulo de pronostico a 12 horas dentro de un sistema mayor que agregue variables y posprocese las salidas.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,76 M | 7,01 G | 504 | 1,105 | 0,6567 | 1,051 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 dado el tamano del modelo (12,76 M de parametros, unos 51 MB de pesos) y la forma de entrada 12 x 1 x 32 x 64; el consumo real depende del framework y del tamano de lote.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo esta pensado para ejecutarse incluso en CPU. Para lotes grandes o entrenamiento, se recomienda una RTX 3090, RTX 4090, A100 o H100.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3050 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido; requiere clonar OpenSTL en la rama OpenSTLv0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 504 FPS segun la documentacion de OpenSTL; la latencia por muestra es del orden de milisegundos en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados numericos de modelos comparables (ConvLSTM, PredRNN, Earthformer, SwinLSTM u otros dentro de OpenSTL) en este mismo checkpoint y configuracion. La comparativa cuantitativa queda por tanto como no disponible. A nivel cualitativo, SimVP + gSTA se distingue por su bajo coste (12,76 M de parametros y 7,01 GFLOPs) frente a alternativas basadas en transformers espacio-temporales, que suelen requerir mas parametros y computo para tareas equivalentes sobre WeatherBench.

## Limitaciones y advertencias

- Modelo de regresion numerica: no genera texto ni responde a instrucciones; su unico uso es la prediccion de rejillas de temperatura.
- Resolucion fija de 5.625 grados y variable unica (t2m): no cubre otras variables meteorologicas ni resoluciones mas finas sin reentrenamiento.
- Horizonte limitado a 12 horas: no es adecuado para pronosticos a medio o largo plazo.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque el codigo y los pesos sean Apache-2.0.
- Riesgo de error acumulado en la prediccion: como todo modelo de pronostico, la calidad decae con el horizonte y depende de la calidad de las observaciones de entrada.
- No se documentan sesgos especificos ni evaluaciones de robustez fuera de la configuracion WeatherBench 5.625 grados.
- Requiere la version concreta de OpenSTL (rama OpenSTLv0.3.0) y `timm<=0.6.11`; otras versiones pueden romper la carga estricta del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_simvp_gsta_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
