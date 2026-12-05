# dronefreak/OpenSTL-Human3.6M

## Resumen

OpenSTL-Human3.6M es un espejo no oficial de los checkpoints preentrenados del proyecto OpenSTL, publicado originalmente por el CAIRI AI Lab de la Westlake University y presentado en el paper "OpenSTL: A Comprehensive Benchmark of Spatio-Temporal Predictive Learning" (NeurIPS 2023 Datasets and Benchmarks Track). No es un modelo de lenguaje, sino una coleccion de 23 checkpoints de distintos metodos de prediccion espacio-temporal de video, entrenados sobre el conjunto de datos Human3.6M en la tarea de predecir 4 fotogramas futuros a partir de 4 fotogramas observados a resolucion 256x256 RGB.

El repositorio reempaqueta los pesos publicados como assets de la release `human-weights` de GitHub en formato safetensors, agrupa cada checkpoint con su log de entrenamiento y anade un cargador (`openstl_hub.py`) que reconstruye cada arquitectura a partir de su log. Los pesos son identicos bit a bit a los state dicts originales en `.pth`.

Su relevancia es la de un benchmark reproducible: permite evaluar y comparar arquitecturas convolucionales y recurrentes (ConvLSTM, PredRNN, PhyDNet, SimVP, E3D-LSTM, MAU, entre otras) en una tarea comun de forecasting de movimiento humano, con licencia Apache-2.0 sobre el codigo y los pesos, aunque el dataset de entrenamiento tiene su propia licencia academica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiples: ConvLSTM, PredRNN (v1/v2/v3), E3D-LSTM, PhyDNet, SimVP, SimVP+gSTA, MIM, CrevNet, MAU, PredNet, DMVFN (23 checkpoints) |
| Parametros totales | Variable por checkpoint; p. ej. ConvLSTM-S 15,5 M, SimVP+gSTA-S 28,76 M (segun checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (tarea de 4 fotogramas de entrada a 256x256) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y `.pth` sin cuantizar) |
| Idiomas soportados | No disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El repositorio agrupa implementaciones de aprendizaje predictivo espacio-temporal. La mayoria son redes convolucionales recurrentes (ConvLSTM, PredRNN, E3D-LSTM, CrevNet, PredNet), algunas hibridas con transformadores o mecanismos de atencion (MAU, DMVFN) y variantes de SimVP con bloques gSTA. La tarea es comun: dado un tensor de 4 fotogramas RGB de 256x256, predecir los 4 siguientes. Los modelos se entrenaron durante 100 epocas por defecto con optimizador Adam, batch size 16 y scheduler coseno sin warm-up, en una o cuatro GPU.

El dataset de entrenamiento es Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con video sincronizado. El repositorio no redistribuye el dataset, solo los pesos. El mirror documenta varias discrepancias del release original: `human_phydnet_cos_ep50.pth` contiene en realidad una red SimVP, `human_simvp_moganet_cos_ep50.pth` y `human_dmvfn_cos_ep50.pth` son SimVP+gSTA, y el conteo de parametros de SimVP+gSTA-S en los docs (11,3 M) no coincide con el checkpoint (28,76 M).

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 observados, a 256x256 RGB.
- Forecasting de movimiento humano: modela la dinamica de secuencias de pose y video de Human3.6M.
- Benchmark comparativo: 23 arquitecturas evaluables bajo una misma tarea y metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Carga programatica: `openstl_hub.py` reconstruye cada arquitectura desde su log de entrenamiento.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo de lenguaje.
- No tiene capacidades multilingues ni de vision general: es especifico de prediccion espacio-temporal.

## Casos de uso

- Investigacion en prediccion de video: usar los checkpoints como linea base reproducible para comparar nuevas arquitecturas de forecasting espacio-temporal con las metricas del model zoo.
- Reproduccion de benchmarks academicos: cargar los pesos con `openstl_hub.py` y verificar los valores de MSE, SSIM y LPIPS reportados en el paper de OpenSTL.
- Analisis de movimiento humano: predecir la evolucion de secuencias de video de Human3.6M para estudiar dinamicas de pose en entornos controlados.
- Prototipado de sistemas de anticipacion visual: integrar un checkpoint ligero (p. ej. ConvLSTM-S de 15,5 M) en un pipeline de demostracion de prediccion de fotogramas.
- Docencia y formacion: ilustrar diferencias entre arquitecturas recurrentes convolucionales y basadas en atencion usando los logs y visualizaciones incluidos.
- Estudio de eficiencia computacional: comparar FLOPs y FPS en V100 entre metodos para seleccionar un compromiso adecuado en despliegues con restricciones de latencia.
- Base para fine-tuning: partir de un checkpoint preentrenado en Human3.6M y adaptarlo a otro dominio de video con la misma tarea 4 a 4.

