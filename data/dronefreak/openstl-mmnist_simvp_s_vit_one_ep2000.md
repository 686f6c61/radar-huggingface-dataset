# dronefreak/OpenSTL-mmnist_simvp_s_vit_one_ep2000

## Resumen

OpenSTL-mmnist_simvp_s_vit_one_ep2000 es un checkpoint de prediccion video-espaciotemporal entrenado sobre el conjunto de datos Moving MNIST. No es un modelo de lenguaje: es un modelo de vision para forecasting de secuencias de video, desarrollado originalmente por el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). Esta publicacion concreta es un espejo no oficial creado por el usuario dronefreak que convierte el checkpoint original en formato safetensors con carga estricta verificada.

El modelo combina la arquitectura SimVP (Simplified Video Prediction) con un backbone ViT (Vision Transformer) y resuelve la tarea de predecir 10 fotogramas futuros a partir de 10 fotogramas observados de secuencias de 64x64 en escala de grises. Cuenta con 46,10 millones de parametros y un coste computacional de 16,9 GFLOPs, lo que lo situa en el rango de modelos ligeros aptos para experimentacion en una sola GPU.

Su relevancia es fundamentalmente academica y de reproducibilidad: permite a investigadores cargar el checkpoint original de OpenSTL sin depender del formato .pth y validar resultados de prediccion espaciotemporal con una API minima. No esta pensado para produccion ni para tareas genericas de vision o lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ViT (encoder espacial ViT, predictor temporal convolucional SimVP) |
| Parametros totales | 46.102.273 (46,10 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (secuencia de entrada fija de 10 fotogramas de 1x64x64) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (modelo de vision, no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (copia bit-identica) y .pth original |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs | 16,9 G |
| FPS | 290 |
| Epocas de entrenamiento | 2000 (OneCycle) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que sustituye los complejos modulos recurrentes o de atencion espaciotemporal por un diseno puramente convolucional: un encoder espacial que comprime cada fotograma, un traductor temporal que modela la evolucion entre fotogramas y un decoder que reconstruye la prediccion. En esta variante, el encoder espacial se sustituye por un Vision Transformer (ViT), de ahi la denominacion SimVP + ViT. El modelo recibe una secuencia de 10 fotogramas en escala de grises de 64x64 y emite los 10 fotogramas siguientes.

El entrenamiento se realizo durante 2000 epocas con un scheduler OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se desplazan por el plano con rebotes. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision supervisado. El checkpoint publicado es una copia bit-exacta del original de la release `mmnist-weights` de OpenSTL, verificada con carga estricta y forward pass en CPU con OpenSTL v0.3.0; las metricas no se han re-evaluado.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados.
- Forecasting espaciotemporal sobre secuencias sinteticas de digitos en movimiento (Moving MNIST).
- Reconstruccion de trayectorias de objetos simples con movimiento aproximadamente lineal y rebotes.
- Inferencia en CPU y GPU sin dependencias de gran tamano (PyTorch + timm <= 0.6.11).
- Carga estricta mediante `openstl_hub.load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general, audio ni modo thinking. Es un modelo especializado y de proposito unico.

## Casos de uso

- Reproduccion de resultados de OpenSTL: cargar el checkpoint en safetensors y verificar las metricas publicadas (MSE 19,74, SSIM 0,9539) sobre el split de test de Moving MNIST, sin depender del formato .pth original.
- Docencia en vision por computador: ilustrar el pipeline completo de prediccion de video (encoder espacial, traductor temporal, decoder) con un modelo de 46 M de parametros que cabe en cualquier portatil.
- Baseline para investigacion en forecasting: usar este checkpoint como referencia de SimVP + ViT frente a variantes como PredRNN, ConvLSTM o Earthformer en experimentos comparativos.
- Prototipado de pipelines de inferencia: integrar `openstl_hub.py` en scripts de evaluacion que necesiten cargar pesos de forma determinista y sin codigo de entrenamiento.
- Pruebas de infraestructura de despliegue: dado su bajo coste (16,9 GFLOPs, 290 FPS), sirve para validar entornos de inferencia en CPU o GPU consumer antes de escalar a modelos mayores.
- Generacion de visualizaciones y demos: producir GIFs comparativos de ground truth frente a prediccion para articulos, clases o presentaciones tecnicas, como el incluido en el repo.
- Validacion de conversiones de formato: el repo documenta el round-trip bit-exacto .pth → safetensors, util como test de regresion en herramientas de conversion de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 46,1 M | 16,9 G | 290 | 19,74 | 61,65 | 0,9539 | 24,59 |

No se proporcionan comparaciones numericas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (46 M de parametros, ~185 MB de pesos, mas activaciones de una secuencia 10x1x64x64). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad.
- CPU: inferencia viable en CPU; el forward pass esta verificado en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con OpenSTL (rama OpenSTLv0.3.0) y timm <= 0.6.11. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: 290 FPS segun la documentacion de OpenSTL (hardware de referencia no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ViT (este) | 46,1 M | 10 x 1 x 64 x 64 | Prediccion de video | Apache-2.0 | HF (espejo) |
| SimVP (variante base) | no disponible | 10 x 1 x 64 x 64 | Prediccion de video | Apache-2.0 | Release OpenSTL |
| PredRNN / ConvLSTM | no disponible | 10 x 1 x 64 x 64 | Prediccion de video | no disponible | Release OpenSTL |
| Earthformer | no disponible | variable | Forecasting espaciotemporal | no disponible | Release OpenSTL |

Los datos de los modelos alternativos no estan detallados en la informacion proporcionada; se citan como familias incluidas en el benchmark OpenSTL, pero sin cifras verificables en este contexto.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con Moving MNIST (digitos sinteticos en movimiento), no generaliza a video real ni a otras resoluciones.
- Resolucion y modalidad fijas: solo acepta 1 canal, 64x64 y secuencias de 10 fotogramas; no admite otras formas de entrada sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no procesa texto, audio ni imagenes naturales.
- Metricas no re-evaluadas: los valores de la tabla proceden de la documentacion de OpenSTL, no de una medicion independiente del espejo.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Dependencias fragiles: requiere la rama OpenSTLv0.3.0 y timm <= 0.6.11; versiones mas recientes pueden romper la carga estricta.
- Terminos de los datos: aunque la licencia del codigo y pesos es Apache-2.0, el dataset Moving MNIST (derivado de MNIST) tiene sus propios terminos que pueden restringir ciertos usos.
- Sin uso comercial claro mas alla de la licencia: el modelo es de investigacion; no hay garantias de robustez ni soporte.
- Riesgo de sobreajuste al dataset sintetico: las predicciones pueden degradarse rapidamente con trayectorias no vistas o ruido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_vit_one_ep2000
- Repo benchmark Moving MNIST: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto oficial): https://www.apache.org/licenses/LICENSE-2.0
