# dronefreak/OpenSTL-mmnist_simvp_s_moga_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_moga_one_ep200 es un checkpoint de investigacion para prediccion espacio-temporal de video, concretamente el modelo SimVP con backbone MogaNet entrenado sobre el benchmark Moving MNIST en la configuracion de 10 fotogramas de entrada y 10 de salida. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso original `mmnist_simvp_s_moga_one_ep200.pth` publicado por el equipo de OpenSTL (CAIRI AI Lab, Westlake University), y anade una copia en safetensors verificada como bit-exacta, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`).

No es un modelo de lenguaje ni un modelo generativo de proposito general: es una red convolucional recurrente de prediccion de fotogramas con 46,78 millones de parametros, entrada de 10 x 1 x 64 x 64 y salida de 10 x 1 x 64 x 64, pensada para tareas de forecasting espacio-temporal sobre secuencias sinteticas de digitos en movimiento. Su relevancia es la de un artefacto de referencia reproducible: permite cargar en PyTorch, con `strict=True`, un checkpoint del benchmark OpenSTL sin depender de los enlaces de release de GitHub, y sirve como linea base para comparar metodos de prediccion de video.

El modelo se entreno durante 200 epocas con un schedule OneCycle y alcanza, segun la documentacion de OpenSTL (no re-medido por el autor del espejo), un MSE de 25,57 y un SSIM de 0,9429 en Moving MNIST. La licencia es Apache-2.0, aunque los terminos del dataset de entrenamiento (Moving MNIST, derivado de MNIST) pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simple Video Prediction) con backbone MogaNet; red convolucional espacio-temporal, no transformer |
| Parametros totales | 46.793.961 (46,78 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada (10 x 1 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje; entrada visual sintetica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_simvp_s_moga_one_ep200.pth`) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro basado en convoluciones: un encoder que comprime cada fotograma, un modulo de traduccion temporal que modela la evolucion entre fotogramas y un decoder que reconstruye la secuencia futura. En esta variante el encoder y el decoder usan bloques MogaNet, una familia de convoluciones modernas con modulacion de contexto y agregacion multiorden que mejora la eficiencia por parametro frente a CNN clasicas. La entrada es un tensor de forma `(batch, 10, 1, 64, 64)` con valores en [0, 1] y la salida es `(batch, 10, 1, 64, 64)`.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan dentro de un fotograma de 64 x 64, con 200 epocas y schedule OneCycle. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. El checkpoint incluye un log de entrenamiento original y el espejo anade un `config.json` reconstruido a partir de ese log; el autor declara haber verificado la carga estricta y un forward en CPU con OpenSTL v0.3.0, pero no haber re-evaluado las metricas.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 64 x 64 en escala de grises.
- Forecasting espacio-temporal sobre secuencias sinteticas de objetos en movimiento (Moving MNIST).
- Inferencia determinista por lotes en PyTorch, con forward pass en CPU y GPU.
- Carga estricta de pesos mediante el loader incluido (`openstl_hub.py`) sobre OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video en escala de grises de 64 x 64.
- No es un modelo de proposito general: su dominio esta acotado al benchmark para el que fue entrenado.

## Casos de uso

- Linea base reproducible en investigacion: cargar el checkpoint con `load_openstl` y comparar metodos de prediccion espacio-temporal contra SimVP + MogaNet bajo las mismas condiciones (10 a 10 fotogramas, MSE/MAE/SSIM/PSNR).
- Validacion de pipelines de evaluacion: usar el modelo como referencia fija para comprobar que un harness de OpenSTL reproduce los numeros publicados (MSE 25,57; SSIM 0,9429) antes de evaluar modelos propios.
- Pruebas de integracion de formato: verificar que un conversor a safetensors o un exportador a TorchScript produce pesos bit-exactos respecto al `.pth` original.
- Docencia y demostraciones: ilustrar prediccion de video con un modelo pequeno (46,78 M de parametros, repo de 0,4 GB) que cabe en cualquier GPU consumer e incluso corre en CPU.
- Benchmarking de hardware: medir FPS y latencia de un modelo convolucional de forecasting (referencia de 255 FPS en la documentacion) en distintas GPUs para calibrar infraestructura.
- Pruebas de robustez de datos sinteticos: estudiar el comportamiento del modelo ante variaciones de Moving MNIST (numero de digitos, velocidad, oclusiones) como paso previo a datasets reales.
- Prototipado de sistemas de prediccion de trayectorias en entornos controlados: usar la arquitectura como plantilla para tareas de forecasting de movimiento antes de escalar a resoluciones o dominios mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 46,8 M | 16,5 G | 255 | 25,57 | 75,19 | 0,9429 | 22,99 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints de OpenSTL ni con metodos alternativos sobre Moving MNIST.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote pequeno, dado el tamano de 46,78 M de parametros (unos 187 MB de pesos) y entradas de 10 x 1 x 64 x 64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo es funcional en RTX 3050, RTX 4060, RTX 4090, A100 y H100 sin cambios.
- Cabe holgadamente en GPU consumer; tambien se ha verificado un forward pass en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` gestiona la descarga desde Hugging Face. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 255 FPS segun la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 46,78 M | 10 x 1 x 64 x 64 | MSE 25,57; SSIM 0,9429 en Moving MNIST | Apache-2.0 | Hugging Face (espejo) y release de OpenSTL |
| Otros metodos de OpenSTL (p. ej. PredRNN, ConvLSTM, PhyDNet) | no disponible en la informacion | 10 x 1 x 64 x 64 en Moving MNIST | no disponible en la informacion | Apache-2.0 (repo OpenSTL) | release de OpenSTL |
| SimVP sin MogaNet (backbone CNN estandar) | no disponible en la informacion | 10 x 1 x 64 x 64 | no disponible en la informacion | Apache-2.0 | release de OpenSTL |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- Dominio muy restringido: solo Moving MNIST sintetico, 64 x 64, escala de grises y un canal; no generaliza a video real ni a otras resoluciones sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones.
- Riesgo de alucinacion en sentido figurado: el modelo produce predicciones plausibles pero no garantiza consistencia fisica de las trayectorias, especialmente en horizontes largos.
- Sesgos: hereda los sesgos de MNIST (digitos manuscritos estadounidenses) y del generador sintetico de Moving MNIST.
- Limitaciones de contexto: ventana fija de 10 fotogramas; no admite secuencias mas largas sin cambios en la arquitectura.
- Licencia: los pesos son Apache-2.0, pero los terminos de Moving MNIST y MNIST pueden restringir usos comerciales o de redistribucion; conviene revisarlos antes de produccion.
- Es un espejo no oficial: el autor declara no estar afiliado a OpenSTL; para citas academicas debe referenciarse el paper original y el paper de MogaNet.
- Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion de OpenSTL.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_moga_one_ep200
- Repo de benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de comparacion: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_moga_one_ep200/resolve/main/assets/mmnist_SimVP_MogaNet.gif
