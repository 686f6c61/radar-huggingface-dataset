# dronefreak/OpenSTL-mmnist_simvp_s_gsta_one_ep2000

## Resumen

OpenSTL SimVP + gSTA para Moving MNIST es un checkpoint de investigación de predicción espacio-temporal (spatiotemporal forecasting) entrenado sobre el conjunto de datos Moving MNIST. No es un modelo de lenguaje: es una red convolucional recurrente que, dadas 10 fotogramas de vídeo de 64x64 píxeles en escala de grises, genera los 10 fotogramas siguientes. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL, publicado en el track Datasets and Benchmarks de NeurIPS 2023.

El modelo combina la arquitectura SimVP (SimVP: Simpler yet Better Video Prediction) con el módulo de atención espacial gSTA (gated Spatio-Temporal Attention). Con 46,77 millones de parámetros y 16,5 GFLOPs por inferencia, está pensado como referencia reproducible para comparar métodos de predicción de vídeo, no como producto final.

Este repositorio concreto es un espejo no oficial del checkpoint original `mmnist_simvp_s_gsta_one_ep2000.pth` publicado en el release `mmnist-weights` del repositorio GitHub de OpenSTL, convertido a safetensors con verificación de ida y vuelta bit a bit. Resulta relevante para quien quiera reproducir los resultados del paper sin depender de descargas desde GitHub Releases y con un formato de pesos estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + gSTA (convolucional espacio-temporal con atención gated) |
| Parametros totales | 46.786.561 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 64 x 64 |
| Tipos de cuantizacion | no disponible (solo pesos fp32 en safetensors y .pth) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 64 x 64 entrada, 10 x 1 x 64 x 64 salida |
| FLOPs por inferencia | 16,5 GFLOPs |
| FPS reportado | 282 |
| Epocas de entrenamiento | 2001 |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un modelo de predicción de vídeo que prescinde de módulos recurrentes explícitos y de mecanismos de atención complejos, apostando por un encoder convolucional, un traductor intermedio y un decoder convolucional. La variante gSTA añade un módulo de atención espacio-temporal con compuerta (gated Spatio-Temporal Attention) que pondera las representaciones intermedias antes de la reconstrucción de los fotogramas. El resultado es una red puramente convolucional con atención ligera, entrenable de extremo a extremo en una sola GPU.

El entrenamiento se realizó durante 2001 épocas sobre Moving MNIST, un conjunto sintético generado a partir de dígitos MNIST (Srivastava et al., ICML 2015) en el que dos dígitos se desplazan por un lienzo de 64x64 con rebotes en los bordes. No hay RLHF, DPO ni ajuste por preferencias: es entrenamiento supervisado con pérdida de reconstrucción sobre los fotogramas futuros. El checkpoint se corresponde con la configuración "small" (sufijo `_s_`) del benchmark OpenSTL y fue entrenado con learning rate 1e-3 según la receta oficial del repositorio.

## Capacidades

- Predicción de vídeo a corto plazo: genera 10 fotogramas futuros a partir de 10 fotogramas observados, manteniendo resolución 64x64 y un canal.
- Predicción espacio-temporal determinista: produce una única trayectoria, no distribuciones ni múltiples muestras.
- Modelado de movimiento de objetos: aprende trayectorias de dígitos con rebotes en los bordes del lienzo.
- Reconstrucción con métricas de imagen: salida comparable píxel a píxel con la verdad de referencia (MSE, MAE, SSIM, PSNR).
- Inferencia en CPU y GPU con un único forward pass, sin decodificación autoregresiva.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de benchmarks académicos: sirve como referencia exacta de la fila "2000 epoch" de la tabla de OpenSTL para Moving MNIST, permitiendo verificar implementaciones propias contra un checkpoint conocido.
- Investigación en predicción de vídeo: punto de partida para ablaciones sobre el módulo gSTA, cambiando la atención o el número de épocas y comparando con estas métricas de referencia.
- Docencia y divulgación: ejemplo compacto (46,8 M de parámetros) para explicar arquitecturas encoder-traductor-decoder en predicción espacio-temporal sin la complejidad de un transformer generativo.
- Validación de pipelines de conversión de pesos: el repo incluye la verificación de ida y vuelta bit a bit entre `.pth` y safetensors, útil como caso de prueba de herramientas de serialización.
- Pruebas de integración de OpenSTL v0.3.0: el loader `openstl_hub.py` permite cargar el modelo de forma estricta y ejecutar un forward en CPU, lo que facilita tests de regresión del framework.
- Prototipado de sistemas de forecasting sobre datos sintéticos: antes de pasar a datasets reales (KTH, Human3.6M, WeatherBench), se puede validar la infraestructura de entrenamiento e inferencia con este checkpoint.
- Demostraciones visuales: el GIF incluido en el repo muestra verdad de referencia frente a predicción, útil para materiales docentes o presentaciones.

