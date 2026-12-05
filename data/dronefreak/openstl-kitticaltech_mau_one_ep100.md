# dronefreak/OpenSTL-kitticaltech_mau_one_ep100

## Resumen

OpenSTL-kitticaltech_mau_one_ep100 es un checkpoint de predicción espacio-temporal de vídeo, no un modelo de lenguaje. Implementa el método MAU (Motion-Aware Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo resuelve la tarea de forecasting de fotogramas: dado un historial de 10 fotogramas de vídeo, predice el siguiente fotograma (configuración 10 → 1).

El checkpoint está entrenado sobre KITTI raw y evaluado sobre Caltech Pedestrian, dos conjuntos de conducción y peatones con resolución de 128 × 160 píxeles. Con 24,33 millones de parámetros y 172 GFLOPs por inferencia, es un modelo compacto orientado a investigación en vídeo predictivo, no a generación de texto ni a tareas multimodales.

Se trata de un espejo no oficial del peso `kitticaltech_mau_one_ep100.pth` del release `kitti-weights` del repositorio OpenSTL, convertido a safetensors con verificación bit a bit. Es relevante para quien necesite reproducir resultados del benchmark OpenSTL sin depender del formato .pth original y con carga estricta verificada sobre OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit), red convolucional espacio-temporal para predicción de vídeo |
| Parametros totales | 24.332.952 (24,33 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3 × 128 × 160 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidad lingüística) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

MAU es una unidad convolucional recurrente diseñada para modelar movimiento y apariencia en secuencias de vídeo. La entrada es un tensor de forma 10 × 3 × 128 × 160 (10 fotogramas RGB) y la salida es 1 × 3 × 128 × 160 (un fotograma predicho). El modelo consume 172 GFLOPs por inferencia y alcanza 16 FPS según la documentación de OpenSTL.

El entrenamiento se realizó durante 100 épocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y la evaluación se hizo sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documentan fases de RLHF ni DPO, al no ser un modelo generativo de lenguaje. La innovación principal es la unidad MAU para capturar dependencias espacio-temporales con un coste computacional contenido.

## Capacidades

- Predicción del siguiente fotograma en secuencias de vídeo de conducción y escenas con peatones.
- Forecasting espacio-temporal de corto plazo (10 fotogramas de entrada, 1 de salida).
- Procesamiento de vídeo a resolución 128 × 160 con 3 canales RGB.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera del vídeo.

## Casos de uso

- Investigación en predicción de vídeo: reproducción de los resultados del benchmark OpenSTL sobre KITTI → Caltech Pedestrian para comparar métodos de forecasting espacio-temporal con métricas MSE, MAE, SSIM, PSNR y LPIPS.
- Detección temprana de peatones en sistemas ADAS: el modelo predice el fotograma siguiente en escenas de conducción, lo que permite anticipar la posición de peatones y alimentar módulos de planificación de trayectorias en prototipos de investigación.
- Evaluación de arquitecturas convolucionales espacio-temporales: sirve como baseline MAU frente a otros métodos de OpenSTL (SimVP, PredRNN, ConvLSTM) en estudios comparativos.
- Docencia y formación: ejemplo compacto de 24 M de parámetros para explicar forecasting de vídeo y unidades de atención al movimiento en cursos de visión por computador.
- Prototipado de compresión de vídeo predictiva: el fotograma predicho puede usarse como referencia para codificación diferencial en pipelines experimentales de bajo coste.
- Benchmarking de hardware: con 172 GFLOPs y 16 FPS documentados, es útil para medir throughput de GPUs en cargas de vídeo predictivo de resolución baja.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 24,3 M | 172,0 G | 16 | 177,8 | 1800,4 | 0,9176 | 26,14 | 0,09673 |

No se incluyen en la información proporcionada resultados comparativos frente a otros métodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (24,33 M de parámetros ≈ 97 MB de pesos, más activaciones de 10 × 3 × 128 × 160).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para pruebas puntuales.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 16 FPS según la documentación de OpenSTL; no se especifica el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MAU (este) | 24,33 M | 10 × 3 × 128 × 160 | Predicción de vídeo 10→1 | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL SimVP | no disponible en la información | mismo benchmark | Predicción de vídeo 10→1 | Apache-2.0 | Repo OpenSTL |
| OpenSTL PredRNN | no disponible en la información | mismo benchmark | Predicción de vídeo 10→1 | Apache-2.0 | Repo OpenSTL |
| OpenSTL ConvLSTM | no disponible en la información | mismo benchmark | Predicción de vídeo 10→1 | Apache-2.0 | Repo OpenSTL |

No se dispone de cifras comparativas de rendimiento entre estos métodos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no debe evaluarse con métricas tipo MMLU o HumanEval.
- Entrenado exclusivamente sobre KITTI raw y evaluado sobre Caltech Pedestrian; el dominio se limita a escenas de conducción y peatones a 128 × 160, por lo que la generalización a otros dominios no está garantizada.
- Riesgo de degradación en secuencias con movimiento rápido, oclusiones o cambios de iluminación no representados en el conjunto de entrenamiento.
- Los datos de entrenamiento KITTI están bajo CC BY-NC-SA 3.0 (no comercial); aunque los pesos se publican como Apache-2.0, el uso comercial debe revisarse con cuidado por la procedencia de los datos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; las métricas no han sido re-evaluadas por el autor del espejo.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11`; versiones distintas pueden romper la carga estricta.
- Sin cuantizaciones publicadas; el despliegue en producción requeriría conversión manual si se busca reducir precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_mau_one_ep100
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `kitti-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
