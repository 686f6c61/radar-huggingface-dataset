# dronefreak/OpenSTL-kth20_simvp_gsta_one_ep100

## Resumen

Este repositorio contiene un checkpoint del modelo SimVP con módulo gSTA, entrenado sobre el conjunto de datos KTH Actions para la tarea de predicción de vídeo espacio-temporal. Concretamente, el modelo recibe 10 fotogramas de entrada de 128x128 píxeles en escala de grises y predice los 20 fotogramas siguientes. Forma parte del benchmark OpenSTL, publicado en NeurIPS 2023 (Datasets and Benchmarks Track), desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo es un espejo no oficial del checkpoint original `kth20_simvp_gsta_one_ep100.pth` publicado en la release `kth20-weights` del repositorio OpenSTL. El autor del repositorio ha añadido una copia bit-idéntica en formato safetensors, un `config.json` con los hiperparámetros registrados y un script de carga (`openstl_hub.py`). No se han re-evaluado las métricas; los resultados que se muestran proceden de la documentación de OpenSTL.

Con 15,63 millones de parámetros y 76,8 GFLOPs por inferencia, se trata de un modelo ligero y especializado, no de un modelo de lenguaje. Su relevancia radica en ser una referencia reproducible para investigación en predicción de vídeo y en servir como base para experimentos de forecasting espacio-temporal con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simple Video Prediction) con módulo gSTA (gated Spatio-Temporal Attention) |
| Parametros totales | 15.640.641 (15,63 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de 10 fotogramas de 1x128x128 |
| Tipos de cuantizacion | No disponible (checkpoint en precisión original, sin variantes cuantizadas publicadas) |
| Idiomas soportados | No disponible (modelo de vídeo, no lingüístico) |
| Licencia | Apache-2.0 (los datos de entrenamiento KTH tienen términos propios, uso no comercial) |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de predicción de vídeo que prescinde de módulos recurrentes y de atención compleja, apostando por un codificador-decodificador convolucional con un módulo intermedio de traducción espacio-temporal. La variante gSTA incorpora atención espacio-temporal con compuertas (gated Spatio-Temporal Attention) en ese módulo intermedio, lo que permite modelar dependencias a largo plazo entre fotogramas sin el coste cuadrático de la atención completa sobre todos los tokens espacio-temporales.

El entrenamiento se realizó durante 100 épocas con un schedule OneCycle sobre el conjunto KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de acciones humanas en escala de grises. La configuración de entrada es 10x1x128x128 y la salida 20x1x128x128. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO, dado que no es un modelo generativo de lenguaje. La innovación principal es la combinación de eficiencia convolucional con atención compuertada para capturar dinámica temporal.

## Capacidades

- Predicción de vídeo a corto plazo: genera 20 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal en secuencias de vídeo en escala de grises de 128x128.
- Modelado de movimiento humano en el dominio de KTH Actions (caminar, correr, saludar, etc.).
- Inferencia rápida: 53 FPS según la documentación de OpenSTL.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del vídeo.

## Casos de uso

- Investigación en predicción de vídeo: sirve como baseline reproducible para comparar nuevas arquitecturas espacio-temporales sobre KTH con métricas estandarizadas (MSE, MAE, SSIM, PSNR, LPIPS).
- Prototipado de sistemas de vigilancia: predicción de la evolución de secuencias de movimiento humano en entornos controlados con cámaras en escala de grises.
- Docencia y divulgación: ejemplo ligero (15,63 M de parámetros) para explicar arquitecturas de predicción de vídeo sin necesidad de grandes recursos.
- Validación de pipelines de despliegue: al ser un modelo pequeño con 76,8 GFLOPs, permite probar integraciones en vLLL, TorchServe o scripts propios con bajo coste.
- Generación de datos sintéticos de movimiento: extrapolación de secuencias cortas para aumentar datasets de acciones humanas en experimentos académicos.
- Benchmarking de hardware: modelo de referencia para medir throughput y latencia en GPUs de gama baja o en CPU, dado su reducido tamaño.
- Reproducibilidad de resultados: permite verificar los números publicados en OpenSTL sin reentrenar, gracias al checkpoint bit-idéntico y al log incluido.

## Benchmarks y rendimiento

Resultados publicados en la documentación de OpenSTL (no re-medidos por el autor del espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,6 M | 76,8 G | 53 | 45,02 | 417,8 | 0,9049 | 27,04 | 0,25240 |

No se han publicado en la información disponible resultados comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en FP32 para un batch de 1 (15,63 M de parámetros, ~62 MB en FP32). Con batch mayor, el consumo crece de forma lineal.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en GTX 1650, RTX 3050, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; también es posible exportar a TorchScript o ONNX. No se proporcionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: 53 FPS según la documentación de OpenSTL, lo que equivale a unos 18,9 ms por inferencia en el hardware de referencia no especificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | MSE (KTH 10→20) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este) | 15,63 M | 10x1x128x128 | 45,02 | Apache-2.0 (datos con restricciones) | Hugging Face |
| SimVP (sin gSTA) | No disponible en la informacion | 10x1x128x128 | No disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |
| PredRNN / ConvLSTM | No disponible en la informacion | Variable | No disponible en la informacion | Varía | Repositorios academicos |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas. Se recomienda consultar la tabla completa del paper de OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Modelo especializado exclusivamente en predicción de vídeo en escala de grises de 128x128; no es un modelo de lenguaje ni un modelo multimodal general.
- Entrenado únicamente sobre KTH Actions, por lo que su generalización a otros dominios de vídeo es limitada.
- El conjunto KTH Actions tiene términos de uso no comercial según sus autores; verificar antes de cualquier uso comercial de los pesos.
- Riesgo de degradación en predicciones a largo plazo: la ventana de salida es fija de 20 fotogramas y la calidad decae con horizontes mayores.
- No se han re-evaluado las métricas en este espejo; los números proceden de la documentación de OpenSTL y podrían no reproducirse exactamente en otro hardware.
- Es un espejo no oficial, sin afiliación con los autores originales; pueden solicitar cambios o retirada.
- No incluye salvaguardas, filtros ni mecanismos de seguridad, al no ser un modelo generativo de texto.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11` para la carga estricta; versiones distintas pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_gsta_one_ep100
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
