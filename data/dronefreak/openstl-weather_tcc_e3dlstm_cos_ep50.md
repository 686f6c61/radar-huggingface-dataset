# dronefreak/OpenSTL-weather_tcc_e3dlstm_cos_ep50

## Resumen

OpenSTL-weather_tcc_e3dlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench a resolucion de 5.625 grados. El modelo predice cobertura nubosa total (total cloud cover, TCC) a partir de 12 fotogramas horarios de entrada y genera los 12 fotogramas siguientes, es decir, un horizonte de pronostico de 12 horas con paso de 1 hora. No es un modelo de lenguaje: es un modelo de vision/video prediction con arquitectura E3D-LSTM, una variante de LSTM con convoluciones 3D que captura dependencias espaciales y temporales en rejillas de 32 x 64 celdas.

El checkpoint contiene 51,09 millones de parametros y fue entrenado durante 50 epocas con un schedule de learning rate coseno. El repositorio de Hugging Face es un espejo no oficial del fichero `weather_tcc_e3dlstm_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio OpenSTL en GitHub, convertido a safetensors con verificacion bit a bit. Su relevancia es la de un baseline reproducible de prediccion meteorologica a corto plazo sobre ERA5, util para comparar metodos de video prediction y para experimentar con modelos de pronostico sin depender de infraestructura HPC.

Al tratarse de un espejo de un artefacto de investigacion, no hay model card conversacional, ni tool calling, ni capacidades de agente: es un modelo puramente regresivo sobre tensores de 5 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (LSTM con convoluciones 3D, prediccion espacio-temporal) |
| Parametros totales | 51.085.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 12 fotogramas (12 h) y salida de 12 fotogramas (12 h) |
| Tipos de cuantizacion | no disponible (pesos en float32; no se publican variantes GGUF/AWQ) |
| Idiomas soportados | no aplica (modelo numerico sobre rejilla; no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion de entrada | 12 x 1 x 32 x 64 (T x C x H x W) |
| Resolucion de salida | 12 x 1 x 32 x 64 |
| FLOPs por inferencia | 169 G |
| Throughput reportado | 35 FPS |
| Dataset de entrenamiento | WeatherBench 5.625 grados (ERA5 regrillado) |
| Epocas de entrenamiento | 50, schedule coseno |

## Arquitectura y entrenamiento

E3D-LSTM combina celdas LSTM con convoluciones 3D para modelar simultaneamente la evolucion temporal y la estructura espacial de una secuencia de mapas. La entrada es un tensor de 12 fotogramas de 1 canal y 32 x 64 celdas; el modelo produce 12 fotogramas futuros de la misma forma. Esta implementacion es la reimplementacion de OpenSTL del metodo E3D-LSTM original, no la de sus autores primigenios.

El entrenamiento se realizo sobre WeatherBench a resolucion 5.625 grados, un dataset derivado de ERA5 (reanalisis del Copernicus Climate Change Service) regrillado por Rasp et al. (JAMES, 2020). Se usaron 50 epocas con schedule coseno. No se documentan en la informacion disponible ni el numero exacto de tokens/pasos, ni la composicion detallada del split, ni si hubo tecnicas de regularizacion adicionales. Los hiperparametros exactos estan en el `config.json` del repo, reconstruido a partir del log de entrenamiento.

No hay innovaciones de inferencia como decodificacion especulativa, atencion lineal o KV cache: es un modelo de pronostico de series espacio-temporales con forward pass fijo.

## Capacidades

- Prediccion de cobertura nubosa total (TCC) a 5.625 grados de resolucion, horizonte de 12 horas con paso horario.
- Pronostico determinista de secuencias espacio-temporales: dada una ventana de 12 fotogramas, devuelve los 12 siguientes.
- Modelado de dependencias espacio-temporales mediante convoluciones 3D y recurrencia LSTM.
- Inferencia sobre tensores normalizados en [0, 1] (mapas de una sola variable).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la rejilla numerica.
- Reutilizable como componente en pipelines de evaluacion de metodos de video prediction (OpenSTL).

## Casos de uso

- Baseline de investigacion en prediccion meteorologica a corto plazo: sirve como referencia para comparar nuevos metodos de video prediction sobre WeatherBench 5.625 grados, usando las metricas MSE, MAE y RMSE publicadas.
- Prototipado de pipelines de pronostico sin HPC: con 51 M de parametros y 169 GFLOPs por inferencia, se puede ejecutar en una GPU de consumo para experimentar con la ventana 12 -> 12 horas antes de escalar a resoluciones mayores.
- Generacion de secuencias sinteticas de nubosidad para data augmentation: los 12 fotogramas predichos pueden usarse como datos aumentados en entrenamientos de modelos de downscaling o de vision meteorologica.
- Evaluacion comparativa de arquitecturas recurrentes vs. convolucionales: al ser un E3D-LSTM, permite contrastar su rendimiento con variantes como ConvLSTM, PredRNN o SwinLSTM dentro del mismo benchmark OpenSTL.
- Ensenanza y docencia: ejemplo reproducible de modelo espacio-temporal con safetensors y loader propio (`openstl_hub.py`) para cursos de deep learning aplicado a ciencias de la Tierra.
- Reproduccion de resultados de OpenSTL: el repo incluye el `.pth` original y el log de entrenamiento, lo que permite verificar bit a bit la carga estricta y reproducir las metricas del paper en un entorno controlado.
- Integracion en servicios de analisis climatico offline: el modelo puede batch-processar series historicas de ERA5 para generar pronosticos de nubosidad a 5.625 grados en estudios de validacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 51,09 M | 169 G | 35 | 0,05729 | 0,15293 | 0,23936 |

No se han publicado en la informacion disponible resultados comparativos adicionales con otros metodos sobre esta misma configuracion (ConvLSTM, PredRNN, etc.) dentro de esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para un batch de 1 (51 M de parametros ~ 204 MB de pesos, mas activaciones de 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el reducido tamano del modelo.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` del repo; no hay soporte oficial para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 35 FPS reportados por OpenSTL en la configuracion de referencia; la latencia por muestra sera del orden de decenas de milisegundos en GPU moderna.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados comparativos con otros checkpoints de la misma categoria (por ejemplo, ConvLSTM, PredRNN, SwinLSTM o PhyDNet sobre WeatherBench 5.625 grados). La comparativa cuantitativa queda por tanto como "no disponible". Cualitativamente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 51,09 M | 12 -> 12 h, 32 x 64 | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otros metodos OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible | 12 -> 12 h, 32 x 64 | Apache-2.0 | GitHub OpenSTL |
| E3D-LSTM original (autores primigenios) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigacion, no operativo: no sustituye a un sistema de pronostico numerico (NWP) ni a modelos como GraphCast, Pangu-Weather o FourCastNet.
- Resolucion muy baja (5.625 grados, rejilla 32 x 64): inadecuado para pronostico local o regional.
- Una sola variable (cobertura nubosa total); no predice temperatura, precipitacion, viento ni otras variables.
- Horizonte limitado a 12 horas; el error crece con el horizonte y no se reportan curvas de skill por plazo.
- Sesgos y alucinaciones: al ser un modelo regresivo, puede producir predicciones fisicamente inconsistentes (por ejemplo, valores fuera de [0, 1] si no se recortan) y suavizado excesivo en fenomenos de alta frecuencia.
- Entrenado sobre ERA5: los usos derivados estan sujetos a la licencia de Copernicus Climate Change Service, que puede restringir la explotacion comercial de los datos de entrenamiento aunque el codigo sea Apache-2.0.
- Es un espejo no oficial: no hay garantia de mantenimiento ni de soporte por parte de los autores originales de OpenSTL ni de E3D-LSTM.
- Sin cuantizaciones publicadas: no hay variantes GGUF, AWQ ni GPTQ; el despliegue en entornos de muy bajos recursos requeriria conversion manual.
- No apto para texto, codigo, dialogos ni tareas de NLP: la etiqueta `pipeline_tag: other` refleja que no encaja en las categorias estandar de Hugging Face.
- Las metricas publicadas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_e3dlstm_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2019MS001978
- ERA5 / Copernicus Climate Change Service: https://cds.climate.copernicus.eu/
