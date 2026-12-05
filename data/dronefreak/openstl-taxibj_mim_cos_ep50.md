# dronefreak/OpenSTL-taxibj_mim_cos_ep50

## Resumen

OpenSTL-taxibj_mim_cos_ep50 es un checkpoint de investigacion para prediccion espaciotemporal de flujos de trafico, concretamente el modelo MIM (Memory In Memory) entrenado sobre el conjunto de datos TaxiBJ. Lo publica el usuario dronefreak como espejo no oficial de los pesos originales del proyecto OpenSTL (CAIRI AI Lab, Westlake University), presentados en el articulo de NeurIPS 2023 Datasets and Benchmarks Track. No es un modelo de lenguaje: es un modelo de vision por video que, a partir de 4 fotogramas observados de una rejilla de flujo de multitudes de 2 canales y 32x32 pixeles, predice los 4 fotogramas siguientes.

El modelo resuelve la tarea de forecasting espaciotemporal: dado un historial corto de mapas de densidad de trafico (entrada/salida de pasajeros en rejilla), genera una prediccion de los mapas futuros. La relevancia actual es acotada y de nicho: sirve como referencia reproducible para investigacion en prediccion de series espacio-temporales, como baseline en benchmarks de trafico urbano y como pieza reutilizable dentro del ecosistema OpenSTL. Con 37,86 millones de parametros y una ventana de 4 a 4 fotogramas, es un modelo pequeno y ligero, pensado para experimentacion, no para despliegues de produccion generalistas.

El checkpoint corresponde al metodo MIM con 50 epocas de entrenamiento y schedule coseno, empaquetado en safetensors bit-identico al .pth original, con config.json y un cargador (openstl_hub.py) para facilitar su uso con OpenSTL v0.3.0. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), reimplementacion en OpenSTL para prediccion espaciotemporal |
| Parametros totales | 37.863.424 (37,86 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 fotogramas de entrada y 4 de salida (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision/video, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) y PyTorch .pth (taxibj_mim_cos_ep50.pth) |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es una arquitectura de prediccion espaciotemporal que combina modulos de memoria para capturar dependencias de largo plazo en secuencias de mapas de rejilla. En OpenSTL se reimplementa como metodo de prediccion de video aplicado a datos de trafico. La entrada tiene forma 4 x 2 x 32 x 32 (4 fotogramas, 2 canales, 32x32) y la salida 4 x 2 x 32 x 32, es decir, prediccion de 4 fotogramas futuros a partir de 4 observados.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el conjunto de datos TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que contiene flujos de multitudes de taxis en rejilla. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens (no aplica) ni si hubo tecnicas de RLHF/DPO (no aplica a este tipo de modelo). El checkpoint es un espejo no oficial de los pesos del release taxibj-weights de OpenSTL; el autor verifico carga estricta y forward en CPU con OpenSTL v0.3.0, pero no re-evaluo las metricas.

## Capacidades

- Prediccion espaciotemporal de flujos de trafico en rejilla: genera 4 fotogramas futuros de mapas de densidad a partir de 4 observados.
- Forecasting de video de corto plazo sobre series 2D con 2 canales.
- Reconstruccion de mapas de flujo de multitudes (entrada/salida) para analisis urbano.
- Integracion como metodo dentro del framework OpenSTL para experimentacion y comparacion de baselines.
- No soporta tool calling, function calling ni uso como agente.
- No tiene capacidades multilingues ni de generacion de texto: es exclusivamente un modelo de vision/prediccion numerica.
- No dispone de modo thinking, vision general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Baseline en investigacion de prediccion espaciotemporal: util como referencia reproducible para comparar nuevos metodos contra MIM en el benchmark TaxiBJ dentro de OpenSTL.
- Prediccion de flujo de trafico urbano a corto plazo: dado un historial de 4 mapas de 32x32, estima los 4 siguientes para estudios de movilidad y planificacion.
- Analisis de densidad de multitudes en zonas de taxi: permite anticipar picos de demanda por celda de rejilla en ventanas de minutos.
- Reproduccion de resultados de papers: al ser un espejo bit-identico del release oficial, sirve para validar pipelines de evaluacion sin depender de la descarga original.
- Docencia y practicas de deep learning espacio-temporal: modelo pequeno (37,86 M de parametros) que cabe en CPU y permite experimentar con cargadores y formatos safetensors.
- Pruebas de integracion de infraestructura de inferencia: su tamano reducido y su forward en CPU lo hacen util para validar pipelines de despliegue de modelos de vision antes de escalar a otros mayores.
- Generacion de visualizaciones comparativas ground truth vs prediccion para comunicacion de resultados, como el GIF incluido en el repo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 37,86 M | 64,10 G | 275 | 0,3110 | 14,96 | 0,9847 | 39,65 |

No se han publicado en la informacion disponible comparaciones con otros metodos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 37,86 M de parametros el modelo ocupa del orden de decenas de MB en precision completa y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU (el autor verifico un forward en CPU). Cualquier GPU moderna (RTX 3060 o superior, A100, H100) es mas que suficiente.
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: OpenSTL v0.3.0 (con timm<=0.6.11), PyTorch, safetensors y huggingface_hub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 275 FPS segun la tabla de OpenSTL (no re-medido); el FLOPs es de 64,10 G por inferencia.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros metodos de OpenSTL (por ejemplo, PredRNN, SimVP, ConvLSTM) con sus metricas en TaxiBJ para una comparacion rigurosa. La model card solo incluye la fila del propio MIM. Por tanto:

| Modelo | Parametros | Contexto/ventana | MSE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-taxibj_mim_cos_ep50 (MIM) | 37,86 M | 4 a 4 fotogramas | 0,3110 | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL en TaxiBJ | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas por el publicador del espejo.
- Modelo de nicho y de investigacion: no es un modelo de lenguaje ni un modelo fundacional; no sirve para tareas de texto, codigo, razonamiento o agentes.
- Dominio muy restringido: entrenado solo sobre TaxiBJ (flujos de taxi en rejilla 32x32); su generalizacion a otras ciudades o resoluciones no esta documentada.
- Ventana muy corta: solo 4 fotogramas de entrada y 4 de salida; no admite contexto largo ni predicciones de horizonte extendido sin reentrenamiento.
- Riesgo de alucinacion: en este contexto se traduce en predicciones erroneas de flujo; las metricas (MSE 0,3110, MAE 14,96) indican error no despreciable en valores absolutos.
- Sesgos: los derivados del dataset TaxiBJ (patrones de movilidad de una ciudad y periodo concretos); no se documentan analisis de sesgo.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir algunos usos.
- Sin soporte de cuantizacion documentado ni integraciones con servidores de inferencia estandar; el uso previsto es via OpenSTL y PyTorch.
- Para produccion: no recomendado como componente critico sin validacion en el dominio objetivo y sin reentrenamiento o fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_mim_cos_ep50
- Repo benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
