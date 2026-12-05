# dronefreak/OpenSTL-mmnist_phydnet_one_ep200

## Resumen

Este repositorio contiene un checkpoint del modelo PhyDNet entrenado sobre el benchmark Moving MNIST dentro del framework OpenSTL, un conjunto de referencia para aprendizaje predictivo espaciotemporal publicado en el track de Datasets and Benchmarks de NeurIPS 2023. No es un modelo de lenguaje: es una red neuronal convolucional recurrente disenada para predecir los siguientes fotogramas de una secuencia de video a partir de los fotogramas observados. En concreto, recibe 10 fotogramas de 64x64 en escala de grises y genera los 10 fotogramas siguientes.

El modelo lo desarrollan los autores de OpenSTL (CAIRI AI Lab, Westlake University) como reimplementacion del metodo PhyDNet original; este repositorio es un espejo no oficial publicado por el usuario dronefreak que anade pesos en safetensors, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`). El checkpoint original `mmnist_phydnet_one_ep200.pth` se mantiene sin cambios y se verifica que la conversion a safetensors es bit-exacta.

Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion de video y como ejemplo de empaquetado de pesos en safetensors para modelos no lingueisticos. No esta pensado para tareas generativas de texto ni para uso en produccion general. El modelo card declara 3,09 M de parametros, mientras que los tensores en safetensors suman 5.830.763 parametros, una discrepancia que conviene tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PhyDNet (CNN recurrente con rama fisica de dinamica latente), reimplementada en OpenSTL |
| Parametros totales | 3,09 M segun model card; 5.830.763 segun tensores safetensors |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada fija de 10 fotogramas (10 x 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

PhyDNet combina una red convolucional recurrente con una rama de "dinamica fisica" que descompone la representacion latente en un componente de dinamica aprendida y otro de residuo, lo que le permite modelar la evolucion temporal de la escena. En OpenSTL se reimplementa esta arquitectura para el benchmark de prediccion espaciotemporal, con entrada de 10 fotogramas y salida de 10 fotogramas de 64x64 en un canal.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se desplazan por el encuadre (Srivastava et al., ICML 2015). No se documenta en la informacion disponible el numero de tokens ni el uso de RLHF o DPO, que no aplican a este tipo de modelo. La innovacion destacable es la separacion entre dinamica fisica y residuo aprendido, y el empaquetado reproducible del checkpoint con verificacion bit-exacta de la conversion a safetensors.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 observados, en 64x64 y escala de grises.
- Modelado de movimiento y trayectorias simples de objetos sobre fondo estatico (Moving MNIST).
- Inferencia determinista por lotes con `_predict` sobre tensores de entrada en el rango [0, 1].
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo de razonamiento, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con `openstl_hub.py` y OpenSTL v0.3.0 para replicar las metricas publicadas de PhyDNet en Moving MNIST y comparar con otros metodos del benchmark.
- Baseline en experimentos de prediccion de video: usar el modelo como referencia frente a arquitecturas nuevas (ConvLSTM, SimVP, PredRNN) sobre el mismo protocolo de 10 a 10 fotogramas.
- Docencia y prototipado: ejemplo minimo de prediccion espaciotemporal con solo 3,09 M de parametros, apto para ejecutarse en CPU y en portatiles.
- Validacion de pipelines de conversion de pesos: el repo incluye verificacion bit-exacta entre `.pth` y safetensors, util como plantilla para migrar checkpoints antiguos.
- Pruebas de integracion de OpenSTL: validar la carga estricta y el forward en CPU con la version 0.3.0 del framework antes de desplegar otros checkpoints.
- Generacion de visualizaciones cualitativas: producir comparativas ground truth frente a prediccion (como el GIF incluido) para articulos o demos de prediccion de movimiento.

## Benchmarks y rendimiento

Resultados declarados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 3,1M | 15,3G | 182 | 28,19 | 78,64 | 0,9374 | 22,62 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquiera con al menos 2 GB de memoria; tambien funciona en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 182 FPS segun la model card (en el hardware de referencia de OpenSTL, no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhyDNet (este repo) | 3,09 M (card) / 5,830 M (safetensors) | 10 a 10 fotogramas, 64x64 | Moving MNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL (ConvLSTM, SimVP, PredRNN) | no disponible en la informacion | 10 a 10 fotogramas, 64x64 | Moving MNIST | Apache-2.0 | Repo OpenSTL y espejos del mismo autor |
| PhyDNet original (autores del metodo) | no disponible en la informacion | 10 a 10 fotogramas | Moving MNIST | no disponible | Publicacion original |

Los datos de los modelos alternativos no se detallan en la informacion proporcionada; para una comparacion numerica completa conviene consultar el benchmark de OpenSTL.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- Entrenado exclusivamente sobre Moving MNIST sintetico; no generaliza a video real ni a resoluciones distintas de 64x64 sin reentrenamiento.
- Discrepancia entre los 3,09 M de parametros de la model card y los 5.830.763 de los tensores safetensors; conviene verificar antes de usarlo como referencia de tamano.
- Las metricas no han sido re-medidas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Riesgo de alucinacion en el sentido de predicciones que se desvian del movimiento real en secuencias largas o con oclusiones.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST) tienen sus propias condiciones que pueden restringir algunos usos.
- Requiere la version 0.3.0 de OpenSTL y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_phydnet_one_ep200
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
