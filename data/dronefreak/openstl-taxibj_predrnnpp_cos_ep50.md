# dronefreak/OpenSTL-taxibj_predrnnpp_cos_ep50

## Resumen

OpenSTL-taxibj_predrnnpp_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado con el metodo PredRNN++ sobre el conjunto de datos TaxiBJ de flujo de multitudes. Lo publica el usuario dronefreak como espejo no oficial de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University), con una copia en safetensors bit a bit identica al `.pth` original. No es un modelo de lenguaje: es una red recurrente convolucional que predice los 4 fotogramas siguientes a partir de 4 fotogramas observados de un mapa de flujo de 2 canales y 32x32 pixeles.

El modelo resuelve un problema concreto de forecasting espacio-temporal: dada una secuencia corta de mapas de flujo de entrada/salida de taxis en una cuadricula urbana, generar la continuacion de la secuencia. Con 38,40 M de parametros y 62,95 GFLOPs por inferencia, esta pensado para experimentos de investigacion y comparativas de benchmarks, no para despliegue en produccion de un sistema de IA generativa general.

Su relevancia actual es fundamentalmente de reproducibilidad: permite cargar en PyTorch un checkpoint del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) sin depender del formato `.pth` original, con pesos en safetensors y un loader incluido. Las metricas publicadas (MSE 0,3348, MAE 15,37, SSIM 0,9834, PSNR 39,47) proceden de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal convolucional, reimplementacion de OpenSTL) |
| Parametros totales | 38.404.096 (38,40 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 4 fotogramas (pre_seq_length=4) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Forma de entrada | 4 x 2 x 32 x 32 (T, C, H, W) |
| Forma de salida | 4 x 2 x 32 x 32 (T, C, H, W) |
| FLOPs por inferencia | 62,95 G |
| FPS | 301 |
| Entrenamiento | 50 epocas, schedule coseno |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que combina celdas convolucionales con una memoria espacial recurrente y una memoria temporal apilada, disenada para capturar dependencias de corto y largo plazo en secuencias de mapas. En esta implementacion de OpenSTL, la entrada es un tensor de 4 fotogramas con 2 canales y 32x32 pixeles, y la salida es la prediccion de los 4 fotogramas siguientes con la misma forma. El checkpoint corresponde a un entrenamiento de 50 epocas con schedule coseno; el `config.json` incluido recoge los hiperparametros registrados en el log original.

Los datos de entrenamiento son TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de mapas de flujo de entrada y salida de taxis en Pekin. El autor del espejo no aporta el numero de tokens ni la composicion detallada del dataset, y no hay indicios de RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo de texto. La innovacion tecnica destacable es la propia de PredRNN++ (celdas recurrentes con memoria espacial y temporal), reimplementada por OpenSTL; el espejo anade un loader (`openstl_hub.py`) que reconstruye la configuracion a partir del log y verifica la carga estricta y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de secuencias espacio-temporales: genera los 4 fotogramas siguientes a partir de 4 fotogramas observados de un mapa de flujo 2x32x32.
- Forecasting de flujo de multitudes y trafico: entrenado especificamente sobre TaxiBJ (flujo de entrada/salida de taxis).
- Inferencia en CPU y GPU: el autor verifica un forward en CPU con carga estricta.
- Carga reproducible: pesos en safetensors bit a bit identicos al `.pth` original, con SHA-256 verificado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general, audio ni modo thinking: la entrada es un tensor numerico de mapas de flujo, no imagenes naturales.

## Casos de uso

- Reproduccion de benchmarks: cargar el checkpoint con `openstl_hub.py` y OpenSTL v0.3.0 para reproducir las metricas publicadas (MSE 0,3348, MAE 15,37) en la tarea TaxiBJ 4 a 4; adecuado porque los pesos son bit a bit identicos al release oficial.
- Comparativa de metodos espacio-temporales: usar este PredRNN++ como linea base frente a otros metodos de OpenSTL (ConvLSTM, SimVP, etc.) sobre la misma cuadricula 32x32 y la misma particion de datos.
- Investigacion en forecasting urbano: experimentar con la prediccion de flujo de taxis en una cuadricula de 32x32 para estudiar la dinamica de multitudes a corto plazo (4 pasos).
- Prototipado de pipelines de prediccion: integrar el modelo en un script de PyTorch que reciba tensores normalizados en [0, 1] y devuelva la secuencia predicha, gracias a su bajo coste (62,95 GFLOPs, 301 FPS).
- Docencia y formacion: usar el checkpoint como ejemplo practico de redes recurrentes convolucionales y de carga de pesos en safetensors en un entorno controlado.
- Validacion de infraestructura de inferencia: probar el loader y el forward en CPU o GPU para verificar la compatibilidad de versiones de OpenSTL y timm antes de entrenar modelos propios.
- Espejo y archivado: conservar una copia en safetensors del checkpoint oficial para evitar dependencias del formato `.pth` en pipelines modernos.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 38,40 M | 62,95 G | 301 | 0,3348 | 15,37 | 0,9834 | 39,47 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,40 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en precision FP32 para los pesos).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere VRAM significativa.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU (el autor verifica un forward en CPU).
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` facilita la carga desde Hugging Face. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 301 FPS segun la documentacion de OpenSTL; el coste por inferencia es de 62,95 GFLOPs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_predrnnpp_cos_ep50 | 38,40 M | 4 x 2 x 32 x 32 | MSE 0,3348, MAE 15,37, SSIM 0,9834, PSNR 39,47 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos de OpenSTL (ConvLSTM, SimVP, etc.) | no disponible | misma tarea TaxiBJ 4 a 4 | no disponible en la informacion proporcionada | Apache-2.0 | Repositorio OpenSTL y releases oficiales |
| ST-ResNet (Zhang et al., 2017) | no disponible | TaxiBJ (formulacion original) | no disponible en la informacion proporcionada | no disponible | Paper AAAI 2017 |

No se dispone de datos comparativos detallados de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier uso en esos escenarios es inadecuado.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujo de taxis en Pekin) con entrada 2x32x32 y horizonte de 4 fotogramas; no generaliza a otras ciudades, resoluciones o variables sin reentrenamiento.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la prediccion de flujos puede divergir de la realidad en situaciones atipicas no representadas en el entrenamiento.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir algunos usos.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- Sin soporte documentado de cuantizacion ni de motores de inferencia de alto nivel; el despliegue se limita a PyTorch.
- Credito obligado: PredRNN++ es una reimplementacion de OpenSTL de un metodo de otro grupo, por lo que deben citarse tanto OpenSTL como el paper original de PredRNN++.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_predrnnpp_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia en OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
