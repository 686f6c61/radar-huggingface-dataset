# dronefreak/OpenSTL-weather_t2m_phydnet_cos_ep50

## Resumen

OpenSTL-weather_t2m_phydnet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PhyDNet dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado originalmente en NeurIPS 2023 (Datasets and Benchmarks Track). No es un modelo de lenguaje: es un modelo de vision por video que predice la evolucion de la temperatura a 2 metros sobre una rejilla global de baja resolucion (32 x 64 celdas, 5.625 grados), partiendo de 12 fotogramas horarios y generando los 12 siguientes.

El checkpoint aqui publicado es un espejo no oficial del archivo `weather_t2m_phydnet_cos_ep50.pth` de la release `weather-5-625-weights` del repositorio OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un `config.json` con los hiperparametros registrados en el log de entrenamiento y un cargador (`openstl_hub.py`). El modelo tiene 5.830.763 parametros segun safetensors (la model card declara 3.09M, probablemente contando solo los pesos del predictor y no los buffers o el decodificador), y su relevancia radica en servir como linea base reproducible y ligera para forecasting meteorologico a corto plazo.

Arquitectura PhyDNet: un modelo recurrente que descompone la dinamica en una parte fisica (celda de evolucion de leyes fisicas, PDE) y una parte residual aprendida por una red convolucional. Se entreno 50 epocas con schedule coseno sobre datos ERA5 regrillados del benchmark WeatherBench. Su tamano minimo permite inferencia en CPU y experimentacion rapida, aunque su habilidad predictiva es limitada a horizontes cortos y resolucion gruesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (recurrente convolucional con descomposicion fisica + residual) |
| Parametros totales | 5.830.763 (safetensors); la model card declara 3.09M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 12 fotogramas x 1 canal x 32 x 64 |
| Tipos de cuantizacion | no disponible (pesos en float32; no se documentan variantes) |
| Idiomas soportados | no aplica (modelo de prediccion numerica, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

PhyDNet combina una celda de evolucion fisica (que impone una dinamica latente basada en ecuaciones en derivadas parciales) con un modulo residual convolucional que captura la dinamica no modelada fisicamente. El modelo opera de forma recurrente sobre secuencias: recibe 12 mapas horarios de temperatura a 2 m normalizados en [0, 1] y produce los 12 mapas siguientes con la misma forma (12 x 1 x 32 x 64). Segun la model card, el checkpoint se entreno durante 50 epocas con schedule coseno.

Los datos de entrenamiento provienen de WeatherBench (Rasp et al., JAMES 2020), que consiste en reanalisis ERA5 del Copernicus Climate Change Service regrillado a 5.625 grados. No se documentan en la informacion disponible el numero exacto de tokens, la composicion detallada del split ni si hubo tecnicas de regularizacion adicionales mas alla del schedule coseno. El checkpoint es una reimplementacion de OpenSTL del metodo PhyDNet original, por lo que conviene citar tambien a los autores del paper de PhyDNet.

## Capacidades

- Prediccion espacio-temporal de campos de temperatura a 2 m sobre rejilla global de 32 x 64 celdas.
- Forecasting determinista a 12 horas vista (horizonte de 12 pasos horarios).
- Entrada y salida con forma fija (12 x 1 x 32 x 64), sin flexibilidad de resolucion ni de horizonte sin reentrenamiento.
- Inferencia en CPU y GPU con PyTorch; verificada carga estricta y forward pass en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la prediccion de video meteorologico.

## Casos de uso

- Linea base reproducible en investigacion de forecasting meteorologico: util para comparar metodos espacio-temporales nuevos contra un checkpoint publico con metricas de referencia (MSE 285.9, MAE 8.7370, RMSE 16.91) sin reentrenar desde cero.
- Prototipado rapido de pipelines de prediccion a corto plazo: al tener solo 3-6M de parametros, se puede ejecutar en CPU o en una GPU consumer para validar la integracion de datos ERA5 y el preprocesado antes de escalar a modelos mayores.
- Educacion y docencia: sirve para ilustrar la descomposicion fisica + residual de PhyDNet y el flujo de evaluacion de OpenSTL con un checkpoint ligero y de licencia permisiva.
- Pruebas de regresion en infraestructura MLOps: su tamano minimo y su forward pass determinista lo hacen adecuado como caso de prueba para validar cargas de safetensors, conversiones de formato y despliegues en contenedores.
- Experimentos de downscaling o interpolacion como componente auxiliar: puede emplearse como generador de campos gruesos que alimenten un modelo posterior de superresolucion, aunque la calidad a 5.625 grados es limitada.
- Demostraciones y visualizaciones interactivas: el GIF incluido y la inferencia rapida (177 FPS reportados) permiten montar demos de comparacion entre verdad terreno y prediccion en notebooks o aplicaciones web ligeras.
- Benchmarking de hardware y frameworks: util para medir latencia y throughput de PyTorch, ONNX u otros runtimes en tareas de video-prediction de baja carga.

## Benchmarks y rendimiento

Resultados declarados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 3.09M | 36.8G | 177 | 285.9 | 8.7370 | 16.91 |

No se han publicado en la informacion disponible resultados comparativos adicionales (por ejemplo, frente a otros metodos de OpenSTL como SimVP, PredRNN o ConvLSTM) ni desagregados por horizonte temporal.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para un batch pequeno (modelo de ~6M parametros y entrada de 12 x 1 x 32 x 64).
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar la inferencia.
- Cabe en GPU consumer y en CPU: el forward pass en CPU esta verificado segun la model card.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), cargador `openstl_hub.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 177 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables (SimVP, PredRNN, ConvLSTM u otros checkpoints de OpenSTL) sobre el mismo benchmark, por lo que la comparacion cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| OpenSTL PhyDNet (este) | 3.09M (card) / 5.83M (safetensors) | 12 x 1 x 32 x 64 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL (SimVP, PredRNN, etc.) | no disponible | no disponible | Apache-2.0 (repo) | GitHub OpenSTL / Hugging Face |
| PhyDNet original (autores del paper) | no disponible | no disponible | no disponible | repositorio original |

## Limitaciones y advertencias

- Resolucion muy gruesa (5.625 grados, 32 x 64 celdas): no apta para prediccion operativa local ni regional.
- Horizonte limitado a 12 horas; el error crece con el paso de prediccion y no se documenta el decaimiento por horizonte.
- Entrada y salida de forma fija: no admite cambios de resolucion, canales ni longitud de secuencia sin reentrenamiento.
- Modelo determinista: no genera ensembles ni incertidumbre calibrada, algo critico en meteorologia operativa.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Discrepancia en el numero de parametros entre la model card (3.09M) y safetensors (5.83M): conviene verificarlo antes de citar cifras.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque los pesos sean Apache-2.0.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de predicciones fisicamente inconsistentes fuera del dominio de entrenamiento.
- No se documentan sesgos especificos ni evaluaciones de robustez ante eventos extremos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_phydnet_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
- Paper original de PhyDNet: no disponible enlace directo en la informacion proporcionada
