# dronefreak/OpenSTL-kitticaltech_dmvfn_one_ep100

## Resumen

OpenSTL-kitticaltech_dmvfn_one_ep100 es un checkpoint de prediccion de video espacio-temporal entrenado con el metodo DMVFN dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una red neuronal convolucional recurrente de 3,56 millones de parametros que, dados 10 fotogramas consecutivos de 3x128x160 pixeles, predice el siguiente fotograma. El checkpoint que nos ocupa es un espejo no oficial (mirror) del peso original `kitticaltech_dmvfn_one_ep100.pth` publicado en el release `kitti-weights` de OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo se ha entrenado sobre KITTI raw y se evalua sobre Caltech Pedestrian, un escenario de conduccion con peatones que exige modelar movimiento no rigido y cambios de iluminacion. Con 1,2 GFLOPs y 557 FPS reportados, esta pensado para experimentacion rapida en prediccion de video, no para despliegue comercial de vision por computador.

Es relevante ahora como pieza reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track): permite cargar el modelo con una funcion de conveniencia (`openstl_hub.py`) y verificar la equivalencia con el peso original, algo util para investigadores que comparan metodos de video prediction sin depender de los ficheros `.pth` sueltos del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMVFN (red convolucional recurrente para prediccion de video), reimplementada en OpenSTL |
| Parametros totales | 3.559.930 (3,56 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas x 3 x 128 x 160 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no aplica (modelo de vision, no de texto) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

DMVFN es un modelo de prediccion de video que combina modulos convolucionales con un esquema recurrente para propagar el estado entre fotogramas; OpenSTL lo reimplementa dentro de su framework unificado de benchmarking espacio-temporal. La entrada es un tensor de forma `(batch, 10, 3, 128, 160)` y la salida es el siguiente fotograma `(batch, 1, 3, 128, 160)`. El checkpoint se entreno durante 100 epocas con un schedule OneCycle, segun los hiperparametros registrados en el `config.json` reconstruido a partir del log original.

El entrenamiento usa KITTI raw (Geiger et al., IJRR 2013) y la evaluacion se hace sobre Caltech Pedestrian (Dollar et al., CVPR 2009). No se documenta en la informacion disponible el numero exacto de tokens o muestras, ni si hubo etapas de ajuste fino adicionales; la model card indica que el wrapper de entrenamiento de DMVFN descarga VGG19 para la funcion de perdida, pero el checkpoint distribuido solo contiene la red, no el wrapper. Las metricas publicadas provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del mirror.

## Capacidades

- Prediccion del siguiente fotograma en secuencias de video de 10 a 1, con resolucion fija de 128x160 y 3 canales RGB.
- Modelado de movimiento espacio-temporal en escenas de conduccion y peatones.
- Inferencia rapida: 557 FPS y 1,2 GFLOPs por muestra segun la documentacion de OpenSTL.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues, vision general, audio ni modo thinking.
- No se documentan capacidades adicionales mas alla de la prediccion de video.

## Casos de uso

- Reproduccion de experimentos del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.py` y comparar MSE, MAE, SSIM, PSNR y LPIPS frente a otros metodos del benchmark sin depender de ficheros `.pth` sueltos.
- Validacion de pipelines de video prediction: usar el forward pass documentado como test de integracion en CI para comprobar que la version de OpenSTL y las dependencias (timm <= 0.6.11) siguen siendo compatibles.
- Investigacion en prediccion de escenas de trafico: entrenar variantes o hacer fine-tuning sobre KITTI y evaluar transferencia a Caltech Pedestrian, un escenario con peatones y cambios de iluminacion.
- Prototipado de sistemas de anticipacion de movimiento en conduccion autonoma a baja resolucion (128x160), como modulo de experimentacion antes de escalar a modelos mayores.
- Docencia y cursos de vision por computador: el tamano reducido (3,56 M de parametros) y la inferencia en CPU permiten ejecutar ejemplos en portatiles sin GPU.
- Benchmarking de hardware: con 557 FPS y 1,2 GFLOPs sirve como carga ligera para medir throughput de GPUs o CPUs en tareas de video.
- Generacion de visualizaciones comparativas (ground truth vs prediccion) para articulos o demos, usando el GIF incluido en el repositorio.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el setting de 100 epocas (no re-medidos por el autor del mirror):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 3,6 M | 1,2 G | 557 | 183,9 | 1531,1 | 0,9314 | 26,95 | 0,04942 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos del benchmark (PredRNN, SimVP, ConvLSTM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 3,56 M de parametros y entradas de 10x3x128x160, el modelo cabe holgadamente en cualquier GPU consumer (menos de 1 GB en la practica, aunque no se documenta una cifra oficial).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el forward pass tambien se ha verificado en CPU.
- Cabe en GPU consumer: si, sin restricciones practicas por memoria.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 557 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.
- Dependencias: `timm<=0.6.11`, `huggingface_hub`, `safetensors` y el repositorio OpenSTL en la rama `OpenSTLv0.3.0`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados de otros metodos del benchmark OpenSTL (PredRNN, SimVP, ConvLSTM, PhyDNet, etc.) para este mismo setting, por lo que la comparativa cuantitativa no esta disponible. A nivel cualitativo:

| Modelo | Parametros | Contexto de entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMVFN (este checkpoint) | 3,56 M | 10 fotogramas 3x128x160 | Prediccion de video | Apache-2.0 (pesos) | Hugging Face (mirror) |
| Otros metodos OpenSTL | no disponible | no disponible | Prediccion de video | Apache-2.0 (codigo) | GitHub OpenSTL |
| Modelos de video generativo (p. ej. difusion) | ordenes de magnitud mayor | variable | Generacion de video | variable | variable |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta agentes ni tool calling. Cualquier uso en esos escenarios es inadecuado.
- Resolucion fija de 128x160 y horizonte de prediccion de un solo fotograma; no se documenta soporte para otras resoluciones u horizontes.
- Entrenado sobre KITTI raw, cuyos terminos son no comerciales (CC BY-NC-SA 3.0); aunque los pesos se distribuyan como Apache-2.0, el uso comercial de estos pesos requiere revisar las condiciones de los datos de entrenamiento.
- Riesgo de degradacion en dominios distintos de KITTI/Caltech Pedestrian (otras camaras, climas, iluminacion o escenas urbanas no representadas).
- Las metricas no han sido re-evaluadas por el autor del mirror; proceden de la documentacion de OpenSTL.
- Es un mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y el autor puede solicitar cambios o retirada.
- Requiere la version concreta de OpenSTL (`OpenSTLv0.3.0`) y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- El wrapper de entrenamiento de DMVFN descarga VGG19 para la perdida; el checkpoint distribuido solo contiene la red, no el wrapper.
- No se documentan sesgos especificos mas alla de los derivados de los datasets de conduccion utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_dmvfn_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
