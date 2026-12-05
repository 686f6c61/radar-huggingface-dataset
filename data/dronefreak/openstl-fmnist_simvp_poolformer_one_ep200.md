# dronefreak/OpenSTL-fmnist_simvp_poolformer_one_ep200

## Resumen

OpenSTL-fmnist_simvp_poolformer_one_ep200 es un checkpoint de prediccion espacio-temporal (video prediction) publicado por el usuario dronefreak como espejo no oficial del release `mfmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una red de prediccion de fotogramas futuros entrenada sobre el benchmark Moving Fashion-MNIST, que recibe 10 fotogramas de 1 canal a 64x64 y genera los 10 siguientes.

El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional para dinamica temporal) con un backbone PoolFormer en lugar de las convoluciones habituales, siguiendo la linea de trabajo del benchmark OpenSTL presentado en NeurIPS 2023 Datasets and Benchmarks Track (arXiv:2306.11249). Con 37,12 millones de parametros y 14,1 GFLOPs por inferencia, es un modelo pequeno orientado a investigacion y reproduccion de resultados, no a produccion general.

Su relevancia es acotada pero clara: sirve como referencia reproducible y en formato safetensors para experimentos de forecasting espacio-temporal, y como ejemplo de integracion de checkpoints academicos en el ecosistema Hugging Face mediante un loader propio (`openstl_hub.py`). El checkpoint es bit-identico al `.pth` original y se ha verificado con carga estricta en OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone PoolFormer (codificador-decodificador convolucional para prediccion espacio-temporal) |
| Parametros totales | 37.115.393 (37,12 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada (10 x 1 x 64 x 64) y 10 de salida |
| Tipos de cuantizacion | no disponible (no se documentan variantes GGUF, INT8 ni FP16) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que separa la extraccion de caracteristicas espaciales del modelado temporal: un codificador reduce cada fotograma a una representacion latente, un modulo de traduccion modela la evolucion temporal en el espacio latente y un decodificador reconstruye los fotogramas futuros. En esta variante el extractor espacial se sustituye por PoolFormer, un backbone basado en capas de pooling con conexiones residuales en lugar de atencion, lo que reduce coste computacional manteniendo capacidad de representacion. La entrada y salida son tensores de forma `(batch, 10, 1, 64, 64)`.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving Fashion-MNIST, un dataset sintetico generado a partir de Fashion-MNIST (Xiao et al., 2017) en el que las imagenes de prendas se desplazan por el plano de la imagen para crear secuencias con movimiento conocido. No se documenta el numero exacto de tokens ni la composicion detallada del dataset mas alla de su origen sintetico, ni se indica uso de RLHF o DPO (no aplica a este tipo de modelo). Las metricas reportadas provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas en escala de grises de 64x64, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias sinteticas de movimiento de objetos.
- Reconstruccion de trayectorias simples de desplazamiento (el dataset Moving Fashion-MNIST contiene movimientos controlados).
- Carga estricta en PyTorch mediante el loader `openstl_hub.py` incluido en el repo.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues, de vision general, audio ni modo thinking.
- No es un modelo generativo de texto: no produce lenguaje natural.

## Casos de uso

- Reproduccion de resultados academicos: permite replicar la fila de 200 epocas de SimVP + PoolFormer en Moving Fashion-MNIST (MSE 30,02; MAE 113,07; SSIM 0,8750; PSNR 21,95) sin depender del `.pth` original, gracias a la copia safetensors bit-identica.
- Baseline en investigacion de prediccion de video: sirve como punto de comparacion para nuevas arquitecturas espacio-temporales sobre un dataset sintetico de bajo coste computacional (14,1 GFLOPs por muestra).
- Pruebas de integracion de pipelines OpenSTL: el loader y el `config.json` con hiperparametros registrados facilitan validar instalaciones de OpenSTL v0.3.0 y `timm<=0.6.11` en entornos CI.
- Docencia y divulgacion: el GIF comparativo de ground truth frente a prediccion y el tamano reducido (0,3 GB de repo) lo hacen adecuado para explicar conceptos de forecasting espacio-temporal en cursos.
- Prototipado de seguimiento de objetos simples: con secuencias de entrada de 10 fotogramas puede evaluarse la capacidad de un modelo convolucional para extrapolar movimiento en escenarios controlados.
- Benchmarking de hardware: sus 37 M de parametros y 341 FPS reportados permiten medir throughput de inference en CPU y GPU consumer con cargas realistas pero ligeras.
- Verificacion de conversiones de formato: util para validar flujos de conversion `.pth` a safetensors con comprobacion de identidad bit a bit.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 37,1 M | 14,1 G | 341 | 30,02 | 113,07 | 0,8750 | 21,95 |

No se han publicado en la informacion disponible resultados comparativos con otras variantes de SimVP ni con modelos alternativos sobre el mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37 M de parametros en FP32 el modelo ocupa aproximadamente 150 MB, y un batch pequeno de clips de 10x1x64x64 requiere pocos cientos de MB adicionales.
- GPU recomendadas: cualquier GPU moderna es suficiente; se ha verificado forward pass en CPU. Para lotes grandes, una RTX 3060 o superior es mas que suficiente; A100/H100 solo tendrian sentido para barridos masivos de experimentos.
- Cabe holgadamente en GPU consumer, incluidas GTX 1650, RTX 3050 y superiores.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput reportado: 341 FPS en la configuracion de referencia de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + PoolFormer (este) | 37,1 M | 10 -> 10 fotogramas 64x64 | MSE 30,02; SSIM 0,8750 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes SimVP en OpenSTL | no disponible en la informacion | 10 -> 10 fotogramas 64x64 | no disponible | Apache-2.0 | release OpenSTL |
| Otros metodos del benchmark OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 10 -> 10 fotogramas 64x64 | no disponible | Apache-2.0 | release OpenSTL |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa cuantitativa queda pendiente de consultar el paper de OpenSTL.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice secuencias de 10 fotogramas en escala de grises a 64x64; no generaliza a otros dominios, resoluciones ni a tareas de lenguaje.
- Entrenado exclusivamente sobre Moving Fashion-MNIST, un dataset sintetico; el rendimiento en video real no esta evaluado y probablemente sea pobre.
- Riesgo de degradacion acumulada: al ser prediccion a corto plazo, errores en fotogramas iniciales se propagan en la secuencia generada.
- Las metricas provienen de la documentacion de OpenSTL y no han sido re-evaluadas por el autor del espejo; deben tratarse como referencia no verificada de forma independiente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, que pueden solicitar cambios o retirada.
- Requiere la rama `OpenSTLv0.3.0` y `timm<=0.6.11`; versiones mas recientes de timm pueden romper la carga.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (Fashion-MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Sin soporte documentado de cuantizacion, exportacion a ONNX ni despliegue en runtimes de inferencia estandar fuera de PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-fmnist_simvp_poolformer_one_ep200
- Repo benchmark agregado: https://huggingface.co/dronefreak/OpenSTL-MovingFMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mfmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mfmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
