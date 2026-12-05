# dronefreak/OpenSTL-fmnist_simvp_vit_one_ep200

## Resumen

OpenSTL-fmnist_simvp_vit_one_ep200 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving Fashion-MNIST, que consiste en secuencias sinteticas de 10 fotogramas de 64x64 pixeles en escala de grises generadas a partir de imagenes de Fashion-MNIST. El modelo predice los 10 fotogramas siguientes a partir de los 10 observados, una tarea de video prediction aplicada a un dataset de juguete controlado. Lo publica el usuario dronefreak como espejo no oficial del checkpoint `fmnist_simvp_vit_one_ep200.pth` del release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en NeurIPS 2023 Datasets and Benchmarks Track.

La arquitectura combina SimVP (un modelo convolucional de prediccion espacio-temporal) con un backbone ViT (Vision Transformer) como extractor de representaciones, y cuenta con 46,10 millones de parametros. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un artefacto de investigacion para reproducir resultados de un benchmark concreto de forecasting espacio-temporal.

Su relevancia es limitada fuera del ambito academico. Resulta util para quien quiera reproducir la linea base SimVP+ViT de OpenSTL sobre Moving Fashion-MNIST sin reentrenar, o como punto de partida para experimentos de prediccion de video en datasets sinteticos. No dispone de soporte linguistico, tool calling ni capacidades de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (convolucional espacio-temporal con backbone Vision Transformer) |
| Parametros totales | 46.102.273 (46,10 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 1x64x64 y salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y PyTorch en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth); incluye config.json y script de carga openstl_hub.py |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP con un encoder y decoder basados en ViT. SimVP es una familia de modelos de prediccion espacio-temporal que sustituye los mecanismos recurrentes por bloques convolucionales y de atencion aplicados sobre la dimension temporal, lo que simplifica el entrenamiento y mejora el rendimiento en benchmarks de forecasting. En esta variante, el backbone ViT procesa cada fotograma y los modulos de SimVP modelan la evolucion temporal entre los 10 fotogramas de entrada y los 10 de salida.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving Fashion-MNIST, sintetizado a partir de Fashion-MNIST (Xiao et al., 2017). No se dispone de informacion sobre el numero exacto de tokens, la composicion detallada del dataset mas alla de su origen sintetico, ni sobre el uso de RLHF o DPO (tecnicas no aplicables a este tipo de modelo). La model card indica que las metricas proceden de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo; el autor verifico una carga estricta y un forward pass en CPU con OpenSTL v0.3.0, asi como la equivalencia bit a bit entre el safetensors y el .pth original.

## Capacidades

- Prediccion de video: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados de 1x64x64 pixeles en escala de grises.
- Forecasting espacio-temporal sobre secuencias sinteticas de Fashion-MNIST en movimiento.
- Reproduccion de la linea base SimVP+ViT del benchmark OpenSTL Moving Fashion-MNIST.
- Inferencia en CPU y GPU mediante PyTorch y el cargador openstl_hub.py.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la prediccion de fotogramas.

## Casos de uso

- Reproduccion de experimentos academicos: permite cargar el checkpoint original de OpenSTL sin reentrenar y verificar los resultados publicados (MSE 31,05; MAE 115,59; SSIM 0,8712; PSNR 21,83) sobre Moving Fashion-MNIST, util para validar pipelines de investigacion.
- Linea base en estudios de prediccion de video: sirve como referencia SimVP+ViT contra la que comparar nuevas arquitecturas en datasets sinteticos de baja resolucion, con un coste computacional bajo (16,9 GFLOPs y 290 FPS segun la documentacion de OpenSTL).
- Docencia y formacion: ejemplo didactico de prediccion espacio-temporal con arquitectura hibrida convolucional-transformer, adecuado para practicas de deep learning por su tamano reducido (0,4 GB de repo) y su licencia permisiva.
- Pruebas de integracion de OpenSTL: el script openstl_hub.py permite validar la carga estricta de pesos y el forward pass en CPU, util para testear entornos con OpenSTL v0.3.0 y timm<=0.6.11.
- Prototipado de pipelines de forecasting: como sustituto rapido en fases iniciales de desarrollo de sistemas que procesen secuencias de imagenes de 64x64 antes de escalar a datasets reales.
- Experimentos de aumentacion o sintesis de datos: la generacion de secuencias de Fashion-MNIST en movimiento puede emplearse para aumentar datasets de juguete en tareas de clasificacion o seguimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 46,1 M | 16,9 G | 290 | 31,05 | 115,59 | 0,8712 | 21,83 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en precision original (46,1 M de parametros en float32 equivalen a unos 184 MB, mas activaciones de las secuencias de 10x1x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- Cabe en cualquier GPU de consumo actual e incluso en CPU; el autor verifico un forward pass en CPU.
- Opciones de despliegue: PyTorch con el cargador openstl_hub.py incluido y OpenSTL v0.3.0 con timm<=0.6.11. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 290 FPS segun la documentacion de OpenSTL, con 16,9 GFLOPs por inferencia.

## Comparativa con modelos similares

No se dispone de datos de otros checkpoints comparables en la informacion proporcionada. Como referencia cualitativa, dentro del propio benchmark OpenSTL existen variantes como SimVP puro, PredRNN, ConvLSTM o Earthformer, pero no se han facilitado sus metricas para Moving Fashion-MNIST en esta ficha.

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-fmnist_simvp_vit_one_ep200 | 46,1 M | 10x1x64x64 | MSE 31,05; SSIM 0,8712 | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otras variantes OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 | GitHub OpenSTL |
| Otros modelos de video prediction | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice secuencias de 10 fotogramas de 1x64x64 en escala de grises; no generaliza a otros dominios, resoluciones ni tareas.
- Entrenado exclusivamente sobre Moving Fashion-MNIST, un dataset sintetico derivado de Fashion-MNIST; puede heredar sesgos de ese dataset (prendas de ropa occidental, baja diversidad visual).
- Riesgo de alucinacion en el sentido de generar fotogramas plausibles pero incorrectos; las metricas publicadas (PSNR 21,83; SSIM 0,8712) indican una calidad de reconstruccion moderada, no alta fidelidad.
- Sin capacidades de lenguaje, tool calling ni agentes; no debe emplearse en casos de uso conversacionales.
- Licencia Apache-2.0 permisiva para uso comercial, pero los terminos del dataset de entrenamiento (Fashion-MNIST) pueden imponer restricciones adicionales.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a la Westlake University, y las metricas no han sido re-evaluadas.
- Requiere versiones concretas de dependencias (OpenSTL v0.3.0, timm<=0.6.11); versiones mas recientes pueden romper la carga estricta de pesos.
- Sin mantenimiento ni soporte documentado; descargas y likes nulos en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_vit_one_ep200
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mfmnist-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