## Benchmarks y rendimiento

Resultados copiados de la documentacion de OpenSTL (no re-medidos en este mirror). Metrica sobre Human3.6M, 4 a 4 fotogramas, 256x256, mejores resultados en tres ensayos.

| Metodo | Epocas | GPUs | Params | FLOPs (G) | FPS (V100) | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|---|---|
| ConvLSTM-S | 50 | 1xbs16 | 15,5 M | 347,0 | 52 | 125,5 | 1566,7 | 0,9813 | 33,40 | 0,03557 |
| SimVP+gSTA-S | 50 | no disponible | 28,76 M (checkpoint) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El resto de filas del model zoo no estan incluidas en la informacion proporcionada; consultar la tabla completa en la documentacion de OpenSTL enlazada abajo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 15-30 M de parametros por checkpoint, la huella en FP32 es del orden de decenas a centenares de MB, mas el coste de activaciones para tensores 4x256x256.
- GPU recomendadas: los benchmarks se midieron en NVIDIA V100; cualquier GPU moderna (A100, H100, RTX 4090, RTX 3090) es suficiente para inferencia.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer con suficiente memoria para el lote de inferencia.
- Opciones de despliegue: PyTorch nativo con `openstl_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: FPS reportado para ConvLSTM-S en V100 es 52; el resto de valores no estan en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenSTL-Human3.6M (este) | Multiples arquitecturas STL | 15,5-28,76 M (por checkpoint) | 4 fotogramas | Prediccion 4 a 4 en Human3.6M | Apache-2.0 (pesos); dataset con licencia academica | Hugging Face (mirror) |
| OpenSTL oficial (GitHub) | Multiples arquitecturas STL | Idem | Idem | Idem | Apache-2.0 | GitHub releases |
| STRPM | Modelo STL | no disponible | 4 fotogramas | Prediccion en Human3.6M | no disponible | GitHub |
| PredRNN / PredRNN++ | RNN convolucional | no disponible | 4 fotogramas | Prediccion espacio-temporal | no disponible | GitHub de autores |

No se dispone de comparativas con modelos de lenguaje ni de vision general porque la categoria es distinta.

## Limitaciones y advertencias

- Es un mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los creditos corresponden al CAIRI AI Lab.
- El dataset Human3.6M tiene licencia academica propia; su uso puede restringir aplicaciones comerciales aunque los pesos sean Apache-2.0.
- Varios metodos del zoo son reimplementaciones de trabajos de terceros (ConvLSTM, PredNet, PredRNN, E3D-LSTM, MIM, CrevNet, PhyDNet, MAU, DMVFN); deben acreditarse tambien.
- El release original contiene errores documentados: checkpoints con arquitectura distinta a la indicada por el nombre y discrepancias en el conteo de parametros.
- Tarea muy acotada: solo predice 4 fotogramas de 256x256 en el dominio de Human3.6M; no generaliza a otros dominios sin fine-tuning.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero la prediccion de fotogramas futuros puede divergir rapidamente en secuencias fuera de distribucion.
- Los valores de benchmarks no se han re-medido en este mirror; se copian de la documentacion de OpenSTL.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release original `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Documentacion del model zoo: https://github.com/chengtan9907/OpenSTL/tree/OpenSTL-Lightning/docs/en/model_zoos
- Configs Human3.6M: https://github.com/chengtan9907/OpenSTL/tree/OpenSTLv0.3.0/configs/human
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Paper Human3.6M (Ionescu et al., TPAMI 2014): http://vision.imar.ro/human3.6m/pami-h36m.pdf
- STRPM (referencia de resolucion): https://github.com/ZhengChang467/STRPM
- Referencias adicionales citadas en los tags: arxiv:2211.12509, arxiv:2111.11418
