# dronefreak/OpenSTL-mmnist_prednet_one_ep200

## Resumen

OpenSTL-mmnist_prednet_one_ep200 es un checkpoint de predicción espacio-temporal entrenado con la arquitectura PredNet dentro del framework OpenSTL, un banco de pruebas integral para aprendizaje predictivo espacio-temporal publicado en el track de Datasets and Benchmarks de NeurIPS 2023. El modelo, desarrollado originalmente por el CAIRI AI Lab de la Westlake University y replicado en este repositorio por el usuario dronefreak, resuelve la tarea de forecasting de vídeo sobre el conjunto Moving MNIST: recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 siguientes.

Con 12,51 millones de parámetros y un coste de 8,6 GFLOPs, es un modelo pequeño y ligero pensado exclusivamente para investigación y evaluación de métodos de predicción espacio-temporal, no para generación de vídeo de propósito general. Su relevancia radica en servir como referencia reproducible de PredNet frente a otros métodos (SimVP, ConvLSTM, SwinLSTM, etc.) dentro del ecosistema OpenSTL, con pesos en safetensors verificados bit a bit respecto al release oficial.

Este repositorio es un espejo no oficial que añade `model.safetensors`, un `config.json` con los hiperparámetros registrados y un cargador (`openstl_hub.py`) para facilitar su uso con Hugging Face Hub. No es un modelo de lenguaje: no genera texto, no soporta tool calling ni capacidades multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con predicción top-down y errores bottom-up, reimplementada en OpenSTL) |
| Parametros totales | 12.510.842 (12,51 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada de 10 fotogramas y salida de 10 fotogramas, resolución 64x64, 1 canal |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs | 8,6 G |
| FPS (inferencia) | 659 |
| Entrenamiento | 200 épocas, scheduler OneCycle |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

PredNet es una arquitectura de red neuronal predictiva inspirada en el córtex visual: cada capa predice la actividad de la capa siguiente mediante conexiones top-down y transmite hacia arriba únicamente el error de predicción residual. En OpenSTL se reimplementa como un modelo de forecasting espacio-temporal que opera sobre secuencias de vídeo con forma `(T, C, H, W)`, en este caso 10 fotogramas de entrada y 10 de salida, con 1 canal y resolución 64x64.

El entrenamiento se realizó durante 200 épocas con el scheduler OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintético generado combinando dígitos de MNIST en movimiento con rebotes dentro del fotograma. No se documentan fases de RLHF, DPO ni ajuste por preferencias, dado que no es un modelo generativo de lenguaje. La model card advierte de un problema en el release upstream: el fichero `mmnist_prednet_one_ep2000.pth` es en realidad una red SimVP y no PredNet, por lo que este espejo se centra en el checkpoint de 200 épocas, que sí carga estrictamente como PredNet.

## Capacidades

- Predicción de fotogramas futuros en secuencias de vídeo: dado un tensor de 10 fotogramas de entrada, devuelve 10 fotogramas predichos.
- Forecasting espacio-temporal sobre datos tipo Moving MNIST (dígitos en movimiento, 64x64, escala de grises).
- Inferencia determinista por lotes mediante `method._predict(x, y)` con `torch.no_grad()`.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, function calling ni agentes.
- No soporta generación de texto, código, matemáticas ni razonamiento simbólico.
- No dispone de capacidades multilingües, visión general, audio ni modo thinking.
- No es un modelo conversacional ni instruccional.

## Casos de uso

- Evaluación comparativa de métodos de predicción espacio-temporal: sirve como baseline PredNet reproducible dentro de OpenSTL para contrastar MSE, MAE, SSIM y PSNR frente a SimVP, ConvLSTM y otros métodos sobre Moving MNIST.
- Investigación en redes predictivas: permite reproducir el comportamiento de PredNet con predicción top-down y errores residuales en un entorno controlado y de bajo coste computacional.
- Docencia y formación: útil para explicar conceptos de forecasting de vídeo y arquitecturas predictivas con un modelo de 12,5 M de parámetros que cabe en cualquier GPU consumer.
- Pruebas de pipelines de despliegue: al ser ligero (8,6 GFLOPs, 659 FPS), permite validar integraciones de inferencia, exportación y serialización sin consumir recursos significativos.
- Desarrollo de prototipos de predicción de movimiento: base para experimentar con extensiones (nuevos datasets sintéticos, cambios de resolución, variantes de pérdida) antes de escalar a modelos mayores.
- Verificación de reproducibilidad: el espejo incluye comprobación bit a bit en safetensors y SHA-256 de cada fichero, útil para auditorías de releases de investigación.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentación de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 12,5M | 8,6G | 659 | 161,38 | 201,16 | 0,7783 | 14,33 |

No se han publicado en la información disponible resultados comparativos adicionales frente a otros métodos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de tamaño 1; el modelo tiene 12,5 M de parámetros (unos 50 MB en FP32).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100, RTX 4090, RTX 3090, RTX 2080 o incluso iGPU son suficientes.
- Cabe holgadamente en GPU consumer: sí, en cualquier modelo con soporte CUDA o incluso en CPU (verificado forward pass en CPU por el autor del espejo).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`git clone -b OpenSTLv0.3.0`), `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 659 FPS según la documentación de OpenSTL (no re-medido en este espejo).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros métodos de OpenSTL (SimVP, ConvLSTM, SwinLSTM, etc.) con los que comparar parámetros, contexto o rendimiento de forma verificable. El repositorio de benchmark `dronefreak/OpenSTL-MovingMNIST` podría contener checkpoints comparables, pero no se detallan en la información disponible.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general; solo predice fotogramas de vídeo sintético tipo Moving MNIST a 64x64 en escala de grises.
- Dominio muy restringido: no generaliza a vídeo real, color, alta resolución ni secuencias arbitrarias sin reentrenamiento.
- Riesgo de alucinación de fotogramas: al ser un modelo predictivo, los fotogramas generados pueden divergir de la realidad en secuencias largas o fuera de distribución.
- No soporta lenguaje, tool calling, agentes ni capacidades multilingües.
- Advertencia del autor: el checkpoint upstream `mmnist_prednet_one_ep2000.pth` es en realidad SimVP, no PredNet; no debe usarse como si fuera PredNet.
- Licencia Apache-2.0 para el código y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios términos que pueden restringir ciertos usos.
- Es un espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; conviene citar tanto OpenSTL como el paper original de PredNet.
- Métricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR provienen de la documentación de OpenSTL y no han sido re-medidos en este repositorio.
- Sin cuantizaciones publicadas ni optimizaciones de despliegue documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_prednet_one_ep200
- Repositorio de benchmark Moving MNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Código OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
