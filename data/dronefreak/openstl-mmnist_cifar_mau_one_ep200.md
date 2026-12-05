# dronefreak/OpenSTL-mmnist_cifar_mau_one_ep200

## Resumen

OpenSTL-mmnist_cifar_mau_one_ep200 es un checkpoint de prediccion espacio-temporal (spatiotemporal forecasting) entrenado con el metodo MAU (Motion-Aware Unit) dentro del framework OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal publicado en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo no es un LLM ni un modelo de lenguaje: es una red neuronal convolucional/recurrente especializada en predecir los siguientes 10 fotogramas de una secuencia de video sintetica de 10 fotogramas de entrada, con resolucion 64x64 y 3 canales RGB, sobre el benchmark Moving MNIST-CIFAR.

El checkpoint lo publica el usuario `dronefreak` como espejo no oficial del peso original `mmnist_cifar_mau_one_ep200.pth` de la release `mmnist-cifar-weights` del repositorio oficial de OpenSTL (CAIRI AI Lab, Westlake University). El autor acredita a los autores originales y distribuye el modelo bajo licencia Apache-2.0. El modelo tiene 4.483.864 parametros (4.48M), un coste de 17.8 GFLOPs por inferencia y una tasa de 201 FPS segun la documentacion de OpenSTL.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigacion en prediccion de video, como baseline en comparaciones de metodos espacio-temporales y como ejemplo didactico de como cargar un checkpoint OpenSTL con safetensors y la API de Hugging Face. No esta pensado para generacion de texto, codigo, vision general ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MAU (Motion-Aware Unit) sobre backbone convolucional/recurrente, implementacion de OpenSTL |
| Parametros totales | 4.483.864 (4.48M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 3 x 64 x 64 → 10 x 3 x 64 x 64 |
| FLOPs | 17.8G por inferencia |
| FPS | 201 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Framework | PyTorch, OpenSTL v0.3.0, timm<=0.6.11 |

## Arquitectura y entrenamiento

MAU (Motion-Aware Unit) es un modulo disenado para modelar el movimiento en secuencias de video combinando informacion espacial y temporal. En OpenSTL se implementa como una red que procesa los 10 fotogramas de entrada y genera los 10 fotogramas siguientes mediante operaciones convolucionales y de agregacion temporal. El checkpoint tiene 4.48M parametros y consume 17.8 GFLOPs por inferencia, lo que lo situa en la gama muy ligera de modelos de prediccion de video.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre el benchmark Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL a partir de digitos MNIST y imagenes CIFAR-10. No se dispone de informacion sobre el numero exacto de tokens o muestras, la composicion detallada del dataset ni sobre el uso de RLHF/DPO (no aplica en este dominio). El autor del espejo no re-evaluo las metricas: los resultados publicados provienen de la documentacion de OpenSTL. La unica innovacion tecnica destacable es la propia integracion de MAU en el ecosistema OpenSTL y la conversion bit-exacta a safetensors con carga estricta verificada en CPU.

## Capacidades

- Prediccion de los 10 fotogramas siguientes a partir de 10 fotogramas de entrada en resolucion 64x64 y 3 canales.
- Modelado de movimiento y dinamica temporal en secuencias sinteticas de digitos y objetos CIFAR-10.
- Inferencia en CPU y GPU con la API `_predict` de OpenSTL.
- Carga estricta desde safetensors o desde el `.pth` original.
- No soporta tool calling, function calling ni agentes.
- No soporta generacion de texto, codigo, matematicas ni vision general.
- No tiene capacidades multilingues (no procesa lenguaje).
- No dispone de thinking mode, vision general, audio ni otras capacidades especiales fuera de la prediccion de video.

## Casos de uso

- Baseline reproducible en investigacion de prediccion de video: sirve para comparar nuevos metodos espacio-temporales contra MAU en Moving MNIST-CIFAR con las mismas metricas (MSE, MAE, SSIM, PSNR) y el mismo protocolo de 10 a 10 fotogramas.
- Docencia y formacion: ejemplo minimo para explicar como cargar un checkpoint OpenSTL con `openstl_hub.load_openstl`, reconstruir la arquitectura desde el log y ejecutar un forward pass en CPU.
- Validacion de pipelines de conversion a safetensors: el autor verifico round-trip bit-exacto y carga estricta, por lo que es util como caso de prueba de herramientas de conversion y serializacion de pesos.
- Pruebas de integracion de OpenSTL v0.3.0: permite verificar que la instalacion del framework, la version de timm y las dependencias funcionan correctamente antes de entrenar modelos propios.
- Experimentos de prediccion de movimiento en secuencias sinteticas: util para estudiar el comportamiento de MAU ante objetos en movimiento con fondos variables (digitos MNIST sobre imagenes CIFAR-10).
- Referencia para ablation studies: al ser un checkpoint ligero (4.48M parametros, 17.8 GFLOPs), permite medir el impacto de cambios en el dataset o en el schedule sin incurrir en costes de computo elevados.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 4.5M | 17.8G | 201 | 58.84 | 255.76 | 0.9408 | 24.19 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos de OpenSTL sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en fp32 dado el tamano del modelo (4.48M parametros) y la resolucion de entrada (10 x 3 x 64 x 64).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU sin problema.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos con poca memoria.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm<=0.6.11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: 201 FPS segun la documentacion de OpenSTL, con 17.8 GFLOPs por inferencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints OpenSTL (PredRNN, SimVP, ConvLSTM, etc.) sobre el mismo benchmark que permitan una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo no linguistico: no genera texto, codigo ni respuestas; cualquier uso en esos dominios es inadecuado.
- Entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real ni a otros dominios sin reentrenamiento.
- Resolucion fija de 64x64 y ventana fija de 10 a 10 fotogramas; no admite otras configuraciones sin cambios en la arquitectura.
- Riesgo de alucinacion entendido como predicciones fisicamente implausibles en secuencias fuera de distribucion.
- El autor del espejo no re-evaluo las metricas; los valores publicados provienen de la documentacion de OpenSTL y podrian no coincidir con una evaluacion independiente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse mediante discussion en el repositorio.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios terminos que pueden restringir algunos usos.
- El modelo depende de OpenSTL v0.3.0 y timm<=0.6.11; versiones mas recientes pueden romper la carga estricta.
- No se dispone de informacion sobre sesgos, ya que el modelo no procesa lenguaje ni datos personales.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_mau_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
