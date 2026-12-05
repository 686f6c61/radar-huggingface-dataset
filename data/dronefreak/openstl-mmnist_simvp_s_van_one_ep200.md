# dronefreak/OpenSTL-mmnist_simvp_s_van_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_van_one_ep200 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST, dentro del marco OpenSTL (CAIRI AI Lab, Westlake University). El modelo combina la arquitectura SimVP (SimVP: Simplified Video Prediction) con bloques VAN (Visual Attention Network) como extractor de caracteristicas, y toma 10 fotogramas de entrada de 64x64 en escala de grises para predecir los 10 fotogramas siguientes.

No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision por computador especializado en forecasting de secuencias de video sinteticas. Su relevancia es la de un artefacto de referencia reproducible para investigacion en prediccion espacio-temporal, con pesos en safetensors verificados bit a bit frente al release oficial y cargables mediante un script incluido (`openstl_hub.py`).

El checkpoint tiene 44,52 millones de parametros, se entreno durante 200 epocas con schedule OneCycle y se distribuye bajo licencia Apache-2.0. Es un mirror no oficial del fichero `mmnist_simvp_s_van_one_ep200.pth` publicado en el release `mmnist-weights` del repositorio OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con extractor VAN (Visual Attention Network), red convolucional/atencional espacio-temporal |
| Parametros totales | 44.537.729 (44,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal) y PyTorch `.pth` original |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 (T x C x H x W) |
| FLOPs | 16,0 G |
| FPS | 288 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes complejos y de mecanismos de atencion costosos: se compone de un encoder, un traductor (translator) y un decoder, todos convolucionales, con el objetivo de modelar la dinamica temporal de forma eficiente. En esta variante, el extractor de caracteristicas se sustituye por VAN (Visual Attention Network), que introduce atencion espacial de tipo large-kernel convolution para capturar dependencias de mayor alcance sin el coste cuadratico de la self-attention clasica.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan dentro de un fotograma de 64x64. La tarea es predecir 10 fotogramas futuros a partir de 10 observados. Se entrenaron 200 epocas con schedule OneCycle. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision sin componente de lenguaje. El checkpoint es un mirror no oficial con copia safetensors verificada bit a bit y carga estricta comprobada con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros de 64x64 en escala de grises a partir de 10 fotogramas observados.
- Forecasting espacio-temporal: modela el movimiento y la trayectoria de objetos en secuencias sinteticas.
- Inferencia determinista: produce una unica prediccion por entrada (no es un modelo generativo estocastico ni difusivo).
- Carga reproducible: incluye `config.json` con hiperparametros y `openstl_hub.py` para reconstruir el modelo y hacer carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del procesamiento de video.

## Casos de uso

- Reproduccion de resultados academicos: sirve como baseline de referencia para comparar metodos de prediccion espacio-temporal en Moving MNIST con las mismas metricas (MSE, MAE, SSIM, PSNR) reportadas por OpenSTL.
- Desarrollo de pipelines de forecasting de video: integrable en prototipos que necesiten predecir los siguientes N fotogramas de una secuencia, usando la ventana fija de 10 a 10.
- Docencia y formacion: ejemplo compacto (44,5 M de parametros) para explicar arquitecturas encoder-translator-decoder y el papel de extractores tipo VAN.
- Validacion de infraestructura de despliegue: por su tamano reducido y sus 288 FPS, es util para probar entornos de inferencia PyTorch antes de escalar a modelos mayores.
- Benchmarking de hardware: sus 16,0 G FLOPs y 288 FPS permiten medir throughput y latencia de GPUs o entornos de ejecucion con una carga controlada y reproducible.
- Investigacion en sustitucion de extractores: al combinar SimVP con VAN, permite estudiar el impacto de distintos backbones en la calidad de prediccion manteniendo el resto del pipeline constante.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos en este mirror):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 44,5 M | 16,0 G | 288 | 26,10 | 76,11 | 0,9417 | 22,89 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de tamano 1, dado el reducido numero de parametros (44,5 M) y la resolucion de 64x64.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; tarjetas de gama alta como A100 o H100 no aportan ventaja practica por el bajo coste computacional del modelo.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3060, GTX 1660 o incluso modelos integrados con soporte PyTorch.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; requiere clonar OpenSTL v0.3.0 y `timm<=0.6.11`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 288 FPS segun la documentacion de OpenSTL, equivalente a aproximadamente 3,5 ms por inferencia en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + VAN (este) | 44,5 M | 10 → 10 fotogramas 64x64 | Prediccion de video | Apache-2.0 | Hugging Face (mirror no oficial) |
| OpenSTL SimVP (variantes sin VAN) | no disponible | 10 → 10 fotogramas 64x64 | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |
| Otros metodos del benchmark OpenSTL (ConvLSTM, PredRNN, etc.) | no disponible | 10 → 10 fotogramas 64x64 | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas detalladas de rendimiento frente a estas alternativas.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST: no generaliza a video real, color, alta resolucion ni dominios distintos sin reentrenamiento.
- Resolucion y formato fijos: solo acepta 10 fotogramas de 64x64 en escala de grises y devuelve exactamente 10 fotogramas.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones ni conversacion.
- Riesgo de deriva en predicciones largas: al ser un modelo de horizonte fijo, no esta disenado para forecasting de secuencias mas alla de los 10 fotogramas de salida.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado en este repositorio.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Sin datos de sesgo documentados; al operar sobre digitos sinteticos, los sesgos relevantes serian los del dataset MNIST original, no evaluados aqui.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`, lo que puede complicar la integracion en entornos con dependencias mas recientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_van_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
