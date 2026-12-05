# dronefreak/OpenSTL-mmnist_cifar_simvp_convnext_one_ep200

## Resumen

OpenSTL SimVP + ConvNeXt es un checkpoint de prediccion video-espaciotemporal entrenado sobre el benchmark Moving MNIST-CIFAR, dentro del framework OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo convolucional puro que, dada una secuencia de 10 fotogramas de 3x64x64 pixeles, predice los 10 fotogramas siguientes. Combina la arquitectura SimVP (un encoder-decoder convolucional sin atencion, pensado para eficiencia) con un backbone ConvNeXt como extractor de caracteristicas espaciales.

El repositorio es un espejo no oficial del checkpoint `mmnist_cifar_simvp_convnext_one_ep200.pth` publicado en el release `mmnist-cifar-weights` del proyecto OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un loader (`openstl_hub.py`) y la configuracion de hiperparametros. Tiene 37,32 millones de parametros y un tamano de repo de 0,3 GB.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigacion en prediccion espacio-temporal y para validar pipelines de inferencia con OpenSTL v0.3.0. No esta pensado para generacion de texto, codigo ni tareas de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (encoder-decoder convolucional) |
| Parametros totales | 37.315.203 (37,32 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x64x64 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs | 14,1 G |
| FPS (inferencia) | 344 |
| Resolucion de entrada/salida | 10 x 3 x 64 x 64 (entrada) / 10 x 3 x 64 x 64 (salida) |

## Arquitectura y entrenamiento

SimVP es una arquitectura convolucional pura para prediccion espacio-temporal que evita mecanismos de atencion y recurrencia. El modelo codifica la secuencia de entrada en un espacio latente mediante capas convolucionales, aplica un traductor (translator) que modela la dinamica temporal y decodifica para producir los fotogramas futuros. En esta variante, el extractor espacial se sustituye por un backbone ConvNeXt, lo que aporta bloques convolucionales modernos con normalizacion LayerNorm y activaciones GELU.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving MNIST-CIFAR, sintetizado por OpenSTL a partir de digitos MNIST y imagenes CIFAR-10: cada muestra contiene un digito en movimiento y una imagen CIFAR-10, lo que anade complejidad visual respecto a Moving MNIST clasico. No se especifica en la informacion disponible el numero de tokens ni el uso de RLHF/DPO (no aplica a este tipo de modelo). El checkpoint se corresponde con la configuracion de 200 epocas del release oficial.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 observados, con resolucion 64x64 y 3 canales.
- Prediccion espacio-temporal sobre secuencias sinteticas (Moving MNIST-CIFAR).
- Inferencia en CPU y GPU con forward pass estandar de PyTorch.
- Carga estricta (`strict load`) verificada con OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video sintetico.

## Casos de uso

- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible para comparar nuevas arquitecturas frente a SimVP + ConvNeXt en Moving MNIST-CIFAR, usando las metricas publicadas (MSE 51,39, SSIM 0,9503).
- Validacion de pipelines OpenSTL: permite comprobar que la instalacion de OpenSTL v0.3.0 y `timm<=0.6.11` funciona correctamente mediante el loader `openstl_hub.py` y un forward pass en CPU.
- Reproducibilidad de experimentos: al ser un espejo bit-exacto del checkpoint oficial, garantiza que los resultados obtenidos coincidan con los del release original.
- Docencia y demostraciones: el GIF incluido y la prediccion 10→10 permiten ilustrar visualmente el funcionamiento de un modelo convolucional de prediccion de video en clases o tutoriales.
- Benchmarking de hardware: con 14,1 GFLOPs y 344 FPS reportados, es util para medir throughput de GPUs y CPUs en cargas convolucionales pequenas.
- Desarrollo de prototipos de forecasting visual: sirve como punto de partida para experimentar con variantes (mas epocas, otros backbones) antes de escalar a datasets reales.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 37,3 M | 14,1 G | 344 | 51,39 | 187,17 | 0,9503 | 24,89 |

No se han publicado resultados comparativos con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (37,3 M de parametros, ~150 MB de pesos, mas activaciones de 10x3x64x64).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4090 o incluso una GTX 1650 pueden ejecutar la inferencia sin problemas.
- Cabe holgadamente en GPU consumer y en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 344 FPS reportados en la configuracion de referencia; la latencia por muestra es del orden de milisegundos en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 37,3 M | 10 x 3 x 64 x 64 | Prediccion video Moving MNIST-CIFAR | Apache-2.0 | Hugging Face (espejo) y release oficial OpenSTL |
| SimVP (variante original) | no disponible en la informacion | 10 x 3 x 64 x 64 | Prediccion video | Apache-2.0 | OpenSTL |
| Otros metodos OpenSTL (PredRNN, PhyDNet, etc.) | no disponible en la informacion | 10 x 3 x 64 x 64 | Prediccion video | Apache-2.0 | OpenSTL |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni responde a prompts.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real sin reentrenamiento.
- Resolucion fija de 64x64 y horizonte fijo de 10 fotogramas; no admite otras formas de entrada sin cambios en la configuracion.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a Westlake University; los creditos corresponden a CAIRI AI Lab.
- Las metricas no fueron re-evaluadas por el autor del espejo; proceden de la documentacion oficial.
- Los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos, que pueden restringir algunos usos pese a la licencia Apache-2.0 del codigo y pesos.
- Riesgo de alucinacion en el sentido de predicciones visualmente plausibles pero incorrectas; no debe usarse en sistemas criticos de decision.
- No se documentan sesgos especificos, pero al derivar de MNIST y CIFAR-10 puede heredar sesgos de composicion de esos datasets.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_convnext_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
