# dronefreak/OpenSTL-kitticaltech_simvp_vit_one_ep100

## Resumen

OpenSTL SimVP + ViT es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark KITTI → Caltech Pedestrian del proyecto OpenSTL. No es un modelo de lenguaje: es un modelo de vision que, dadas 10 observaciones consecutivas de un video (tensores de 3×128×160 pixeles), predice el siguiente fotograma. Lo desarrolla el CAIRI AI Lab de la Westlake University dentro del benchmark OpenSTL, publicado en NeurIPS 2023 (Datasets and Benchmarks Track).

La arquitectura combina SimVP (un codificador-decodificador convolucional para modelado temporal) con un bloque de Vision Transformer (ViT) que actua como traductor espacial entre las caracteristicas del encoder y las del decoder. Con solo 12,70 millones de parametros y 155 GFLOPs por inferencia, es un modelo muy ligero pensado para experimentacion en prediccion de video y no para despliegue generativo general.

Este repositorio es un espejo no oficial del checkpoint oficial `kitticaltech_simvp_vit_one_ep100.pth`, con una copia bit a bit en safetensors, `config.json` reconstruido a partir del log de entrenamiento y un cargador (`openstl_hub.py`) para usarlo con OpenSTL v0.3.0. Su relevancia es practica para quien quiera evaluar o reproducir el benchmark sin depender del `.pth` original y con carga estricta verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decodificador convolucional) + bloque ViT como traductor espacial |
| Parametros totales | 12.700.739 (12,70 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas (10 × 3 × 128 × 160) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento con terminos propios (KITTI: CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional para prediccion espacio-temporal: un encoder que comprime la secuencia de entrada, un modulo de traduccion temporal y un decoder que reconstruye los fotogramas futuros. En esta variante, el traductor se sustituye por un bloque basado en Vision Transformer, que aplica atencion sobre los tokens espaciales para modelar dependencias globales entre regiones del fotograma. La salida es un unico fotograma de 3×128×160 a partir de 10 fotogramas de entrada.

El entrenamiento se realizo durante 100 epocas con un schedule OneCycle, usando KITTI raw (Geiger et al., IJRR 2013) como conjunto de entrenamiento y Caltech Pedestrian (Dollár et al., CVPR 2009) como conjunto de evaluacion. No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Prediccion del siguiente fotograma en video: recibe 10 fotogramas y genera 1 fotograma futuro.
- Modelado espacio-temporal de escenas de conduccion y de peatones (KITTI y Caltech Pedestrian).
- Razonamiento temporal de corto plazo sobre secuencias de 10 pasos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues: no procesa texto.
- Sin modo thinking, vision general, audio ni otras capacidades generativas fuera de la prediccion de video.

## Casos de uso

- Investigacion en prediccion de video: reproduccion del benchmark KITTI → Caltech Pedestrian con carga estricta y verificacion bit a bit, util para comparar variantes de SimVP.
- Prediccion de trayectorias de peatones en escenas urbanas: el modelo anticipa el siguiente fotograma, lo que permite estimar el movimiento de peatones en entornos de conduccion.
- Deteccion temprana de movimiento en sistemas ADAS experimentales: la prediccion del fotograma siguiente puede alimentar modulos de alerta en prototipos de asistencia a la conduccion.
- Generacion de datos sinteticos para aumento de dataset: los fotogramas predichos pueden usarse como ejemplos adicionales en pipelines de aumento de datos de video.
- Evaluacion de arquitecturas hibridas CNN + Transformer: sirve como referencia ligera (12,7 M de parametros) para medir el impacto del bloque ViT frente a traductores puramente convolucionales.
- Prototipado rapido en CPU: con 155 GFLOPs y 12,7 M de parametros, es viable ejecutar inferencia en CPU para pruebas de integracion y validacion de pipelines.
- Docencia y experimentacion en vision por computador: modelo de bajo coste para ilustrar prediccion espacio-temporal en cursos y laboratorios.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 12,7 M | 155,0 G | 25 | 146,4 | 1615,8 | 0,9379 | 27,43 | 0,06659 |

No se han publicado en la informacion disponible comparaciones con otros metodos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,7 M de parametros y entrada de 1×10×3×128×160, cabe holgadamente en cualquier GPU consumer (menos de 1 GB en precision FP32).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU consumer: si, en practicamente todas.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo).
- Latencia y throughput: 25 FPS segun la documentacion de OpenSTL.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros checkpoints de OpenSTL ni con modelos de prediccion de video alternativos.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no genera texto ni responde a prompts.
- Entrada y salida fijas: 10 fotogramas de 3×128×160 de entrada y 1 fotograma de 3×128×160 de salida; no admite otras resoluciones o longitudes sin reentrenamiento.
- Entrenado especificamente en KITTI y evaluado en Caltech Pedestrian; el rendimiento fuera de esos dominios (conduccion y peatones) no esta documentado.
- Riesgo de alucinacion visual: los fotogramas predichos pueden contener artefactos o detalles inexistentes, especialmente en escenas con movimiento complejo.
- Restriccion de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0 no comercial; conviene revisar los terminos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Sin datos de sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_vit_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kitti-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones vis-video: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
