# dronefreak/OpenSTL-weather_tcc_simvp_mlpmixer_cos_ep50

## Resumen

OpenSTL-weather_tcc_simvp_mlpmixer_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado sobre WeatherBench para la variable de cobertura total de nubes (total cloud cover, tcc) a resolucion de 5.625 grados. El modelo predice las 12 horas siguientes a partir de 12 horas de observaciones, con una forma de entrada y salida de 12 x 1 x 32 x 64 (tiempo x canal x latitud x longitud). Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track); este repositorio concreto es un espejo no oficial publicado por el usuario dronefreak.

La relevancia de este checkpoint es doble. Por un lado, sirve como referencia reproducible para tareas de prediccion meteorologica a corto plazo con modelos puramente neuronales, sin asimilacion fisica. Por otro, su tamano contenido (11,10 millones de parametros) y su coste computacional bajo (5,92 GFLOPs por muestra) lo convierten en una pieza util para experimentar en entornos con recursos limitados, incluida CPU.

Arquitectonicamente combina SimVP, un marco de prediccion de video que aprende la dinamica temporal sin recurrencia explicita, con un bloque MLP-Mixer como extractor espacial. No es un modelo de lenguaje ni un modelo multimodal general: es un modelo de regresion de campos meteorologicos 2D con un unico canal. El contexto temporal es fijo (12 fotogramas de entrada), no hay ventana de contexto textual ni capacidades de instruccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con extractor espacial MLP-Mixer (red neuronal convolucional/MLP para prediccion espaciotemporal) |
| Parametros totales | 11.100.257 (11,10 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana fija de 12 pasos temporales de entrada y 12 de salida) |
| Tipos de cuantizacion | no disponible (entrenado en precision estandar; sin variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Entrada | 12 x 1 x 32 x 64 (tiempo x canal x lat x lon), valores en [0, 1] |
| Salida | 12 x 1 x 32 x 64 (tiempo x canal x lat x lon) |
| FLOPs | 5,92 GFLOPs |
| FPS | 713 |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es un marco de prediccion de video que sustituye la recurrencia de las redes LSTM/ConvLSTM clasicas por un codificador y un decodificador convolucionales con un modulo de traduccion intermedio que modela la evolucion temporal de forma agregada. En esta variante, el extractor espacial se sustituye por un MLP-Mixer, que mezcla informacion a lo largo de los tokens espaciales y de los canales mediante perceptrones multicapa en lugar de atencion. El resultado es un modelo completamente feed-forward, sin mecanismos de atencion, lo que simplifica el despliegue y reduce el coste de inferencia.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre WeatherBench, el dataset de referencia de Rasp et al. (JAMES 2020) construido a partir del reanalisis ERA5 del Copernicus Climate Change Service, remuestreado a 5.625 grados. La tarea concreta es la prediccion autorregresiva de 12 a 12 horas de la variable tcc. No se documenta en la informacion disponible el numero de tokens ni la composicion exacta del split, ni si hubo ajuste por RLHF o DPO (no aplica en un modelo de regresion). La innovacion tecnica principal es la propia combinacion SimVP + MLP-Mixer dentro del benchmark OpenSTL, que permite comparar de forma homogenea metodos espaciotemporales bajo el mismo protocolo.

## Capacidades

- Prediccion espaciotemporal de campos 2D de cobertura nubosa total a resolucion de 5.625 grados.
- Pronostico determinista a 12 horas vista, a partir de 12 horas de observaciones previas.
- Modelado de dinamica temporal agregada sin recurrencia explicita (feed-forward puro).
- Inferencia en CPU y GPU con un coste de 5,92 GFLOPs por muestra.
- Integracion con el ecosistema OpenSTL v0.3.0 mediante el loader `openstl_hub.py` incluido en el repo.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Pronostico de nubosidad a corto plazo para estudios climaticos: el modelo genera las 12 horas siguientes de cobertura nubosa a partir de las 12 previas, util para analisis de variabilidad diurna en regiones concretas con resolucion de 5.625 grados.
- Baseline en investigacion de prediccion meteorologica: sirve como referencia cuantitativa (MSE, MAE, RMSE) frente a metodos mas complejos como FourCastNet, GraphCast o SwinRNN, ya que OpenSTL publica metricas homogeneas.
- Prototipado rapido en entornos sin GPU: con 11,10 M de parametros y 5,92 GFLOPs, se puede ejecutar en CPU para validar pipelines de datos antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo didactico de prediccion espaciotemporal con arquitecturas feed-forward, sin atencion ni recurrencia, facil de inspeccionar y modificar.
- Generacion de datos sinteticos de nubosidad para aumento de datasets: las predicciones pueden usarse como campos plausibles en experimentos de downscaling o como entrada en modelos de emulacion.
- Evaluacion comparativa de arquitecturas: al ser un checkpoint oficial de OpenSTL, permite reproducir la tabla de resultados del paper y comparar SimVP + MLP-Mixer con otras variantes (ConvLSTM, PredRNN, SwinLSTM) bajo el mismo protocolo.
- Experimentos de sensibilidad a la resolucion: el modelo esta entrenado a 5.625 grados y puede servir para estudiar como degradan las metricas al reescalar las entradas.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 11,10 M | 5,92 G | 713 | 0,04925 | 0,15264 | 0,22192 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre la misma variable y resolucion dentro de este repositorio. El paper de OpenSTL contiene la tabla completa de comparativas, pero no se reproduce aqui para no inventar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (11,10 M de parametros, aproximadamente 44 MB de pesos, mas activaciones de 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU moderna es sobredimensionada para este modelo; una NVIDIA T4, RTX 3060 o incluso una GTX 1650 son suficientes. A100 y H100 no aportan ventaja practica por el bajo coste computacional.
- Cabe en cualquier GPU de consumo actual e incluso en CPU. La model card verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Throughput estimado: 713 FPS segun la documentacion de OpenSTL (no re-medido). La latencia por muestra es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto temporal | Variable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 11,10 M | 12 -> 12 pasos | tcc a 5.625 grados | Apache-2.0 | Hugging Face (espejo no oficial) |
| OpenSTL SimVP + Conv | no disponible en la informacion | 12 -> 12 pasos | mismas variables WeatherBench | Apache-2.0 | repo OpenSTL |
| OpenSTL PredRNN / SwinLSTM | no disponible en la informacion | 12 -> 12 pasos | mismas variables WeatherBench | Apache-2.0 | repo OpenSTL |
| FourCastNet | no disponible en la informacion | no disponible | multiples variables ERA5 | no disponible | repo NVIDIA |

La comparacion cuantitativa con estas alternativas esta en el paper de OpenSTL; no se dispone de cifras concretas en la informacion proporcionada para reproducirlas aqui.

## Limitaciones y advertencias

- Modelo de regresion determinista: no genera incertidumbre ni ensembles; una unica prediccion por muestra.
- Entrenado exclusivamente para cobertura nubosa total (tcc); no predice temperatura, presion, viento ni precipitacion.
- Resolucion fija de 5.625 grados y ventana fija de 12 -> 12 horas; no admite otras configuraciones sin reentrenamiento.
- Riesgo de deriva en predicciones autorregresivas si se encadenan multiples pasos mas alla de las 12 horas para las que fue entrenado.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni dialogos.
- Sesgos potenciales derivados del reanalisis ERA5 y del periodo de entrenamiento de WeatherBench; puede infrarrepresentar eventos extremos poco frecuentes.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (ERA5) tienen sus propios terminos (Copernicus Climate Change Service); es responsabilidad del usuario verificar la licencia de ERA5 para uso comercial.
- Es un espejo no oficial: el autor del repo no esta afiliado a OpenSTL, y las metricas no han sido re-evaluadas, solo verificada la carga estricta y el round-trip bit-exacto de los pesos.
- No hay garantia de mantenimiento ni soporte del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_tcc_simvp_mlpmixer_cos_ep50
- Repo agregado OpenSTL-WeatherBench: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2019MS001978
- Paper MLP-Mixer (referencia citada por el autor): https://arxiv.org/abs/2105.01601
