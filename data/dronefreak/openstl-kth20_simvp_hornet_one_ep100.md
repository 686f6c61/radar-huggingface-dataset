# dronefreak/OpenSTL-kth20_simvp_hornet_one_ep100

## Resumen

OpenSTL-kth20_simvp_hornet_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos KTH Actions. No es un modelo de lenguaje: es un modelo de vision por computador que, dadas 10 fotogramas consecutivos de una secuencia de video en escala de grises de 128x128 pixeles, predice los 20 fotogramas siguientes. La tarea se conoce como video prediction o spatiotemporal forecasting.

El modelo combina la arquitectura SimVP (Simplified Video Prediction), un codificador-decodificador convolucional con un modulo de traduccion temporal, con bloques HorNet (recursive gated convolution) como extractor espacial. Lo desarrolla el CAIRI AI Lab de la Universidad de Westlake en el marco del benchmark OpenSTL, presentado en NeurIPS 2023 Datasets and Benchmarks Track. El checkpoint concreto lo publica el usuario dronefreak como espejo no oficial del release oficial `kth20-weights`, con pesos convertidos a safetensors de forma bit-exacta.

Con 15,26 millones de parametros y un coste de 75,3 GFLOPs por inferencia, es un modelo muy ligero pensado para investigacion en prediccion de video, no para produccion comercial de generacion de video. Su relevancia es la de servir como referencia reproducible del benchmark OpenSTL sobre KTH, con metricas publicadas (MSE 46,84, SSIM 0,9005, PSNR 26,80) que permiten comparar variantes de arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con bloques HorNet (recursive gated convolution) como extractor espacial |
| Parametros totales | 15.261.441 (15,26 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); el dataset KTH Actions tiene terminos propios de uso no comercial |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`kth20_simvp_hornet_one_ep100.pth`) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes o de atencion complejos: usa un encoder convolucional que comprime la dimension espacial y expande los canales, un modulo de traduccion temporal (normalmente un MLP o convolucion 3D ligera) que modela la evolucion entre fotogramas, y un decoder convolucional que reconstruye la secuencia futura. En esta variante, el extractor espacial del encoder y decoder se sustituye por bloques HorNet, que implementan convoluciones recursivas con compuertas (gnConv) inspiradas en los mecanismos de atencion de segundo orden, mejorando la modelizacion de dependencias espaciales sin coste cuadratico.

El entrenamiento se realizo durante 100 epocas con planificador OneCycle sobre KTH Actions, un dataset de 2004 (Schuldt, Laptev y Caputo) con seis clases de acciones humanas (andar, correr, caminar, trotar, saludar y aplaudir) grabadas en video en escala de grises. La entrada es de 10 fotogramas y la salida de 20, con resolucion 128x128 y un solo canal. No se documenta en la informacion disponible el numero exacto de tokens o clips de entrenamiento, ni el uso de RLHF o DPO (no aplica a este tipo de modelo). El checkpoint es un espejo no oficial: los pesos son bit-identicos al release oficial `kth20-weights` de OpenSTL v0.3.0, con el prefijo `module.` de DDP eliminado y verificacion de carga estricta en CPU.

## Capacidades

- Prediccion de video: genera 20 fotogramas futuros a partir de 10 fotogramas observados en escala de grises a 128x128.
- Prediccion espacio-temporal de corto plazo sobre secuencias de accion humana.
- Reconstruccion de movimiento humano en las seis clases de KTH (andar, correr, caminar, trotar, saludar, aplaudir).
- Inferencia determinista por fotograma (no genera multiples muestras).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.
- Carga e inferencia via PyTorch y el loader `openstl_hub.py` incluido en el repo.

## Casos de uso

- Investigacion en prediccion de video: sirve como referencia reproducible del benchmark OpenSTL sobre KTH para comparar variantes de arquitectura (SimVP puro, PredRNN, SwinLSTM, etc.) con metricas estandarizadas.
- Reproduccion de resultados academicos: el checkpoint bit-exacto permite validar implementaciones de SimVP + HorNet y verificar que la carga estricta funciona con OpenSTL v0.3.0.
- Docencia en vision por computador: ejemplo ligero (15,26 M de parametros) para explicar encoder-decoder temporal y convoluciones recursivas con compuertas en un curso de deep learning.
- Prototipado de vigilancia o analisis de movimiento: con secuencias de accion humana en escala de grises, puede usarse para predecir el siguiente tramo de una secuencia y detectar anomalias por error de prediccion.
- Base para fine-tuning en dominios acotados: al ser pequeno y Apache-2.0, se puede reentrenar sobre otros datasets de video en escala de grises de baja resolucion con recursos modestos.
- Benchmarking de hardware: su coste de 75,3 GFLOPs y 58 FPS permite medir throughput de GPUs y frameworks de inferencia en tareas de vision temporal.
- Generacion de datos sinteticos de movimiento: util para aumentar datasets de acciones humanas con secuencias plausibles predichas.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,3 M | 75,3 G | 58 | 46,84 | 421,2 | 0,9005 | 26,80 | 0,26921 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote de un clip (15,26 M de parametros y activaciones de 10x1x128x128 a 20x1x128x128); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para inferencia puntual. Para throughput alto, RTX 3060 o superior.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas (GTX 1050 en adelante) e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de vision de este tipo). Requiere OpenSTL v0.3.0 y `timm<=0.6.11`.
- Latencia y throughput estimados: 58 FPS segun la model card (en el hardware de referencia de OpenSTL, no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + HorNet (este) | 15,26 M | 10 -> 20 fotogramas, 128x128, 1 canal | Prediccion de video KTH | Apache-2.0 (dataset con terminos propios) | Hugging Face, espejo no oficial |
| SimVP (variante base OpenSTL) | no disponible en esta ficha | misma entrada KTH 10 -> 20 | Prediccion de video KTH | Apache-2.0 | Release oficial OpenSTL |
| PredRNN / SwinLSTM (OpenSTL) | no disponible en esta ficha | misma entrada KTH 10 -> 20 | Prediccion de video KTH | Apache-2.0 | Release oficial OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de parametros o metricas de las alternativas; consultar el benchmark OpenSTL para la comparacion completa.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no procesa texto ni mantiene conversaciones; no debe evaluarse con criterios de LLM.
- Dominio muy restringido: entrenado solo en KTH Actions (acciones humanas en escala de grises, 128x128); no generaliza a otros dominios de video sin fine-tuning.
- Entrada fija: requiere exactamente 10 fotogramas de entrada y produce 20 de salida; no admite longitudes variables.
- Riesgo de alucinacion visual: como todo modelo predictivo, puede generar fotogramas plausibles pero incorrectos en secuencias fuera de distribucion.
- Sesgos del dataset: KTH tiene un numero limitado de sujetos, escenarios y condiciones de iluminacion; los sesgos del dataset se heredan en las predicciones.
- Licencia del dataset: aunque los pesos son Apache-2.0, KTH Actions se declara de uso no comercial por sus autores; verificar terminos antes de cualquier uso comercial de los pesos.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Metricas no re-medidas: los valores de la tabla proceden de la documentacion de OpenSTL, no de una reevaluacion del espejo.
- Sin garantias de produccion: checkpoint de investigacion, sin soporte, sin versionado semantico ni SLA.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_hornet_one_ep100
- Dataset KTH Actions en HF: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL (GitHub): https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- GIF de demostracion: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_hornet_one_ep100/resolve/main/assets/kth20_SimVP_HorNet.gif
