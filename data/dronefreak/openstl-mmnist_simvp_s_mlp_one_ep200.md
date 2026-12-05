# dronefreak/OpenSTL-mmnist_simvp_s_mlp_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_mlp_one_ep200 es un checkpoint de prediccion espaciotemporal entrenado sobre el conjunto de datos sintetico Moving MNIST, publicado como espejo no oficial de los pesos oficiales del benchmark OpenSTL. El modelo implementa SimVP con un mezclador MLP-Mixer como bloque interno, una arquitectura puramente convolucional y de mezcla de canales disenada para predecir los 10 fotogramas siguientes a partir de 10 fotogramas de entrada de 64x64 pixeles en escala de grises.

Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y el repositorio de Hugging Face es un espejo mantenido por el usuario dronefreak con una copia bit a bit identica en safetensors del checkpoint original `mmnist_simvp_s_mlp_one_ep200.pth`. No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling. Es un modelo de vision por computador para forecasting de video, con 38,19 millones de parametros y una ventana fija de 10 fotogramas de entrada y 10 de salida.

Su relevancia es la de un artefacto de referencia reproducible: permite cargar en PyTorch un baseline de SimVP sobre Moving MNIST sin depender del release de GitHub, con metricas publicadas (MSE 29,52, SSIM 0,9338, PSNR 22,22) y un script de carga que reconstruye la configuracion desde el log de entrenamiento. Es util para investigacion en prediccion de video, no para aplicaciones de produccion generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con bloque MLP-Mixer (encoder-decoder convolucional + mezcladores MLP) |
| Parametros totales | 38.192.449 (38,19 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida, 1 canal, 64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch), ademas de config.json y openstl_hub.py |
| FLOPs | 14,7 G |
| FPS | 334 |
| Entrada / salida | 10 x 1 x 64 x 64 / 10 x 1 x 64 x 64 |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espaciotemporal que prescinde por completo de atencion y de recurrencia. La variante publicada aqui sustituye el bloque de traduccion temporal por un MLP-Mixer: un encoder convolucional comprime cada fotograma, un conjunto de mezcladores MLP alterna mezclas espaciales (entre tokens de una misma posicion) y mezclas de canal (entre caracteristicas de un mismo token), y un decoder convolucional reconstruye los 10 fotogramas futuros. El resultado son 38,19 M de parametros y 14,7 GFLOPs por inferencia, con un throughput de 334 FPS segun la documentacion de OpenSTL.

El entrenamiento se realizo durante 200 epocas con el planificador OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST (Srivastava et al., ICML 2015) en el que dos digitos se desplazan por un lienzo de 64x64 con rebotes en los bordes. No hay datos publicados sobre numero de tokens, composicion del dataset mas alla de Moving MNIST, ni sobre fases de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion tecnica es la propia SimVP: demostrar que una arquitectura convolucional con mezcladores MLP, sin atencion, compite con transformers de video en coste y precision en benchmarks de forecasting.

## Capacidades

- Prediccion de video a corto plazo: dado un tensor de 10 fotogramas de 1x64x64, genera los 10 fotogramas siguientes de forma determinista.
- Forecasting espaciotemporal sobre secuencias sinteticas de digitos en movimiento (Moving MNIST).
- Reconstruccion de trayectorias y posiciones futuras de objetos en escenas simples de 64x64 en escala de grises.
- Inferencia en CPU y GPU con forward pass estandar de PyTorch, sin dependencias de kernels especializados.
- Carga estricta (strict load) verificada contra el checkpoint original con OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, vision general, audio ni capacidades multilingues.

## Casos de uso

- Reproduccion de baselines academicos: cargar el checkpoint con `openstl_hub.load_openstl` y comparar nuevas arquitecturas de prediccion de video contra las metricas publicadas (MSE 29,52, SSIM 0,9338) sin reentrenar el baseline.
- Docencia en vision por computador: ilustrar el funcionamiento de SimVP y MLP-Mixer con un modelo pequeno (38 M de parametros) que se ejecuta en CPU en segundos y produce visualizaciones ground truth vs prediccion.
- Pruebas de integracion de pipelines de forecasting: validar el preprocesado de video (normalizacion a [0,1], forma T x C x H x W) y el postprocesado antes de escalar a datasets reales.
- Benchmarking de hardware: con 14,7 GFLOPs y 334 FPS reportados, sirve para medir throughput de GPU y CPU en cargas de video prediction con una referencia fija.
- Desarrollo de metodos de forecasting: usar el checkpoint como inicializacion o como teacher en destilacion para experimentos con arquitecturas mas grandes sobre Moving MNIST.
- Verificacion de tooling de safetensors: el repo documenta una conversion bit a bit exacta desde .pth, util como caso de prueba de pipelines de conversion y validacion de hashes.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 38,2 M | 14,7 G | 334 | 29,52 | 83,36 | 0,9338 | 22,22 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos de OpenSTL (PredRNN, ConvLSTM, PhyDNet, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision FP32 para inferencia por lotes pequenos, dado el tamano de 38,19 M de parametros (unos 153 MB de pesos) y tensores de entrada de 10x1x64x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona sin problemas en GTX 1650, RTX 3060, RTX 4090, A100 y H100. No requiere tensor cores ni precision mixta.
- Cabe holgadamente en cualquier GPU de consumo e incluso en CPU: la model card verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; tambien se puede cargar el .pth con la libreria OpenSTL (rama OpenSTLv0.3.0) y `timm<=0.6.11`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 334 FPS reportados en la documentacion de OpenSTL (hardware no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Metricas Moving MNIST | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 38,19 M | 10 -> 10 fotogramas, 64x64 | MSE 29,52, SSIM 0,9338, PSNR 22,22 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes SimVP de OpenSTL (p. ej. SimVP con bloques Inception o ViT) | no disponible | 10 -> 10 fotogramas, 64x64 | no disponible en la informacion proporcionada | Apache-2.0 | release OpenSTL |
| PredRNN / ConvLSTM (baselines clasicos de Moving MNIST) | no disponible | 10 -> 10 fotogramas, 64x64 | no disponible en la informacion proporcionada | varía por implementacion | repos academicos |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas; las cifras de otros metodos deberian consultarse directamente en el paper de OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con Moving MNIST sintetico (digitos en movimiento sobre fondo negro); no generaliza a video real, escenas naturales ni resoluciones distintas de 64x64.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas y no admite instrucciones; cualquier uso conversacional es inviable.
- Ventana fija: la forma de entrada y salida esta fijada en 10 fotogramas de 1x64x64; no admite longitudes variables sin cambios en la arquitectura.
- Riesgo de degradacion en predicciones a largo plazo: como todo modelo autorregresivo de video, los errores se acumulan mas alla del horizonte de 10 fotogramas.
- Metricas no re-medidas: el autor del espejo declara explicitamente que no re-evaluo los resultados; las cifras proceden de la documentacion de OpenSTL.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos, que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; la version canonica es el release `mmnist-weights` del repositorio de GitHub.
- Sin datos publicados sobre sesgos, calibracion o robustez mas alla del benchmark sintetico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_mlp_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
