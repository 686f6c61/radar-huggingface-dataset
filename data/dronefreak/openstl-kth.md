# dronefreak/OpenSTL-KTH

## Resumen

OpenSTL-KTH es un espejo no oficial de los checkpoints preentrenados del benchmark KTH Actions (configuracion 10 a 20 frames) publicados por el proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es una coleccion de 23 modelos de prediccion espacio-temporal de video, cada uno correspondiente a una arquitectura distinta (ConvLSTM, PredNet, E3D-LSTM, SimVP, MogaNet, Uniformer, entre otras) entrenada para predecir 20 frames futuros a partir de 10 frames observados en video en escala de grises de 128x128 pixeles.

El proposito del repositorio es preservar los pesos que los autores originales distribuyeron como assets de una release de GitHub, anadiendo copias en formato safetensors, agrupando cada checkpoint con su log de entrenamiento y corrigiendo enlaces roto en la documentacion upstream. Resulta relevante para investigadores que trabajan en forecasting espacio-temporal, ya que ofrece un conjunto homogeneo de arquitecturas comparables bajo el mismo protocolo de evaluacion (MSE, MAE, SSIM, PSNR, LPIPS) y facilita la reproducibilidad de los resultados del paper OpenSTL presentado en NeurIPS 2023 Datasets and Benchmarks.

El tamano del repositorio es de 3,4 GB y la licencia declarada es Apache-2.0, aunque el dataset de entrenamiento (KTH Actions) tiene restricciones de uso no comercial que conviene verificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: ConvLSTM, E3D-LSTM, PredNet, PredRNN, CrevNet, PhyDNet, MIM, MAU, DMVFN, SimVP (con backbones ViT, Uniformer, MogaNet, MLPMixer) |
| Parametros totales | Variable por checkpoint: desde 12,5M (PredNet) hasta 53,5M (E3D-LSTM) en los datos disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 10 frames de entrada, 20 frames de salida |
| Tipos de cuantizacion | No disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 (pesos); dataset KTH Actions con restricciones no comerciales |
| Formato de pesos | safetensors y .pth (PyTorch state dict) |

## Arquitectura y entrenamiento

El repositorio agrupa 23 checkpoints que cubren distintas familias de modelos de prediccion de video. ConvLSTM y E3D-LSTM emplean recurrencia convolucional; PredNet se basa en prediccion jerarquica inspirada en el cortex visual; PredRNN y sus variantes introducen celdas espacio-temporales con memoria desacoplada; PhyDNet separa dinamica fisica y residual; MIM usa modelado de movimiento; SimVP es un modelo puramente convolucional sin recurrencia ni atencion, y sus variantes sustituyen el encoder por backbones tipo ViT, Uniformer, MogaNet o MLPMixer. Todos comparten el mismo protocolo: entrada de 10 frames, salida de 20 frames, 128x128 en escala de grises.

El entrenamiento se realizo durante 100 epocas con optimizador Adam, batch size de 16 y scheduler Onecycle, en configuraciones de una GPU o 4 GPUs con DDP segun el metodo. No se documenta en la informacion disponible el numero exacto de tokens ni composicion del dataset mas alla del KTH Actions, ni si hubo etapas de RLHF o DPO (no aplica al tratarse de prediccion de video). La innovacion principal del proyecto OpenSTL es ofrecer una implementacion unificada y reproducible de todas estas arquitecturas bajo un mismo pipeline de evaluacion.

## Capacidades

- Prediccion de frames futuros de video: genera 20 frames a partir de 10 observados en 128x128 escala de grises.
- Forecasting espacio-temporal: modela dinamicas temporales y espaciales conjuntamente.
- Reconstruccion y sintesis de movimiento humano (caminar, correr, saludar, boxing, etc. del dataset KTH).
- Evaluacion comparativa: cada checkpoint incluye log de entrenamiento y metricas reproducibles (MSE, MAE, SSIM, PSNR, LPIPS).
- Carga programatica mediante `openstl_hub.py`, que reconstruye cada arquitectura a partir de su log.
- No soporta tool calling, function calling, agentes, capacidades multilingues ni thinking mode: no es un modelo de lenguaje.

## Casos de uso

