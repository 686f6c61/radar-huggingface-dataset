# dronefreak/OpenSTL-fmnist_prednet_one_ep200

## Resumen

OpenSTL-fmnist_prednet_one_ep200 es un checkpoint de PredNet entrenado sobre el benchmark Moving Fashion-MNIST dentro del framework OpenSTL, un conjunto de referencia para aprendizaje predictivo espaciotemporal publicado en la conferencia Datasets and Benchmarks de NeurIPS 2023 por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de prediccion de video que recibe 10 fotogramas de 1 canal a 64x64 pixeles y genera los 10 fotogramas siguientes. El repositorio es un espejo no oficial del peso original `fmnist_prednet_one_ep200.pth` de la release `mfmnist-weights` de OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo tiene 12,51 millones de parametros, consume 8,6 GFLOPs por muestra y alcanza 659 FPS segun la documentacion de OpenSTL. Se entreno durante 200 epocas con un schedule OneCycle. Su interes es fundamentalmente academico y de investigacion: sirve como linea base reproducible para experimentos de forecasting espaciotemporal y para validar implementaciones de PredNet, no para aplicaciones de produccion con datos reales.

La relevancia practica es limitada fuera del ambito de benchmark. El propio autor advierte que las metricas no se han re-evaluado y que el checkpoint procede de una release de terceros bajo licencia Apache-2.0. Cualquier uso comercial debe revisar ademas los terminos del dataset Fashion-MNIST subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con capas apiladas de prediccion de error) |
| Parametros totales | 12.510.842 (12,51M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` original |

## Arquitectura y entrenamiento

PredNet es una arquitectura de prediccion de video inspirada en el procesamiento predictivo cortical. Se compone de capas apiladas donde cada nivel predice la representacion del nivel inferior y propaga el error de prediccion hacia arriba, combinando convoluciones con conexiones recurrentes entre capas. OpenSTL reimplementa este metodo y lo integra en su framework comun de entrenamiento. La entrada y la salida son tensores de forma `(batch, 10, 1, 64, 64)`, es decir, 10 fotogramas de entrada y 10 de salida en escala de grises.

El entrenamiento se realizo sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que los objetos se desplazan por la escena. Se ejecutaron 200 epocas con un schedule OneCycle. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, ya que no aplican a este tipo de modelo. La model card no detalla el numero total de tokens ni la composicion exacta del dataset mas alla de su origen sintetico.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 siguientes.
- Forecasting espaciotemporal sobre secuencias sinteticas en escala de grises de 64x64.
- Aprendizaje de dinamicas de movimiento simples (objetos que se desplazan sobre fondo uniforme).
- Evaluacion reproducible como linea base en benchmarks de OpenSTL.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision general, audio ni modo thinking.
- No es un modelo generativo de texto ni un modelo conversacional.

## Casos de uso

- Investigacion en prediccion de video: sirve como linea base PredNet para comparar con otros metodos de OpenSTL (SimVP, ConvLSTM, SwinLSTM) sobre Moving Fashion-MNIST, con metricas MSE, MAE, SSIM y PSNR ya publicadas.
- Validacion de implementaciones: util para verificar que una reimplementacion de PredNet reproduce el forward pass y las metricas del paper original en un entorno controlado.
- Docencia y formacion: ejemplo compacto (12,5M parametros, 0,1 GB) para explicar arquitecturas predictivas recurrentes y forecasting espaciotemporal en cursos de vision por computador.
- Pruebas de pipelines de inferencia: al ser pequeno y rapido (659 FPS), permite testear infraestructura de despliegue de modelos de video sin coste elevado.
- Reproducibilidad de benchmarks: el espejo safetensors bit-exacto facilita auditorias y comparaciones frente al `.pth` original de la release `mfmnist-weights`.
- Prototipado de metricas: sirve para validar funciones de evaluacion (SSIM, PSNR, MSE) sobre predicciones conocidas antes de aplicarlas a modelos mayores.
- Experimentos de ablacion: punto de partida para estudiar el efecto de cambios en arquitectura o entrenamiento sobre un dataset sintetico bien delimitado.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 12,5M | 8,6G | 659 | 185,94 | 318,30 | 0,6713 | 14,83 |

No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un batch unitario en FP32; el checkpoint ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es muy ligero. Funciona en CPU con latencia aceptable para pruebas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU o CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el repositorio incluye `openstl_hub.py` como loader. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 659 FPS segun la documentacion de OpenSTL, aunque no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-fmnist_prednet_one_ep200 | 12,5M | 10x1x64x64 | Prediccion de video (Moving FMNIST) | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (SimVP, ConvLSTM, SwinLSTM) | no disponible en la informacion | misma entrada/salida | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |
| PredNet original (Lotter et al.) | no disponible en la informacion | variable | Prediccion de video | no disponible | Implementacion original |

No se dispone de datos comparativos detallados con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice fotogramas en escala de grises de 64x64 sobre el dataset sintetico Moving Fashion-MNIST; no generaliza a video real ni a otras resoluciones.
- Metricas no re-evaluadas por el autor del espejo: los valores de la tabla proceden de la documentacion de OpenSTL y podrian no coincidir con una ejecucion actual.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde al CAIRI AI Lab (Westlake University) y a los autores originales de PredNet.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero las predicciones pueden divergir rapidamente en escenarios con movimiento complejo, degradando SSIM y PSNR.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero el dataset de entrenamiento (Fashion-MNIST) tiene sus propios terminos que pueden limitar ciertos usos.
- Sin soporte documentado de cuantizacion: no hay variantes GGUF, INT8 ni ONNX publicadas.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- Sin datos de sesgos: al ser un modelo de vision sobre un dataset sintetico, no se documentan sesgos sociales, pero tampoco se ha realizado ninguna evaluacion al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_prednet_one_ep200
- Repositorio benchmark OpenSTL-MovingFMNIST: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
