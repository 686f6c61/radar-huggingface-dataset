# dronefreak/OpenSTL-weather_t2m_predrnn_cos_ep50

## Resumen

OpenSTL-weather_t2m_predrnn_cos_ep50 es un checkpoint de predicción espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, implementa el método PredRNN aplicado a la predicción de temperatura a 2 metros (t2m) a una resolución de 5.625 grados, con un horizonte de 12 horas de entrada y 12 horas de salida sobre rejillas de 32x64 celdas.

El modelo es un mirror no oficial publicado por el usuario dronefreak del checkpoint original `weather_t2m_predrnn_cos_ep50.pth` del release `weather-5-625-weights` del repositorio OpenSTL. Incluye una copia bit-idéntica en safetensors, un `config.json` reconstruido a partir del log de entrenamiento y un loader (`openstl_hub.py`). No es un modelo de lenguaje: es una red recurrente convolucional para forecasting meteorológico.

Con 23,57 millones de parámetros, 278 GFLOPs por inferencia y 22 FPS, es relevante como referencia reproducible para investigación en predicción espacio-temporal y como baseline frente a modelos meteorológicos más grandes (GraphCast, Pangu-Weather, FourCastNet) en la tarea concreta de nowcasting de temperatura a baja resolución.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espacio-temporal convolucional, reimplementación en OpenSTL) |
| Parametros totales | 23.568.384 (23,57 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada de 12 frames (12 h), salida de 12 frames (12 h) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo numérico, no lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors + PyTorch `.pth` |
| Resolución de rejilla | 32 x 64 (lat x lon), 1 canal (t2m) |
| FLOPs por inferencia | 278 G |
| Throughput | 22 FPS (según OpenSTL docs, no re-medido) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN es un modelo recurrente espacio-temporal que apila celdas LSTM con una memoria espacial compartida (spatiotemporal LSTM) para propagar información tanto en el eje temporal como en el espacial. En OpenSTL se reimplementa como red convolucional recurrente que procesa secuencias de 12 frames de entrada de forma (1, 32, 64) y produce 12 frames de salida de la misma forma. El checkpoint corresponde a un entrenamiento de 50 épocas con schedule de learning rate coseno.

Los datos de entrenamiento provienen de WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y regrillado a 5.625 grados. La tarea es forecasting determinista de temperatura a 2 m. No se documenta en la información disponible el número exacto de tokens ni la composición detallada del dataset más allá de la fuente ERA5. No se indica uso de RLHF/DPO (no aplica a este tipo de modelo). El checkpoint es un mirror verificado con carga estricta y forward en CPU con OpenSTL v0.3.0, pero las métricas no se han re-evaluado.

## Capacidades

- Predicción determinista de temperatura a 2 m sobre rejillas de 32x64 a resolución 5.625 grados.
- Forecasting a 12 horas vista (12 frames horarios de entrada) con salida de 12 horas.
- Modelado de dependencias espacio-temporales mediante memoria recurrente convolucional.
- Integración con el ecosistema OpenSTL v0.3.0 (loader `openstl_hub.py`).
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de la rejilla numérica.

## Casos de uso

- Baseline de investigación en predicción espacio-temporal: sirve como referencia reproducible (23,57 M parámetros, MSE 1.331) para comparar nuevos métodos en WeatherBench 5.625 grados dentro del benchmark OpenSTL.
- Nowcasting de temperatura a baja resolución: permite generar una predicción a 12 horas de t2m sobre una rejilla global gruesa, útil para experimentos de asimilación o como entrada a modelos de downscaling.
- Evaluación de técnicas de forecasting recurrente: al ser un PredRNN puro, permite aislar el efecto de la memoria espacio-temporal frente a arquitecturas transformer o basadas en atención.
- Prototipado rápido en CPU/GPU consumer: con 23,57 M de parámetros y 278 GFLOPs, se puede ejecutar en una sola GPU de gama media o incluso en CPU para pruebas de pipeline.
- Docencia y reproducción de resultados: el repo incluye log de entrenamiento, config reconstruido y loader, lo que facilita reproducir el experimento de 50 épocas con schedule coseno.
- Componente en pipelines de comparación multi-modelo: al estar en safetensors y con loader estandarizado, se puede integrar en scripts de evaluación automática junto a otros checkpoints de OpenSTL-WeatherBench.
- Estudio de sensibilidad a resolución: útil para analizar cómo se degrada la predicción al pasar de rejillas finas (0.25 grados) a 5.625 grados antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos en este mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 23,57 M | 278 G | 22 | 1,331 | 0,7246 | 1,154 |

No se han publicado en la información disponible comparaciones directas con otros métodos sobre el mismo split más allá de estos valores absolutos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el modelo (23,57 M parámetros ≈ 94 MB de pesos) más activaciones de la secuencia 12x1x32x64; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna es suficiente; para throughput alto se puede usar A100, H100, RTX 4090 o RTX 3090, aunque el cuello de botella es la recurrencia, no la memoria.
- Cabe en GPU consumer: sí, en cualquier GPU consumer con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo). El loader `openstl_hub.py` facilita la carga desde Hugging Face.
- Latencia y throughput estimados: 22 FPS según OpenSTL docs (no re-medido); 278 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Params | Contexto / horizonte | Resolución | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 23,57 M | 12 h → 12 h | 5.625° | 1,331 | Apache-2.0 | Hugging Face (mirror) |
| Otros métodos OpenSTL (p. ej. SimVP, ConvLSTM) | no disponible en la información | 12 h → 12 h | 5.625° | no disponible | Apache-2.0 | GitHub OpenSTL |
| GraphCast | no disponible | 6 h → 10 días | 0.25° | no disponible | no disponible | DeepMind |
| Pangu-Weather | no disponible | hasta 7 días | 0.25° | no disponible | no disponible | Huawei |

No se dispone en la información proporcionada de métricas comparables de los métodos alternativos sobre el mismo split, por lo que la comparación cuantitativa queda limitada al valor absoluto publicado para este checkpoint.

## Limitaciones y advertencias

- Es un mirror no oficial: no está afiliado ni respaldado por los autores de OpenSTL; cualquier cambio o retirada debe solicitarse vía discussion en el repo.
- Las métricas no se han re-evaluado en este mirror; proceden de la documentación de OpenSTL y podrían no reproducirse exactamente.
- Resolución muy gruesa (5.625 grados): no apta para predicción operativa local ni regional; solo para investigación y comparación de métodos.
- Horizonte corto (12 horas) y una sola variable (t2m): no captura otras variables meteorológicas ni dependencias multi-variable.
- Modelo determinista: no genera incertidumbre ni ensembles; el riesgo de deriva en predicciones más allá de 12 horas no está caracterizado en la información disponible.
- Los datos de entrenamiento (ERA5 vía WeatherBench) tienen su propia licencia de Copernicus, que puede restringir algunos usos comerciales derivados aunque el código y los pesos sean Apache-2.0.
- PredRNN es una reimplementación de OpenSTL de un método de otro grupo; conviene citar también el paper original de PredRNN.
- No es un modelo de lenguaje: no aplican consideraciones de sesgo lingüístico, alucinación textual ni seguridad conversacional, pero sí posibles sesgos en la distribución de ERA5 (cobertura temporal, sesgos de reanálisis).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_predrnn_cos_ep50
- Repo benchmark OpenSTL-WeatherBench en HF: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la información proporcionada
- Paper original de PredRNN: no disponible enlace directo en la información proporcionada
