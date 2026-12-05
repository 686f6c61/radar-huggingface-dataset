# dronefreak/OpenSTL-mmnist_e3dlstm_one_ep200

## Resumen

OpenSTL-mmnist_e3dlstm_one_ep200 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving MNIST con el metodo E3D-LSTM, dentro del marco OpenSTL publicado en NeurIPS 2023 (Datasets and Benchmarks Track). Lo desarrolla el CAIRI AI Lab de la Westlake University, y este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que convierte el peso original `.pth` a `safetensors` con una copia bit a bit identica, anade un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`).

No es un modelo de lenguaje: es una red neuronal recurrente convolucional 3D que predice los 10 fotogramas siguientes de una secuencia de 10 fotogramas de 64x64 pixeles en escala de grises, simulando digitos MNIST en movimiento. Con 51,35 millones de parametros y un coste de 298,9 GFLOPs por muestra, su interes es fundamentalmente academico y de investigacion en forecasting espacio-temporal, no de produccion general.

El checkpoint corresponde al entrenamiento de 200 epocas con schedule OneCycle. Es relevante como referencia reproducible del benchmark OpenSTL y como ejemplo de empaquetado de pesos de vision por computador en formato safetensors con carga estricta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (recurrente convolucional 3D con memoria, reimplementacion de OpenSTL) |
| Parametros totales | 51.347.456 (51,35 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia de entrada de 10 fotogramas, salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |
| Resolucion y canales | 64 x 64 x 1 (escala de grises) |
| Forma de entrada/salida | 10 x 1 x 64 x 64 -> 10 x 1 x 64 x 64 |
| Coste computacional | 298,9 GFLOPs por muestra |
| FPS de referencia | 18 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM es una variante de red recurrente que combina convoluciones 3D con celdas LSTM para modelar dependencias espaciales y temporales de forma conjunta. En OpenSTL se trata de una reimplementacion de un metodo de terceros, por lo que la autoria intelectual del diseno corresponde a sus autores originales, mientras que el codigo y los pesos del benchmark pertenecen al CAIRI AI Lab.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que rebotan en un lienzo de 64x64. El checkpoint concreto se entreno durante 200 epocas con un schedule OneCycle. No se documentan en la informacion disponible detalles sobre el numero exacto de tokens o muestras vistas, composicion del dataset mas alla de Moving MNIST, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

La innovacion practica de este repositorio es de empaquetado: se verifica un round trip bit a bit entre `.pth` y `safetensors`, una carga estricta con OpenSTL v0.3.0 y un forward en CPU, con SHA-256 de cada fichero. El autor advierte ademas de un problema en el release original: el fichero `mmnist_e3dlstm_one_ep2000.pth` es en realidad una red ConvLSTM, no E3D-LSTM.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados.
- Forecasting espacio-temporal de series de imagenes en escala de grises a 64x64.
- Reconstruccion de trayectorias de objetos simples (digitos en movimiento) en dominios sinteticos.
- Inferencia en CPU y GPU con PyTorch, mediante el cargador incluido.
- Carga estricta de pesos verificada contra OpenSTL v0.3.0.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia exacta de E3D-LSTM en Moving MNIST para comparar con otros metodos de OpenSTL (ConvLSTM, PredRNN, SimVP) bajo las mismas condiciones de 10 a 10 fotogramas.
- Docencia e investigacion en forecasting espacio-temporal: permite a estudiantes cargar un modelo entrenado y experimentar con prediccion de secuencias sin necesidad de reentrenar 200 epocas.
- Validacion de pipelines de conversion de pesos: el repositorio demuestra un flujo reproducible `.pth` a `safetensors` con verificacion SHA-256, util como plantilla para otros checkpoints.
- Pruebas de integracion de OpenSTL: el cargador `openstl_hub.py` facilita tests de regresion de la libreria y de la compatibilidad con versiones de `timm`.
- Prototipado de modelos de prediccion de video en dominios sinteticos: como punto de partida para experimentar con arquitecturas recurrentes antes de escalar a datos reales.
- Benchmarking de hardware: con 298,9 GFLOPs por muestra y 18 FPS de referencia, permite medir throughput de GPU y CPU en cargas de vision recurrentes.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 51,0 M | 298,9 G | 18 | 35,97 | 78,28 | 0,9320 | 21,11 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un lote de una muestra en precision FP32; el modelo tiene 51,35 M de parametros (unos 205 MB en FP32) y activaciones pequenas a 64x64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; A100, H100 o RTX 4090 estan sobredimensionadas para este modelo.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050 o superiores, y tambien en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 18 FPS de referencia segun la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 51,35 M | 10 -> 10 fotogramas 64x64 | Prediccion Moving MNIST | Apache-2.0 | Hugging Face (espejo) |
| OpenSTL ConvLSTM | no disponible en la informacion | 10 -> 10 fotogramas 64x64 | Prediccion Moving MNIST | Apache-2.0 | Release OpenSTL |
| OpenSTL SimVP | no disponible en la informacion | 10 -> 10 fotogramas 64x64 | Prediccion Moving MNIST | Apache-2.0 | Release OpenSTL |
| PredRNN (referencia externa) | no disponible en la informacion | 10 -> 10 fotogramas 64x64 | Prediccion Moving MNIST | no disponible | Repositorios academicos |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada; los metodos mencionados forman parte del mismo benchmark OpenSTL y pueden evaluarse con las mismas metricas (MSE, MAE, SSIM, PSNR).

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice secuencias sinteticas de digitos MNIST en movimiento; no generaliza a video real ni a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta instrucciones.
- Riesgo de alucinacion en el sentido de predicciones visuales incorrectas: al ser un modelo generativo de fotogramas, puede producir trayectorias plausibles pero falsas.
- Sesgo de dominio: entrenado exclusivamente con Moving MNIST, hereda las caracteristicas de ese dataset sintetico.
- Limitacion de resolucion y contexto: entrada fija de 10 fotogramas a 64x64; no admite secuencias mas largas ni mayor resolucion sin cambios arquitectonicos.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos, que pueden restringir ciertos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Advertencia sobre el release upstream: `mmnist_e3dlstm_one_ep2000.pth` es en realidad ConvLSTM y no E3D-LSTM, lo que puede inducir a error si se usa directamente.
- Metricas no re-evaluadas: los resultados proceden de la documentacion de OpenSTL, no de una verificacion independiente en este repositorio.
- Sin garantias para produccion: no hay pruebas de robustez, latencia en distintos hardwares ni soporte de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_e3dlstm_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
