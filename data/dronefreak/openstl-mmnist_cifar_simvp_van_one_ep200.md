# dronefreak/OpenSTL-mmnist_cifar_simvp_van_one_ep200

## Resumen

OpenSTL-mmnist_cifar_simvp_van_one_ep200 es un checkpoint de prediccion espacio-temporal (video prediction) que combina la arquitectura SimVP con el bloque de atencion visual VAN (Visual Attention Network) como backbone. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo resuelve la tarea de forecasting de fotogramas: recibe 10 frames de entrada de 64x64 píxeles en color y predice los 10 siguientes.

Se trata de un modelo pequeno y especializado (44,52 M de parametros, 16,0 GFLOPs, 288 FPS) entrenado exclusivamente sobre el dataset sintetico Moving MNIST-CIFAR, generado a partir de digitos MNIST y fotografias CIFAR-10. No es un modelo de lenguaje ni un modelo multimodal de proposito general: es una pieza de referencia para investigacion en aprendizaje predictivo espacio-temporal.

Este repositorio concreto es un espejo no oficial del checkpoint original `mmnist_cifar_simvp_van_one_ep200.pth` publicado en los releases de GitHub de OpenSTL, con una copia bit-identica en safetensors y un script de carga (`openstl_hub.py`) que reconstruye la configuracion a partir del log de entrenamiento. Su relevancia es practica para quien quiera reproducir resultados de OpenSTL sin depender del formato `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone VAN (Visual Attention Network), red convolucional/atencional espacio-temporal |
| Parametros totales | 44.539.011 (44,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 frames x 3 canales x 64 x 64 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y pth en fp32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs | 16,0 GFLOPs |
| Throughput | 288 FPS (segun docs de OpenSTL) |
| Salida | 10 frames x 3 canales x 64 x 64 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro basado en redes convolucionales: un encoder que comprime la secuencia de entrada, un translator que modela la dinamica temporal en el espacio latente y un decoder que reconstruye los frames futuros. En esta variante el backbone del encoder/decoder es VAN, que introduce mecanismos de atencion visual de gran kernel como alternativa a la autoatencion clasica, manteniendo un coste computacional bajo. La entrada y la salida son tensores de forma (10, 3, 64, 64).

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico en el que OpenSTL compone digitos en movimiento (MNIST) sobre fondos de imagenes CIFAR-10. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, ni si hubo tecnicas de RLHF o DPO (no aplicables en este dominio). El checkpoint es una copia bit-exacta del release oficial `mmnist-cifar-weights`; el autor del espejo verifico carga estricta y forward pass en CPU con OpenSTL v0.3.0, pero no re-evaluo las metricas.

## Capacidades

- Prediccion de video a corto plazo: dados 10 frames, genera los 10 siguientes con coherencia espacio-temporal.
- Forecasting espacio-temporal sobre secuencias sinteticas de 64x64 con objetos en movimiento.
- Modelado de trayectorias y dinamicas simples de objetos (digitos desplazandose sobre fondos).
- Inferencia en CPU y GPU sin dependencias de gran escala (solo PyTorch y OpenSTL).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera de la prediccion de frames.

## Casos de uso

- Reproduccion de benchmarks de investigacion: sirve como baseline SimVP+VAN para comparar nuevos metodos de prediccion espacio-temporal sobre Moving MNIST-CIFAR con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Prototipado de pipelines de video prediction: al cargarse con `openstl_hub.py` en pocas lineas, permite integrar un predictor funcional en cuadernos de experimentacion sin entrenar desde cero.
- Docencia y formacion: ejemplo compacto (44,5 M de parametros, 0,4 GB) para explicar arquitecturas encoder-translator-decoder y el efecto de distintos backbones (VAN frente a ConvNeXt, Swin, etc.).
- Validacion de infraestructura de inferencia: con 288 FPS y 16 GFLOPs sirve para probar pipelines de carga de safetensors, forward en CPU/GPU y serializacion de tensores.
- Pruebas de cuantizacion y optimizacion: modelo pequeno y de licencia permisiva para experimentar con poda, cuantizacion o exportacion a otros runtimes sin coste elevado.
- Generacion de datos sinteticos de video para aumentar datasets de entrenamiento de otros modelos de vision, usando las predicciones como secuencias plausibles.
- Comparacion de backbones en OpenSTL: permite aislar el efecto de VAN manteniendo el resto de hiperparametros del benchmark.

## Benchmarks y rendimiento

Resultados publicados en los docs de OpenSTL para el setting de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 44,5M | 16,0G | 288 | 59,59 | 221,32 | 0,9398 | 25,20 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otras variantes de OpenSTL (por ejemplo SimVP con otros backbones) en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo en fp32 ocupa aproximadamente 0,18 GB de pesos, por lo que con batch pequeno cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para maximizar throughput, A100, H100 o RTX 4090. Para uso docente o de prototipado, RTX 3060, RTX 4060 o incluso T4.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales e incluso en CPU (el autor verifico forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, script `openstl_hub.py` incluido, carga via `safetensors` o `torch.load` del `.pth`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 288 FPS segun los docs de OpenSTL; la latencia por muestra sera del orden de milisegundos en GPU moderna y mayor en CPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros checkpoints de OpenSTL (por ejemplo SimVP con backbone ConvNeXt, Swin o ViT, o metodos como PredRNN, PhyDNet o MIM) medidos sobre el mismo dataset y con las mismas condiciones. Se indica por tanto:

| Modelo | Parametros | Contexto/entrada | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + VAN (este) | 44,5M | 10 frames 64x64 | 59,59 | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otras variantes OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Otros metodos de video prediction | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo con Moving MNIST-CIFAR sintetico; no generaliza a video real ni a resoluciones distintas de 64x64.
- Entrada y salida fijas: 10 frames de entrada y 10 de salida; no admite ventanas variables sin reentrenar o modificar la configuracion.
- No es un modelo de lenguaje: no genera texto, no responde a prompts y no soporta tool calling.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles: al ser un modelo generativo de frames, puede producir trayectorias incoherentes fuera de la distribucion de entrenamiento.
- Metricas no re-evaluadas: el autor del espejo no volvio a medir MSE/MAE/SSIM/PSNR; los valores proceden de los docs de OpenSTL.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse via discussion del repo.
- Licencia Apache-2.0 permisiva para uso comercial del codigo y pesos, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos, que pueden restringir algunos usos.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin sesgos linguisticos documentados (no aplica), pero posible sesgo hacia la composicion estadistica de Moving MNIST-CIFAR (digitos y clases CIFAR-10 concretas).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_van_one_ep200
- Repo benchmark MovingMNIST-CIFAR: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
