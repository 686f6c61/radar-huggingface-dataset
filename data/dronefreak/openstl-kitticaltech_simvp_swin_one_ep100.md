# dronefreak/OpenSTL-kitticaltech_simvp_swin_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_swin_one_ep100 es un checkpoint de prediccion espacio-temporal de video, no un modelo de lenguaje. Implementa la combinacion SimVP + Swin dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo toma 10 fotogramas consecutivos de 3x128x160 pixeles y predice el siguiente fotograma, resolviendo la tarea de forecasting de video corto plazo sobre el par de dominios KITTI (conduccion) a Caltech Pedestrian (peatones).

Con 15,58 millones de parametros y un unico checkpoint de 100 epocas entrenado con schedule OneCycle, el modelo es un artefacto de investigacion reproducible mas que un producto. Su relevancia actual es como referencia de benchmark: permite comparar arquitecturas de prediccion espacio-temporal con metricas estandarizadas (MSE, MAE, SSIM, PSNR, LPIPS) y sirve como bloque base para experimentos de world models, planificacion en conduccion autonoma y vigilancia.

Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak: replica bit a bit el `.pth` original del release `kitti-weights` de OpenSTL, anade una copia en safetensors, un `config.json` con hiperparametros reconstruidos del log y un script de carga (`openstl_hub.py`). No es un modelo de proposito general ni soporta texto, codigo ni dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-predictor-decoder convolucional) con bloques Swin Transformer |
| Parametros totales | 15.580.531 (15,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 10 fotogramas |
| Tipos de cuantizacion | no disponible (solo pesos fp32 en safetensors y .pth) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 (pesos y codigo); datos de entrenamiento con terminos propios |
| Formato de pesos | safetensors y PyTorch `.pth` |

Especificaciones adicionales relevantes:

| Parametro | Valor |
|---|---|
| Forma de entrada | 10 x 3 x 128 x 160 (T, C, H, W) |
| Forma de salida | 1 x 3 x 128 x 160 |
| FLOPs | 95,2 G |
| Throughput reportado | 49 FPS |
| Epocas de entrenamiento | 100 (OneCycle) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional de tipo encoder-translator-decoder pensada para prediccion espacio-temporal: un encoder comprime cada fotograma, un modulo intermedio modela la evolucion temporal y un decoder reconstruye el fotograma futuro. En esta variante, los bloques del modulo intermedio se sustituyen por bloques Swin Transformer, que aportan atencion por ventanas desplazadas para capturar dependencias espaciales de mayor alcance sin el coste cuadratico de la atencion global. El resultado son 15,3 M de parametros y 95,2 GFLOPs por inferencia.

El entrenamiento usa 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) como conjunto de entrenamiento y evalua sobre Caltech Pedestrian (Dollár et al., CVPR 2009), un escenario de transferencia entre dominios (conduccion urbana a peatones). No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision predictiva. El checkpoint incluido en este repositorio es identico bit a bit al del release oficial `kitti-weights` de OpenSTL; el espejo anade unicamente metadatos, script de carga y verificacion de round-trip estricto con OpenSTL v0.3.0.

## Capacidades

