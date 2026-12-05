# dronefreak/OpenSTL-mmnist_simvp_s_swin_one_ep2000

## Resumen

OpenSTL SimVP + Swin sobre Moving MNIST es un checkpoint de investigacion para prediccion espacio-temporal de video, no un modelo de lenguaje. Lo publica el autor de Hugging Face `dronefreak` como espejo no oficial del peso `mmnist_simvp_s_swin_one_ep2000.pth` del release `mmnist-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo combina el marco SimVP (SimVP: Simpler yet Better Video Prediction) con un encoder Swin Transformer y resuelve la tarea de pronosticar los 10 fotogramas siguientes a partir de 10 fotogramas observados en secuencias de Moving MNIST.

La relevancia es acotada pero clara: sirve como referencia reproducible y ligera (46,1 M de parametros, 16,4 GFLOPs por muestra) para evaluar arquitecturas de prediccion de video en un benchmark sintetico y controlado, y como punto de partida para experimentos de forecasting espacio-temporal con arquitecturas hibridas conv+transformer. No es un modelo generativo de proposito general ni soporta texto, codigo o dialogo: su entrada y salida son tensores de video de forma `10 x 1 x 64 x 64` (T, C, H, W) con valores en [0, 1].

El checkpoint se distribuye con pesos en safetensors verificados como copia bit a bit del `.pth` original, junto con `config.json`, el log de entrenamiento y un script de carga (`openstl_hub.py`) que reconstruye la configuracion a partir del log. La licencia es Apache-2.0, heredada de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder Swin Transformer (prediccion espacio-temporal de video) |
| Parametros totales | 46.123.841 (46,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` original |
| Entrada / salida | `10 x 1 x 64 x 64` → `10 x 1 x 64 x 64` (T, C, H, W), valores en [0, 1] |
| FLOPs por muestra | 16,4 G |
| FPS de referencia | 294 |
| Libreria | PyTorch (OpenSTL v0.3.0, `timm<=0.6.11`) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

SimVP es un marco de prediccion de video que sustituye los modulos recurrentes o de atencion complejos por un encoder y un decoder convolucionales con un modulo de traduccion intermedio; en esta variante el encoder se sustituye por un Swin Transformer, lo que introduce atencion por ventanas con jerarquia de resoluciones y mejora la captura de dependencias espaciales de mayor alcance sin el coste cuadratico de un transformer global. El modelo procesa la pila de 10 fotogramas como un tensor espacio-temporal y emite directamente los 10 fotogramas futuros en una sola pasada, sin decodificacion autorregresiva.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un marco de 64 x 64, con 2000 epocas y un scheduler OneCycle. No se documentan en la informacion disponible fases de RLHF, DPO ni ajuste por preferencias, algo esperable en un modelo de vision. La innovacion tecnica destacable es la combinacion SimVP+Swin dentro del benchmark OpenSTL, que permite comparar de forma homogenea arquitecturas conv, recurrentes y transformer bajo el mismo protocolo de evaluacion.

## Capacidades

- Prediccion de fotogramas futuros: dado un tensor `(B, 10, 1, 64, 64)`, devuelve `(B, 10, 1, 64, 64)` con los 10 fotogramas siguientes.
- Forecasting espacio-temporal de corto plazo sobre secuencias sinteticas de digitos en movimiento.
- Inferencia en una sola pasada (no autorregresiva), lo que simplifica el despliegue y reduce la latencia acumulada.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU funcional.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues, vision general (clasificacion, deteccion, VQA), audio ni modo thinking.
- No es un modelo de difusion: no genera video arbitrario a partir de prompts, solo extrapola secuencias dadas.

## Casos de uso

