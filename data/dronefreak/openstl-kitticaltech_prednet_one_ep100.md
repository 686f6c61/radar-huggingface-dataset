# dronefreak/OpenSTL-kitticaltech_prednet_one_ep100

## Resumen

OpenSTL-kitticaltech_prednet_one_ep100 es un checkpoint de PredNet entrenado para prediccion de video espacio-temporal dentro del benchmark KITTI a Caltech Pedestrian (10 fotogramas de entrada, 1 de salida). Lo publica el usuario dronefreak como espejo no oficial de los pesos liberados por OpenSTL, el benchmark de aprendizaje predictivo espacio-temporal del CAIRI AI Lab (Westlake University), presentado en NeurIPS 2023 Datasets and Benchmarks Track. PredNet es una red neuronal predictiva con conexiones top-down que reconstruye cada fotograma a partir de predicciones de niveles jerarquicos, no un transformer generativo de texto.

El modelo resuelve una tarea muy concreta: dado un clip de 10 fotogramas RGB de 128x160, predecir el siguiente fotograma. Se entrena con KITTI raw y se evalua con Caltech Pedestrian, por lo que su dominio es conduccion y peatones en escenas urbanas. Con 12,52 millones de parametros y 42,8 GFLOPs por muestra, es un modelo compacto orientado a investigacion en forecasting espacio-temporal, no a generacion de lenguaje, codigo ni agentes.

Su relevancia actual es la de un artefacto de referencia reproducible: el repositorio incluye pesos en safetensors bit-identicos al .pth original, config.json con hiperparametros, un loader y verificacion de carga estricta en CPU con OpenSTL v0.3.0. No es un modelo de proposito general y no debe confundirse con un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredNet (red neuronal predictiva con prediccion jerarquica top-down), reimplementacion de OpenSTL |
| Parametros totales | 12.515.244 (12,52 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de 10 fotogramas de entrada; salida de 1 fotograma) |
| Tipos de cuantizacion | no disponible (pesos en precision original; safetensors y .pth) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); datos de entrenamiento KITTI con licencia CC BY-NC-SA 3.0, uso no comercial |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 3 x 128 x 160 entrada; 1 x 3 x 128 x 160 salida |
| FLOPs | 42,8 G por muestra |
| FPS | 94 |
| Entrenamiento | 100 epocas, schedule OneCycle |

## Arquitectura y entrenamiento

PredNet es una red predictiva inspirada en el cortex visual: una jerarquia de modulos LSTM que predicen la representacion del nivel inferior y propagan el error de prediccion hacia arriba, con conexiones top-down. OpenSTL la reimplementa dentro de su framework comun de benchmarking espacio-temporal, con una interfaz unificada de entrenamiento y evaluacion. El checkpoint se entrena durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) y se evalua sobre Caltech Pedestrian (Dollar et al., CVPR 2009).

No se documenta en la informacion disponible el numero exacto de tokens ni la composicion detallada del dataset mas alla de las fuentes citadas. No hay RLHF ni DPO: es entrenamiento supervisado de reconstruccion/prediccion de fotogramas. La innovacion tecnica es la propia arquitectura predictiva jerarquica de PredNet y su integracion en el benchmark OpenSTL, que permite comparacion homogenea con otros metodos (ConvLSTM, SimVP, etc.). El espejo anade verificacion de round-trip bit-exacto en safetensors y carga estricta con OpenSTL v0.3.0.

## Capacidades

- Prediccion del siguiente fotograma en clips de video de 10 fotogramas a 128x160.
- Forecasting espacio-temporal de escenas de conduccion y peatones.
- Reconstruccion jerarquica con senales de error de prediccion por nivel.
- Inferencia en CPU y GPU con PyTorch; carga estricta verificada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No tiene modo thinking, vision general, audio ni otras modalidades.
- No es un modelo de proposito general: solo predice fotogramas dentro de su dominio.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como linea base reproducible de PredNet para comparar con otros metodos del benchmark OpenSTL en KITTI a Caltech Pedestrian.
- Reproduccion de resultados: cargar los pesos con openstl_hub.py y verificar las metricas publicadas (MSE 159,8; SSIM 0,9286; PSNR 27,21) en el mismo protocolo.
- Deteccion de peatones asistida: predecir el siguiente fotograma para anticipar trayectorias de peatones en escenas urbanas y alimentar un detector aguas abajo.
- Analisis de flujo en conduccion: forecasting de escenas de trafico para estudiar modelos de mundo ligeros en entornos simulados.
- Docencia y divulgacion: ejemplo compacto (12,5 M parametros) de red predictiva jerarquica para explicar error de prediccion y conexiones top-down.
- Pruebas de infraestructura de vision: validar pipelines de inferencia PyTorch, carga de safetensors y despliegue en CPU/GPU con un modelo pequeno y rapido (94 FPS).
- Benchmarking de hardware: medir throughput y latencia en GPUs consumer con una carga de 42,8 GFLOPs por muestra.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 100 epocas | 12,5M | 42,8G | 94 | 159,8 | 1568,9 | 0,9286 | 27,21 | 0,11289 |

No se proporcionan comparaciones con otros metodos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 12,52 M parametros los pesos ocupan decenas de MB y la activacion para un lote pequeno es minima. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM (RTX 3060, RTX 4090, A100, H100); el modelo no requiere hardware de gama alta.
- Cabe en GPU consumer y en CPU: la carga estricta y el forward en CPU estan verificados por el autor del espejo.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm<=0.6.11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 94 FPS segun la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

No se dispone de datos de otros metodos del benchmark en la informacion proporcionada para construir una comparativa fiable. Se indica "no disponible".

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredNet (este) | 12,52 M | 10 fotogramas in / 1 out | MSE 159,8; SSIM 0,9286 | Apache-2.0 (datos no comerciales) | Hugging Face |
| Otros metodos OpenSTL | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de vision especifico: no genera texto, codigo ni mantiene conversaciones; no debe evaluarse como un LLM.
- Dominio restringido a KITTI y Caltech Pedestrian (conduccion y peatones); el rendimiento fuera de ese dominio no esta documentado.
- Resolucion fija de 128x160 y ventana fija de 10 fotogramas; no admite contexto variable.
- La licencia Apache-2.0 cubre pesos y codigo, pero KITTI raw tiene licencia CC BY-NC-SA 3.0 (no comercial): revisar terminos antes de cualquier uso comercial de los pesos.
- Es un espejo no oficial; el autor no esta afiliado a OpenSTL. Las metricas no se han re-evaluado.
- Riesgo de artefactos y desenfoque en predicciones a un solo paso; no se documenta evaluacion multi-paso.
- Posibles sesgos derivados de los datos de conduccion (escenas urbanas, condiciones de iluminacion y geografia concretas).
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica el concepto de alucinacion en sentido linguistico).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_prednet_one_ep100
- Repositorio del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
