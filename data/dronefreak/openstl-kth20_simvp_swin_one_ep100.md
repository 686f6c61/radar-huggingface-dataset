# dronefreak/OpenSTL-kth20_simvp_swin_one_ep100

## Resumen

OpenSTL-kth20_simvp_swin_one_ep100 es un checkpoint de prediccion espacio-temporal de video basado en la combinacion SimVP + Swin, publicado como espejo no oficial de los pesos oficiales del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) del CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision que, a partir de 10 fotogramas observados de una secuencia de video (1 canal, 128x128 pixeles), predice los 20 fotogramas siguientes.

El modelo resuelve la tarea de video prediction / spatiotemporal forecasting sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de acciones humanas como caminar, correr, saludar o boxear. Con 15,53 millones de parametros y un coste de 75,9 GFLOPs por muestra, es un modelo ligero pensado para investigacion y benchmarking, no para despliegue comercial de producto.

Su relevancia es doble: por un lado sirve como referencia reproducible del rendimiento de la arquitectura SimVP con backbone Swin en la configuracion 10 a 20 fotogramas; por otro, su publicacion como safetensors con cargador propio facilita la integracion en pipelines de PyTorch sin depender del formato .pth original. El checkpoint fue entrenado 100 epocas con schedule OneCycle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone Swin (transformer jerarquico con ventanas desplazadas) para prediccion espacio-temporal |
| Parametros totales | 15.530.097 (15,53 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); el dataset KTH Actions tiene terminos propios de uso no comercial |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un marco de prediccion espacio-temporal que separa el modelado espacial del temporal: un encoder traduce cada fotograma a una representacion latente, un translator modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante, el translator se sustituye por un backbone Swin, un transformer jerarquico que aplica self-attention por ventanas desplazadas, lo que aporta capacidad de modelado de dependencias espaciales a multiple escala dentro de cada paso temporal.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions, en la configuracion de 10 fotogramas de entrada y 20 de salida, con resolucion de 128x128 y un unico canal. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables a un modelo de vision de este tipo). El checkpoint es un espejo bit a bit del .pth oficial de la release kth20-weights de OpenSTL, con el prefijo DDP `module.` eliminado y verificacion de carga estricta y forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video: dado un tensor de 10 fotogramas de entrada de forma (1, 10, 1, 128, 128), genera 20 fotogramas futuros de forma (1, 20, 1, 128, 128).
- Prediccion espacio-temporal sobre secuencias de acciones humanas en escala de grises.
- Reconstruccion de movimiento a partir de contexto temporal corto (10 fotogramas).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video en escala de grises.
- Integracion con el ecosistema OpenSTL mediante el cargador `openstl_hub.py` incluido en el repositorio.

## Casos de uso

- Benchmarking de arquitecturas de prediccion de video: sirve como linea base reproducible para comparar variantes de SimVP, Swin u otros backbones sobre KTH Actions con la metrica estandar del benchmark (MSE, MAE, SSIM, PSNR, LPIPS).
- Investigacion en modelos espacio-temporales: permite estudiar como un backbone transformer jerarquico (Swin) se comporta como translator temporal frente a alternativas convolucionales, con un coste de 75,9 GFLOPs por muestra que cabe en una sola GPU.
- Prototipado de sistemas de vigilancia o analisis de movimiento humano: el modelo puede predecir la evolucion de una secuencia de accion humana en escala de grises, util como modulo de experimentacion en pipelines de analisis de video.
- Educacion y docencia: ejemplo didactico de pipeline completo de prediccion de video con PyTorch, safetensors y carga estricta de pesos, adecuado para cursos de vision por computador.
- Validacion de infraestructura de despliegue: por su tamano reducido (0,1 GB de repositorio) es util para probar pipelines de inferencia, carga de safetensors y forwards en CPU antes de escalar a modelos mayores.
- Reproducibilidad de resultados publicados: al ser un espejo bit a bit del checkpoint oficial, permite reproducir las metricas reportadas en la documentacion de OpenSTL sin depender de la release de GitHub.
- Generacion de visualizaciones comparativas ground truth vs prediccion: el repositorio incluye un GIF de ejemplo que ilustra el comportamiento del modelo, util para comunicacion cientifica.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,3 M | 75,9 G | 65 | 45,72 | 405,7 | 0,9039 | 27,01 | 0,25178 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo en precision original (15,53 M de parametros); el tensor de entrada y las activaciones intermedias son el factor dominante, pero siguen siendo modestos para 10 fotogramas de 128x128.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha verificado un forward en CPU con OpenSTL v0.3.0.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` incluido; requiere OpenSTL v0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 65 FPS reportados en la documentacion de OpenSTL para la configuracion de 100 epocas; no se especifica el hardware de medida.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints de OpenSTL (por ejemplo, variantes con translator CNN, PredRNN, ConvLSTM o Earthformer) que permitan una comparativa numerica fiable. La comparativa cualitativa posible es la siguiente:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| OpenSTL-kth20_simvp_swin_one_ep100 | 15,53 M | 10 fotogramas de entrada, 20 de salida | Prediccion de video KTH | Apache-2.0 |
| Otras variantes de OpenSTL | no disponible | no disponible | Prediccion de video | Apache-2.0 |
| Alternativas fuera de OpenSTL | no disponible | no disponible | Prediccion de video | no disponible |

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no soporta tool calling ni agentes; no debe presentarse como un modelo de lenguaje.
- Entrenado exclusivamente sobre KTH Actions: generaliza mal fuera de ese dominio (acciones humanas en escala de grises, 128x128, 1 canal).
- El dataset KTH Actions tiene terminos de uso no comercial segun sus autores; conviene revisarlos antes de cualquier uso comercial de los pesos, aunque la licencia del codigo y los pesos sea Apache-2.0.
- Riesgo de alucinacion en sentido figurado: el modelo puede generar fotogramas plausibles pero incorrectos, especialmente en secuencias largas o con movimiento rapido; las metricas reportadas (MSE 45,72, LPIPS 0,25178) reflejan error no despreciable.
- No se han re-evaluado las metricas: los valores proceden de la documentacion de OpenSTL, no de una medicion independiente del espejo.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse via discussion en el repositorio.
- Requiere versiones concretas del entorno (OpenSTL v0.3.0, `timm<=0.6.11`); otras versiones pueden romper la carga estricta de pesos.
- Sin informacion sobre sesgos: no se documentan analisis de sesgo demografico, de genero ni de otro tipo sobre el dataset ni el modelo.
- Sin soporte documentado de cuantizacion: no hay versiones GGUF, AWQ, GPTQ ni similar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_swin_one_ep100
- Repositorio del benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
