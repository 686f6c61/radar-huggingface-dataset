# dronefreak/OpenSTL-fmnist_simvp_van_one_ep200

## Resumen

OpenSTL-fmnist_simvp_van_one_ep200 es un checkpoint de prediccion espacio-temporal de video que combina la arquitectura SimVP (Simplified Video Prediction) con el bloque de atencion VAN (Visual Attention Network) como backbone. Lo publica el usuario dronefreak en Hugging Face como espejo no oficial del peso `fmnist_simvp_van_one_ep200.pth` del release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo resuelve una tarea acotada: dado un historico de 10 fotogramas de 64x64 en un canal, predecir los siguientes 10 fotogramas.

El checkpoint tiene 44,52 millones de parametros y esta entrenado durante 200 epocas con un schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las imagenes de prendas se desplazan por el plano. No es un modelo de lenguaje ni un modelo multimodal de proposito general: es un banco de pruebas academico para metodos de prediccion de video, con entrada y salida fijas de `10 x 1 x 64 x 64`.

Su relevancia es la de un artefacto de referencia reproducible: permite cargar el metodo SimVP+VAN con un `load_openstl` sobre OpenSTL v0.3.0 y verificar el forward en CPU, sirviendo como baseline para comparar arquitecturas de forecasting espacio-temporal. La licencia es Apache-2.0, aunque los terminos del dataset de entrenamiento pueden restringir algunos usos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (Simplified Video Prediction) con backbone VAN (Visual Attention Network) |
| Parametros totales | 44.537.729 (44,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-identica) y .pth original de PyTorch |
| Resolucion y canales | 64 x 64, 1 canal (escala de grises) |
| FLOPs | 16,0 G |
| FPS | 288 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que prescinde de modulos recurrentes o de atencion compleja: codifica los fotogramas de entrada con un encoder convolucional, modela la evolucion temporal en un modulo intermedio de tipo translator y decodifica los fotogramas futuros. En esta variante el backbone del encoder/decoder es VAN, una red de atencion visual con kernels grandes y atencion descompuesta que sustituye a las convoluciones clasicas. La forma de trabajo es fija: `10 x 1 x 64 x 64` de entrada y `10 x 1 x 64 x 64` de salida.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving Fashion-MNIST, un dataset sintetico derivado de Fashion-MNIST en el que cada imagen se desplaza de forma controlada para generar secuencias. No se documenta en la informacion disponible el numero de tokens ni el volumen exacto de secuencias, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de vision de este tipo). El checkpoint se distribuye con `config.json` reconstruido a partir del log de entrenamiento y un `openstl_hub.py` que reconstruye el metodo con carga estricta; el forward en CPU se ha verificado con OpenSTL v0.3.0, pero las metricas no se han reevaluado.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados, con resolucion fija de 64x64 y un canal.
- Forecasting espacio-temporal: modela el movimiento de objetos (prendas) sobre un plano en el dataset Moving Fashion-MNIST.
- Inferencia determinista: produce una unica prediccion por entrada, sin muestreo estocastico ni modo de pensamiento.
- Ejecucion en CPU y GPU: el forward funciona en CPU con PyTorch sin requisitos especiales.
- Carga reproducible: integracion con `openstl_hub.load_openstl` y carga estricta del state dict.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No incluye vision de proposito general, audio ni otras modalidades.

## Casos de uso

- Baseline academico para prediccion de video: sirve como referencia SimVP+VAN contra la que comparar nuevas arquitecturas en el benchmark Moving Fashion-MNIST, con metricas MSE, MAE, SSIM y PSNR ya publicadas.
- Reproduccion de experimentos: un investigador puede cargar el checkpoint con `load_openstl`, ejecutar el forward y contrastar resultados con la tabla del README sin reentrenar.
- Docencia de forecasting espacio-temporal: el modelo y su GIF de comparacion entre ground truth y prediccion son material didactico para explicar tareas de video prediction con datos sinteticos.
- Pruebas de pipelines de inferencia: al ser pequeno (44,5 M de parametros, 0,4 GB de repo) y correr en CPU, es util para validar integraciones de PyTorch, safetensors y Hugging Face Hub antes de escalar a modelos mayores.
- Prototipado de seguimiento de objetos sinteticos: el modelo aprende el desplazamiento de formas simples, util como caja de arena para experimentar con perdidas y metricas de prediccion.
- Verificacion de integridad de pesos: la copia safetensors bit-identica permite comprobar flujos de conversion y round-trip entre `.pth` y safetensors en entornos de investigacion.
- Comparacion de backbones: al fijar SimVP con VAN, permite aislar el efecto del backbone frente a otras variantes de OpenSTL en el mismo dataset.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no reevaluados):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 44,5 M | 16,0 G | 288 | 31,39 | 116,28 | 0,8703 | 22,82 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark (por ejemplo, otras variantes de SimVP o PredRNN) para este mismo checkpoint.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision FP32 para una sola muestra de inferencia (44,5 M de parametros, unos 178 MB en FP32); el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; no requiere A100 ni H100. Una RTX 4090 o una GTX 1650 bastan sobradamente.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no son aplicables a este tipo de modelo). El forward en CPU esta verificado.
- Latencia y throughput: 288 FPS segun la documentacion de OpenSTL; no se especifica la GPU empleada en esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+VAN (este) | 44,5 M | 10 x 1 x 64 x 64 | Prediccion de video en Moving Fashion-MNIST | Apache-2.0 | Hugging Face (espejo) y release de GitHub |
| Otras variantes OpenSTL (SimVP, PredRNN, etc.) | no disponible | misma tarea y dataset | Prediccion de video | Apache-2.0 | Repositorio OpenSTL |
| Modelos de prediccion de video de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de cifras de parametros, contexto o rendimiento de las alternativas para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice secuencias de 10 fotogramas de 64x64 en un canal sobre el dataset sintetico Moving Fashion-MNIST; no generaliza a video real ni a otras resoluciones.
- No es un modelo de lenguaje ni multimodal: no genera texto, no responde preguntas y no admite instrucciones.
- Riesgo de alucinacion en el sentido de predicciones fisicamente implausibles: al ser un modelo de forecasting, puede producir fotogramas futuros incoherentes fuera de la distribucion de entrenamiento.
- Sin datos de sesgo documentados; el dataset base (Fashion-MNIST) contiene categorias de prendas y podria arrastrar sesgos de representacion, no evaluados en la informacion disponible.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los terminos del dataset de entrenamiento pueden limitar algunos usos; conviene revisarlos antes de un uso comercial.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no se han reevaluado tras la conversion a safetensors.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.
- Sin mantenimiento ni garantias: 0 descargas y 0 likes en el momento de la consulta; el autor puede retirar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_van_one_ep200
- Repositorio OpenSTL (codigo): https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (arXiv 2306.11249): https://arxiv.org/abs/2306.11249
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
