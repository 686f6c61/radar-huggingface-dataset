# dronefreak/OpenSTL-kth20_predrnnpp_one_ep100

## Resumen

OpenSTL-kth20_predrnnpp_one_ep100 es un checkpoint de prediccion espacio-temporal de video basado en el metodo PredRNN++, publicado como espejo no oficial dentro del ecosistema de OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve la tarea de forecasting de fotogramas futuros: recibe 10 fotogramas observados de una secuencia de accion humana y genera los 20 fotogramas siguientes, con una resolucion de 128x128 pixeles en un unico canal (escala de grises).

Se trata de un modelo de vision puro, no de un modelo de lenguaje: no procesa texto ni dispone de contexto tokenizado, tool calling ni capacidades conversacionales. Su arquitectura es una red recurrente espacio-temporal (familia PredRNN) con 38,31 millones de parametros, entrenada durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schuldt, Laptev y Caputo, ICPR 2004).

Es relevante para investigadores que trabajan en prediccion de video, world models y benchmarking de metodos espacio-temporales, ya que ofrece un checkpoint reproducible con pesos en safetensors verificados bit a bit frente al `.pth` original, ademas de un loader (`openstl_hub.py`) y un `config.json` con los hiperparametros registrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal, reimplementacion de OpenSTL) |
| Parametros totales | 38.313.984 (38,31 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: 10 fotogramas de 1x128x128; salida: 20 fotogramas de 1x128x128) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (los pesos); el dataset KTH Actions tiene terminos propios de uso no comercial |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que apila celdas convolucionales con memoria separada en el tiempo y en el espacio (unidades tipo Causal LSTM y Gradient Highway Unit), disenada para modelar dependencias de largo plazo en secuencias de video. La implementacion incluida corresponde a la reimplementacion de OpenSTL, con entrada `10 x 1 x 128 x 128` y salida `20 x 1 x 128 x 128`.

El checkpoint fue entrenado durante 100 epocas con schedule OneCycle sobre KTH Actions, un dataset de acciones humanas (caminar, correr, saludar, etc.) en escala de grises. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La model card indica que las metricas provienen de la documentacion de OpenSTL y no han sido re-medidas en este espejo. El coste computacional reportado es de 4162,0 GFLOPs por inferencia y 5 FPS.

## Capacidades

- Prediccion de fotogramas futuros de video: dado un clip de 10 fotogramas, genera los 20 siguientes.
- Forecasting espacio-temporal en escala de grises a 128x128, orientado a secuencias de accion humana.
- Reconstruccion aproximada del movimiento en escenas tipo KTH (caminar, correr, gestos).
- Carga estricta verificada en CPU con OpenSTL v0.3.0 y conversion bit-exacta a safetensors.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso basado en lenguaje.
- No tiene capacidades multilingues (no procesa texto).
- No incorpora thinking mode, vision general, audio ni otras modalidades fuera del video.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline reproducible de PredRNN++ sobre KTH para comparar nuevos metodos espacio-temporales con las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Benchmarking de world models: evaluar la capacidad de un modelo de predecir la evolucion de una escena a partir de observaciones parciales, usando la ventana 10 a 20 fotogramas como protocolo estandar.
- Docencia y reproduccion cientifica: el `config.json` y el loader permiten reconstruir el modelo sin depender de scripts externos, util para cursos de vision por computador.
- Prototipado de vigilancia y analisis de movimiento: extrapolar trayectorias de personas en clips de baja resolucion para experimentos de deteccion de anomalias.
- Estudio de compresion de video: analizar la calidad de la prediccion temporal como componente de codecs predictivos, midiendo SSIM y PSNR sobre los fotogramas generados.
- Validacion de pipelines de entrenamiento: usar el checkpoint como referencia para verificar que una reimplementacion de PredRNN++ produce resultados equivalentes sobre KTH.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes de la documentacion de OpenSTL (no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 38,3 M | 4162,0 G | 5 | 39,84 | 370,4 | 0,9124 | 28,13 | 0,19871 |

No se han publicado en la informacion disponible comparaciones directas con otros metodos sobre el mismo checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 38,31 M de parametros (unos 153 MB en fp32), por lo que cabe holgadamente en cualquier GPU consumer; la memoria dominante proviene de las activaciones de los 20 fotogramas de salida a 128x128.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; se ha verificado forward pass en CPU.
- Cabe en GPU consumer: si, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 (`timm<=0.6.11`), carga via `openstl_hub.py` y `huggingface_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 5 FPS reportados en la documentacion de OpenSTL; el coste por inferencia es de 4162,0 GFLOPs.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_predrnnpp (este) | 38,31 M | 10 a 20 fotogramas, 1x128x128 | 10 fotogramas | Apache-2.0 (dataset KTH con terminos propios) | Hugging Face (espejo no oficial) |
| PredRNN++ original | no disponible en la informacion | 10 a 20 fotogramas (protocolo OpenSTL) | 10 fotogramas | no disponible | Implementacion original de los autores |
| Otros metodos OpenSTL sobre KTH | no disponible en la informacion | 10 a 20 fotogramas | 10 fotogramas | Apache-2.0 | Repositorio OpenSTL |

No se dispone en la informacion proporcionada de resultados numericos de los modelos alternativos para una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo de vision especifico para KTH: no generaliza a otros dominios de video sin reentrenamiento.
- Entrada restringida a escala de grises y 128x128; no admite video en color ni resoluciones superiores de forma nativa.
- Riesgo de desenfoque y perdida de detalle en predicciones a largo plazo (20 fotogramas), inherente a los metodos recurrentes de forecasting.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- La licencia Apache-2.0 cubre los pesos, pero el dataset KTH Actions tiene terminos de uso no comercial; debe revisarse antes de cualquier uso comercial de los pesos entrenados.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Los sesgos concretos del modelo no estan documentados en la informacion disponible; al entrenarse solo con KTH, hereda los sesgos de composicion de dicho dataset (escenas controladas, numero reducido de acciones y sujetos).
- Para produccion, verificar la version de OpenSTL (v0.3.0) y la restriccion `timm<=0.6.11`, ya que versiones posteriores pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_predrnnpp_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
