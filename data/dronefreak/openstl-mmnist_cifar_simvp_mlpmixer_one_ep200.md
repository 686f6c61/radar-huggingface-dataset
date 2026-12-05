# dronefreak/OpenSTL-mmnist_cifar_simvp_mlpmixer_one_ep200

## Resumen

OpenSTL SimVP + MLP-Mixer para Moving MNIST-CIFAR es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST-CIFAR, que combina digitos de MNIST con imagenes de CIFAR-10 como fondo. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del proyecto OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). El repositorio de Hugging Face es un espejo no oficial creado por el usuario dronefreak, con una copia bit a bit en safetensors del peso original `.pth` publicado en el release `mmnist-cifar-weights` del repositorio de GitHub de OpenSTL.

El modelo resuelve una tarea concreta de forecasting de video: dado un clip de 10 fotogramas de 3 x 64 x 64 píxeles, predice los 10 fotogramas siguientes. No es un modelo de lenguaje ni un modelo generativo de propósito general; es un checkpoint de investigación para evaluar metodos de prediccion espacio-temporal. Su relevancia es la de servir como referencia reproducible del metodo SimVP combinado con MLP-Mixer en el benchmark Moving MNIST-CIFAR, con un tamaño de 38,19 millones de parametros y un coste computacional de 14,7 GFLOPs por muestra.

La arquitectura es un encoder-decoder convolucional de tipo SimVP en el que el modulo de traduccion entre encoder y decoder se sustituye por bloques MLP-Mixer. Se entreno durante 200 epocas con un scheduler OneCycle. El checkpoint se publica con licencia Apache-2.0 y esta pensado para su uso con la version v0.3.0 del repositorio OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con modulo de traduccion basado en MLP-Mixer |
| Parametros totales | 38.193.731 (38,19 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 3 canales x 64 x 64 píxeles |
| Tipos de cuantizacion | no disponible; el checkpoint se distribuye en precision de entrenamiento (safetensors y .pth) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_cifar_simvp_mlpmixer_one_ep200.pth`) |
| FLOPs | 14,7 GFLOPs |
| Resolucion de entrada/salida | 10 x 3 x 64 x 64 (entrada) y 10 x 3 x 64 x 64 (salida) |
| Epocas de entrenamiento | 200, con scheduler OneCycle |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion espacio-temporal que prescinde de modulos recurrentes o de atencion complejos: un encoder convolucional comprime cada fotograma de entrada, un modulo de traduccion modela la evolucion temporal en el espacio latente y un decoder convolucional reconstruye los fotogramas futuros. En esta variante, el modulo de traduccion se implementa con bloques MLP-Mixer, que alternan mezclas de tokens (parches espaciales) y mezclas de canales mediante perceptrones multicapa, sin convoluciones ni atencion en esa etapa. El resultado es un modelo relativamente ligero y rapido: 38,19 M de parametros y 14,7 GFLOPs, con 334 FPS reportados en la documentacion de OpenSTL.

El entrenamiento se realizo sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL a partir de digitos de MNIST compuestos sobre imagenes de CIFAR-10. El modelo se entreno durante 200 epocas con un scheduler OneCycle. La model card no detalla el numero total de tokens ni la composicion exacta del dataset, ni menciona tecnicas de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion tecnica principal es la sustitucion del modulo de traduccion de SimVP por MLP-Mixer, que reduce la complejidad frente a alternativas con atencion y mantiene un rendimiento competitivo en el benchmark.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados de 3 x 64 x 64 píxeles.
- Forecasting espacio-temporal: modela la evolucion conjunta de contenido y fondo en secuencias sinteticas con objetos en movimiento.
- Inferencia determinista: produce una unica prediccion por entrada, sin muestreo estocastico.
- Ejecucion en CPU y GPU: el forward pass funciona en CPU con OpenSTL v0.3.0, segun la verificacion del autor del espejo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del procesamiento de video.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.py` y evaluar MSE, MAE, SSIM y PSNR sobre el split de test de Moving MNIST-CIFAR para comparar con otros metodos del benchmark.
- Baseline en investigacion de prediccion espacio-temporal: usar el modelo como referencia SimVP + MLP-Mixer al proponer nuevas arquitecturas o modulos de traduccion.
- Pruebas de integracion de OpenSTL: validar pipelines de entrenamiento, evaluacion y visualizacion con un checkpoint conocido y metricas publicadas.
- Demostraciones de forecasting de video: generar GIFs comparativos entre ground truth y prediccion para material docente o divulgativo sobre aprendizaje predictivo.
- Estudio de arquitecturas sin atencion: analizar el comportamiento de MLP-Mixer como modulo temporal frente a alternativas convolucionales o Transformer en tareas de prediccion de video.
- Experimentos de eficiencia: medir latencia y throughput (334 FPS reportados) en distintas GPUs para caracterizar el coste de SimVP + MLP-Mixer en produccion de investigacion.
- Prototipado de sistemas de prediccion de movimiento en entornos controlados: usar el modelo como componente de un pipeline mayor para probar la interfaz de entrada/salida antes de sustituirlo por un modelo entrenado con datos reales.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 38,2 M | 14,7 G | 334 | 57,03 | 206,46 | 0,9446 | 24,34 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch de 1 (38,19 M de parametros, aproximadamente 153 MB de pesos, mas activaciones de 10 x 3 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GTX 1650, RTX 3050, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre OpenSTL v0.3.0 con PyTorch y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 334 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + MLP-Mixer (este) | 38,19 M | 10 x 3 x 64 x 64 | MSE 57,03; SSIM 0,9446; PSNR 24,34 | Apache-2.0 | Hugging Face (espejo) y release de GitHub |
| SimVP (variante convolucional estandar) | no disponible en la informacion | 10 x 3 x 64 x 64 | no disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |
| Otros metodos del benchmark OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 10 x 3 x 64 x 64 | no disponible en la informacion | Apache-2.0 | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de otros metodos sobre Moving MNIST-CIFAR para esta ficha.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo de lenguaje ni un generador de video de propósito general; su uso esta acotado a prediccion espacio-temporal sobre secuencias de 64 x 64 píxeles.
- Dominio sintetico: entrenado exclusivamente con Moving MNIST-CIFAR, generado a partir de MNIST y CIFAR-10; no se espera generalizacion a video real sin reentrenamiento.
- Entrada fija: requiere exactamente 10 fotogramas de 3 x 64 x 64 píxeles; no admite resoluciones ni longitudes variables sin adaptacion.
- Riesgo de alucinacion: como modelo predictivo determinista, puede generar fotogramas plausibles pero incorrectos cuando la dinamica del objeto se sale de la distribucion de entrenamiento.
- Sesgos: hereda los sesgos de los datasets MNIST y CIFAR-10 (digitos manuscritos y clases de objetos de CIFAR-10), aunque el impacto practico es limitado por el caracter sintetico de la tarea.
- Licencia: Apache-2.0 permite uso comercial del codigo y los pesos, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos que pueden restringir ciertos usos.
- Espejo no oficial: el repositorio no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Compatibilidad: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta del checkpoint.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_mlpmixer_one_ep200
- Repositorio del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST-CIFAR: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
