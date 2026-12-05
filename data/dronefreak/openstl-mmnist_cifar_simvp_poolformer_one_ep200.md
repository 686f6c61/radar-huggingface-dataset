# dronefreak/OpenSTL-mmnist_cifar_simvp_poolformer_one_ep200

## Resumen

OpenSTL-mmnist_cifar_simvp_poolformer_one_ep200 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo implementa la arquitectura SimVP con un backbone PoolFormer y esta entrenado especificamente para la tarea Moving MNIST-CIFAR: dado un clip de 10 fotogramas de entrada de 3x64x64 pixeles, predice los 10 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general, sino un modelo de vision especializado en forecasting de video sintetico.

El checkpoint cuenta con 37,12 millones de parametros y se distribuye en formato safetensors y PyTorch (.pth), con licencia Apache-2.0. El repositorio es un espejo no oficial del peso original publicado en el release mmnist-cifar-weights del repositorio GitHub de OpenSTL; el autor del espejo (dronefreak) anade el fichero safetensors, un config.json con los hiperparametros registrados y un cargador auxiliar openstl_hub.py. Las metricas reportadas (MSE 60,98, MAE 219,50, SSIM 0,9399, PSNR 24,16) proceden de la documentacion de OpenSTL y no han sido re-evaluadas en este espejo.

Su relevancia es acotada y de caracter academico: sirve como referencia reproducible para investigacion en prediccion espacio-temporal y como baseline en comparativas de metodos (SimVP, PredRNN, PhyDNet, etc.) sobre el dataset sintetico Moving MNIST-CIFAR. No esta pensado para produccion ni para tareas fuera de su dominio de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (metaformer con pooling) |
| Parametros totales | 37.116.675 (37,12 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de 10 fotogramas de entrada (10 x 3 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en fp32 segun safetensors/PyTorch) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP (Simplified Video Prediction), un encoder-decoder convolucional con un modulo intermedio de translation que en esta variante sustituye el bloque original por un PoolFormer. PoolFormer es una arquitectura tipo MetaFormer que reemplaza el mecanismo de atencion por una operacion de average pooling como token mixer, lo que reduce coste computacional manteniendo capacidad de modelado espacial. La entrada es un tensor de forma (batch, 10, 3, 64, 64) y la salida tiene la misma forma para los 10 fotogramas futuros; el coste computacional reportado es de 14,1 GFLOPs y 341 FPS.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving MNIST-CIFAR, sintetizado por los autores de OpenSTL a partir de digitos MNIST y de imagenes CIFAR-10 superpuestas en movimiento. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es la combinacion SimVP + PoolFormer como bloque intermedio, evaluada como uno de los metodos del benchmark OpenSTL.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas de 64x64 RGB, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias sinteticas de digitos y objetos en movimiento (Moving MNIST-CIFAR).
- Reconstruccion visual con calidad medida por SSIM (0,9399) y PSNR (24,16 dB) en el conjunto de evaluacion del benchmark.
- Inferencia en CPU y GPU via PyTorch, con carga estricta verificada en OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline academico en investigacion de prediccion de video: util para comparar nuevos metodos de forecasting espacio-temporal contra SimVP + PoolFormer bajo las mismas condiciones del benchmark OpenSTL.
- Reproduccion de experimentos: permite replicar la tabla de resultados del paper OpenSTL (NeurIPS 2023) sin reentrenar, gracias al checkpoint y al log de hiperparametros incluidos.
- Docencia y divulgacion: ejemplo compacto (37 M de parametros, 0,3 GB) para explicar arquitecturas encoder-decoder con MetaFormer en cursos de vision por computador.
- Pruebas de pipelines de inferencia de video: validacion de codigo de carga, preprocesado y postprocesado en frameworks PyTorch antes de escalar a modelos mayores.
- Benchmarking de hardware: con 14,1 GFLOPs y 341 FPS reportados, sirve para medir throughput de GPUs y CPUs en tareas de prediccion de video de baja resolucion.
- Investigacion en modelos eficientes: el uso de pooling como token mixer en lugar de atencion lo hace adecuado para estudiar alternativas ligeras a transformers en series temporales visuales.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 200 epocas (no re-medidos en este espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 37,1 M | 14,1 G | 341 | 60,98 | 219,50 | 0,9399 | 24,16 |

No se han publicado en la informacion disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (37 M de parametros, aproximadamente 150 MB de pesos, mas activaciones de 10x3x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3050, RTX 4090, A100, H100 sin problema.
- Cabe holgadamente en GPU de consumo (GTX 1650, RTX 2060, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador openstl_hub.py incluido; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este modelo).
- Latencia y throughput: 341 FPS reportados en la documentacion de OpenSTL; el hardware de medida no se especifica.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints de OpenSTL (PredRNN, PhyDNet, ConvLSTM, etc.) con los que comparar parametros, contexto o metricas de forma fiable, por lo que no se presenta tabla comparativa.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice sobre Moving MNIST-CIFAR (64x64, 10 fotogramas); no generaliza a video real ni a otras resoluciones o duraciones.
- No es un modelo de lenguaje: carece de capacidades de texto, codigo, matematicas, tool calling o agentes.
- Riesgo de alucinacion visual: al ser un modelo generativo de fotogramas, puede producir predicciones plausibles pero incorrectas en escenarios fuera de distribucion.
- Sesgos: los datos sinteticos heredan posibles sesgos de MNIST y CIFAR-10 (clases limitadas, resolucion baja, composicion artificial).
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL; las metricas no han sido re-evaluadas y los cambios o retiradas pueden solicitarlo los autores originales.
- No apto para produccion: carece de soporte de cuantizacion, serving optimizado o garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_poolformer_one_ep200
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