- Prediccion de un unico fotograma futuro a partir de 10 fotogramas pasados de 128x160 pixeles en color.
- Forecasting espacio-temporal de corto plazo en dominios de conduccion y peatones.
- Transferencia entre dominios: entrenado en KITTI, evaluado en Caltech Pedestrian sin reentrenamiento.
- Inferencia determinista en CPU y GPU mediante PyTorch; el forward pass esta verificado en CPU.
- Carga estricta con `timm<=0.6.11` y OpenSTL v0.3.0.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni modo thinking.
- No procesa audio ni texto; su unica modalidad es video RGB.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline reproducible en experimentos de forecasting espacio-temporal, comparando MSE, SSIM y LPIPS contra otras variantes de OpenSTL con la misma particion de datos.
- World models para conduccion autonoma: el modelo anticipa el siguiente fotograma de una secuencia de camara frontal, lo que permite estudiar planificacion a corto plazo y deteccion de eventos inminentes en simulacion.
- Vigilancia y analisis de peatones: al haber sido evaluado en Caltech Pedestrian, sirve para prototipar prediccion de movimiento de personas en secuencias de camara fija antes de invertir en modelos mayores.
- Deteccion de anomalias en video: comparar el fotograma predicho con el real y usar el error de reconstruccion como senal de anomalia en escenas de trafico o peatonales.
- Compresion de video asistida: la prediccion del siguiente fotograma puede alimentar esquemas de codificacion predictiva en entornos de recursos limitados, dado su bajo coste (95,2 GFLOPs, 49 FPS).
- Docencia y reproduccion de benchmarks: el repositorio incluye `config.json`, log de entrenamiento y loader, lo que facilita replicar el pipeline completo de OpenSTL en cursos de vision por computador.
- Base para fine-tuning: al ser Apache-2.0 y tener solo 15,3 M de parametros, es viable ajustarlo en una unica GPU consumer sobre dominios propios con secuencias de 128x160.

## Benchmarks y rendimiento

Resultados reportados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,3 M | 95,2 G | 49 | 155,2 | 1588,9 | 0,9299 | 27,25 | 0,08113 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos sobre la misma particion.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para una inferencia con batch 1 (15,58 M de parametros, unos 62 MB de pesos, mas activaciones de 10x3x128x160).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo no necesita A100 ni H100. Una RTX 3060, RTX 4060 o incluso una GTX 1650 son suficientes.
- Cabe holgadamente en GPU consumer, en iGPU modernas y en CPU. El forward pass en CPU esta verificado por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 49 FPS reportados en la configuracion de referencia de OpenSTL; la latencia concreta depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + Swin (este) | 15,58 M | 10x3x128x160 a 1x3x128x160 | 10 fotogramas | Apache-2.0 (datos con terminos propios) | Hugging Face, espejo no oficial |
| OpenSTL SimVP (variante convolucional pura) | no disponible en la informacion | misma tarea | 10 fotogramas | Apache-2.0 | Release oficial OpenSTL |
| Otras variantes OpenSTL (PredRNN, ConvLSTM, etc.) | no disponible en la informacion | misma tarea | 10 fotogramas | Apache-2.0 | Release oficial OpenSTL |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada; la model card solo incluye las metricas de esta configuracion.

## Limitaciones y advertencias

- Modelo de vision predictiva, no de lenguaje: no genera texto, codigo ni mantiene conversaciones. Cualquier uso como asistente es un error de categoria.
- Entrada fija de 10 fotogramas a 128x160; no admite resoluciones ni ventanas temporales arbitrarias sin reentrenamiento o ajuste.
- Predice un unico fotograma futuro; no es un generador de video largo.
- Entrenado en KITTI raw, cuyos terminos son CC BY-NC-SA 3.0 (no comercial). Aunque los pesos son Apache-2.0, el uso comercial puede quedar restringido por los datos de entrenamiento; hay que revisar esos terminos antes de produccion.
- Evaluado en Caltech Pedestrian, un dominio distinto al de entrenamiento; el rendimiento en escenas fuera de conduccion o peatones no esta caracterizado.
- Riesgo de alucinacion visual: en escenas con oclusiones, movimiento rapido o iluminacion atipica, el fotograma predicho puede contener objetos inexistentes o difuminados.
- Es un espejo no oficial sin afiliacion con los autores de OpenSTL; los responsables pueden solicitar cambios o retirada.
- Las metricas no han sido re-medidas por el autor del espejo; proceden de la documentacion de OpenSTL.
- Sin cuantizaciones publicadas: no hay versiones GGUF, int8 ni fp16 verificadas en el repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte asociado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_swin_one_ep100
- Repositorio benchmark del espejo: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
