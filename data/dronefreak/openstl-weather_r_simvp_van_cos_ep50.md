# dronefreak/OpenSTL-weather_r_simvp_van_cos_ep50

## Resumen

OpenSTL-weather_r_simvp_van_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark WeatherBench. Concretamente, el modelo aprende a predecir la humedad relativa a resolucion de 5.625 grados durante las 12 horas siguientes a partir de las 12 horas previas de observaciones. Combina la arquitectura SimVP (un codificador-decodificador convolucional puro, sin atencion) con bloques VAN (Visual Attention Network) como extractor de caracteristicas.

Se trata de un espejo no oficial del checkpoint original `weather_r_simvp_van_cos_ep50.pth` publicado en el release `weather-5-625-weights` del repositorio de GitHub de OpenSTL, convertido a safetensors de forma bit-exacta. El modelo es muy pequeno (12,15 millones de parametros, 6,70 GFLOPs) y esta pensado como referencia reproducible para experimentos de nowcasting meteorologico, no como modelo de produccion.

Su relevancia es metodologica: permite comparar variantes de SimVP frente a otros metodos de OpenSTL (ConvLSTM, PredRNN, SwinLSTM, etc.) sobre el mismo dataset ERA5 regrillado, con una licencia Apache-2.0 permisiva y un formato de pesos facil de cargar en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con backbone VAN |
| Parametros totales | 12.158.625 (12,15 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 frames de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puramente convolucional que sustituye la recurrencia o la atencion por un encoder espacial, un traductor temporal y un decoder espacial. En esta variante el extractor de caracteristicas espaciales es VAN (Visual Attention Network), que introduce atencion espacial de tipo large kernel sin usar self-attention clasica. La entrada y la salida tienen forma `12 x 1 x 32 x 64` (12 pasos temporales, 1 canal de humedad relativa, rejilla de 32 x 64 celdas a 5.625 grados).

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno, sobre WeatherBench (Rasp et al., JAMES 2020), que es ERA5 reanalizado y regrillado por el Copernicus Climate Change Service. No se documenta en la informacion disponible el numero exacto de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de regresion espacio-temporal). El checkpoint se distribuye con `config.json` reconstruido a partir del log original y verificado con carga estricta y forward pass en CPU usando OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de campos meteorologicos 2D: dado un tensor `(B, 12, 1, 32, 64)` de humedad relativa observada, devuelve `(B, 12, 1, 32, 64)` con las 12 horas siguientes.
- Modelado de dependencias temporales de corto plazo (12 a 12 horas) mediante capas convolucionales y bloques VAN.
- Inferencia rapida: 523 FPS reportados en la documentacion de OpenSTL, adecuado para barridos experimentales.
- Carga directa en PyTorch con `safetensors` o `.pth`, sin dependencias de tokenizers ni de frameworks de inferencia LLM.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve para replicar la tabla de resultados de OpenSTL en WeatherBench 5.625 grados y comparar SimVP+VAN con ConvLSTM, PredRNN o SwinLSTM bajo el mismo protocolo.
- Baseline de nowcasting de humedad: util como referencia de baja latencia (523 FPS) frente a modelos mas pesados en experimentos de prediccion a 12 horas.
- Ablacion de arquitecturas: al ser un checkpoint pequeno y con configuracion registrada, permite estudiar el efecto de sustituir el backbone VAN por otros extractores dentro de SimVP.
- Prototipado de pipelines de evaluacion meteorologica: integrable en scripts que calculan MSE, MAE y RMSE sobre ERA5 regrillado para validar nuevas propuestas.
- Docencia y formacion: ejemplo compacto (12 M de parametros) para explicar prediccion espacio-temporal convolucional sin la complejidad de modelos fundacionales.
- Generacion de GIFs comparativos verdad vs prediccion: el repositorio incluye un GIF de referencia que facilita la inspeccion cualitativa en articulos y presentaciones.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 12,15 M | 6,70 G | 523 | 31,712 | 3,812 | 5,631 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos de OpenSTL en este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un batch pequeno; el modelo completo ocupa unos 48 MB en fp32.
- GPU recomendadas: cualquier GPU moderna sirve; una RTX 3060, RTX 4090, A100 o H100 ejecutan el forward sin cuello de botella. En CPU tambien es viable (verificado en el propio repositorio).
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo (recomendado, segun el `openstl_hub.py` incluido), exportacion a TorchScript u ONNX posible pero no documentada. No aplica vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 523 FPS segun la documentacion de OpenSTL, lo que equivale a unos 1,9 ms por muestra en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + VAN (este) | 12,15 M | 12 -> 12 h | Humedad relativa 5.625 grados | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP (backbone ConvNeXt) | no disponible en la informacion | 12 -> 12 h | WeatherBench | Apache-2.0 | GitHub OpenSTL |
| OpenSTL ConvLSTM | no disponible en la informacion | 12 -> 12 h | WeatherBench | Apache-2.0 | GitHub OpenSTL |
| OpenSTL PredRNN / SwinLSTM | no disponible en la informacion | 12 -> 12 h | WeatherBench | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de parametros ni de metricas de los metodos alternativos en este mismo checkpoint.

## Limitaciones y advertencias

- Modelo de regresion numerica: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Entrenado exclusivamente para humedad relativa a 5.625 grados; no generaliza a otras variables (temperatura, viento, geopotencial) ni a resoluciones mas finas sin reentrenamiento.
- Ventana fija de 12 horas de entrada y 12 de salida; no soporta contextos mas largos.
- Riesgo de suavizado espectral: como muchos modelos convolucionales, tiende a infraestimar extremos y alta frecuencia espacial.
- Los datos de entrenamiento (ERA5) tienen su propia licencia de Copernicus, que puede restringir ciertos usos aunque los pesos sean Apache-2.0.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- No apto para uso operativo en prediccion meteorologica real sin validacion adicional y sin comparacion con modelos numericos de referencia.
- Sin informacion sobre sesgos especificos mas alla de los derivados del dataset ERA5 y del regrillado a 5.625 grados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_r_simvp_van_cos_ep50
- Repositorio benchmark del mismo autor: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
