# dronefreak/OpenSTL-fmnist_simvp_moganet_one_ep200

## Resumen

OpenSTL-fmnist_simvp_moganet_one_ep200 es un checkpoint de prediccion espacio-temporal (spatiotemporal forecasting) entrenado sobre el benchmark Moving Fashion-MNIST. Implementa la combinacion SimVP + MogaNet dentro del framework OpenSTL, un banco de pruebas de aprendizaje predictivo espacio-temporal publicado en el track Datasets and Benchmarks de NeurIPS 2023 por el CAIRI AI Lab de la Westlake University.

El modelo no es un modelo de lenguaje: es una red convolucional de prediccion de video que recibe 10 fotogramas consecutivos de 64x64 en escala de grises (1 canal) y genera los 10 fotogramas siguientes. SimVP aporta el esquema de traduccion extremo a extremo sin recurrencia explicita, mientras que MogaNet actua como extractor de caracteristicas con agregacion espacial y de canal.

Es relevante como referencia reproducible para investigacion en prediccion de video y series temporales de imagenes: el checkpoint procede de la release oficial `mfmnist-weights` de OpenSTL y este repositorio es un espejo no oficial con copia bit a bit en safetensors, configuracion y cargador incluidos. Con 46,8 M de parametros y 16,5 GFLOPs por muestra, es ligero y ejecutable en CPU para validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + MogaNet (red convolucional espacio-temporal, sin recurrencia) |
| Parametros totales | 46.793.961 (46,8 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (solo pesos en FP32 safetensors y checkpoint .pth) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs | 16,5 G |
| FPS | 255 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura combina el esquema SimVP (SimVP: Simpler yet Better Video Prediction), que sustituye los modulos recurrentes por un encoder, un translator y un decoder convolucionales que procesan la secuencia completa de forma conjunta, con MogaNet como bloque de extraccion de caracteristicas. MogaNet emplea agregacion multiorden de informacion espacial y de canal, lo que mejora la representacion de patrones locales en imagenes pequenas como las de este benchmark.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving Fashion-MNIST, un conjunto sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las prendas se desplazan por el plano de la imagen. No se documenta en la informacion disponible el numero de tokens ni el uso de RLHF/DPO, algo que no aplica a este tipo de modelo. El checkpoint procede de la release oficial `mfmnist-weights` de OpenSTL y el espejo verifica carga estricta y forward en CPU con OpenSTL v0.3.0, aunque las metricas no se han reevaluado.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en resolucion 64x64 y un canal.
- Prediccion espacio-temporal de series de imagenes (spatiotemporal forecasting) sobre datos tipo Moving Fashion-MNIST.
- Inferencia por lotes en CPU y GPU con PyTorch; el forward es determinista con `torch.no_grad()`.
- Carga reproducible mediante `openstl_hub.load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline SimVP + MogaNet para comparar nuevas variantes de arquitectura sobre Moving Fashion-MNIST con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Validacion de pipelines de OpenSTL: el cargador `openstl_hub.py` permite comprobar que una instalacion de OpenSTL v0.3.0 funciona correctamente con una carga estricta de pesos.
- Docencia y demostraciones: el modelo es lo bastante pequeno (46,8 M de parametros) para ejecutarse en un portatil y mostrar visualmente la diferencia entre fotogramas reales y predichos.
- Pruebas de reproduccion cientifica: al ser una copia bit a bit del checkpoint oficial, sirve para verificar resultados publicados sin depender de la release de GitHub.
- Prototipado de seguimiento de objetos sinteticos: modelar el desplazamiento de siluetas de prendas en secuencias de bajo coste computacional.
- Benchmarking de hardware: con 16,5 GFLOPs y 255 FPS reportados, es util para medir throughput de GPU o CPU en cargas de vision de baja resolucion.
- Integracion en pipelines de investigacion con Hugging Face Hub: descarga y carga programatica mediante `hf_hub_download` y `safetensors`.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no reevaluados en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 46,8 M | 16,5 G | 255 | 25,14 | 99,69 | 0,8960 | 22,73 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un lote de una muestra (10 x 1 x 64 x 64 de entrada); el modelo completo ocupa unos 187 MB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; funciona sin problema en RTX 3060, RTX 4090, A100 o H100, aunque el modelo es demasiado pequeno para aprovechar GPUs de gama alta.
- Cabe en cualquier GPU de consumo e incluso en CPU: la model card verifica un forward en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 255 FPS reportados en la documentacion de OpenSTL (hardware no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MogaNet (este) | 46,8 M | 10 → 10 fotogramas 64x64 | Prediccion video Moving FMNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP (original, Tan et al.) | no disponible en la informacion | variable | Prediccion video general | Apache-2.0 (OpenSTL) | GitHub OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | variable | Prediccion video | Apache-2.0 (OpenSTL) | GitHub OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a estos metodos.

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- Entrenado exclusivamente sobre Moving Fashion-MNIST sintetico; no generaliza a video real ni a otras resoluciones o numero de canales.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no admite contextos variables.
- Resolucion limitada a 64x64 en escala de grises, insuficiente para aplicaciones de produccion con video real.
- Riesgo de desviacion acumulada en predicciones largas: al no ser autoregresivo, no puede extenderse mas alla de los 10 fotogramas sin tecnicas externas.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y las metricas no se han reevaluado en este repositorio.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (Fashion-MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- No se documentan sesgos especificos, pero al derivar de Fashion-MNIST hereda las limitaciones de representatividad de ese conjunto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_moganet_one_ep200
- Repositorio benchmark agregado: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- GIF de demostracion: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_moganet_one_ep200/resolve/main/assets/moving_fashionmnist_SimVP_MogaNet.gif
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
