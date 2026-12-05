# dronefreak/OpenSTL-mmnist_cifar_convlstm_one_ep200

## Resumen

OpenSTL ConvLSTM para Moving MNIST-CIFAR es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving MNIST-CIFAR, dentro del marco OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es una red convolucional recurrente (ConvLSTM) que, dada una secuencia de 10 fotogramas de 64x64 píxeles con 3 canales, predice los 10 fotogramas siguientes. El repositorio es un espejo no oficial del peso `mmnist_cifar_convlstm_one_ep200.pth` publicado en el release `mmnist-cifar-weights` del proyecto OpenSTL, convertido a safetensors con verificacion bit a bit.

El modelo resuelve el problema de forecasting video sintetico: aprender a continuar trayectorias de digitos MNIST superpuestos sobre fondos CIFAR-10. Con 15,50 millones de parametros y 58,8 GFLOPs por inferencia, es un modelo pequeno pensado como referencia reproducible de la familia ConvLSTM dentro del benchmark OpenSTL, no como sistema de produccion.

Es relevante ahora porque OpenSTL se ha consolidado como benchmark de referencia para aprendizaje predictivo espacio-temporal (NeurIPS 2023 Datasets and Benchmarks Track), y este checkpoint permite reproducir la linea base ConvLSTM sin depender del release de GitHub. La ficha describe exclusivamente el artefacto publicado; las metricas provienen de la documentacion de OpenSTL y no han sido re-evaluadas por el autor del espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (re-implementacion de OpenSTL, encoder-decoder recurrente convolucional) |
| Parametros totales | 15.497.216 (15,50 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (10 x 3 x 64 x 64); salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_cifar_convlstm_one_ep200.pth`) |
| FLOPs por inferencia | 58,8 G |
| FPS medidos | 113 |
| Entrada / salida | `10 x 3 x 64 x 64` in, `10 x 3 x 64 x 64` out |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones lineales de una LSTM por convoluciones, de modo que el estado oculto conserva estructura espacial. El checkpoint sigue la implementacion de OpenSTL, que envuelve la celda ConvLSTM en un esquema de prediccion secuencia a secuencia: codifica los 10 fotogramas observados en el estado recurrente y decodifica 10 fotogramas futuros. La forma de entrada y salida es fija (`10 x 3 x 64 x 64`), por lo que no admite resoluciones o longitudes arbitrarias sin reentrenamiento o adaptacion.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL combinando digitos MNIST en movimiento con imagenes de fondo de CIFAR-10. El repositorio incluye el log de entrenamiento original (`mmnist_cifar_convlstm_one_ep200.log`) y un `config.json` con los hiperparametros registrados. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un modelo puramente supervisado con perdida de reconstruccion espacio-temporal. La innovacion tecnica relevante es la propia reimplementacion unificada de OpenSTL, que permite cargar el checkpoint con `strict=True` sobre la version v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados de 64x64.
- Forecasting espacio-temporal en dominios sinteticos con objetos en movimiento y fondos texturizados.
- Reconstruccion de trayectorias de digitos superpuestos sobre imagenes CIFAR-10.
- Inferencia por lotes en CPU y GPU mediante el loader `openstl_hub.py` incluido.
- Carga estricta de pesos verificada contra el `.pth` original con round trip safetensors bit a bit.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, de vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Reproduccion de la linea base ConvLSTM de OpenSTL: sirve para validar pipelines de evaluacion y comparar metodos espacio-temporales sobre Moving MNIST-CIFAR sin descargar el release de GitHub.
- Docencia e investigacion en prediccion de video: modelo pequeno (15,5 M de parametros) que cabe en cualquier GPU y permite experimentar con arquitecturas recurrentes convolucionales en horas.
- Pruebas de integracion de infraestructura de inferencia: con 58,8 GFLOPs y 113 FPS es util como carga de trabajo ligera para validar servidores de inferencia o benchmarks de throughput.
- Desarrollo de metricas de evaluacion: permite ejercitar calculos de MSE, MAE, SSIM y PSNR sobre secuencias sinteticas con valores de referencia publicados.
- Prototipado de sistemas de forecasting fisico simplificado: el patron entrada 10 fotogramas / salida 10 fotogramas se traslada a dominios como trafico, clima o sensores una vez reentrenado.
- Verificacion de conversiones de formato: el repositorio incluye comprobaciones de SHA-256 y carga estricta, util como ejemplo de pipeline `.pth` a safetensors reproducible.
- Baseline en cursos de deep learning generativo: la tarea Moving MNIST-CIFAR es visualmente interpretable y el modelo es lo bastante pequeno para entrenar desde cero en una sola GPU consumer.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el checkpoint de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 15,5 M | 58,8 G | 113 | 73,31 | 338,56 | 0,9204 | 23,09 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos de OpenSTL (PredRNN, SimVP, MIM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote pequeno (15,5 M de parametros, aproximadamente 62 MB de pesos, mas activaciones de 10 x 3 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problema para inferencia puntual.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) e incluso en iGPU modernas con suficiente memoria compartida.
- Despliegue: no es compatible con vLLM, TGI, llama.cpp u Ollama, que estan orientados a modelos de lenguaje. La via soportada es PyTorch nativo con el loader `openstl_hub.py` y OpenSTL v0.3.0.
- Throughput de referencia: 113 FPS segun la documentacion de OpenSTL (hardware no especificado en la informacion disponible).
- Dependencias: `timm<=0.6.11`, `huggingface_hub`, `safetensors` y el repositorio OpenSTL en la rama `OpenSTLv0.3.0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (ConvLSTM, 200 ep) | 15,5 M | 10 x 3 x 64 x 64 | Moving MNIST-CIFAR 10 a 10 | Apache-2.0 | Hugging Face (espejo no oficial) |
| ConvLSTM original (Shi et al.) | no disponible | variable | precipitacion nowcasting | codigo de referencia | implementaciones de terceros |
| Otros metodos OpenSTL (PredRNN, SimVP, MIM) | no disponible en esta ficha | 10 x 3 x 64 x 64 | mismo benchmark | Apache-2.0 | release `mmnist-cifar-weights` de OpenSTL |

No se dispone de datos numericos comparativos de estos metodos en la informacion proporcionada; para una comparacion rigurosa conviene consultar la tabla completa del paper OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Modelo de vision especializado: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Entrada y salida de forma fija: solo acepta secuencias de 10 fotogramas de 64x64 con 3 canales; no generaliza a otras resoluciones o longitudes sin reentrenar.
- Entrenado exclusivamente sobre datos sinteticos (Moving MNIST-CIFAR); el rendimiento en video real no esta caracterizado y probablemente sea pobre.
- Metricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR proceden de la documentacion de OpenSTL y el autor del espejo no los ha verificado.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; pueden solicitar cambios o retirada.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (MNIST y CIFAR-10) tienen sus propios terminos, que pueden restringir algunos usos.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles: el modelo puede generar trayectorias incoherentes cuando los objetos se solapan o salen del marco.
- Sin soporte documentado de cuantizacion ni de aceleradores de inferencia tipo TensorRT; el despliegue eficiente requiere trabajo adicional.
- ConvLSTM es una reimplementacion de OpenSTL de un metodo de terceros; conviene citar tambien el paper original de ConvLSTM ademas del paper de OpenSTL.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_convlstm_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
