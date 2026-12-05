# dronefreak/OpenSTL-kth20_simvp_van_one_ep100

## Resumen

OpenSTL-kth20_simvp_van_one_ep100 es un checkpoint de prediccion espacio-temporal de video publicado por el usuario dronefreak como espejo no oficial del release `kth20-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una red de forecasting de video que, a partir de 10 fotogramas observados de 128x128 en escala de grises, predice los 20 fotogramas siguientes de una secuencia de acciones humanas del dataset KTH Actions.

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con un backbone VAN (Visual Attention Network) como encoder/decoder convolucional. Cuenta con 14,89 millones de parametros y unos 73,8 GFLOPs por inferencia, lo que lo situa en el rango de modelos ligeros ejecutables en CPU o en GPUs de consumo. Se entreno durante 100 epocas con un schedule OneCycle sobre KTH.

Su relevancia es acotada y de nicho: sirve como referencia reproducible para investigacion en prediccion de video, como baseline en benchmarks de OpenSTL y como ejemplo de empaquetado en safetensors de un checkpoint originalmente distribuido en `.pth`. No es un modelo de proposito general ni soporta texto, codigo ni tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + VAN (encoder-decoder convolucional con atencion visual) |
| Parametros totales | 14.901.441 (14,89 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas, salida de 20 fotogramas |
| Tipos de cuantizacion | no disponible (checkpoint en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KTH Actions con terminos propios |
| Formato de pesos | safetensors (principal) y `.pth` original de PyTorch |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puramente convolucional que sustituye los componentes recurrentes o de atencion costosos por un encoder espacial, un traductor temporal y un decoder espacial. En esta variante, el backbone del encoder/decoder es VAN (Visual Attention Network), que introduce mecanismos de atencion espacial eficientes sobre convoluciones. La entrada es un tensor de forma `10 x 1 x 128 x 128` (10 fotogramas, 1 canal, 128x128) y la salida es `20 x 1 x 128 x 128`.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KTH Actions (Schüldt, Laptev y Caputo, ICPR 2004), que contiene secuencias de seis acciones humanas (caminar, correr, correr en el sitio, saludar, aplaudir y boxear) en escala de grises. No se documenta el numero exacto de tokens ni la composicion detallada del split, aunque es el protocolo estandar de KTH en OpenSTL. No hay RLHF ni DPO: es un modelo de regresion supervisada con perdida MSE. El checkpoint es un espejo bit-identico del `.pth` original, con prefijo DDP `module.` eliminado y verificacion de carga estricta con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 20 siguientes.
- Forecasting espacio-temporal en escala de grises a 128x128.
- Modelado de movimiento humano en las seis clases de KTH Actions.
- Inferencia en CPU y GPU (verificado forward pass en CPU con OpenSTL v0.3.0).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Baseline de investigacion en prediccion de video: util para comparar nuevas arquitecturas contra SimVP+VAN en el protocolo KTH 10→20 con metricas MSE, MAE, SSIM, PSNR y LPIPS reproducibles.
- Reproducibilidad de experimentos: al estar en safetensors con `config.json` y loader `openstl_hub.py`, permite cargar el modelo de forma determinista en pipelines de evaluacion automatizados.
- Prototipado de vigilancia o analisis de movimiento: con clips de 10 fotogramas en grises se puede anticipar la trayectoria de una persona en escenas controladas, aunque la resolucion 128x128 limita su uso real.
- Docencia y demos de video prediction: el tamano de 14,9 M y 73,8 GFLOPs permite ejecutarlo en portatiles para ilustrar forecasting espacio-temporal.
- Pruebas de integracion de OpenSTL: sirve como checkpoint de referencia para validar versiones de la libreria, carga estricta y compatibilidad de formatos.
- Generacion de datos sinteticos de movimiento para aumento de dataset: los 20 fotogramas predichos pueden usarse como secuencias aumentadas en tareas de clasificacion de acciones, con cautela por la deriva acumulada.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 14,9 M | 73,8 G | 55 | 45,05 | 409,1 | 0,9074 | 27,07 | 0,23116 |

No se proporcionan comparaciones directas con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (14,9 M de parametros mas activaciones de 10x1x128x128 y 20x1x128x128).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 55 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-kth20_simvp_van_one_ep100 | 14,9 M | 10→20 fotogramas 128x128 | Prediccion de video KTH | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (kth20) | no disponible en la informacion | 10→20 fotogramas 128x128 | Prediccion de video KTH | Apache-2.0 (OpenSTL) | Release OpenSTL |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | 10→20 fotogramas 128x128 | Prediccion de video KTH | Apache-2.0 (OpenSTL) | Release OpenSTL |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- Dominio muy restringido: solo acciones humanas de KTH en escala de grises a 128x128; no generaliza a video en color, escenas complejas ni otras resoluciones.
- Deriva acumulada: la prediccion de 20 fotogramas sufre degradacion progresiva; los ultimos fotogramas son menos fiables.
- Posibles sesgos del dataset KTH: escenas controladas, pocos sujetos y seis acciones, lo que limita la representatividad.
- Riesgo de alucinacion visual: el modelo puede generar movimiento plausible pero incorrecto en secuencias fuera de distribucion.
- Licencia de los pesos Apache-2.0, pero los datos de entrenamiento KTH Actions tienen terminos propios que restringen el uso comercial; conviene revisarlos antes de cualquier despliegue productivo.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL y los autores originales pueden solicitar cambios o retirada.
- Metricas no re-evaluadas por el mirror; proceden de la documentacion de OpenSTL.
- Sin soporte documentado de cuantizacion ni de runtimes de inferencia optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_simvp_van_one_ep100
- Dataset KTH Actions (espejo): https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kth20: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
