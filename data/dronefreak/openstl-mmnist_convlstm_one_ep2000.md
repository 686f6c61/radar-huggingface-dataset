# dronefreak/OpenSTL-mmnist_convlstm_one_ep2000

## Resumen

OpenSTL ConvLSTM para Moving MNIST es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving MNIST, un conjunto sintetico de secuencias de digitos en movimiento. El modelo toma 10 fotogramas de entrada de 64x64 píxeles en escala de grises y predice los 10 fotogramas siguientes, resolviendo una tarea de video prediction a corto plazo. Lo publica el usuario dronefreak como espejo no oficial del checkpoint `mmnist_convlstm_one_ep2000` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en NeurIPS 2023 Datasets and Benchmarks Track.

No es un modelo de lenguaje ni un modelo fundacional: es una red convolucional recurrente (ConvLSTM) de 15,08 millones de parametros, con una ventana fija de 10 a 10 fotogramas y una resolucion de 64x64 en un solo canal. Su relevancia es de caracter academico y de referencia: sirve como linea base reproducible para comparar metodos de prediccion espacio-temporal dentro del ecosistema OpenSTL, y su publicacion en safetensors con cargador propio facilita la verificacion bit a bit frente al `.pth` original.

El checkpoint se distribuye bajo licencia Apache-2.0, pesa aproximadamente 0,1 GB y no tiene descargas ni interacciones registradas en Hugging Face. No soporta texto, codigo ni vision general; su unico dominio es la prediccion de secuencias de video sinteticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (red convolucional recurrente, reimplementacion de OpenSTL) |
| Parametros totales | 15.083.520 (15,08 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`mmnist_convlstm_one_ep2000.pth`) |
| Entrada / salida | 10 x 1 x 64 x 64 entrada, 10 x 1 x 64 x 64 salida |
| FLOPs | 56,8 G |
| FPS | 113 |
| Entrenamiento | 2000 epocas, schedule OneCycle |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es ConvLSTM, una variante recurrente en la que las puertas de la LSTM sustituyen las multiplicaciones matriciales por convoluciones 2D, de modo que el estado oculto conserva estructura espacial. OpenSTL la implementa como reimplementacion de un metodo ajeno, por lo que la autoria original del diseno ConvLSTM corresponde a otro grupo y debe citarse tambien. El modelo opera sobre tensores de forma `(batch, 10, 1, 64, 64)` y produce `(batch, 10, 1, 64, 64)`, sin mecanismos de atencion ni componentes transformer.

El entrenamiento se realizo durante 2000 epocas con un schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan dentro del encuadre. No se documentan en la informacion disponible el numero exacto de tokens (no aplica), la composicion detallada del dataset ni fases de RLHF o DPO, que no tienen sentido en esta tarea. La innovacion tecnica destacable es de infraestructura mas que de modelado: el espejo anade `config.json` con los hiperparametros registrados en el log, un cargador `openstl_hub.py` que reconstruye el modelo desde el log y realiza carga estricta, y una conversion a safetensors verificada como bit-exacta frente al `.pth` original con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados.
- Prediccion espacio-temporal sobre secuencias de 64x64 en un canal, con digitos en movimiento.
- Inferencia determinista por fotograma dentro de la ventana fija de 10 a 10.
- Carga estricta verificada en CPU con OpenSTL v0.3.0 mediante el cargador incluido.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera de la secuencia de video sintetica.

## Casos de uso

- Linea base en investigacion de prediccion espacio-temporal: se usa como referencia ConvLSTM contra la que medir metodos mas recientes (SimVP, PredRNN, etc.) dentro del benchmark OpenSTL, gracias a sus metricas publicadas y reproducibles.
- Validacion de pipelines de video prediction: permite comprobar de extremo a extremo la carga de pesos, el preprocesado de secuencias 10x1x64x64 y el calculo de MSE, MAE, SSIM y PSNR antes de escalar a datasets reales.
- Docencia y divulgacion: ilustra de forma visual y barata (15 M de parametros, 0,1 GB) como funciona una ConvLSTM y que errores tipicos comete en la prediccion de movimiento.
- Pruebas de infraestructura de inferencia: con 56,8 GFLOPs y 113 FPS sirve para medir latencia y throughput de frameworks de PyTorch en CPU y GPU sin cargar modelos grandes.
- Reproduccion de resultados academicos: el espejo bit-exacto permite replicar las cifras del paper de OpenSTL sin depender de la release original de GitHub.
- Desarrollo de sistemas de prevision de movimiento en dominios controlados: como prototipo para tareas de prediccion de trayectorias en entornos sinteticos antes de migrar a datasets reales de trafico o meteorologia.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 15,0 M | 56,8 G | 113 | 22,41 | 73,07 | 0,9480 | 23,54 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1, dado el tamano de 15 M de parametros y tensores de 10x1x64x64; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el modelo no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 o incluso GPUs de gama baja, y funciona en CPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 113 FPS segun la documentacion de OpenSTL; el espejo no ha re-medido esta cifra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 15,08 M | 10 -> 10 fotogramas, 64x64 | Video prediction sintetica | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL (SimVP, PredRNN, etc.) | no disponible en la informacion | misma ventana 10 -> 10 | misma tarea | Apache-2.0 en el repositorio OpenSTL | release OpenSTL |
| ConvLSTM original (Shi et al.) | no disponible en la informacion | no disponible | prediccion espacio-temporal | no disponible | publicacion original |

No se dispone de datos numericos comparativos de estos metodos en la informacion proporcionada; la comparacion cuantitativa debe consultarse en el paper de OpenSTL.

## Limitaciones y advertencias

- El modelo solo predice secuencias sinteticas de digitos en movimiento; no generaliza a video real, texto, codigo ni otras modalidades.
- Ventana fija de 10 fotogramas de entrada y 10 de salida; no admite contextos variables.
- Resolucion fija de 64x64 en un canal; no soporta imagenes en color ni alta resolucion.
- Riesgo de desenfoque y deriva acumulada en predicciones largas, tipico de ConvLSTM; las metricas publicadas (MSE 22,41, MAE 73,07) reflejan ese error.
- No hay evaluacion de sesgos, robustez ni alucinacion en el sentido habitual, al no ser un modelo generativo de lenguaje.
- El espejo no esta afiliado ni respaldado por los autores de OpenSTL; el credito corresponde al CAIRI AI Lab y a los autores originales de ConvLSTM.
- La licencia Apache-2.0 cubre el codigo y los pesos de OpenSTL, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir algunos usos.
- Las metricas no han sido re-evaluadas por el autor del espejo; solo se verifico la carga estricta y la conversion bit-exacta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_convlstm_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
