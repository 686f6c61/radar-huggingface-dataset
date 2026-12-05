# dronefreak/OpenSTL-kitticaltech_simvp_van_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_van_one_ep100 es un checkpoint de prediccion de video espacio-temporal entrenado con la metodologia SimVP y el backbone VAN (Visual Attention Network) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en NeurIPS 2023 (Datasets and Benchmarks Track). El modelo resuelve una tarea acotada de forecasting visual: dado un historico de 10 fotogramas RGB de 128x160 pixeles, predice el siguiente fotograma en una unica salida (10 a 1). El checkpoint se entrena con la parte de KITTI raw y se evalua sobre Caltech Pedestrian, el split conocido como KittiCaltech.

Se trata de un modelo pequeno, 14,90 millones de parametros y 92,5 GFLOPs por inferencia, con 41 FPS medidos en la configuracion de referencia. No es un modelo de lenguaje ni un modelo multimodal generativo: es un modelo denso de prediccion de video, sin tokenizador, sin capacidades de instruccion ni tool calling. Su interes practico esta en servir como referencia reproducible del benchmark OpenSTL y como base para experimentos de prediccion de movimiento en escenas de conduccion y peatones.

El repositorio es un espejo no oficial del checkpoint original `kitticaltech_simvp_van_one_ep100.pth` publicado en la release `kitti-weights` del repositorio OpenSTL, convertido a safetensors con verificacion bit-exacta y acompanado de un loader (`openstl_hub.py`) y del log de entrenamiento. La licencia del codigo es Apache-2.0, pero los pesos derivan de datos de entrenamiento con restricciones no comerciales (KITTI, CC BY-NC-SA 3.0), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone VAN (Visual Attention Network), red convolucional/atencional espacio-temporal |
| Parametros totales | 14.902.723 (14,90 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 10 fotogramas (10 x 3 x 128 x 160) |
| Tipos de cuantizacion | no disponible (el repo solo distribuye safetensors y .pth en precision de entrenamiento) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 para el codigo y los pesos; datos de entrenamiento KITTI con CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`kitticaltech_simvp_van_one_ep100.pth`) |
| Entrada / salida | 10 x 3 x 128 x 160 entrada; 1 x 3 x 128 x 160 salida |
| FLOPs por inferencia | 92,5 G |
| FPS de referencia | 41 |
| Epocas de entrenamiento | 100, schedule OneCycle |
| Libreria | PyTorch (probado con OpenSTL v0.3.0 y timm <= 0.6.11) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que sigue un diseno encoder-translator-decoder completamente convolucional. El encoder comprime cada fotograma de entrada en representaciones latentes; el translator modela la evolucion temporal en el espacio latente; y el decoder reconstruye el fotograma futuro. En esta variante el backbone del encoder y decoder es VAN, una arquitectura de atencion visual con convoluciones de gran kernel y atencion por canales que sustituye a las CNN clasicas manteniendo un coste computacional moderado. El resultado son 14,90 M de parametros y 92,5 GFLOPs por prediccion, con 41 FPS en la configuracion de referencia.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y la evaluacion se hace sobre Caltech Pedestrian (Dollár et al., CVPR 2009). No se documenta en la informacion disponible el numero exacto de tokens ni de clips de entrenamiento, ni si hubo etapas de ajuste fino adicionales. El checkpoint distribuido es una conversion bit-exacta del `.pth` original de la release `kitti-weights`, verificada con carga estricta y forward pass en CPU con OpenSTL v0.3.0; las metricas no se han re-evaluado en el espejo.

## Capacidades

- Prediccion de video a corto plazo: dado un historico de 10 fotogramas, genera el siguiente fotograma (10 a 1) en resolucion 128x160.
- Forecasting espacio-temporal en escenas de conduccion y de peatones, entrenado especificamente en el dominio KITTI/Caltech.
- Reconstruccion densa de fotogramas RGB en el rango [0, 1], apta para pipelines de vision por computador.
- Inferencia rapida: 41 FPS de referencia, adecuada para prototipado en tiempo casi real.
- Carga reproducible mediante `openstl_hub.load_openstl`, que reconstruye la configuracion desde el log de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No dispone de capacidades multilingues, vision-lenguaje, audio ni thinking mode.

