# dronefreak/OpenSTL-kitticaltech_simvp_moga_one_ep100

## Resumen

OpenSTL SimVP + MogaNet es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark KITTI → Caltech Pedestrian dentro del framework OpenSTL. El modelo toma 10 fotogramas consecutivos de 3×128×160 píxeles y predice el siguiente fotograma (1×3×128×160), lo que lo convierte en un modelo de video prediction de horizonte corto, no en un modelo de lenguaje. Lo desarrolla el CAIRI AI Lab de la Westlake University y este repositorio es un espejo no oficial publicado por el usuario `dronefreak` que convierte el checkpoint original `.pth` a safetensors con carga verificada.

La arquitectura combina SimVP (un predictor espacio-temporal basado en un encoder-decodificador convolucional con un traductor intermedio) con MogaNet como backbone convolucional moderno que incorpora modulos de agregacion multiorden. El resultado es un modelo compacto de 15,64 millones de parametros y 96,2 GFLOPs por inferencia, con 36 FPS, pensado para experimentacion en forecasting de escenas de conduccion y peatones.

Es relevante ahora como pieza reproducible y ligera para investigacion en prediccion de video: el checkpoint esta disponible en safetensors, con `config.json` reconstruido a partir del log de entrenamiento y un loader (`openstl_hub.py`) que permite cargarlo con OpenSTL v0.3.0 sin depender del `.pth` original. No es un modelo generativo de texto ni tiene capacidades de razonamiento, tool calling ni multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + MogaNet (encoder-decodificador convolucional espacio-temporal) |
| Parametros totales | 15.645.289 (15,64 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 10 fotogramas (10 × 3 × 128 × 160) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones oficiales; el checkpoint se distribuye en safetensors fp32 y `.pth`) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KITTI con licencia CC BY-NC-SA 3.0 (no comercial) |
| Formato de pesos | safetensors (bit-identico al `.pth` original) y `.pth` |
| Entrada / salida | 10 × 3 × 128 × 160 → 1 × 3 × 128 × 160 |
| FLOPs | 96,2 G |
| FPS | 36 |
| Entrenamiento | 100 epocas, schedule OneCycle |
| Framework | PyTorch, OpenSTL v0.3.0, timm ≤ 0.6.11 |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que sigue un esquema encoder-translator-decoder: un encoder convolucional comprime cada fotograma de entrada, un modulo de traduccion modela la evolucion temporal entre representaciones y un decoder reconstruye el fotograma futuro. En esta variante el backbone convolucional es MogaNet, que sustituye las convoluciones estandar por modulos de agregacion multiorden con conexiones residuales y normalizacion, mejorando la eficiencia por parametro frente a backbones tipo ResNet o ConvNeXt en tareas densas de vision.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre el dataset KITTI raw (Geiger et al., IJRR 2013) y se evalua sobre Caltech Pedestrian (Dollár et al., CVPR 2009), en el protocolo estandar de OpenSTL de 10 fotogramas de entrada y 1 de salida a resolucion 128×160. No se documentan en la informacion disponible detalles sobre aumento de datos, funcion de perdida exacta ni si hubo entrenamiento adicional con RLHF/DPO (no aplica en este dominio). La innovacion principal es la combinacion SimVP + MogaNet dentro de un benchmark reproducible, con checkpoint verificado bit a bit y loader estricto.

## Capacidades

- Prediccion de video de horizonte corto: dado un clip de 10 fotogramas, genera el fotograma inmediatamente siguiente.
- Forecasting espacio-temporal en escenas de conduccion y de peatones (KITTI, Caltech Pedestrian).
- Evaluacion cuantitativa con metricas de reconstruccion: MSE, MAE, SSIM, PSNR y LPIPS.
- Inferencia en CPU y GPU con un unico forward pass (`method._predict`).
- Integracion con el ecosistema OpenSTL para comparativas contra otros metodos (SimVP, PredRNN, ConvLSTM, etc.).
- No soporta tool calling, function calling, agentes, razonamiento multi-step, texto, audio ni capacidades multilingues.
- No dispone de modo thinking ni de generacion autoregresiva de secuencias largas.