## Benchmarks y rendimiento

Resultados reportados en la documentación de OpenSTL (no re-evaluados en este espejo):

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 46,8 M | 16,5 G | 282 | 15,05 | 49,80 | 0,9675 | 25,97 |

No se han publicado en la información disponible resultados comparativos con otros métodos del benchmark para este checkpoint concreto; la tabla completa de OpenSTL incluye SimVP, PredRNN, PhyDNet, ConvLSTM y variantes, pero sus cifras no se detallan aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 para un batch de tamaño 1 (46,8 M de parámetros x 4 bytes ≈ 187 MB de pesos, más activaciones de un vídeo de 10x1x64x64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo cabe holgadamente en GPUs de consumo.
- CPU: la inferencia en CPU es viable; el repo verifica un forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el loader `openstl_hub.py` descarga y reconstruye el modelo desde el log. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Throughput: 282 FPS reportados por OpenSTL en la configuración de referencia (hardware no especificado en la información disponible). La latencia por inferencia individual no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + gSTA (este) | 46,8 M | 10 x 1 x 64 x 64 | Prediccion de video Moving MNIST | Apache-2.0 | Hugging Face (espejo) y GitHub Releases |
| SimVP (sin gSTA) | no disponible | 10 x 1 x 64 x 64 | Prediccion de video Moving MNIST | Apache-2.0 | OpenSTL |
| PredRNN / PredRNN++ | no disponible | secuencias variables | Prediccion de video | codigo abierto | OpenSTL |
| PhyDNet | no disponible | secuencias variables | Prediccion de video con priors fisicos | codigo abierto | OpenSTL |
| ConvLSTM | no disponible | secuencias variables | Prediccion de video | codigo abierto | OpenSTL |

Las cifras concretas de parámetros y métricas de los métodos alternativos no están disponibles en la información proporcionada; se remite a la tabla completa del paper de OpenSTL (arXiv:2306.11249).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con Moving MNIST sintético; no generaliza a vídeo real, texto, imágenes naturales ni otras resoluciones.
- Entrada y salida fijas: 10 fotogramas de 64x64 en un canal; no admite otras formas sin reentrenamiento.
- Métricas no re-evaluadas: el espejo declara que los números provienen de la documentación de OpenSTL y no se han vuelto a medir; posibles discrepancias con el entorno original.
- Espejo no oficial: no está afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Licencia del dato de entrenamiento: Moving MNIST se deriva de MNIST, cuyos términos pueden imponer restricciones adicionales al uso comercial aunque el código sea Apache-2.0.
- Sin capacidades de lenguaje: no debe evaluarse como modelo conversacional ni usarse para tareas de NLP, tool calling o agentes.
- Riesgo de alucinación en el sentido generativo: al ser determinista, no "inventa" contenido semántico, pero puede producir predicciones visualmente plausibles y físicamente incorrectas en trayectorias ambiguas.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones posteriores pueden romper la carga estricta.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ; el despliegue eficiente en entornos sin PyTorch no está soportado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_gsta_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- GIF de demostracion: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_gsta_one_ep2000/resolve/main/assets/mmnist_SimVP_gSTA.gif