## Casos de uso

- Prediccion de trayectorias de peatones en entornos urbanos: el modelo anticipa el siguiente fotograma de una secuencia de Caltech Pedestrian, lo que permite estimar el movimiento inmediato de peatones en sistemas de asistencia a la conduccion.
- Baseline reproducible para investigacion en prediccion de video: sirve como referencia del benchmark OpenSTL para comparar nuevas arquitecturas espacio-temporales con las mismas condiciones de entrenamiento y evaluacion.
- Deteccion temprana de obstaculos en ADAS: la prediccion del siguiente fotograma permite anticipar la aparicion de objetos en el campo de vision y activar alertas con un fotograma de antelacion.
- Prototipado de modulos de forecasting en pipelines de robotica movil: al ser un modelo de 14,90 M de parametros y 92,5 GFLOPs, se puede ejecutar en GPUs de gama media para validar arquitecturas antes de escalar.
- Generacion de datos sinteticos de secuencias de trafico: las predicciones se pueden usar para aumentar datasets de conduccion con fotogramas plausibles del siguiente instante.
- Docencia y experimentacion en vision espacio-temporal: el repo incluye loader, config y log, lo que facilita reproducir el entrenamiento y analizar el efecto del backbone VAN frente a CNN clasicas.
- Evaluacion de robustez de modelos de prediccion: al estar entrenado en KITTI y evaluado en Caltech, es util para estudiar generalizacion entre dominios de camara y escena.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en el espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 14,9 M | 92,5 G | 41 | 127,5 | 1476,5 | 0,9462 | 27,98 | 0,05500 |

No se han publicado en la informacion disponible resultados comparativos con otros checkpoints del mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 con entrada 10 x 3 x 128 x 160; el checkpoint ocupa aproximadamente 60 MB en safetensors FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: 41 FPS de referencia en la configuracion del benchmark, equivalente a unos 24 ms por prediccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + VAN (este) | 14,90 M | 10 fotogramas 128x160 | Prediccion de video 10 a 1 | Apache-2.0 (datos NC) | Hugging Face, espejo no oficial |
| SimVP original (OpenSTL) | ~13 M (variante base) | 10 fotogramas 128x160 | Prediccion de video 10 a 1 | Apache-2.0 | Release oficial OpenSTL |
| PredNet / ConvLSTM clasicos | variable, decenas de M | secuencias variables | Prediccion de video | variable | Multiples repositorios |

No se dispone en la informacion proporcionada de resultados numericos de los modelos alternativos para una comparacion cuantitativa directa.

## Limitaciones y advertencias

- Modelo de vision acotado: no genera texto, no razona, no soporta instrucciones ni tool calling; cualquier expectativa de uso como LLM es incorrecta.
- Dominio restringido: entrenado en KITTI y evaluado en Caltech Pedestrian; el rendimiento fuera de escenas de conduccion o peatones no esta caracterizado.
- Resolucion fija de 128x160 y ventana fija de 10 fotogramas; no admite entradas de otra forma sin reentrenamiento.
- Riesgo de predicciones borrosas o deriva en secuencias largas, habitual en forecasting visual de un solo paso.
- Sesgos derivados de los datasets: KITTI y Caltech reflejan condiciones de camara, iluminacion y geografia concretas, lo que puede degradar la generalizacion.
- Restriccion de licencia relevante: aunque el codigo y los pesos son Apache-2.0, los datos de entrenamiento KITTI tienen licencia CC BY-NC-SA 3.0 (no comercial); conviene revisar los terminos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no se han re-evaluado en este repositorio.
- Sin cuantizaciones publicadas ni soporte documentado en runtimes de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_van_one_ep100
- Repositorio benchmark espejo: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