## Casos de uso

- Prediccion de trayectorias de peatones en video de vigilancia: el modelo predice el siguiente fotograma de una escena de Caltech Pedestrian a partir de 10 previos, util para detectar movimiento inminente y alimentar modulos de tracking.
- Baselines en investigacion de video prediction: sirve como referencia reproducible (15,6 M parametros, 96,2 GFLOPs, 36 FPS) para comparar nuevos metodos espacio-temporales dentro de OpenSTL.
- Forecasting en sistemas ADAS y conduccion autonoma: predice el fotograma siguiente de la camara frontal en KITTI para evaluar la capacidad del modelo de anticipar la dinamica de la escena.
- Deteccion de anomalias en video: comparando el fotograma predicho con el real se puede calcular un error de reconstruccion (MSE/SSIM) que actua como senal de anomalia en secuencias de trafico o peatones.
- Prototipado rapido en CPU: al ser un modelo de 15,6 M parametros y 0,1 GB, se puede ejecutar en un portatil sin GPU para validar pipelines de preprocesado y metricas antes de escalar.
- Compresion y transmision de video: el fotograma predicho puede usarse como referencia para codificacion diferencial en escenarios de bajo ancho de banda con camaras fijas.
- Docencia y reproduccion de benchmarks: el repo incluye `config.json`, log de entrenamiento y loader, lo que facilita replicar el experimento y verificar la carga estricta del checkpoint.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,6 M | 96,2 G | 36 | 131,4 | 1512,1 | 0,9442 | 27,79 | 0,05394 |

No se han publicado en la informacion disponible resultados comparativos frente a otros metodos en este repositorio; para comparativas dentro del benchmark KITTI → Caltech Pedestrian conviene consultar la tabla oficial de OpenSTL.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (15,6 M parametros y activaciones de 10×3×128×160); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha GPUs de gama alta por su tamano.
- Cabe en GPU consumer: si, en todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- CPU: ejecutable en CPU; el forward pass es ligero y adecuado para prototipado.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 36 FPS reportados en la documentacion de OpenSTL (hardware de referencia no especificado); en CPU la latencia sera notablemente mayor y dependera del numero de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 15,6 M | 10 → 1 fotograma, 128×160 | Video prediction KITTI → Caltech | Apache-2.0 (datos no comerciales) | Hugging Face (espejo) |
| SimVP + ConvNeXt / ResNet (OpenSTL) | ~10-20 M segun backbone | 10 → 1 fotograma | Video prediction | Apache-2.0 | Repo OpenSTL |
| PredRNN / ConvLSTM (OpenSTL) | ~5-15 M | 10 → 1 fotograma | Video prediction | Apache-2.0 | Repo OpenSTL |
| Modelos generativos de video (p. ej. difusion) | cientos de M a miles de M | variable | Generacion de video | variable | variable |

La comparativa detallada de metricas entre metodos esta en las tablas del paper OpenSTL (NeurIPS 2023 D&B); este repositorio no incluye una comparativa propia.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Horizonte de prediccion muy corto: solo predice 1 fotograma a partir de 10; no esta disenado para forecasting de secuencias largas.
- Resolucion fija: entrada y salida a 128×160; no admite otras resoluciones sin reentrenamiento.
- Sesgos de dominio: entrenado en KITTI (conduccion) y evaluado en Caltech Pedestrian; el rendimiento puede degradarse en otras escenas, iluminaciones o camaras.
- Restriccion de licencia de datos: KITTI raw es CC BY-NC-SA 3.0 (no comercial), por lo que el uso comercial de estos pesos requiere revisar los terminos de los datos de entrenamiento aunque el codigo sea Apache-2.0.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en escenas con oclusiones o movimiento rapido.
- No es un espejo oficial: el repositorio lo mantiene un tercero; los autores originales pueden solicitar cambios o retirada.
- Metricas no re-medidas: los valores de la tabla proceden de la documentacion de OpenSTL y no han sido re-evaluados en este repositorio.
- Dependencia de versiones: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_simvp_moga_one_ep100
- Repo agregado OpenSTL-KittiCaltech: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