- Reproduccion de resultados del benchmark OpenSTL: cargar el checkpoint con `openstl_hub.py` y verificar MSE/MAE/SSIM/PSNR frente a la tabla publicada, util para validar pipelines de evaluacion propios.
- Baseline en investigacion de prediccion de video: comparar nuevas arquitecturas (predrnn, convlstm, transformers) contra este SimVP+Swin bajo el mismo protocolo de Moving MNIST.
- Prototipado de forecasting espacio-temporal en dominios controlados: usar el modelo como caja de arena para probar tecnicas de interpolacion de fotogramas o extrapolacion antes de pasar a datos reales.
- Docencia y divulgacion: ejemplo minimo y reproducible (0,4 GB, 46 M de parametros) para explicar prediccion de video y arquitecturas hibridas conv+transformer en un curso o tutorial.
- Pruebas de infraestructura de inferencia: al ser ligero y tener FPS de referencia (294), sirve para medir throughput de GPUs, contenedores o frameworks de serving sin la variabilidad de modelos grandes.
- Investigacion en fisica y simulacion simplificada: adaptar la cabeza de prediccion a dominios con dinamica de particulas (fluidos 2D, trayectorias) tras fine-tuning, aprovechando la ventana fija de 10→10.
- Generacion de datos sinteticos de video para aumentar datasets de entrenamiento en tareas de tracking o segmentacion sobre secuencias sinteticas.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Configuracion | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas, OneCycle | 46,1 M | 16,4 G | 294 | 19,11 | 59,84 | 0,9584 | 24,53 |

No se han publicado en la informacion disponible comparaciones numericas con otras variantes de OpenSTL (predrnn, convlstm, tau, etc.) ni resultados en otros datasets.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para lotes pequenos (46 M de parametros ≈ 185 MB de pesos, mas activaciones de un tensor `10 x 1 x 64 x 64` por muestra).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU para pruebas puntuales.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; el modelo es pequeno y no requiere vLLM, TGI ni llama.cpp (no son aplicables a este tipo de modelo). Se puede exportar a TorchScript o ONNX manualmente, aunque no se documenta en la informacion disponible.
- Latencia y throughput: FPS de referencia 294 segun la documentacion de OpenSTL; no se especifica la GPU empleada para esa medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + Swin (este) | 46,1 M | 10 → 10 fotogramas, 64 x 64 | Prediccion de video Moving MNIST | Apache-2.0 | HF (espejo) + release OpenSTL |
| Otras variantes OpenSTL (predrnn, convlstm, tau, etc.) | no disponible en la informacion | 10 → 10 fotogramas | Prediccion de video Moving MNIST | Apache-2.0 | Release OpenSTL |
| Modelos de difusion de video (p. ej. familia SVD) | orden de miles de millones | variable, condicionados por texto/imagen | Generacion de video | licencias variadas | HF |

La comparacion con modelos de difusion no es directa: este checkpoint no genera video a partir de prompts, solo extrapola secuencias. Frente a otras variantes de OpenSTL es donde la comparacion tiene sentido, pero no se dispone de sus metricas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST sintetico; el rendimiento en video real (camaras, satelite, medica) no esta validado y probablemente sea muy inferior.
- Ventana fija de 10 fotogramas de entrada y 10 de salida a 64 x 64; no admite contextos mas largos ni resoluciones superiores sin reentrenamiento o adaptacion.
- No es un modelo de lenguaje: no genera texto, codigo, respuestas ni dialogos; cualquier caso de uso conversacional queda fuera de su alcance.
- Riesgo de alucinacion entendido como prediccion fisicamente incoherente: los digitos pueden fusionarse, desaparecer o rebotar de forma no realista en horizontes largos o escenas complejas.
- Sesgos: limitados al dataset MNIST (digitos manuscritos, sin color, sin texturas); no hay evaluacion de sesgos demograficos porque no procesa personas.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los terminos del dataset Moving MNIST (derivado de MNIST) pueden imponer restricciones adicionales; la model card lo advierte explicitamente.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el autor del espejo.
- Requiere versiones concretas (`OpenSTLv0.3.0`, `timm<=0.6.11`) para carga estricta; otras versiones pueden fallar al reconstruir la configuracion desde el log.
- No se documentan cuantizaciones ni formatos alternativos de despliegue; el uso en produccion exigiria trabajo adicional de exportacion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_swin_one_ep2000
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `mmnist-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper original de Swin Transformer: no disponible en la informacion proporcionada
- Paper de Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la informacion proporcionada
