# dronefreak/OpenSTL-kth20_simvp_incepu_one_ep100

## Resumen

OpenSTL-kth20_simvp_incepu_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos KTH Actions. No es un modelo de lenguaje: es una red convolucional recurrente que, a partir de 10 fotogramas observados de 128x128 en escala de grises, genera los 20 fotogramas siguientes. El modelo implementa la combinacion SimVP + IncepU dentro del benchmark OpenSTL, publicado por el CAIRI AI Lab de la Westlake University en NeurIPS 2023 (Datasets and Benchmarks Track).

El checkpoint original procede del release oficial `kth20-weights` de OpenSTL y este repositorio es un espejo no oficial que anade una copia bit-identica en safetensors, un `config.json` con los hiperparametros registrados y un script de carga (`openstl_hub.py`) verificado con carga estricta y forward pass en CPU sobre OpenSTL v0.3.0. El modelo tiene 12,15 millones de parametros y un coste de 62,8 GFLOPs por inferencia.

Su relevancia es la de un artefacto de referencia reproducible: permite validar pipelines de prediccion de video con una arquitectura ligera (12,2M de parametros, 77 FPS) sin necesidad de reimplementar el codigo de OpenSTL. No esta pensado para generacion de texto, razonamiento ni tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + IncepU (convolucional espacio-temporal, prediccion de video) |
| Parametros totales | 12.152.385 (12,15M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); el dataset KTH Actions es de uso no comercial segun sus autores |
| Formato de pesos | safetensors y PyTorch `.pth` |
| FLOPs por inferencia | 62,8G |
| Salida | 20 fotogramas x 1 canal x 128 x 128 |
| Entrenamiento | 100 epocas, schedule OneCycle |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puramente convolucional que evita el uso de RNN o transformers: un encoder reduce la dimension espacial de los fotogramas de entrada, un modulo de traduccion modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante, el bloque de traduccion usa el bloque IncepU, una variante de inception con convoluciones separables en el eje temporal. El resultado es un modelo de 12,15M de parametros y 62,8 GFLOPs que infiere a 77 FPS.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), un dataset de reconocimiento de acciones humanas con seis clases (andar, correr, correr en el sitio, saludar, aplaudir y boxear) en video en escala de grises. No se documenta el numero exacto de tokens ni de clips de entrenamiento en la informacion disponible, ni el uso de RLHF/DPO (no aplicable a este tipo de modelo). Las metricas reportadas proceden de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 20 siguientes manteniendo coherencia espacial y temporal.
- Modelado de movimiento humano sobre las seis acciones de KTH.
- Inferencia en CPU y GPU con un coste computacional bajo (62,8 GFLOPs).
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision semantica, audio ni otras capacidades especiales.

## Casos de uso

- Validacion de pipelines de prediccion de video: sirve como referencia reproducible para comprobar que una instalacion de OpenSTL v0.3.0 carga pesos y ejecuta el forward pass correctamente antes de entrenar modelos propios.
- Investigacion en prediccion espacio-temporal: permite reproducir la linea base SimVP + IncepU sobre KTH y comparar con variantes como PredRNN, ConvLSTM o MIM.
- Prototipado de vigilancia y analisis de movimiento: con 10 fotogramas de entrada se pueden anticipar 20 fotogramas de una accion humana, util para experimentos de deteccion temprana en video de baja resolucion.
- Benchmarking de hardware: al tener un coste fijo de 62,8 GFLOPs y 77 FPS, es util para medir throughput de GPUs y CPUs en cargas de vision por video.
- Docencia y demos: el GIF incluido y la API de carga simplificada permiten ilustrar el funcionamiento de un modelo de prediccion de video sin infraestructura compleja.
- Base para fine-tuning: al ser un checkpoint de 12,2M de parametros con licencia Apache-2.0, se puede adaptar a otros datasets de video con recursos modestos.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo), configuracion de 100 epocas sobre KTH Actions, 10 a 20 fotogramas:

| Metrica | Valor |
|---|---|
| Parametros | 12,2M |
| FLOPs | 62,8G |
| FPS | 77 |
| MSE | 41,11 |
| MAE | 397,1 |
| SSIM | 0,9065 |
| PSNR | 27,46 |
| LPIPS | 0,26496 |

No se dispone de comparaciones con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un lote de tamano 1 (12,15M de parametros, unos 48 MB de pesos, mas activaciones de 10 x 1 x 128 x 128).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna y en CPU.
- Opciones de despliegue: OpenSTL v0.3.0 con PyTorch, script `openstl_hub.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 77 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, dentro del propio benchmark OpenSTL existen variantes como PredRNN, ConvLSTM, MIM, PhyDNet y Earthformer, pero no se han incluido sus metricas en este repositorio. La comparativa cuantitativa queda como no disponible.

## Limitaciones y advertencias

- Modelo de vision para prediccion de video: no genera texto, no razona y no responde a prompts en lenguaje natural.
- Entrenado exclusivamente sobre KTH Actions (seis acciones humanas en escala de grises, 128x128); no generaliza a otros dominios sin fine-tuning.
- Entrada y salida fijas: 10 fotogramas de entrada y 20 de salida; no admite longitudes variables sin reconfiguracion.
- Riesgo de desenfoque y deriva temporal en predicciones largas, inherente a los modelos convolucionales de prediccion de video.
- La licencia Apache-2.0 cubre los pesos, pero el dataset KTH Actions tiene terminos de uso no comercial segun sus autores; conviene revisarlos antes de cualquier uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- No se documentan sesgos especificos, pero al entrenarse solo con acciones humanas de KTH puede presentar sesgos de dominio y de representacion de los sujetos del dataset.
- No hay informacion sobre cuantizaciones ni despliegue en entornos de produccion de alto rendimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_incepu_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