- Investigacion en prediccion de video: usar los 23 checkpoints como linea base para comparar nuevas arquitecturas bajo el protocolo 10 a 20 frames de KTH.
- Reproduccion de resultados del paper OpenSTL: los logs y pesos permiten verificar las metricas reportadas en NeurIPS 2023 D&B.
- Prototipado de vigilancia y analisis de movimiento: los modelos de baja latencia (PredNet a 399 FPS en V100) sirven para experimentos de prediccion de trayectorias humanas en video de bajo coste computacional.
- Docencia y aprendizaje: el repositorio ofrece ejemplos de multiples familias de modelos espacio-temporales con pesos listos para usar y scripts de carga.
- Benchmarking de hardware: las diferencias de FLOPs (desde 3,4G en PredNet hasta 1368G en ConvLSTM-S) permiten evaluar rendimiento de GPUs en cargas muy dispares.
- Desarrollo de pipelines de forecasting: integrar SimVP o variantes ligeras en sistemas de prediccion de frames para video de baja resolucion.
- Estudio de eficiencia arquitectonica: comparar atencion, recurrencia y convolucion pura bajo un mismo dataset y metrica.

## Benchmarks y rendimiento

Resultados del model zoo de OpenSTL en KTH Actions (10 a 20 frames), copiados de la documentacion upstream:

| Metodo | Setting | GPUs | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 100 epoch | 1xbs16 | 14,9M | 1368,0G | 16 | 47,65 | 445,5 | 0,8977 | 26,99 | 0,26686 |
| E3D-LSTM | 100 epoch | 2xbs8 | 53,5M | 217,0G | 17 | 136,40 | 892,7 | 0,8153 | 21,78 | 0,48358 |
| PredNet | 100 epoch | 1xbs16 | 12,5M | 3,4G | 399 | 152,11 | 783,1 | 0,8094 | 22,45 | 0,32159 |

Los datos de los 20 checkpoints restantes no estan completos en la informacion proporcionada. Se documentan dos discrepancias entre la documentacion upstream y los checkpoints reales: `kth20_simvp_vit_one_ep100` figura con 12,7M parametros en los docs pero tiene 15,33M, y `kth20_simvp_uniformer_one_ep100` figura con 11,8M pero tiene 14,42M.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano de los checkpoints (12,5M a 53,5M parametros) la inferencia cabe holgadamente en GPUs consumer de 8 GB o menos.
- GPU recomendadas: los FPS reportados se midieron en NVIDIA V100; cualquier GPU moderna (RTX 3060 en adelante) es suficiente para inferencia.
- Cabe en GPU consumer: si, practicamente todas las variantes.
- Opciones de despliegue: PyTorch nativo con `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: PredNet alcanza 399 FPS en V100; ConvLSTM-S y E3D-LSTM se situan en 16 y 17 FPS respectivamente.

## Comparativa con modelos similares

| Modelo | Params | Contexto/ventana | MSE (KTH) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredNet (OpenSTL) | 12,5M | 10 a 20 frames | 152,11 | Apache-2.0 | Hugging Face (este repo) |
| ConvLSTM-S (OpenSTL) | 14,9M | 10 a 20 frames | 47,65 | Apache-2.0 | Hugging Face (este repo) |
| E3D-LSTM (OpenSTL) | 53,5M | 10 a 20 frames | 136,40 | Apache-2.0 | Hugging Face (este repo) |

Las tres alternativas pertenecen al mismo zoo y comparten protocolo de evaluacion. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- El dataset KTH Actions tiene restricciones de uso no comercial segun sus autores; verificar antes de cualquier uso comercial de los pesos.
- Varios metodos son reimplementaciones de trabajos de terceros (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN) y requieren atribucion adicional.
- Dominio muy acotado: solo video en escala de grises de 128x128 y acciones humanas del dataset KTH; no generaliza a otros dominios sin reentrenamiento.
- No es un modelo de lenguaje: no soporta texto, codigo, tool calling ni agentes.
- Se documentan errores en la release upstream (parametros mal reportados en dos checkpoints SimVP) que no se han corregido.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero la prediccion de frames puede generar contenido visual plausible y fisicamente incorrecto en escenarios fuera de distribucion.
- Solo 0 descargas y 0 likes en el momento de la consulta: comunidad practicamente inexistente, sin soporte ni issues resueltos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KTH
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Documentacion del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs KTH: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/kth
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Paper KTH Actions (ICPR 2004): https://ieeexplore.ieee.org/document/1334462
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
