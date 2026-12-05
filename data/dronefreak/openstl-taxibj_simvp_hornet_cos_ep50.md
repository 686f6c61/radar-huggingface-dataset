# dronefreak/OpenSTL-taxibj_simvp_hornet_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_hornet_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ (flujo de multitudes de taxi en Pekin) dentro del benchmark OpenSTL. No es un modelo de lenguaje: es un modelo de vision por computador para *video prediction* / *spatiotemporal forecasting*, es decir, predice los 4 fotogramas siguientes de un cubo espacio-temporal a partir de 4 fotogramas observados. La entrada y la salida tienen forma `4 x 2 x 32 x 32` (tiempo x canales x alto x ancho), donde los 2 canales representan flujo de entrada y flujo de salida.

El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional para prediccion espacio-temporal) con bloques HorNet (convoluciones recursivas con funciones de Green) y fue entrenado durante 50 epocas con un schedule de learning rate coseno. Tiene 9,68 millones de parametros y 2,54 GFLOPs, lo que lo situa en el rango de modelos muy ligeros, aptos para inferencia en CPU o GPU de gama baja.

Este repositorio es un espejo no oficial del checkpoint `taxibj_simvp_hornet_cos_ep50.pth` publicado por el equipo de OpenSTL (CAIRI AI Lab, Westlake University). Anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados, un cargador (`openstl_hub.py`) y un GIF de comparacion. Es relevante para quien quiera reproducir los resultados del benchmark OpenSTL sin depender del formato `.pth` original ni del repositorio GitHub, y para quien investigue prediccion de trafico urbano con modelos convolucionales ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (convolucional, codificador-decodificador espacio-temporal) |
| Parametros totales | 9.679.650 (9,68 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); ventana de entrada de 4 fotogramas de 2 x 32 x 32 |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en FP32 safetensors) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`taxibj_simvp_hornet_cos_ep50.pth`) |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro para prediccion espacio-temporal que sustituye el uso de RNN o transformers por un codificador-decodificador con bloques de convolucion separables en el tiempo y en el espacio, mas un modulo de traduccion entre ambos dominios. En esta variante, los bloques internos se sustituyen por HorNet, que implementa convoluciones recursivas basadas en funciones de Green de alto orden, mejorando la capacidad de modelar dependencias espaciales de largo alcance sin aumentar excesivamente el coste computacional. El resultado es un modelo de 9,68 M de parametros y 2,54 GFLOPs por muestra.

El entrenamiento se realizo sobre TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de mapas de flujo de multitudes de taxi en Pekin con resolucion de 32 x 32 y 2 canales. Se entrenaron 50 epocas con un schedule de learning rate coseno. La model card no detalla el numero de tokens ni la composicion exacta del dataset mas alla de la referencia a TaxiBJ, ni menciona RLHF/DPO (no aplica a este tipo de modelo). El checkpoint se distribuye como espejo no oficial del release `taxibj-weights` de OpenSTL, con verificacion de carga estricta y forward pass en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de los 4 fotogramas siguientes de un cubo espacio-temporal de 2 x 32 x 32 a partir de 4 fotogramas observados.
- Forecasting de flujo de trafico/multitudes en rejillas urbanas de baja resolucion (32 x 32).
- Inferencia en CPU y GPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- Carga estricta de pesos via `openstl_hub.load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera del forecasting espacio-temporal.

## Casos de uso

- Prediccion de flujo de trafico urbano: el modelo estima la evolucion del flujo de taxis en una rejilla de 32 x 32 durante los 4 siguientes intervalos, util para planificacion de rutas y gestion de flotas en entornos urbanos de baja resolucion.
- Benchmarking de metodos espacio-temporales: sirve como baseline SimVP + HorNet reproducible para comparar nuevas arquitecturas de prediccion de video sobre TaxiBJ con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Investigacion academica en prediccion espacio-temporal: permite reproducir los resultados del paper OpenSTL sin depender del formato `.pth` original ni del repositorio GitHub, gracias al cargador y al `config.json` incluidos.
- Prototipado rapido en CPU: con 9,68 M de parametros y 2,54 GFLOPs, se puede ejecutar en portatiles sin GPU para validar pipelines de datos antes de escalar a modelos mayores.
- Docencia y formacion: ejemplo didactico de modelo convolucional de prediccion de video con pesos verificados bit a bit y licencia permisiva.
- Integracion en pipelines de simulacion de movilidad: el modelo puede alimentar simuladores de trafico que necesiten una prediccion a corto plazo del flujo de vehiculos en una rejilla pequena.
- Generacion de visualizaciones comparativas: el GIF incluido y la API de prediccion permiten generar comparaciones ground truth vs prediccion para articulos o demos.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 9,68 M | 2,54 G | 1350 | 0,3186 | 15,01 | 0,9843 | 39,66 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos del benchmark (por ejemplo, PredRNN, MIM, PhyDNet) en este repositorio; para ello habria que consultar el paper OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una muestra de 1 x 4 x 2 x 32 x 32; el modelo completo ocupa aproximadamente 39 MB en FP32 (9,68 M parametros x 4 bytes).
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en cualquier GPU consumer actual e incluso en CPU; verificado forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `huggingface_hub` + `safetensors` para descarga y carga; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1350 FPS segun la model card (medido en el entorno original de OpenSTL, no re-medido en este repo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | MSE (TaxiBJ 4→4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 9,68 M | 4 fotogramas de 2 x 32 x 32 | 0,3186 | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP (variante base OpenSTL) | no disponible en esta ficha | 4 fotogramas de 2 x 32 x 32 | no disponible | Apache-2.0 | GitHub OpenSTL |
| PredRNN / PredRNN++ | no disponible en esta ficha | 4 fotogramas de 2 x 32 x 32 | no disponible | no disponible | GitHub OpenSTL |
| PhyDNet | no disponible en esta ficha | 4 fotogramas de 2 x 32 x 32 | no disponible | no disponible | GitHub OpenSTL |

No se dispone en la informacion proporcionada de los valores numericos de los modelos alternativos; para una comparativa rigurosa hay que consultar las tablas del paper OpenSTL (NeurIPS 2023 D&B).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos escenarios es inadecuado.
- Dominio muy restringido: entrenado exclusivamente sobre TaxiBJ (flujo de taxis en Pekin, rejilla 32 x 32, 2 canales). No generaliza a otras ciudades, resoluciones o tipos de trafico sin reentrenamiento.
- Resolucion baja: 32 x 32 es insuficiente para muchas aplicaciones reales de trafico; el modelo no escala a rejillas mayores sin cambios arquitectonicos.
- Ventana corta: solo predice 4 fotogramas hacia adelante; no es adecuado para forecasting de largo plazo.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe error de prediccion acumulado: el MSE de 0,3186 y MAE de 15,01 indican un error no despreciable en la reconstruccion del flujo.
- Licencia Apache-2.0 permisiva para uso comercial del codigo y pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos que pueden restringir algunos usos; la model card lo advierte explicitamente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Sin garantias de mantenimiento: 0 descargas y 0 likes en el momento de la ficha; el repositorio puede quedar obsoleto respecto al release original de OpenSTL.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`); versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_hornet_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper TaxiBJ (ST-ResNet, AAAI 2017): no disponible como enlace directo en la informacion proporcionada
- Paper HorNet: no disponible como enlace directo en la informacion proporcionada
