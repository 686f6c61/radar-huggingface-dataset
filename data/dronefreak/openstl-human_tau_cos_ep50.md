# dronefreak/OpenSTL-human_tau_cos_ep50

## Resumen

OpenSTL-human_tau_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado con el metodo TAU (Temporal Attention Unit) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve la tarea de forecasting de fotogramas: recibe 4 fotogramas observados de una secuencia de video y predice los 4 fotogramas siguientes, en resolucion 256x256 y 3 canales RGB. Este repositorio concreto es un espejo no oficial del peso `human_tau_cos_ep50.pth` publicado en el release `human-weights` de OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo se evalua sobre el dataset Human3.6M, un corpus de captura de movimiento humano con licencia academica propia. Con 37,65 millones de parametros y un coste de 182 GFLOPs por inferencia, es un modelo compacto orientado a investigacion en prediccion de movimiento humano, no a generacion de video general. No es un modelo de lenguaje ni un transformer autorregresivo de texto: es una red convolucional con atencion temporal disenada especificamente para series de fotogramas.

Su relevancia actual es la de servir como referencia reproducible del estado del arte en prediccion espacio-temporal: el checkpoint permite cargar el modelo con OpenSTL v0.3.0, verificar la carga estricta y ejecutar inferencia en CPU, lo que facilita la comparacion con otros metodos del benchmark (SimVP, PredRNN, ConvLSTM, etc.) sin depender del formato `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional con atencion temporal, dentro del framework OpenSTL |
| Parametros totales | 37.662.723 (37,65 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4 fotogramas de entrada (4 x 3 x 256 x 256); salida de 4 fotogramas |
| Tipos de cuantizacion | no disponible (solo pesos FP32 en safetensors y `.pth`) |
| Idiomas soportados | no aplica (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); el dataset Human3.6M tiene licencia academica propia |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`human_tau_cos_ep50.pth`) |

## Arquitectura y entrenamiento

TAU (Temporal Attention Unit) es un metodo de prediccion espacio-temporal presentado por el mismo grupo en CVPR 2023. La arquitectura combina capas convolucionales para la extraccion de caracteristicas espaciales con un mecanismo de atencion temporal que modela la dependencia entre fotogramas consecutivos, sin recurrencia explicita. El checkpoint corresponde a la configuracion de 4 fotogramas de entrada y 4 de salida sobre Human3.6M, con 37,65 M de parametros y 182 GFLOPs por muestra.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno (de ahi el sufijo `cos_ep50`). El dataset es Human3.6M (Ionescu et al., TPAMI 2014), que contiene secuencias de movimiento humano capturadas con sensores; el modelo aprende a predecir la evolucion de la imagen a partir de los fotogramas observados. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del split de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es el uso de atencion temporal para capturar dependencias de largo alcance entre fotogramas manteniendo un coste computacional bajo.

## Capacidades

- Prediccion de video a corto plazo: dado un tensor de 4 fotogramas (3 x 256 x 256 cada uno), genera los 4 fotogramas siguientes.
- Forecasting espacio-temporal de movimiento humano sobre secuencias tipo Human3.6M.
- Inferencia determinista en CPU y GPU con `torch.no_grad()` mediante el loader `openstl_hub.py`.
- Carga estricta verificada con OpenSTL v0.3.0 y conversion bit-exacta a safetensors.
- No soporta tool calling, function calling ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingues, vision general, audio ni modo thinking.
- Salida limitada a video RGB de la misma resolucion que la entrada (256x256).

## Casos de uso

- Prediccion de movimiento humano en investigacion: el modelo permite estimar los fotogramas futuros de una secuencia de Human3.6M para comparar metodos de forecasting espacio-temporal en condiciones controladas.
- Benchmark reproducible de modelos espacio-temporales: sirve como baseline TAU dentro de OpenSTL para medir MSE, MAE, SSIM, PSNR y LPIPS frente a SimVP, PredRNN o ConvLSTM.
- Prototipado de sistemas de anticipacion en video vigilancia: con 4 fotogramas de entrada y 26 FPS en la configuracion de referencia, puede integrarse en pipelines que necesiten predecir la evolucion inmediata de una escena.
- Analisis de secuencias de captura de movimiento: util para estudiar la continuidad temporal de poses y articulaciones en datasets de motion capture.
- Educacion y docencia: ejemplo compacto (37,65 M de parametros) para explicar atencion temporal y prediccion de video en cursos de vision por computador.
- Verificacion de pipelines de conversion de pesos: el repo incluye comprobaciones de round-trip bit-exacto y SHA-256, util para validar flujos de safetensors en produccion.
- Investigacion en compresion de video: la prediccion de fotogramas futuros puede emplearse como modulo auxiliar en codificacion predictiva.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 37,6 M | 182,0 | 26 | 113,3 | 1390,7 | 0,9839 | 34,03 | 0,02783 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una muestra de 4 fotogramas de entrada y 4 de salida a 256x256; el modelo pesa unos 150 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son suficientes y sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, `openstl_hub.py` para carga desde Hugging Face, y `torch.no_grad()` para inferencia. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision).
- Latencia y throughput estimados: 26 FPS segun la model card en la configuracion de referencia; el coste es de 182 GFLOPs por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 37,65 M | 4 -> 4 | Forecasting video Human3.6M | Apache-2.0 (pesos); dataset con licencia academica | Hugging Face (espejo no oficial) |
| OpenSTL SimVP | no disponible en la informacion | 4 -> 4 (configuracion Human3.6M) | Forecasting video | Apache-2.0 | Repo OpenSTL |
| PredRNN / ConvLSTM | no disponible en la informacion | variable | Forecasting video | depende de implementacion | Repo OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros ni de rendimiento de los metodos alternativos para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se han re-evaluado, solo se copian de la documentacion.
- El dataset Human3.6M tiene licencia academica propia que puede restringir el uso comercial de modelos entrenados con el; hay que revisar sus terminos antes de cualquier despliegue.
- Modelo de vision especifico para prediccion de fotogramas: no genera texto, no razona, no soporta tool calling ni agentes.
- Resolucion y horizonte fijos: entrada 4 x 3 x 256 x 256 y salida 4 x 3 x 256 x 256; no admite otras resoluciones sin reentrenamiento.
- Riesgo de degradacion en dominios distintos de Human3.6M: el modelo esta entrenado sobre movimiento humano capturado en condiciones concretas y puede generalizar mal a otras escenas.
- No se documentan sesgos especificos, pero al entrenarse con un dataset academico de captura de movimiento puede heredar sesgos de composicion demografica y de escena del corpus original.
- No hay soporte documentado de cuantizacion (GGUF, INT8); el despliegue es en FP32.
- Uso previsto de investigacion; para produccion conviene validar el rendimiento en el dominio objetivo antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_tau_cos_ep50
- Repo benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
