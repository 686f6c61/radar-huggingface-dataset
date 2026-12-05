# dronefreak/OpenSTL-mmnist_simvp_s_convnext_one_ep2000

## Resumen

OpenSTL-mmnist_simvp_s_convnext_one_ep2000 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos sintetico Moving MNIST. Lo publica el usuario dronefreak como espejo no oficial de los pesos oficiales del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea muy concreta: dado un video de 10 fotogramas de entrada de 64x64 píxeles en escala de grises, predecir los 10 fotogramas siguientes.

No es un modelo de lenguaje ni un modelo generativo generalista. Se trata de un modelo de vision por computador especializado en forecasting de video, construido con la arquitectura SimVP (un encoder-decoder convolucional puro para prediccion espacio-temporal) sustituyendo su backbone original por un ConvNeXt. Con 37,31 millones de parametros y un coste de 14,1 GFLOPs por inferencia, esta pensado para investigacion en prediccion de series de video y como referencia reproducible del benchmark OpenSTL.

Su relevancia es acotada: sirve como baseline ligero y reproducible para comparar metodos de spatiotemporal forecasting, y como ejemplo de empaquetado limpio en safetensors de un checkpoint de PyTorch. No esta pensado para produccion ni para tareas fuera de Moving MNIST.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (encoder-decoder convolucional espacio-temporal) |
| Parametros totales | 37.313.921 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida, 1 canal, 64x64 |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch .pth (copia bit-identica) |

## Arquitectura y entrenamiento

SimVP es un modelo de prediccion de video puramente convolucional que evita el uso de RNN, transformers o mecanismos de atencion. Consta de un encoder espacial que comprime cada fotograma, un traductor que modela la evolucion temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante concreta, el backbone convolucional se sustituye por bloques ConvNeXt, lo que incrementa la capacidad de extraccion de caracteristicas espaciales manteniendo un coste computacional moderado (14,1 GFLOPs por inferencia).

El entrenamiento se realizo durante 2000 epocas con un schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que se mueven por el encuadre con rebotes en los bordes. El checkpoint procede del release oficial `mmnist-weights` de OpenSTL y se ha verificado con carga estricta y forward pass en CPU usando OpenSTL v0.3.0. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision.

## Capacidades

- Prediccion de video a corto plazo: genera los 10 fotogramas siguientes a partir de 10 fotogramas observados, con resolucion 64x64 y un canal.
- Forecasting espacio-temporal: modela el movimiento de objetos en secuencias sinteticas con trayectorias rectilineas y rebotes.
- Inferencia rapida: 344 FPS segun la documentacion de OpenSTL, lo que permite procesar secuencias en tiempo real en hardware modesto.
- Carga reproducible: incluye `openstl_hub.py` con funcion `load_openstl` que reconstruye la configuracion desde el log de entrenamiento.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- Sin modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Baseline en investigacion de prediccion de video: util como referencia reproducible para comparar nuevos metodos de spatiotemporal forecasting contra el resultado publicado de SimVP + ConvNeXt en Moving MNIST (MSE 17,58, SSIM 0,9617).
- Docencia y divulgacion: ejemplo minimo y autocontenido para explicar arquitecturas encoder-decoder en prediccion de secuencias, con pesos ligeros que caben en cualquier equipo.
- Validacion de pipelines de inferencia: sirve para probar integraciones con OpenSTL v0.3.0, carga de safetensors y forward pass en CPU o GPU antes de escalar a modelos mayores.
- Pruebas de reproducibilidad: al incluir log de entrenamiento, config y pesos bit-identicos, permite verificar que un entorno reconstruye exactamente el checkpoint original.
- Prototipado de sistemas de tracking sintetico: el modelo aprende a seguir objetos en movimiento, lo que puede servir como sanity check en pipelines de seguimiento antes de usar datos reales.
- Benchmark de hardware: con 37,3M de parametros y 14,1 GFLOPs, es adecuado para medir throughput y latencia de frameworks (PyTorch, ONNX, TensorRT) sin ruido de modelos grandes.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para el checkpoint de 2000 epocas sobre Moving MNIST (10 a 10 fotogramas). No han sido re-medidos por el autor del espejo.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 37,3M | 14,1G | 344 | 17,58 | 55,76 | 0,9617 | 25,06 |

No se han publicado resultados comparativos adicionales frente a otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un lote de 1 secuencia (37,3M de parametros, unos 150 MB de pesos, mas activaciones de 10x1x64x64).
- GPU recomendadas: cualquier GPU moderna sirve; el modelo es tan pequeno que no requiere A100 ni H100. Una RTX 4090, RTX 3090, RTX 2080 o incluso una GTX 1650 lo ejecutan sin problemas.
- Cabe en GPU de consumo: si, en practicamente todas las GPU con al menos 1-2 GB de VRAM. Tambien funciona en CPU con latencia aceptable.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; exportacion a ONNX o TensorRT posible pero no documentada. No hay soporte oficial en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 344 FPS segun la documentacion oficial, equivalente a unos 2,9 ms por secuencia en el hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvNeXt (este) | 37,3M | 10 a 10 fotogramas, 64x64 | Moving MNIST | Apache-2.0 | Hugging Face (espejo) |
| SimVP original (OpenSTL) | no disponible | 10 a 10 fotogramas, 64x64 | Moving MNIST | Apache-2.0 | Release oficial OpenSTL |
| PredRNN / PredRNN++ | no disponible | 10 a 10 fotogramas, 64x64 | Moving MNIST | no disponible | Repositorios de investigacion |
| ConvLSTM | no disponible | 10 a 10 fotogramas, 64x64 | Moving MNIST | no disponible | Multiples implementaciones |

Los datos de parametros y rendimiento de los metodos alternativos no estan disponibles en la informacion proporcionada. La comparacion cuantitativa detallada puede consultarse en el paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track).

## Limitaciones y advertencias

- Dominio extremadamente restringido: solo funciona con secuencias tipo Moving MNIST (digitos en movimiento, 64x64, escala de grises). No generaliza a video real ni a otras resoluciones.
- No es un modelo de lenguaje: no procesa texto, no responde preguntas ni soporta instrucciones.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en trayectorias complejas o cruces de objetos.
- Sin evaluacion independiente: las metricas proceden de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo.
- Licencia Apache-2.0 permite uso comercial del codigo y pesos, pero los datos de entrenamiento (MNIST y Moving MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL ni a Westlake University; los autores originales pueden solicitar cambios o retirada.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- Sin cuantizaciones publicadas: no hay variantes GGUF, int8 ni int4, lo que limita opciones de despliegue en entornos muy restringidos (aunque el modelo ya es muy ligero en fp32).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_convnext_one_ep2000
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (arXiv): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos oficiales: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la informacion proporcionada
