# dronefreak/OpenSTL-fmnist_convlstm_one_ep200

## Resumen

OpenSTL-fmnist_convlstm_one_ep200 es un checkpoint de prediccion video-espaciotemporal basado en ConvLSTM, publicado como espejo no oficial por el usuario dronefreak a partir de la release `mfmnist-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision que, dada una secuencia de 10 fotogramas de 64x64 en escala de grises, predice los 10 fotogramas siguientes. El checkpoint se entrena sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST donde las prendas se desplazan por el lienzo.

El modelo tiene 15,08 millones de parametros y una huella de repo de 0,1 GB, lo que lo convierte en una pieza ligera y facil de desplegar en CPU o GPU consumer. Su relevancia es fundamentalmente como referencia reproducible del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track): permite validar pipelines de forecasting espaciotemporal y comparar metodos (ConvLSTM, SimVP, PredRNN, etc.) bajo una misma configuracion de 10 a 10 fotogramas.

La ficha describe un artefacto de investigacion, no un producto: no soporta texto, tool calling ni agentes, y sus idiomas no aplican. La licencia es Apache-2.0, aunque los terminos del dataset de entrenamiento pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvLSTM (convolucional recurrente, reimplementacion de OpenSTL) |
| Parametros totales | 15.083.520 (15,08 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-identica) y .pth original |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 (escala de grises) |
| FLOPs | 56,8 G |
| FPS | 113 |
| Entrenamiento | 200 epocas, schedule OneCycle |
| Libreria | PyTorch (OpenSTL v0.3.0) |

## Arquitectura y entrenamiento

ConvLSTM sustituye las operaciones totalmente conectadas de una LSTM clasica por convoluciones, de modo que el estado oculto conserva la estructura espacial de la entrada. El modelo procesa la secuencia de 10 fotogramas de forma recurrente, actualizando celdas con puertas de entrada, olvido y salida convolucionales, y genera los 10 fotogramas futuros. La implementacion incluida es la reimplementacion de OpenSTL de un metodo original de otro grupo, por lo que la autoria intelectual del bloque ConvLSTM debe atribuirse tambien a sus autores originales.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintetico derivado de Fashion-MNIST (Xiao et al., 2017) en el que las imagenes se desplazan por el lienzo para crear dinamica temporal. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables en un modelo de vision). El checkpoint incluye `config.json` con los hiperparametros registrados en el log de entrenamiento y un cargador (`openstl_hub.py`) que reconstruye el modelo y realiza una carga estricta.

## Capacidades

- Prediccion de video a corto plazo: dada una secuencia de 10 fotogramas de 64x64 en escala de grises, genera los 10 fotogramas siguientes.
- Forecasting espaciotemporal sobre objetos en movimiento (prendas desplazandose en Moving Fashion-MNIST).
- Reconstruccion bit-exacta del checkpoint original: el safetensors es copia bit-identica del `.pth`, verificado con carga estricta y forward en CPU con OpenSTL v0.3.0.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, audio ni otras modalidades.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia fija para comparar nuevos metodos de forecasting espaciotemporal contra ConvLSTM bajo la configuracion 10→10 de OpenSTL, con metricas MSE, MAE, SSIM y PSNR ya publicadas.
- Validacion de pipelines de entrenamiento: al incluir el log y el `config.json`, permite comprobar que un pipeline propio reproduce las mismas condiciones (200 epocas, OneCycle) antes de escalar a otros metodos.
- Docencia y divulgacion: ejemplo minimo y autocontenido (15 M de parametros, 0,1 GB) para explicar modelos recurrentes convolucionales y prediccion de video en un cuaderno o en CPU.
- Pruebas de integracion de safetensors: el round-trip bit-exacto y la carga estricta lo convierten en un caso de test para herramientas de conversion y verificacion de pesos.
- Prototipado de forecasting de baja resolucion: en escenarios con sensores de baja resolucion (64x64) y secuencias cortas, puede servir de linea base antes de adoptar arquitecturas mas costosas.
- Investigacion sobre moving MNIST/Fashion-MNIST: punto de partida para experimentos de generalizacion, robustez al ruido o cambios de dinamica en datasets sinteticos.
- Evaluacion de latencia y throughput: con 113 FPS y 56,8 GFLOPs, util para medir el coste de inferencia de un modelo recurrente convolucional en hardware objetivo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 15,0 M | 56,8 G | 113 | 28,87 | 113,20 | 0,8793 | 22,07 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark OpenSTL.

## Requisitos de hardware

- VRAM estimada: muy baja; con 15 M de parametros en FP32 el peso ocupa aproximadamente 60 MB, y la inferencia con lotes pequenos de 10x1x64x64 cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU (verificado forward en CPU segun la model card).
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4090 y similares; tambien en iGPU y CPU.
- Opciones de despliegue: PyTorch + OpenSTL v0.3.0 (flujo documentado), con `timm<=0.6.11`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 113 FPS y 56,8 GFLOPs por inferencia segun la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL ConvLSTM (este) | 15,08 M | 10 → 10 fotogramas 64x64 | Forecasting espaciotemporal | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (SimVP, PredRNN, etc.) | no disponible en la informacion | Configuracion 10 → 10 en el mismo benchmark | Forecasting espaciotemporal | Apache-2.0 (repo OpenSTL) | Repo OpenSTL y releases |
| ConvLSTM original (paper) | no disponible en la informacion | Variable | Forecasting espaciotemporal | no disponible | Publicacion original |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estos modelos; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de vision especifico para Moving Fashion-MNIST: no generaliza a otros dominios sin reentrenamiento y no realiza ninguna tarea linguistica.
- Resolucion y secuencia fijas (64x64, 10 fotogramas de entrada); no admite entradas de otra forma sin adaptacion.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Riesgo de alucinacion en el sentido de predicciones visuales plausibles pero incorrectas en fotogramas lejanos; la metrica MSE de 28,87 y PSNR de 22,07 indican error apreciable.
- Sesgos: hereda los del dataset Fashion-MNIST y de la sintesis de movimiento, no representativos de video real.
- Licencia Apache-2.0 para el codigo y pesos, pero los terminos del dataset de entrenamiento pueden restringir algunos usos; revisar antes de uso comercial.
- No apto para produccion en tareas de vision general, texto, agentes o tool calling.
- Dependencia de versiones concretas (OpenSTL v0.3.0, `timm<=0.6.11`) para la carga estricta del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_convlstm_one_ep200
- Repo del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
