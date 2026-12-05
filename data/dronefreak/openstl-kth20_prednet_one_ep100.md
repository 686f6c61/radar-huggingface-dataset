# dronefreak/OpenSTL-kth20_prednet_one_ep100

## Resumen

OpenSTL-kth20_prednet_one_ep100 es un checkpoint de prediccion video-espaciotemporal basado en PredNet, entrenado sobre el conjunto de datos KTH Actions para la tarea de forecasting de 10 a 20 fotogramas. No es un modelo de lenguaje: es un modelo de vision por computador especializado en predecir la evolucion futura de secuencias de video de acciones humanas. Lo publica el usuario dronefreak como espejo no oficial del checkpoint `kth20_prednet_one_ep100.pth` del release oficial de OpenSTL, proyecto desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023.

El modelo opera sobre tensores de entrada de forma `10 x 1 x 128 x 128` (10 fotogramas observados, 1 canal en escala de grises, 128x128 pixeles) y produce una prediccion de `20 x 1 x 128 x 128`. Con 12,51 millones de parametros y 3,4 GFLOPs por inferencia, es un modelo ligero pensado para benchmarking de metodos de spatiotemporal forecasting, no para produccion a gran escala.

Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar arquitecturas de prediccion de video (PredNet, ConvLSTM, SimVP, etc.) dentro del ecosistema OpenSTL, con pesos en safetensors y un loader (`openstl_hub.py`) que reconstruye la configuracion desde el log de entrenamiento original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con capas apiladas de prediccion de error) |
| Parametros totales | 12.510.842 (12,51 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 10 fotogramas de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (los pesos); datos de entrenamiento KTH con terminos propios |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada | 10 x 1 x 128 x 128 (T, C, H, W) |
| Salida | 20 x 1 x 128 x 128 (T, C, H, W) |
| FLOPs | 3,4 G |
| FPS | 399 |
| Epocas de entrenamiento | 100 (schedule OneCycle) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

PredNet es una red neuronal predictiva inspirada en el cortex visual: apila modulos que generan predicciones top-down de la entrada y calculan errores de prediccion bottom-up, propagando solo la senal de error entre capas. Esta implementacion es la re-implementacion de OpenSTL del metodo original de Lotter, Kreiman y Cox. La entrada se procesa como secuencia temporal de 10 fotogramas en escala de grises a 128x128, y la red autoregresivamente predice los 10 fotogramas siguientes hasta completar 20.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de seis acciones humanas (caminar, correr, saltar, etc.) grabadas en cuatro escenarios. No se documenta en la informacion disponible el numero exacto de tokens o fotogramas de entrenamiento, ni el uso de RLHF/DPO (no aplica a este tipo de modelo). La innovacion tecnica principal es el propio mecanismo de prediccion por error de PredNet, evaluado de forma estandarizada dentro del benchmark OpenSTL.

## Capacidades

- Prediccion de video: genera 20 fotogramas futuros a partir de 10 observados, en escala de grises y 128x128.
- Forecasting espaciotemporal de acciones humanas (caminar, correr, saltar, etc.).
- Reconstruccion y prediccion de movimiento a corto plazo en secuencias de video.
- Inferencia en CPU y GPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- Carga estricta de pesos con `load_openstl` desde el repositorio de Hugging Face.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Benchmarking de metodos de spatiotemporal forecasting: usar este checkpoint como linea base PredNet para comparar MSE, MAE, SSIM y PSNR frente a otras arquitecturas de OpenSTL (SimVP, ConvLSTM, etc.) en el mismo split de KTH.
- Reproduccion de resultados academicos: cargar los pesos con `openstl_hub.py` y verificar las metricas publicadas (MSE 152,11; MAE 783,1; SSIM 0,8094; PSNR 22,45; LPIPS 0,32159) sin reentrenar.
- Investigacion en redes predictivas: estudiar el comportamiento de PredNet en prediccion de movimiento humano y analizar la propagacion de errores entre capas.
- Prototipado de sistemas de vigilancia o analisis de movimiento: predecir la trayectoria a corto plazo de personas en secuencias de camaras fijas (con las limitaciones de resolucion y escala de grises del modelo).
- Docencia y formacion: ejemplo didactico de forecasting de video con un modelo ligero (12,5 M de parametros) que cabe en cualquier GPU consumer.
- Validacion de pipelines de despliegue: probar integracion de checkpoints OpenSTL en flujos de inferencia con PyTorch, safetensors y huggingface_hub.
- Generacion de visualizaciones comparativas ground truth vs prediccion para articulos o demos, usando el GIF incluido en el repo.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 12,5 M | 3,4 G | 399 | 152,11 | 783,1 | 0,8094 | 22,45 | 0,32159 |

No se han publicado en la informacion disponible comparaciones numericas con otros modelos en esta misma ficha; el benchmark completo de OpenSTL incluye otras arquitecturas, pero sus cifras no se detallan aqui.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB para un batch de 1 con entrada `10 x 1 x 128 x 128` (12,5 M de parametros en fp32 ocupan ~50 MB; los tensores de activacion son pequenos).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; carga via `huggingface_hub` + `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 399 FPS segun la documentacion de OpenSTL (medido en el entorno del benchmark, no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_prednet_one_ep100 (este) | 12,51 M | 10 → 20 fotogramas | Prediccion de video KTH | Apache-2.0 (pesos) | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL en KTH (SimVP, ConvLSTM, etc.) | no disponible en esta ficha | 10 → 20 fotogramas | Prediccion de video KTH | Apache-2.0 | Release oficial OpenSTL |
| PredNet original (Lotter et al.) | no disponible | variable | Prediccion de video | no disponible | Repositorio original |

No se dispone en la informacion proporcionada de cifras comparativas detalladas (parametros, metricas) de los metodos alternativos de OpenSTL en KTH; consultar el benchmark oficial para una comparacion completa.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona, no soporta tool calling ni agentes; no debe evaluarse como un LLM.
- Dominio muy restringido: entrenado exclusivamente en KTH Actions (acciones humanas, escala de grises, 128x128); no generaliza a otros dominios de video sin reentrenamiento.
- Resolucion y canal limitados: entrada monocanal y 128x128, lo que descarta aplicaciones que requieran color o alta resolucion.
- Ventana fija: entrada de 10 fotogramas y salida de 20; no admite contextos variables.
- Riesgo de alucinacion visual: como todo modelo predictivo, puede generar fotogramas plausibles pero incorrectos en escenarios no vistos.
- Licencia de datos: el dataset KTH tiene terminos de uso no comercial segun sus autores; verificar antes de cualquier uso comercial de los pesos, aunque la licencia del codigo y pesos sea Apache-2.0.
- Espejo no oficial: no afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Sin garantias de mantenimiento: repo con 0 descargas y 0 likes en el momento de la consulta; creado en diciembre de 2026.
- Sesgos: no documentados en la informacion disponible; el dataset KTH tiene una composicion acotada de sujetos y escenarios que puede introducir sesgos de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_prednet_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
