# dronefreak/OpenSTL-fmnist_predrnnv2_one_ep200

## Resumen

OpenSTL-fmnist_predrnnv2_one_ep200 es un checkpoint de prediccion video-espaciotemporal (spatiotemporal forecasting) entrenado sobre el benchmark Moving Fashion-MNIST con el metodo PredRNN.V2, dentro del framework OpenSTL desarrollado por el CAIRI AI Lab de la Westlake University. El modelo recibe 10 fotogramas de entrada de 64x64 píxeles en escala de grises (1 canal) y predice los 10 fotogramas siguientes, resolviendo la tarea de forecasting de video a corto plazo sobre secuencias sinteticas de prendas de vestir en movimiento.

Se trata de un modelo recurrente espaciotemporal de 23,86 millones de parametros (23.855.104 exactos segun safetensors), con una huella de repo de 0,2 GB. No es un modelo de lenguaje: no procesa texto ni tiene capacidades multilingues, tool calling ni razonamiento simbolico. Su relevancia es como referencia reproducible y espejo no oficial de los pesos publicados en el release `mfmnist-weights` de OpenSTL, con copia bit-identica en safetensors, configuracion registrada y cargador (`openstl_hub.py`) verificado con OpenSTL v0.3.0.

El checkpoint fue entrenado durante 200 epocas con schedule OneCycle y reporta MSE 24,13, MAE 97,46, SSIM 0,9004 y PSNR 22,96 sobre el conjunto de test de Moving Fashion-MNIST. La licencia es Apache-2.0, aunque los terminos del dataset original (Fashion-MNIST) pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN.V2 (red recurrente espaciotemporal con celdas ST-LSTM y memoria en zigzag), implementacion de OpenSTL |
| Parametros totales | 23.855.104 (23,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada (10 x 1 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (principal), .pth (PyTorch original) |

## Arquitectura y entrenamiento

PredRNN.V2 es una red neuronal recurrente espaciotemporal que extiende las celdas ST-LSTM con un mecanismo de memoria espacial compartida entre capas (memory in zigzag), disenado para capturar dependencias a corto y largo plazo en secuencias de imagenes. La implementacion incluida en OpenSTL sigue la formulacion original del metodo, adaptada a la interfaz comun del benchmark. La entrada es un tensor de forma (batch, 10, 1, 64, 64) con valores en [0, 1] y la salida es (batch, 10, 1, 64, 64).

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las prendas se desplazan por el plano de la imagen. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen sintetico. No consta RLHF, DPO ni tecnicas de alineacion, por tratarse de una tarea de regresion de pixeles. El checkpoint reporta 116,6 GFLOPs y 52 FPS en la configuracion de 200 epocas.

## Capacidades

- Prediccion de fotogramas futuros: dado un contexto de 10 frames, genera los 10 siguientes.
- Forecasting espaciotemporal sobre secuencias en escala de grises de 64x64 (1 canal).
- Modelado de movimiento y deformacion de objetos sinteticos (prendas de vestir en desplazamiento).
- Inferencia determinista por lotes con `_predict` sobre tensores PyTorch.
- Carga estricta verificada en CPU con OpenSTL v0.3.0 y ronda safetensors bit-exacta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia exacta de PredRNN.V2 sobre Moving Fashion-MNIST para comparar nuevas propuestas de forecasting espaciotemporal con las mismas metricas (MSE, MAE, SSIM, PSNR).
- Docencia e investigacion en video prediction: permite ilustrar el funcionamiento de celdas ST-LSTM y memoria en zigzag con un dataset sintetico controlado y de bajo coste computacional.
- Baseline en pipelines de experimentacion: al ser un checkpoint pequeno (23,86 M) y con cargador verificado, se integra rapidamente como linea base en scripts de evaluacion de OpenSTL.
- Pruebas de infraestructura de inferencia: util para validar entornos PyTorch, carga de safetensors y ejecucion en CPU/GPU antes de desplegar modelos mayores.
- Generacion de visualizaciones comparativas ground truth vs prediccion: el repo incluye un GIF de referencia que puede reproducirse con el mismo checkpoint para auditoria cualitativa.
- Estudio de limitaciones de modelos recurrentes: permite medir la degradacion de la prediccion a partir del quinto o sexto fotograma y analizar el desenfoque progresivo tipico de PredRNN.V2.
- Prototipado de tareas de interpolacion/extrapolacion temporal en dominios sinteticos antes de trasladar el enfoque a datos reales.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para la configuracion de 200 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 23,9 M | 116,6 G | 52 | 24,13 | 97,46 | 0,9004 | 22,96 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para un lote de 1 secuencia en fp32; el modelo ocupa unos 95 MB en pesos (23,86 M x 4 bytes) y el estado recurrente anade una huella pequena.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una RTX 3060, RTX 4060 o superior ejecuta la inferencia sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0 (con `timm<=0.6.11`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: 52 FPS segun la documentacion de OpenSTL para la configuracion de 200 epocas; 116,6 GFLOPs por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL PredRNN.V2 (este) | 23,86 M | 10 -> 10 frames, 1x64x64 | Forecasting Moving Fashion-MNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL (p. ej. ConvLSTM, SimVP) | no disponible en la informacion | 10 -> 10 frames, 1x64x64 | Mismo benchmark | Apache-2.0 | Repo OpenSTL y releases |
| PredRNN.V2 original (paper de referencia) | no disponible en la informacion | Variable | Forecasting general | Segun publicacion original | Codigo de los autores originales |

No se dispone en la informacion proporcionada de cifras comparativas detalladas frente a ConvLSTM, SimVP u otros metodos del benchmark; consultar el repositorio OpenSTL para la tabla completa.

## Limitaciones y advertencias

- Modelo de nicho: no es un modelo de lenguaje ni un modelo multimodal general; no responde a prompts de texto ni genera contenido linguistico.
- Dominio muy restringido: entrenado solo sobre Moving Fashion-MNIST sintetico en escala de grises a 64x64; no generaliza a video real, color ni resoluciones mayores sin reentrenamiento.
- Degradacion temporal: como todo PredRNN.V2, la prediccion se vuelve borrosa en los ultimos fotogramas; el SSIM de 0,9004 y el PSNR de 22,96 reflejan esa perdida de nitidez.
- Riesgo de alucinacion visual: puede generar texturas o movimientos plausibles pero incorrectos en secuencias ambiguas.
- Sesgos: heredados del dataset Fashion-MNIST (clases de prendas, poses sinteticas); no se documenta un analisis de sesgos.
- Licencia: Apache-2.0 para el codigo y pesos de OpenSTL, pero los terminos del dataset original (Fashion-MNIST) pueden restringir ciertos usos; verificar antes de uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Sin soporte ni mantenimiento garantizado: 0 descargas y 0 likes en el momento de la consulta; repo creado y actualizado en 2026-12-05.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_predrnnv2_one_ep200
- Repo benchmark MovingFMNIST: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
