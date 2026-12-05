# dronefreak/OpenSTL-mmnist_simvp_s_uniformer_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_uniformer_one_ep200 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST, publicado como espejo no oficial en Hugging Face por el usuario dronefreak. El modelo original forma parte de OpenSTL, un marco de evaluacion comparativa de aprendizaje predictivo espacio-temporal desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. La arquitectura combina SimVP (un predictor convolucional de extremo a extremo) con bloques UniFormer para modelar dependencias locales y globales en la dimension temporal.

El modelo resuelve una tarea acotada: dado un clip de 10 fotogramas de 64x64 en escala de grises con digitos MNIST en movimiento, predecir los 10 fotogramas siguientes. Con 44,83 millones de parametros y un coste de 16,5 GFLOPs por muestra, es un modelo ligero pensado para investigacion y validacion de metodos de forecasting espacio-temporal, no para generacion de video en produccion. Su relevancia es fundamentalmente metodologica: sirve como referencia reproducible para comparar variantes de arquitecturas predictivas sobre un benchmark estandar y de bajo coste computacional.

El checkpoint se distribuye con pesos en safetensors bit-identicos al `.pth` original de la release `mmnist-weights`, junto con el log de entrenamiento, un `config.json` con los hiperparametros y un script de carga (`openstl_hub.py`) que reconstruye el modelo y realiza una carga estricta. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (convolucional espacio-temporal con atencion tipo transformer) |
| Parametros totales | 44.839.425 (44,83 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 10 fotogramas de entrada (10 x 1 x 64 x 64); salida de 10 fotogramas |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth |
| FLOPs por muestra | 16,5 G |
| FPS (referencia) | 296 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP con un encoder y decoder convolucionales que comprimen y reconstruyen la secuencia de fotogramas en el espacio latente, y un modulo de traduccion intermedio en el que se insertan bloques UniFormer. UniFormer combina atencion local (ventanas espacio-temporales) con atencion global, lo que permite capturar tanto la dinamica de corto alcance entre pixeles vecinos como dependencias de mayor alcance entre fotogramas. La entrada es un tensor de forma 10 x 1 x 64 x 64 y la salida tiene la misma forma, con prediccion directa de los 10 fotogramas futuros.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan dentro del encuadre (Srivastava et al., ICML 2015). No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de forecasting visual. El checkpoint es un espejo no oficial del `.pth` publicado en la release `mmnist-weights` de OpenSTL; el autor verifica round-trip bit-exacto a safetensors, carga estricta y forward en CPU con OpenSTL v0.3.0, pero no ha re-evaluado las metricas.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados en escala de grises a 64x64.
- Forecasting espacio-temporal: modela trayectorias de objetos en movimiento dentro de secuencias sinteticas.
- Reconstruccion de secuencias: puede emplearse para tareas de interpolacion o completado de frames dentro del mismo dominio.
- Inferencia en CPU y GPU: el forward pass funciona en CPU, lo que facilita la reproducibilidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video en escala de grises.
- Integracion con el ecosistema OpenSTL para benchmarking y comparacion con otras variantes (SimVP, PredRNN, ConvLSTM, etc.).

## Casos de uso

- Reproduccion de benchmarks academicos: sirve como referencia fija para comparar nuevas arquitecturas de prediccion espacio-temporal sobre Moving MNIST con las mismas metricas (MSE, MAE, SSIM, PSNR) y el mismo protocolo 10 a 10.
- Docencia e investigacion en video prediction: el bajo coste (16,5 GFLOPs, 44,8 M de parametros) permite entrenar y evaluar variantes en una sola GPU consumer, ideal para cursos y trabajos fin de master.
- Validacion de pipelines de despliegue: al cargar en CPU con OpenSTL v0.3.0 y safetensors, es util para probar integraciones de inferencia sin depender de GPU.
- Pruebas de cuantizacion y optimizacion: su tamano reducido lo hace adecuado para experimentar con tecnicas de compresion, pruning o exportacion a otros runtimes sin un coste elevado.
- Generacion de secuencias sinteticas de digitos en movimiento: util para aumentar datasets de juguete en tareas de tracking o deteccion sobre MNIST animado.
- Baseline en estudios de forecasting fisico simplificado: permite medir la capacidad de un modelo convolucional-atencional para extrapolar dinamicas simples antes de escalar a dominios reales (trafico, meteorologia, video real).

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 44,8 M | 16,5 G | 296 | 30,38 | 85,87 | 0,9308 | 22,13 |

No se han publicado en la informacion disponible comparaciones numericas con otros checkpoints concretos de OpenSTL sobre Moving MNIST.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en fp32 para lotes pequenos (44,8 M de parametros, ~180 MB de pesos, mas activaciones de 10 x 1 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050, RTX 3050, RTX 4090, A100 o H100 sin problemas.
- Cabe holgadamente en GPU consumer, incluidas las integradas de portatiles recientes con soporte CUDA.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, script `openstl_hub.py` incluido, y exportacion manual a ONNX o TorchScript. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 296 FPS de referencia segun la model card, aunque la medicion exacta depende del hardware y no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + UniFormer (este) | 44,8 M | 10 frames 64x64 | Moving MNIST 10 a 10 | Apache-2.0 | Hugging Face (espejo), release OpenSTL |
| SimVP baseline (OpenSTL) | ~13-58 M segun variante | 10 frames 64x64 | Moving MNIST 10 a 10 | Apache-2.0 | Release OpenSTL |
| PredRNN / PredRNN-v2 (OpenSTL) | no disponible en la informacion | 10 frames 64x64 | Moving MNIST 10 a 10 | Apache-2.0 | Release OpenSTL |
| ConvLSTM (OpenSTL) | no disponible en la informacion | 10 frames 64x64 | Moving MNIST 10 a 10 | Apache-2.0 | Release OpenSTL |

No se dispone de metricas comparativas detalladas de estas alternativas en la informacion proporcionada; la comparacion cuantitativa requeriria consultar la documentacion de OpenSTL.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST (digitos en escala de grises a 64x64); no generaliza a video real, color, alta resolucion ni escenas naturales.
- Horizonte fijo: entrada y salida de 10 fotogramas; no admite ventanas variables sin reentrenamiento o adaptacion.
- Metricas no re-evaluadas: el autor del espejo no ha reproducido los numeros; provienen de la documentacion de OpenSTL.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir trayectorias fisicamente implausibles en secuencias fuera de distribucion.
- Sesgos: hereda los sesgos de MNIST (digitos manuscritos occidentales); no aplica sesgo linguistico.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, codigo, razonamiento ni tareas de NLP.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; pueden solicitar cambios o retirada.
- Sin soporte documentado de cuantizacion: no hay versiones GGUF, AWQ ni GPTQ publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_uniformer_one_ep200
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper UniFormer (citado como referencia adicional): no disponible en la informacion proporcionada
- Paper Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la informacion proporcionada
