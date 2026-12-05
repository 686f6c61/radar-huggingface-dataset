# dronefreak/OpenSTL-fmnist_simvp_convmixer_one_ep200

## Resumen

OpenSTL SimVP + ConvMixer para Moving Fashion-MNIST es un checkpoint de prediccion video-espaciotemporal entrenado sobre el benchmark Moving Fashion-MNIST, una variante sintetica del conocido dataset Fashion-MNIST en la que los objetos se desplazan a lo largo de la secuencia. El modelo toma 10 fotogramas de entrada de 1x64x64 píxeles y predice los 10 fotogramas siguientes, resolviendo una tarea de forecasting espaciotemporal de corto plazo. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track).

La arquitectura combina SimVP, un modelo de prediccion espacio-temporal basado en un encoder-decoder convolucional con modulos de traslacion temporal, con bloques ConvMixer como extractor de caracteristicas espaciales. Con solo 3,94 millones de parametros y 5,5 GFLOPs, es un modelo muy ligero pensado para investigacion y validacion de metodos, no para produccion a gran escala.

Este repositorio de Hugging Face es un espejo no oficial del checkpoint original `fmnist_simvp_convmixer_one_ep200.pth` publicado en el release `mfmnist-weights` de OpenSTL. Anade pesos en safetensors, un `config.json` con hiperparametros y un cargador (`openstl_hub.py`), manteniendo los ficheros originales sin modificar. Es relevante para quienes quieran reproducir resultados del benchmark OpenSTL sin depender de descargas manuales de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional espacio-temporal) + ConvMixer |
| Parametros totales | 3.936.257 (3,94 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida (1x64x64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch nativo) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion espacio-temporal puramente convolucional que sustituye los componentes recurrentes o basados en atencion por un encoder que comprime la dimension espacial, un modulo de traslacion temporal que modela la evolucion entre fotogramas y un decoder que reconstruye la secuencia futura. En esta variante, los bloques ConvMixer aportan mezcla espacial mediante convoluciones depthwise y pointwise, manteniendo la resolucion y evitando mecanismos de atencion. El resultado es una red compacta de 3,94 M de parametros y 5,5 GFLOPs por inferencia.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre el dataset Moving Fashion-MNIST, sintetizado a partir de Fashion-MNIST (Xiao et al., 2017). La entrada y la salida son tensores de forma 10x1x64x64. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es la simplicidad arquitectonica: un baseline convolucional eficiente que compite con metodos recurrentes y transformer en tareas de prediccion video.

## Capacidades

- Prediccion de fotogramas futuros: dado un tensor de 10 fotogramas en escala de grises de 64x64, genera los 10 fotogramas siguientes.
- Forecasting espaciotemporal de corto plazo sobre secuencias sinteticas de objetos en movimiento.
- Inferencia determinista y reproducible: la salida es un tensor continuo de la misma forma que la entrada.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues ni de texto.
- Sin modo thinking, vision general, audio ni otras modalidades.
- Entrenado especificamente sobre Moving Fashion-MNIST; su generalizacion a otros dominios no esta documentada.

## Casos de uso

- Reproduccion de benchmarks academicos: permite replicar la fila "200 epoch" de la tabla de resultados de OpenSTL sobre Moving Fashion-MNIST con carga estricta desde safetensors, util para comparar nuevas arquitecturas contra este baseline.
- Docencia e investigacion en prediccion video: por su tamano reducido (3,94 M de parametros) sirve como ejemplo didactico de SimVP + ConvMixer y de pipelines de forecasting espaciotemporal.
- Pruebas de integracion en pipelines de vision: al ser un modelo ligero con salida tensorial fija, encaja en tests unitarios y de regresion de codigo de prediccion video.
- Prototipado de sistemas de prediccion de movimiento: util para validar la viabilidad de un enfoque convolucional antes de escalar a datasets reales como KTH, Human3.6M o WeatherBench.
- Experimentos de eficiencia: con 5,5 GFLOPs y 658 FPS reportados, sirve para medir latencia en hardware modesto y comparar con metodos mas pesados.
- Generacion de visualizaciones comparativas: el repo incluye un GIF de comparacion entre ground truth y prediccion que puede reutilizarse en articulos o demos.
- Base para fine-tuning en dominios sinteticos similares: al estar en safetensors y con licencia Apache-2.0, puede adaptarse a otros datasets de movimiento con la misma forma de entrada.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 200 epocas (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 3,9 M | 5,5 G | 658 | 31,21 | 115,74 | 0,8709 | 21,71 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ocupa aproximadamente 16 MB en fp32 (3,94 M de parametros) y la entrada/salida son tensores pequenos (10x1x64x64).
- GPU recomendadas: cualquier GPU moderna sirve; se ha verificado un forward pass en CPU. Para reproducir los 658 FPS reportados se recomienda una GPU dedicada (por ejemplo, RTX 3090, RTX 4090, A100 o H100).
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; el repo incluye `openstl_hub.py` para carga via `huggingface_hub`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 658 FPS reportados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvMixer (este) | 3,94 M | 10 -> 10 frames, 1x64x64 | Moving Fashion-MNIST | Apache-2.0 | Hugging Face (espejo) |
| SimVP baseline (OpenSTL) | no disponible en esta ficha | 10 -> 10 frames | Moving Fashion-MNIST | Apache-2.0 | GitHub OpenSTL |
| PredRNN / ConvLSTM (OpenSTL) | no disponible en esta ficha | 10 -> 10 frames | Moving Fashion-MNIST | Apache-2.0 | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estos metodos para el mismo checkpoint; la documentacion de OpenSTL contiene la tabla completa del benchmark, pero no se ha incluido aqui.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto ni responde a instrucciones; no debe presentarse como un modelo de lenguaje.
- Entrenado exclusivamente sobre Moving Fashion-MNIST sintetico; el rendimiento en datasets reales (trafico, clima, video natural) no esta validado.
- Resolucion fija de 64x64 y secuencia fija de 10 fotogramas; no admite entradas de otra forma sin reentrenamiento.
- Sesgos: al derivarse de Fashion-MNIST, hereda las limitaciones y posibles sesgos de representacion de ese dataset (clases de ropa, imagenes en escala de grises).
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenarios fuera de distribucion.
- Licencia Apache-2.0 permite uso comercial del codigo y los pesos, pero los datos de entrenamiento (Fashion-MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas, solo se ha verificado la carga estricta y el forward pass en CPU.
- Requiere `timm<=0.6.11` y OpenSTL v0.3.0; versiones mas recientes pueden romper la compatibilidad del cargador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_convmixer_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
