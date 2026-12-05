# dronefreak/OpenSTL-human_simvp_uniformer_cos_ep50

## Resumen

OpenSTL-human_simvp_uniformer_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial dentro del ecosistema del benchmark OpenSTL. El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional puro para forecasting de video) con un bloque UniFormer, y resuelve la tarea de predecir 4 fotogramas futuros a partir de 4 fotogramas observados, con resolucion de 256x256 y tres canales de color. Lo desarrolla originalmente el CAIRI AI Lab de la Westlake University y lo redistribuye el usuario dronefreak en Hugging Face con pesos en safetensors bit-identicos al `.pth` original.

El interes de este checkpoint es acotado pero concreto: sirve como referencia reproducible para investigacion en prediccion de movimiento humano y como baseline del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). No es un modelo generativo de lenguaje ni un modelo multimodal de proposito general: es un modelo de vision por computador especializado, con 27,71 millones de parametros y 211 GFLOPs por inferencia, pensado para evaluar metodos de spatiotemporal forecasting.

Su relevancia practica esta en la reproducibilidad: el repositorio incluye el log de entrenamiento original, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`) que reconstruye la configuracion y hace carga estricta. Esto permite reutilizar el checkpoint sin depender del release de GitHub, aunque las metricas publicadas no se han re-evaluado en este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (codificador-decodificador convolucional con bloque UniFormer) |
| Parametros totales | 27.717.379 (27,71 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 fotogramas de 3x256x256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision completa; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un codificador que comprime la secuencia de entrada en el espacio y el tiempo, un traductor que modela la dinamica temporal y un decodificador que reconstruye los fotogramas futuros. En esta variante, el traductor incorpora un bloque UniFormer, que combina atencion local y global para capturar dependencias espacio-temporales de forma mas eficiente que la atencion completa. La entrada es un tensor de forma 4 x 3 x 256 x 256 (cuatro fotogramas RGB) y la salida es otro tensor de la misma forma con los cuatro fotogramas predichos.

El entrenamiento se realizo durante 50 epocas con un scheduler coseno sobre Human3.6M (Ionescu et al., TPAMI 2014), un conjunto de captura de movimiento humano con licencia academica. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint incluye el log de entrenamiento original, lo que permite reconstruir los hiperparametros exactos mediante el cargador incluido.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas observados, a 256x256 y RGB.
- Forecasting de movimiento humano: entrenado especificamente sobre Human3.6M, captura la dinamica de poses y movimiento corporal.
- Inferencia determinista: produce una unica prediccion por entrada, sin muestreo estocastico.
- Carga estricta verificada: el autor confirma round-trip bit-exacto entre `.pth` y safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo thinking. Es un modelo puramente de vision espacio-temporal.

## Casos de uso

- Investigacion en prediccion de video: sirve como baseline reproducible para comparar metodos de spatiotemporal forecasting sobre Human3.6M con las mismas condiciones de entrenamiento (50 epocas, scheduler coseno).
- Reproduccion de resultados del benchmark OpenSTL: el log y el `config.json` permiten reconstruir la configuracion exacta y verificar la carga del checkpoint sin depender del release de GitHub.
- Prediccion de poses y movimiento en entornos controlados: util para prototipos de analisis de movimiento humano en laboratorio, siempre que se respeten los terminos de Human3.6M.
- Evaluacion de arquitecturas hibridas convolucional-atencion: el bloque UniFormer sobre SimVP permite estudiar el impacto de la atencion local/global en la calidad de prediccion.
- Docencia y formacion: ejemplo compacto (27,71 M de parametros) de pipeline completo de forecasting de video, con carga en CPU viable.
- Pruebas de integracion en pipelines de vision: validacion de preprocesado, formas de tensor y postprocesado en sistemas de analisis de video antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos en este espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epocas | 27,7 M | 211,0 | 14 | 116,3 | 1497,7 | 0,9824 | 33,76 | 0,03385 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 27,71 M de parametros en precision completa el peso ronda los 110 MB, y el forward pass sobre un unico clip de 4x3x256x256 es asumible en GPU consumer de gama media y en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente; A100 y H100 no son necesarias para inferencia, solo para entrenamiento o evaluacion por lotes a gran escala.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 y superiores) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el cargador oficial es `openstl_hub.py` con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: la model card reporta 14 FPS en la configuracion de evaluacion; no se detalla el hardware empleado para esa medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 27,71 M | 4x3x256x256 a 4x3x256x256 | 4 a 4 fotogramas | Apache-2.0 (datos con licencia propia) | Hugging Face, espejo no oficial |
| SimVP base (OpenSTL) | no disponible en la informacion | misma tarea | 4 a 4 fotogramas | Apache-2.0 | OpenSTL GitHub |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | misma tarea | 4 a 4 fotogramas | Apache-2.0 | OpenSTL GitHub |

No se dispone en la informacion proporcionada de datos numericos de los modelos alternativos para una comparacion cuantitativa de MSE, SSIM o PSNR.

## Limitaciones y advertencias

- Modelo especializado: no es un LLM ni un modelo multimodal; no genera texto, codigo ni responde a instrucciones.
- Dominio restringido: entrenado exclusivamente sobre Human3.6M; el rendimiento fuera de ese dominio (otras escenas, camaras o resoluciones) no esta garantizado.
- Licencia de los datos: Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir usos comerciales del modelo entrenado, aunque los pesos sean Apache-2.0. Es necesario revisar dichos terminos antes de cualquier uso en produccion.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado y proceden de la documentacion original.
- Riesgo de alucinacion visual: como todo modelo de prediccion, puede generar fotogramas plausibles pero fisicamente incorrectos en secuencias ambiguas o de movimiento rapido.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre un dataset academico de captura de movimiento, puede heredar sesgos de composicion demografica del mismo.
- Sin cuantizaciones oficiales: no se ofrecen variantes GGUF, AWQ ni GPTQ; el despliegue se limita a PyTorch/OpenSTL.
- Dependencia de version: requiere OpenSTL v0.3.0 y `timm<=0.6.11`, lo que puede complicar la integracion en entornos con versiones mas recientes.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_uniformer_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
