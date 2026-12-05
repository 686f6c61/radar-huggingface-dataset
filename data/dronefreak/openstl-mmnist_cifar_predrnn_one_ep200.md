# dronefreak/OpenSTL-mmnist_cifar_predrnn_one_ep200

## Resumen

OpenSTL PredRNN para Moving MNIST-CIFAR es un checkpoint de investigacion para prediccion espacio-temporal de video, no un modelo de lenguaje. Lo publica el usuario dronefreak como espejo no oficial del peso `mmnist_cifar_predrnn_one_ep200.pth` incluido en la release `mmnist-cifar-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo toma 10 fotogramas de entrada de 3x64x64 y predice los 10 siguientes.

La arquitectura es PredRNN, una red recurrente espacio-temporal con celdas ST-LSTM que propagan estado tanto en el eje temporal como en el espacial. El checkpoint tiene 24.559.616 parametros en safetensors (frente a los 23,8M que declara la documentacion de OpenSTL, discrepancia advertida por el propio autor del espejo) y se entreno durante 200 epocas con schedule OneCycle sobre el benchmark sintetico Moving MNIST-CIFAR, generado combinando digitos de MNIST con imagenes de CIFAR-10.

Su relevancia es acotada: sirve como referencia reproducible para comparar metodos de prediccion espacio-temporal dentro del benchmark OpenSTL, no como modelo listo para produccion. No procesa texto, no tiene tokenizador ni ventana de contexto linguistico, y su dominio de aplicacion se limita a secuencias sinteticas de 64x64 pixeles. Es util para investigadores que quieran validar implementaciones de PredRNN o reproducir las metricas publicadas sin depender del `.pth` original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espacio-temporal con celdas ST-LSTM) |
| Parametros totales | 24.559.616 (safetensors); 23,8M segun la documentacion de OpenSTL |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x64x64 |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y `.pth` en fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Entrada / salida | 10 x 3 x 64 x 64 → 10 x 3 x 64 x 64 |
| FLOPs | 116,0G |
| FPS | 54 |
| Epocas de entrenamiento | 200, schedule OneCycle |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

PredRNN es una red recurrente espacio-temporal en la que cada celda ST-LSTM mantiene dos estados: uno temporal, que se propaga entre pasos de tiempo, y otro espacial, que se propaga verticalmente entre capas dentro del mismo paso. Esa doble memoria permite modelar dependencias de corto y largo plazo en secuencias de video sin recurrir a atencion. OpenSTL reimplementa el metodo original de otro grupo de investigacion, por lo que la autoria intelectual del diseno corresponde a los autores de PredRNN y la implementacion concreta al CAIRI AI Lab.

El entrenamiento se realizo sobre Moving MNIST-CIFAR, un dataset sintetico que OpenSTL genera combinando digitos en movimiento de MNIST con imagenes de fondo de CIFAR-10. El checkpoint corresponde a 200 epocas con schedule OneCycle. No se documentan en la informacion disponible el numero exacto de tokens ni de muestras, la composicion detallada del dataset, ni si hubo refinamiento posterior tipo RLHF o DPO (no aplicable en un modelo de vision de este tipo). Tampoco se describe ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de fotogramas futuros: dado un bloque de 10 fotogramas de 3x64x64, genera los 10 siguientes.
- Modelado espacio-temporal: captura movimiento y apariencia en secuencias sinteticas de digitos sobre fondos CIFAR-10.
- Reconstruccion y forecasting de video a corto plazo en resolucion baja.
- Inferencia en CPU verificada por el autor del espejo (forward pass estricto con OpenSTL v0.3.0).
- Carga estricta desde safetensors con round trip bit-exacto respecto al `.pth` original.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision de alta resolucion, audio ni generacion de texto.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con `openstl_hub.py` y comparar MSE, MAE, SSIM y PSNR frente a otros metodos de OpenSTL sobre Moving MNIST-CIFAR, sin depender del `.pth` original.
- Validacion de implementaciones de PredRNN: comprobar que una reimplementacion propia produce predicciones equivalentes usando este peso como referencia bit-exacta.
- Docencia en vision por computador: ilustrar prediccion espacio-temporal con un modelo pequeno (24,56M de parametros) que cabe en cualquier equipo y se ejecuta en CPU.
- Pruebas de pipelines de inferencia: integrar el modelo en un script de evaluacion para medir latencia y throughput (54 FPS de referencia) en hardware concreto.
- Investigacion de forecasting de video a corto plazo: usar el modelo como linea base para experimentos con datasets sinteticos similares antes de escalar a datos reales.
- Verificacion de integridad de artefactos: emplear la copia safetensors para auditar que un pipeline de carga produce resultados identicos al peso PyTorch original.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL, no re-medidos por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 23,8M | 116,0G | 54 | 50,09 | 225,04 | 0,9499 | 24,90 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark OpenSTL para esta misma fila.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para una muestra de 10 fotogramas de 3x64x64; el checkpoint ocupa unos 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo, incluida una GTX 1650 o una iGPU con soporte CUDA; tambien se ha verificado inferencia en CPU.
- Opciones de despliegue: script Python con PyTorch y OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 54 FPS de referencia segun la documentacion de OpenSTL, sin especificar el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN (este) | 24,56M | 10 x 3 x 64 x 64 | MSE 50,09; SSIM 0,9499; PSNR 24,90 | Apache-2.0 | Hugging Face (espejo) y release de OpenSTL |
| Otros metodos de OpenSTL (p. ej. SimVP, ConvLSTM) | no disponible en la informacion | no disponible | no disponible | Apache-2.0 | Repo OpenSTL |
| PredRNN original (autores del metodo) | no disponible en la informacion | no disponible | no disponible | no disponible | Publicacion original |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Dominio muy restringido: solo funciona con secuencias sinteticas de 3x64x64 y 10 fotogramas de entrada; no generaliza a video real de otra resolucion o duracion sin reentrenamiento.
- Discrepancia de parametros: la documentacion de OpenSTL declara 23,8M y el checkpoint real tiene 24,56M, lo que puede invalidar comparaciones estrictas con la tabla publicada.
- Metricas no re-medidas: el autor del espejo advierte que no re-evaluo MSE, MAE, SSIM ni PSNR; solo verifico la carga estricta y el forward pass.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y PredRNN es a su vez una reimplementacion de un metodo de otro grupo.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos, que pueden restringir algunos usos.
- Riesgo de alucinacion en el sentido de predicciones visuales plausibles pero incorrectas: el modelo genera fotogramas futuros que pueden divergir de la realidad, especialmente en horizontes largos.
- Sin soporte de cuantizacion documentado ni tooling de despliegue estandar; requiere el repositorio OpenSTL y `timm<=0.6.11`.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_predrnn_one_ep200
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Release de pesos original: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
