# dronefreak/OpenSTL-kth20_predrnn_one_ep100

## Resumen

OpenSTL-kth20_predrnn_one_ep100 es un checkpoint de prediccion de video espacio-temporal basado en PredRNN, publicado como espejo no oficial de los pesos del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track) desarrollado por el CAIRI AI Lab de la Westlake University. El modelo no es un LLM ni un modelo de lenguaje: es una red recurrente espacio-temporal entrenada para predecir los 20 fotogramas siguientes a partir de 10 fotogramas observados de secuencias de acciones humanas del dataset KTH Actions. Su relevancia es acotada y experimental: sirve como referencia reproducible para investigacion en forecasting de video y como baseline dentro de la familia OpenSTL.

El checkpoint tiene 23,57 millones de parametros (23.568.384 segun los safetensors) y opera sobre tensores de forma 10 x 1 x 128 x 128 en entrada y 20 x 1 x 128 x 128 en salida, es decir, video en escala de grises a 128x128 pixeles. Se entreno durante 100 epocas con un schedule OneCycle. El repositorio incluye una copia bit-exacta en safetensors del `.pth` original, un `config.json` con los hiperparametros registrados, un loader (`openstl_hub.py`) y el GIF de comparacion cualitativa.

Es relevante ahora unicamente en el contexto de investigacion en prediccion espacio-temporal: no compite con modelos generativos de video modernos ni con modelos fundacionales, y su utilidad practica esta limitada al dominio KTH (personas caminando, corriendo, saludando, etc.). La licencia del codigo es Apache-2.0, pero los datos de entrenamiento KTH tienen terminos propios que restringen el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN (red recurrente espacio-temporal con celdas ST-LSTM apiladas) |
| Parametros totales | 23.568.384 (23,57 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 20 de salida |
| Tipos de cuantizacion | no disponible (no se documentan variantes cuantizadas; los pesos se distribuyen en safetensors y `.pth` en precision original) |
| Idiomas soportados | no aplica (modelo de vision, no de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos), con terminos adicionales del dataset KTH |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`kth20_predrnn_one_ep100.pth`) |

## Arquitectura y entrenamiento

PredRNN es una arquitectura recurrente espacio-temporal en la que se apilan celdas ST-LSTM (Spatio-Temporal LSTM) que comparten una memoria global entre capas, lo que permite modelar dependencias tanto espaciales como temporales. La implementacion incluida es la re-implementacion de OpenSTL del metodo original de otro grupo, no una version propia de los autores de OpenSTL. La entrada es una secuencia de 10 fotogramas monocromo de 128x128 y la salida son 20 fotogramas predichos de la misma resolucion y canal.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de acciones humanas en escala de grises. No se documentan en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). La innovacion tecnica destacable es la memoria espacio-temporal compartida entre capas de PredRNN, que en el momento de su publicacion mejoro sobre LSTM convcionales para forecasting de video.

## Capacidades

- Prediccion de video espacio-temporal: genera 20 fotogramas futuros a partir de 10 observados en secuencias de 128x128 en escala de grises.
- Forecasting de movimiento humano en el dominio KTH (caminar, correr, saludar, aplaudir, boxear, etc.).
- Inferencia determinista por lotes con `_predict`, adecuada para evaluacion con MSE, MAE, SSIM, PSNR y LPIPS.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video monocromo de baja resolucion.

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como baseline PredRNN para comparar metodos de prediccion espacio-temporal en KTH dentro del marco OpenSTL, con metricas ya publicadas (MSE 41,07; SSIM 0,9097; PSNR 27,95).
- Investigacion en forecasting de video: permite estudiar el comportamiento de memorias espacio-temporales compartidas en secuencias cortas y de baja resolucion sin reentrenar.
- Docencia y practicas: ejemplo autocontenido de pipeline de prediccion de video con PyTorch, safetensors y un loader reproducible.
- Validacion de infraestructura de inferencia: modelo pequeno (23,57 M de parametros) util para probar pipelines de carga estricta, forward en CPU y comparacion bit-exacta de pesos.
- Generacion de visualizaciones cualitativas: produce GIFs de comparacion ground truth vs prediccion para articulos o demos.
- Estudio de limites de dominio: analisis de degradacion de predicciones fuera del dominio KTH o con resoluciones distintas a 128x128.
- Pruebas de cuantizacion y optimizacion: al ser un modelo pequeno, es adecuado para experimentar con tecnicas de compresion y despliegue en hardware limitado (aunque no se documentan variantes cuantizadas oficiales).

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epoch | 23,6 M | 2800,0 G | 7 | 41,07 | 380,6 | 0,9097 | 27,95 | 0,21892 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos en esta ficha; los valores anteriores corresponden exclusivamente a este checkpoint sobre KTH Actions (10 a 20 fotogramas).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 23,57 M de parametros en fp32 el modelo ocupa aproximadamente 95 MB de pesos, y la inferencia sobre lotes pequenos de 10 x 1 x 128 x 128 cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; se ha verificado un forward en CPU con OpenSTL v0.3.0. Para lotes grandes, una RTX 3060 o superior es mas que suficiente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` incluido; requiere clonar OpenSTL en la rama `OpenSTLv0.3.0` y `timm<=0.6.11`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: la model card reporta 7 FPS en la configuracion de evaluacion de OpenSTL; no se detalla el hardware empleado para esa medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_predrnn_one_ep100 (este) | 23,57 M | 10x1x128x128 / 20x1x128x128 | 10 frames in, 20 out | Apache-2.0 (datos KTH con terminos propios) | Hugging Face (espejo no oficial) |
| Otros metodos OpenSTL sobre KTH (p. ej. SimVP, ConvLSTM) | no disponible en esta ficha | misma forma | misma ventana | Apache-2.0 | Repositorio OpenSTL y release `kth20-weights` |
| PredRNN original (paper de referencia) | no disponible en esta ficha | variable | variable | no disponible | Publicacion original |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a otros metodos de la misma categoria; la comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con KTH Actions, un dataset antiguo, en escala de grises y con un conjunto reducido de acciones y condiciones de grabacion; generaliza mal fuera de ese dominio.
- Riesgo de alucinacion: en prediccion de video, el modelo puede generar movimiento plausible pero incorrecto; no hay garantia de consistencia fisica ni de fidelidad a la escena real.
- Limitaciones de contexto o idioma: ventana fija de 10 fotogramas de entrada y 20 de salida; resolucion fija de 128x128 y un solo canal. No procesa texto ni otros idiomas.
- Restricciones de licencia para uso comercial: el codigo y los pesos son Apache-2.0, pero los autores del dataset KTH declaran que es gratuito solo para uso no comercial; hay que revisar esos terminos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; PredRNN es una re-implementacion de un metodo de otro grupo, cuyos autores deben citarse tambien.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion de OpenSTL.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (MMLU, HumanEval, GSM8K, etc.) ni usarse para tareas de texto, codigo o razonamiento simbolico.
- No se documentan variantes cuantizadas oficiales ni soporte para runtimes de inferencia de LLM.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_predrnn_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `kth20-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
