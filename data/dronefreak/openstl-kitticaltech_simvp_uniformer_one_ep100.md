# dronefreak/OpenSTL-kitticaltech_simvp_uniformer_one_ep100

## Resumen

OpenSTL-kitticaltech_simvp_uniformer_one_ep100 es un checkpoint de prediccion de video espacio-temporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) que combina la arquitectura SimVP con un modulo UniFormer. El modelo resuelve una tarea concreta de forecasting: dado un clip de 10 fotogramas consecutivos de 3x128x160 pixeles, predice el siguiente fotograma (1x3x128x160). Es un modelo de vision por computador para prediccion de video, no un modelo de lenguaje, y no procesa texto ni mantiene conversaciones.

El checkpoint se ha entrenado sobre el dataset KITTI raw y se evalua sobre Caltech Pedestrian, un escenario de conduccion y peatones. Con 11,79 millones de parametros y 104 GFLOPs por inferencia, es un modelo muy ligero pensado para investigacion en prediccion espacio-temporal, no para produccion a gran escala. Alcanza un SSIM de 0,9393 y un PSNR de 27,66 dB en el benchmark KittiCaltech con 100 epochs de entrenamiento.

Este repositorio es un espejo no oficial del checkpoint original `kitticaltech_simvp_uniformer_one_ep100.pth` publicado en el release `kitti-weights` del repositorio GitHub de OpenSTL, con una copia en safetensors verificada bit a bit. Su relevancia es la de servir como punto de partida reproducible para experimentos de prediccion de video y como referencia dentro del benchmark OpenSTL (NeurIPS 2023 D&B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + UniFormer (red convolucional y transformer para prediccion espacio-temporal) |
| Parametros totales | 11.790.659 (11,79 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x128x160 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en FP32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con licencia CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y PyTorch .pth |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puramente convolucional que aprende la dinamica temporal mediante un encoder, un translator y un decoder, sin recurrencia ni atencion explicita. En esta variante, el modulo UniFormer introduce bloques de atencion local-global (transformer) sobre las representaciones espacio-temporales, combinando la eficiencia convolucional con la capacidad de modelar dependencias de largo alcance. La entrada es un tensor de forma 10 x 3 x 128 x 160 y la salida es 1 x 3 x 128 x 160.

El entrenamiento se realizo durante 100 epochs con un scheduler OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y se evalua en Caltech Pedestrian (Dollár et al., CVPR 2009). No se especifica en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un modelo de vision). El checkpoint forma parte del benchmark OpenSTL publicado en NeurIPS 2023 Datasets and Benchmarks Track.

## Capacidades

- Prediccion de video: genera el siguiente fotograma a partir de 10 fotogramas de entrada de 3x128x160 pixeles.
- Forecasting espacio-temporal: modela la evolucion de escenas de conduccion y peatones.
- Inferencia en CPU y GPU: el checkpoint carga en modo estricto con OpenSTL v0.3.0 y ejecuta un forward pass en CPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (es un modelo de vision sin componente de texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales.
- No es un modelo generativo de texto: no produce descripciones ni respuestas en lenguaje natural.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline reproducible dentro del benchmark OpenSTL para comparar metodos SimVP, UniFormer y variantes híbridas con las mismas condiciones de entrenamiento (100 epochs, OneCycle).
- Prediccion de trayectorias de peatones en escenas de conduccion: el modelo aprende la dinamica de Caltech Pedestrian y puede alimentar modulos de anticipacion de movimiento en sistemas ADAS de investigacion.
- Deteccion temprana de eventos en video de trafico: predecir el siguiente fotograma permite calcular residuos entre prediccion y observacion real para senalar anomalias o cambios bruscos en la escena.
- Prototipado rapido en CPU: con 11,79 M de parametros y 104 GFLOPs, se puede ejecutar en portatiles sin GPU para validar pipelines de datos y preprocesado antes de escalar a modelos mayores.
- Aumento de datos sinteticos: generar fotogramas futuros plausibles para aumentar datasets de video de conduccion en experimentos de augmentation.
- Educacion y docencia: ejemplo compacto y ligero para explicar arquitecturas de prediccion espacio-temporal y el flujo de trabajo de OpenSTL.
- Benchmarking de hardware: medir throughput (28 FPS reportados) y latencia en distintas GPUs para comparar eficiencia de arquitecturas convolucionales frente a transformers puros.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el setting de 100 epochs (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 11,8 M | 104,0 G | 28 | 135,9 | 1534,2 | 0,9393 | 27,66 | 0,06867 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (11,79 M de parametros, aproximadamente 47 MB de pesos, mas activaciones de 10 x 3 x 128 x 160).
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta disenado para ejecutarse incluso en CPU. Para throughput alto, una RTX 4090 o A100 no aprovecharan su capacidad por el reducido tamano del modelo.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 3060, RTX 4090) y en CPU.
- Opciones de despliegue: OpenSTL v0.3.0 (recomendado, con `openstl_hub.py`), PyTorch nativo, timm<=0.6.11 como dependencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: 28 FPS reportados en la documentacion de OpenSTL; la latencia concreta por GPU no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + UniFormer (este) | 11,79 M | 10 x 3 x 128 x 160 | SSIM 0,9393; PSNR 27,66 | Apache-2.0 (datos KITTI no comercial) | Hugging Face (espejo) y release OpenSTL |
| SimVP puro (OpenSTL) | no disponible en la informacion | misma entrada | no disponible en la informacion | Apache-2.0 | release OpenSTL |
| Otros metodos del benchmark OpenSTL (PredRNN, MIM, PhyDNet, etc.) | no disponible en la informacion | misma entrada | no disponible en la informacion | Apache-2.0 | release OpenSTL |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto, no responde preguntas y no debe presentarse como un modelo de lenguaje.
- Entrada fija: solo acepta clips de 10 fotogramas de 3x128x160 y predice un unico fotograma; no admite otras resoluciones ni longitudes sin reentrenamiento.
- Entrenado en KITTI y evaluado en Caltech Pedestrian: su generalizacion a otros dominios (interiores, camaras fijas, otros sensores) no esta validada.
- Datos de entrenamiento con licencia CC BY-NC-SA 3.0 (KITTI): aunque los pesos se publican como Apache-2.0, el uso comercial de los pesos puede estar restringido por los terminos de los datos de entrenamiento; conviene revisarlos antes de cualquier despliegue comercial.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenas con oclusiones, movimientos rapidos o condiciones de iluminacion no vistas.
- Sin garantias de produccion: es un checkpoint de investigacion sin evaluacion de robustez, sesgos ni seguridad en entornos reales.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Dependencia de version: requiere OpenSTL v0.3.0 y timm<=0.6.11; versiones distintas pueden romper la carga estricta del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_uniformer_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
