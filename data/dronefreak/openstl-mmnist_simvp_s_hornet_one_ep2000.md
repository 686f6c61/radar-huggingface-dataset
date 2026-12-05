# dronefreak/OpenSTL-mmnist_simvp_s_hornet_one_ep2000

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP + HorNet entrenado sobre el conjunto de datos Moving MNIST para la tarea de prediccion espacio-temporal de video (10 fotogramas de entrada, 10 fotogramas de salida, resolucion 64x64 en escala de grises). No es un modelo de lenguaje: es un modelo de vision por computador especializado en forecasting de video, desarrollado originalmente por el CAIRI AI Lab de la Westlake University dentro del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). El checkpoint alojado aqui es un espejo no oficial, con pesos en safetensors identicos bit a bit al `.pth` original publicado en el release `mmnist-weights` del repositorio OpenSTL.

El modelo combina la arquitectura SimVP (un predictor espacio-temporal basado en un encoder-decoder convolucional con modulo de traduccion temporal) con bloques HorNet (convoluciones recursivas de alto orden con funciones de filtrado gaussianas) como extractor de caracteristicas espaciales. Cuenta con 45,74 millones de parametros y esta entrenado durante 2000 epocas con un schedule OneCycle. Su relevancia es fundamentalmente academica y de referencia: sirve como baseline reproducible para investigacion en prediccion de video y como ejemplo de integracion de checkpoints OpenSTL en el ecosistema Hugging Face.

El modelo no procesa texto, no soporta tool calling ni generacion de lenguaje, y su dominio de aplicacion esta estrictamente limitado a la prediccion de secuencias de video sinteticas de digitos en movimiento. Es, por tanto, una pieza de infraestructura para benchmarking, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + HorNet (encoder-decoder convolucional espacio-temporal con convoluciones recursivas de alto orden) |
| Parametros totales | 45.738.305 (45,74 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada fija de 10 fotogramas, salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion de entrada/salida | 64 x 64, 1 canal (escala de grises) |
| FLOPs | 16,3 G |
| FPS | 287 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video que prescinde de atencion y de convoluciones recurrentes: utiliza un encoder convolucional para comprimir cada fotograma, un modulo de traduccion temporal (habitualmente un MLP o convolucion 1x1 aplicada sobre la dimension temporal) para modelar la dinamica entre fotogramas, y un decoder convolucional que reconstruye la secuencia futura. La variante aqui publicada sustituye el extractor espacial por bloques HorNet, que implementan convoluciones recursivas de alto orden mediante funciones de filtrado gaussianas, mejorando la captura de dependencias espaciales de largo alcance sin incrementar excesivamente el coste computacional.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un marco de 64x64 píxeles. Se emplearon 2000 epocas con un schedule de learning rate OneCycle. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, la composicion del dataset mas alla de su origen sintetico, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es la sustitucion del backbone espacial por HorNet dentro del pipeline SimVP, evaluada de forma sistematica en el benchmark OpenSTL.

## Capacidades

- Prediccion de video: genera 10 fotogramas futuros a partir de 10 fotogramas observados, en resolucion 64x64 y un unico canal.
- Forecasting espacio-temporal: modela el movimiento y la trayectoria de objetos (digitos) dentro de una secuencia.
- Inferencia rapida: 287 FPS segun la documentacion de OpenSTL, adecuada para experimentacion iterativa.
- Carga estricta verificada: el loader `openstl_hub.py` reconstruye la configuracion desde el log de entrenamiento y realiza una carga estricta del checkpoint.
- No soporta tool calling, function calling ni agentes.
- No soporta generacion de texto, razonamiento, codigo ni matematicas.
- No tiene capacidades multilingues ni de vision general (solo el dominio Moving MNIST).
- No dispone de thinking mode, audio ni modalidades adicionales.

## Casos de uso

- Benchmark de referencia en investigacion: util como baseline reproducible para comparar nuevas arquitecturas de prediccion de video espacio-temporal sobre Moving MNIST, gracias a sus metricas publicadas (MSE 17,40; MAE 55,70; SSIM 0,9624; PSNR 25,14).
- Validacion de pipelines de entrenamiento: sirve para verificar que un entorno OpenSTL v0.3.0 esta correctamente instalado, ya que el checkpoint carga de forma estricta y produce una salida determinista en CPU.
- Docencia y formacion: ejemplo didactico de modelo encoder-decoder espacio-temporal sin atencion, util para explicar arquitecturas SimVP y HorNet en cursos de vision por computador.
- Pruebas de infraestructura de serving: al ser un modelo pequeno (45,7 M de parametros, 0,4 GB), permite validar despliegues de inferencia en PyTorch o TorchScript antes de escalar a modelos mayores.
- Investigacion en prediccion de trayectorias: el modelo aprende dinamicas de movimiento de objetos, lo que permite estudiar tecnicas de forecasting fisico en un entorno controlado y sintetico.
- Reproducibilidad de resultados: permite replicar las cifras del benchmark OpenSTL sin depender del release original de GitHub, facilitando la verificacion independiente.
- Integracion en estudios comparativos de backbones: al estar empaquetado en safetensors y con loader propio, se puede incorporar en scripts automatizados de evaluacion que comparen SimVP con otros metodos de OpenSTL.

## Benchmarks y rendimiento

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 2000 epocas | 45,7 M | 16,3 G | 287 | 17,40 | 55,70 | 0,9624 | 25,14 |

Datos tomados de la documentacion de OpenSTL, no re-medidos por el autor del espejo. No se dispone de comparaciones adicionales con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (45,7 M de parametros, ~183 MB de pesos, mas activaciones de la secuencia de 10 fotogramas a 64x64).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para inferencia puntual.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1 GB de VRAM.
- Opciones de despliegue: PyTorch nativo (recomendado, via `openstl_hub.py`), TorchScript, ONNX (previa exportacion manual). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 287 FPS segun la documentacion de OpenSTL; la latencia por lote depende del hardware concreto y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + HorNet (este) | 45,7 M | 10 → 10 fotogramas, 64x64 | Prediccion de video | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| SimVP (variante base) | no disponible | 10 → 10 fotogramas, 64x64 | Prediccion de video | Apache-2.0 | GitHub OpenSTL |
| Otros metodos OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible | 10 → 10 fotogramas, 64x64 | Prediccion de video | Apache-2.0 | GitHub OpenSTL |

No se dispone de datos comparativos detallados de rendimiento entre estas variantes en la informacion proporcionada. El benchmark OpenSTL original contiene las comparaciones completas.

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo funciona con secuencias de digitos MNIST en movimiento a 64x64 en escala de grises; no generaliza a video real ni a otras resoluciones.
- No es un modelo de lenguaje: no procesa texto, no responde a prompts y no soporta ninguna tarea de NLP.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero el modelo puede generar predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.
- Sesgos: hereda los sesgos del dataset MNIST y de la generacion sintetica de Moving MNIST (digitos, tipografia y dinamicas concretas).
- Limitaciones de contexto: la ventana es fija (10 fotogramas de entrada); no admite secuencias mas largas sin reentrenamiento o adaptacion.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos que pueden restringir ciertos usos; el autor lo advierte explicitamente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas y proceden de la documentacion original.
- Requiere versiones concretas: OpenSTL v0.3.0 y `timm<=0.6.11` para la carga estricta; otras versiones pueden fallar.
- No apto para produccion comercial en tareas reales de vision: su utilidad es academica y de benchmarking.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_hornet_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia en el repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
