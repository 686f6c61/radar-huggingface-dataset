# dronefreak/OpenSTL-weather_t2m_e3dlstm_cos_ep50

## Resumen

OpenSTL-weather_t2m_e3dlstm_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre WeatherBench para la variable de temperatura a 2 metros (t2m) a resolucion de 5.625 grados. No es un modelo de lenguaje: es un modelo de video-prediccion basado en E3D-LSTM (Encoder-Decoder LSTM 3D) que recibe 12 fotogramas horarios de entrada y predice los 12 siguientes, con una rejilla de 32x64 celdas y un canal. Lo publica el usuario dronefreak como espejo no oficial del checkpoint original de OpenSTL (CAIRI AI Lab, Westlake University), con pesos convertidos a safetensors de forma bit-exacta.

El modelo resuelve un problema concreto de nowcasting meteorologico a corto plazo: dado el estado pasado de la temperatura global en baja resolucion, estimar la evolucion a 12 horas. Es relevante para investigadores que quieran reproducir resultados de OpenSTL sin depender del formato .pth original, y como linea base ligera (51 millones de parametros) frente a modelos de emulacion climatica mas pesados.

La arquitectura es E3D-LSTM, una extension de LSTM con convoluciones 3D que captura dependencias espacio-temporales. El entrenamiento se realizo durante 50 epocas con schedule coseno. La licencia es Apache-2.0, aunque los datos de entrenamiento (ERA5/WeatherBench) tienen sus propias condiciones de uso que pueden restringir aplicaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (encoder-decoder LSTM con convoluciones 3D) |
| Parametros totales | 51.085.312 (51,09 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 12 fotogramas de entrada y 12 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; no se documentan variantes) |
| Idiomas soportados | no aplica (modelo numerico espacio-temporal, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal), .pth (original de OpenSTL) |
| Dimensiones de entrada | 12 x 1 x 32 x 64 |
| Dimensiones de salida | 12 x 1 x 32 x 64 |
| FLOPs | 169 G |
| FPS | 35 |
| Benchmark | WeatherBench 5.625 grados, temperatura a 2 m, 12 a 12 horas |

## Arquitectura y entrenamiento

E3D-LSTM combina capas LSTM con convoluciones 3D para modelar simultaneamente dependencias temporales y espaciales en secuencias de rejillas. El checkpoint sigue el esquema encoder-decoder de OpenSTL: la entrada son 12 pasos temporales de una rejilla 32x64 con un canal (temperatura a 2 m normalizada en [0, 1]) y la salida son los 12 pasos siguientes. El modelo tiene 51,09 M de parametros y consume 169 GFLOPs por inferencia, con un throughput medido de 35 FPS.

El entrenamiento se realizo sobre WeatherBench, que es ERA5 reanalizado y remuestreado a 5.625 grados (Rasp et al., JAMES 2020), durante 50 epocas con schedule de learning rate coseno. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de regularizacion adicionales. El checkpoint es un espejo no oficial del release `weather-5-625-weights` de OpenSTL; la conversion a safetensors elimina el prefijo `module.` de DDP y se verifico con carga estricta y forward en CPU con OpenSTL v0.3.0. Las metricas no se re-evaluaron.

## Capacidades

- Prediccion espacio-temporal de series de rejilla: dado un tensor de 12 pasos de temperatura a 2 m, genera los 12 pasos siguientes.
- Modelado de dependencias espacio-temporales mediante convoluciones 3D y LSTM, adecuado para campos continuos en rejillas regulares.
- Inferencia determinista y ligera: 51 M de parametros, 169 GFLOPs, 35 FPS, apta para CPU y GPU de gama baja.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general ni audio; su unica modalidad es la rejilla numerica de temperatura.
- Reutilizable como bloque en pipelines de OpenSTL para comparativas de metodos espacio-temporales.

## Casos de uso

- Nowcasting de temperatura a corto plazo: el modelo predice 12 horas de temperatura global a 5.625 grados a partir de 12 horas de observaciones, util como linea base en estudios de prediccion meteorologica a corto plazo.
- Reproduccion de benchmarks academicos: al ser un espejo bit-exacto del checkpoint de OpenSTL, permite reproducir la tabla de resultados del paper (MSE 1.592, MAE 0.8059, RMSE 1.262) sin depender del formato .pth.
- Comparativa de metodos espacio-temporales: sirve como referencia E3D-LSTM frente a ConvLSTM, SimVP, PredRNN y otros metodos incluidos en OpenSTL sobre el mismo dataset y resolucion.
- Ensenanza y divulgacion: su tamano reducido (51 M de parametros) y su ventana fija lo hacen apropiado para demostraciones de prediccion espacio-temporal en cursos de deep learning.
- Prototipado de pipelines de emulacion climatica: puede integrarse como primer modulo en cadenas de post-proceso o downscaling antes de sustituirlo por modelos de mayor resolucion.
- Validacion de infraestructura de inferencia: con 35 FPS y 169 GFLOPs, es util para medir latencia y throughput en entornos de despliegue antes de escalar a modelos climaticos mayores.
- Experimentos de transferencia: al estar entrenado sobre ERA5/WeatherBench, puede servir de inicializacion para fine-tuning en otras variables o resoluciones dentro del mismo marco de OpenSTL.

## Benchmarks y rendimiento

| Setting | Parametros | FLOPs | FPS | MSE | MAE | RMSE |
|---|---|---|---|---|---|---|
| 50 epocas | 51,09 M | 169 G | 35 | 1.592 | 0.8059 | 1.262 |

Datos tomados de la documentacion de OpenSTL, no re-medidos en este espejo. No se dispone de comparativas con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (51 M de parametros, ~200 MB de pesos, mas activaciones de la rejilla 12x1x32x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin aprovechar su capacidad.
- Cabe en GPU de consumo y tambien en CPU: el forward pass en CPU esta verificado segun la model card.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; requiere OpenSTL v0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 35 FPS medidos en la configuracion de referencia de OpenSTL; la latencia por inferencia a ese throughput es de aproximadamente 28,6 ms por muestra.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de otros metodos de OpenSTL (ConvLSTM, SimVP, PredRNN, etc.) sobre el mismo benchmark, por lo que no es posible establecer una comparativa numerica fiable sin inventar datos.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde a CAIRI AI Lab (Westlake University) y a los autores originales de E3D-LSTM.
- Las metricas no se han re-evaluado en este repositorio; proceden de la documentacion de OpenSTL y pueden no coincidir con una ejecucion propia.
- Resolucion muy baja (5.625 grados, rejilla 32x64): no es adecuada para prediccion operativa de alta resolucion.
- Ventana fija de 12 a 12 horas: no admite contextos mas largos ni horizontes arbitrarios sin cambios en la arquitectura.
- Entrenado unicamente para la variable t2m: no predice precipitacion, viento ni otras variables sin reentrenamiento.
- Los datos de entrenamiento (ERA5, Copernicus Climate Change Service) tienen su propia licencia que puede restringir usos derivados, aunque los pesos sean Apache-2.0.
- Riesgo de deriva y suavizado en predicciones a 12 horas, comun en modelos deterministas de este tipo; no se documenta incertidumbre ni ensembles.
- Dependencia estricta de OpenSTL v0.3.0 y `timm<=0.6.11`: versiones mas recientes pueden romper la carga del checkpoint.
- Sin soporte documentado de cuantizacion ni de exportacion a ONNX u otros formatos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-weather_t2m_e3dlstm_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-WeatherBench
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/weather-5-625-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-weather-5-625
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- WeatherBench (Rasp et al., JAMES 2020): no disponible enlace directo en la informacion proporcionada
