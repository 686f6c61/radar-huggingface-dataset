# dronefreak/OpenSTL-human_simvp_incepu_cos_ep50

## Resumen

OpenSTL-human_simvp_incepu_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M con el metodo SimVP combinado con el modelo IncepU. Lo publica el usuario dronefreak como espejo no oficial de los pesos `human_simvp_incepu_cos_ep50.pth` del repositorio OpenSTL (CAIRI AI Lab, Westlake University), convertidos a safetensors con una copia bit a bit identica. No es un modelo de lenguaje: es un modelo convolucional que recibe 4 fotogramas RGB de 256x256 y predice los 4 fotogramas siguientes.

El modelo resuelve el problema de forecasting espacio-temporal de secuencias de movimiento humano, una tarea de vision por computador con aplicaciones en animacion, vigilancia y analisis biomecanico. Con 41,16 millones de parametros y un coste de 197 GFLOPs por inferencia, es un modelo ligero que corre a unas 26 FPS en el hardware de referencia del benchmark.

Su relevancia actual es acotada: se trata de un artefacto de investigacion para reproducir resultados del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), no de un modelo listo para produccion. La licencia Apache-2.0 del codigo no elimina las restricciones academicas de Human3.6M, que condicionan el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + IncepU (convolucional espacio-temporal, no transformer) |
| Parametros totales | 41.156.355 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento con licencia academica propia |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro para prediccion espacio-temporal que sustituye los bloques recurrentes o de atencion por un encoder-decoder convolucional con modulos de traduccion temporal. La variante IncepU sustituye los bloques basicos por modulos de tipo Inception, lo que aumenta la capacidad de capturar patrones a multiples escalas espaciales sin disparar el numero de parametros. El modelo recibe una secuencia de 4 fotogramas de 3 canales y 256x256 pixeles y devuelve otros 4 fotogramas de la misma forma.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre Human3.6M (Ionescu et al., TPAMI 2014), un dataset de captura de movimiento humano con videos multi-vista. No se documenta en la informacion disponible el numero de tokens o muestras exactas, la composicion del dataset ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo). No hay innovaciones de decodificacion especulativa ni atencion lineal; la contribucion tecnica es la propia arquitectura SimVP-IncepU evaluada en el benchmark OpenSTL.

## Capacidades

- Prediccion de video a corto plazo: dado un contexto de 4 fotogramas, genera los 4 siguientes.
- Forecasting espacio-temporal de movimiento humano en resolucion 256x256.
- Modelado de dinamica temporal y espacial mediante convoluciones multi-escala (IncepU).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues (no procesa texto).
- Sin modo thinking, vision general, audio ni otras modalidades fuera del video RGB.
- Salida en el espacio de pixeles; no produce representaciones semanticas ni detecciones.

## Casos de uso

- Reproduccion de benchmarks academicos: cargar el checkpoint con OpenSTL v0.3.0 y verificar las metricas publicadas (MSE 115.8, SSIM 0.9822, PSNR 33.73) sobre Human3.6M para comparar variantes de SimVP.
- Investigacion en prediccion de video: usar el modelo como baseline convolucional frente a arquitecturas transformer o SSM en experimentos de forecasting espacio-temporal.
- Interpolacion y extension de secuencias de movimiento: predecir fotogramas futuros a partir de 4 observados en entornos controlados de captura de movimiento.
- Prototipado en animacion y previsualizacion: generar los siguientes fotogramas de una secuencia de movimiento humano para validar pipelines de sintesis antes de invertir en modelos mayores.
- Analisis de movimiento en laboratorio: estudiar la dinamica predicha por el modelo como aproximacion de la continuidad del movimiento en secuencias de Human3.6M.
- Docencia y formacion: ejemplo practico de arquitectura convolucional espacio-temporal y de evaluacion con MSE, MAE, SSIM, PSNR y LPIPS en un curso de vision por computador.
- Validacion de infraestructura de despliegue: modelo pequeno (0,3 GB de repo) util para probar pipelines de inferencia PyTorch con safetensors y carga estricta.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 41,2M | 197,0 | 26 | 115,8 | 1511,5 | 0,9822 | 33,73 | 0,03467 |

No se han publicado en la informacion disponible comparaciones numericas con otros checkpoints del mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 41,16M de parametros en FP32 los pesos ocupan unos 165 MB y la activacion para un batch de 1 con 4 fotogramas de 256x256 es moderada, por lo que deberia caber en GPUs de consumo con 4-8 GB.
- GPU recomendadas: no se especifican; el benchmark reporta 26 FPS en el hardware de referencia de OpenSTL (no detallado).
- Cabe en GPU de consumo: previsiblemente si (RTX 3060 o superiores), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama OpenSTLv0.3.0), `timm<=0.6.11`, `huggingface_hub` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 26 FPS segun la tabla de resultados; latencia por inferencia no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros checkpoints de OpenSTL (por ejemplo, variantes con ViT, PredRNN o MIM) ni de modelos de prediccion de video comparables, por lo que no es posible construir una tabla comparativa fiable sin inventar cifras.

## Limitaciones y advertencias

- Modelo de investigacion: no es un modelo de proposito general ni un asistente conversacional.
- Ventana fija de 4 fotogramas de entrada y salida; no admite contextos variables sin reentrenamiento.
- Entrenado exclusivamente sobre Human3.6M, por lo que generalizara mal fuera de ese dominio (escenas, camaras y sujetos distintos).
- Riesgo de artefactos y desenfoque en predicciones a partir del cuarto fotograma; el error acumulado crece con el horizonte.
- Sesgos derivados del dataset: sujetos, iluminacion, puntos de vista y acciones limitados a los de Human3.6M.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir el uso comercial de modelos entrenados con ella; hay que revisarlos antes de cualquier despliegue.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y no se han re-evaluado las metricas; la verificacion se limita a la carga estricta y a un forward en CPU.
- No redistribuye el dataset ni ofrece garantias de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_incepu_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
