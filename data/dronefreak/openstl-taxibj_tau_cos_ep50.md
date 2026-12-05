# dronefreak/OpenSTL-taxibj_tau_cos_ep50

## Resumen

OpenSTL-taxibj_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo TAU (Temporal Attention Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision por computador especializado en prevision de flujo de multitudes sobre la ciudad de Pekin, usando el conjunto de datos TaxiBJ. Dado un historico de 4 fotogramas de un mapa de calor de 2 canales y 32x32 pixeles, predice los 4 fotogramas siguientes.

El modelo resuelve el problema de la prediccion espacio-temporal de series de video sinteticas o de sensores: en este caso, la densidad de flujo de pasajeros de taxi en una rejilla urbana. Es relevante como referencia reproducible del estado del arte en forecasting espacio-temporal, y como ejemplo de modelo pequeno (9,55 M de parametros) que se puede desplegar en CPU o en GPU de consumo con latencias muy bajas.

Este repositorio es un espejo no oficial del checkpoint `taxibj_tau_cos_ep50.pth` publicado en el release `taxibj-weights` del repositorio oficial de OpenSTL. Anade una copia bit a bit identica en formato safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`). La arquitectura subyacente es una red neuronal convolucional con atencion temporal (TAU), no un transformer generativo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional con atencion temporal |
| Parametros totales | 9.553.122 (9,55 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 4 fotogramas (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| FLOPs | 2,49 G |
| FPS (inferencia) | 1268 |
| Forma de entrada | 4 x 2 x 32 x 32 (T x C x H x W) |
| Forma de salida | 4 x 2 x 32 x 32 (T x C x H x W) |
| Epocas de entrenamiento | 50, con schedule coseno |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

TAU (Temporal Attention Unit) es un modulo de atencion temporal propuesto por el mismo grupo de investigacion (Tan et al., CVPR 2023) que se integra en una red convolucional para modelar dependencias entre fotogramas. La arquitectura procesa la secuencia de entrada de 4 fotogramas de 2 canales y 32x32 pixeles y genera los 4 fotogramas siguientes, manteniendo la resolucion espacial. El modelo tiene 9,55 M de parametros y consume 2,49 GFLOPs por inferencia.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto de datos TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que registra flujos de entrada y salida de pasajeros de taxi en una rejilla de Pekin. No se dispone de informacion sobre el numero exacto de tokens o muestras procesadas, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint se publica como parte del benchmark OpenSTL, cuyo objetivo es la comparacion estandarizada de metodos de prediccion espacio-temporal bajo condiciones controladas.

## Capacidades

- Prediccion de video sintetico y forecasting espacio-temporal: genera 4 fotogramas futuros a partir de 4 fotogramas observados en una rejilla de 32x32.
- Modelado de flujo de multitudes: especializado en mapas de calor de densidad de trafico de taxi con 2 canales (entrada y salida de pasajeros).
- Inferencia de alta velocidad: 1268 FPS segun las metricas reportadas en la documentacion de OpenSTL, lo que permite procesamiento en tiempo real o por lotes.
- Carga estricta y reproducible: el repositorio incluye un loader (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento y verifica la carga con `strict=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision y prediccion numerica.
- No dispone de modo thinking ni de capacidades de vision general (no es un VLM): su entrada esta restringida a tensores de la forma especificada.

## Casos de uso

- Prediccion de trafico urbano: el modelo puede integrarse en un pipeline de monitorizacion que recibe los ultimos 4 mapas de flujo de una rejilla urbana y emite una prediccion a corto plazo de la densidad de taxis, util para gestion de flotas y planificacion de turnos.
- Benchmarking de metodos espacio-temporales: sirve como referencia reproducible (metricas MSE, MAE, SSIM y PSNR publicadas) para comparar nuevas arquitecturas de forecasting bajo el protocolo OpenSTL.
- Prototipado rapido en investigacion: con 9,55 M de parametros y 2,49 GFLOPs, se puede ejecutar en CPU para validar ideas de atencion temporal sin necesidad de infraestructura GPU.
- Simulacion y generacion de datos sinteticos: los 4 fotogramas predichos pueden usarse para aumentar datasets de entrenamiento de otros modelos de vision o de planificacion urbana.
- Deteccion de anomalias en series espacio-temporales: comparando la prediccion del modelo con la observacion real, se pueden identificar picos de flujo anomalos (eventos, incidentes) en la rejilla.
- Despliegue en dispositivos de borde: el reducido tamano del checkpoint (0,1 GB) y la latencia de milisegundos permiten integrarlo en sistemas embebidos o en GPUs de consumo para monitorizacion en tiempo real.
- Educacion y divulgacion: ejemplo didactico de como se estructura un modelo de prediccion espacio-temporal con atencion temporal y como se publica un checkpoint reproducible en Hugging Face.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 9,55 M | 2,49 G | 1268 | 0,3108 | 14,93 | 0,9848 | 39,74 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo benchmark (mas alla de estos valores absolutos).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32, dado el tamano del modelo (9,55 M de parametros, ~38 MB de pesos) y la entrada de 4 x 2 x 32 x 32. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes o despliegue de alto throughput, una RTX 3060, RTX 4090, A100 o H100 ofrecen margen de sobra.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1 GB de VRAM; tambien en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo). Se puede exportar a TorchScript u ONNX para produccion.
- Latencia y throughput estimados: 1268 FPS segun la documentacion de OpenSTL, lo que equivale a menos de 1 ms por inferencia en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (TaxiBJ) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 9,55 M | 4 -> 4 fotogramas | 0,3108 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. PredRNN, SimVP, ConvLSTM) | no disponible en la informacion | 4 -> 4 fotogramas | no disponible | Apache-2.0 | Repositorio OpenSTL |
| ST-ResNet (referencia del dataset) | no disponible | no disponible | no disponible | no disponible | Paper AAAI 2017 |

No se dispone de datos comparativos detallados de otros metodos sobre TaxiBJ en la informacion proporcionada. El benchmark OpenSTL publica tablas comparativas completas en su repositorio y paper, que se recomienda consultar para una comparacion rigurosa.

## Limitaciones y advertencias

- Modelo de vision especializado: no es un modelo de lenguaje ni un VLM; no puede procesar texto, imagenes arbitrarias ni audio.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (rejilla de 32x32 de Pekin); no generaliza a otras ciudades, resoluciones o tipos de series sin reentrenamiento.
- Forma de entrada fija: espera tensores de 4 x 2 x 32 x 32; cualquier otra forma requiere adaptacion del pipeline.
- Riesgo de alucinacion en sentido amplio: como todo modelo predictivo, puede generar fotogramas futuros plausibles pero incorrectos en escenarios anomalos no vistos durante el entrenamiento.
- Sesgos de los datos: TaxiBJ refleja patrones de movilidad de Pekin en un periodo concreto; el modelo hereda esos sesgos geograficos y temporales.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir ciertos usos comerciales o de redistribucion.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Sin soporte de cuantizacion documentado: no se han publicado versiones GGUF, AWQ ni GPTQ; el despliegue se realiza en precision original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_tau_cos_ep50
- Repositorio benchmark OpenSTL-TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones (vis-traffic): https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
