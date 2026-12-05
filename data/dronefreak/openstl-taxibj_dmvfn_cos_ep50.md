# dronefreak/OpenSTL-taxibj_dmvfn_cos_ep50

## Resumen

OpenSTL-taxibj_dmvfn_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos TaxiBJ de flujos de multitudes de taxi. Lo publica el usuario dronefreak como espejo no oficial de los pesos `taxibj_dmvfn_cos_ep50.pth` del release `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y presentado en el track Datasets and Benchmarks de NeurIPS 2023. El modelo implementa el metodo DMVFN (Deformable Motion Video Frame Network) dentro del framework OpenSTL.

No es un modelo de lenguaje: es una red neuronal convolucional para forecasting de mapas de flujo de trafico, que recibe 4 fotogramas historicos de 2 canales y 32x32 pixeles y predice los 4 fotogramas siguientes. Con solo 3,54 millones de parametros y 0,057 GFLOPs por inferencia, esta pensado para tareas de prediccion de series espacio-temporales de baja resolucion y alta frecuencia de muestreo.

Su relevancia es practica para investigadores que quieran reproducir los resultados del benchmark OpenSTL sin descargar los pesos originales desde GitHub, ya que incluye una copia bit-exacta en safetensors, el log de entrenamiento, un `config.json` con los hiperparametros y un script de carga (`openstl_hub.py`) verificado contra OpenSTL v0.3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DMVFN (Deformable Motion Video Frame Network) sobre PyTorch, reimplementacion de OpenSTL |
| Parametros totales | 3.541.426 (3,54 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 4 fotogramas de 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors y .pth en fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| FLOPs por inferencia | 0,057 G |
| Entrada / salida | 4 x 2 x 32 x 32 → 1 x 2 x 32 x 32 (prediccion autoregresiva de 4 pasos) |
| FPS reportado | 6347 |

## Arquitectura y entrenamiento

DMVFN es una red convolucional para prediccion de video que modela el movimiento deformable entre fotogramas mediante modulos de alineacion y agregacion temporal, en lugar de recurrir a atencion o a modelos recurrentes. En esta ficha se usa la reimplementacion incluida en OpenSTL, con entrada de 4 fotogramas de 2 canales y 32x32 pixeles y salida autoregresiva de 4 fotogramas. El modelo se entrena con una perdida que combina error de reconstruccion y una perdida perceptual basada en VGG19 (por eso el wrapper de entrenamiento descarga VGG19; el checkpoint publicado solo contiene la red, no el wrapper de entrenamiento).

El entrenamiento se realizo durante 50 epocas con un scheduler de learning rate coseno sobre el dataset TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), que contiene mapas de flujo de entrada y salida de taxis en Pekin. No se especifica en la informacion disponible el numero total de tokens ni la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion tecnica principal es el uso de deformacion de movimiento para alinear fotogramas, lo que reduce el coste computacional frente a alternativas basadas en atencion.

## Capacidades

- Prediccion de flujos espacio-temporales de trafico (entrada y salida de taxis) en rejillas de 32x32.
- Forecasting autoregresivo de 4 fotogramas a partir de 4 fotogramas historicos.
- Modelado de movimiento deformable entre fotogramas consecutivos.
- Inferencia muy rapida (6347 FPS reportados) gracias a su bajo coste computacional.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Prediccion de demanda de taxi por zonas: el modelo estima los mapas de flujo de entrada y salida de taxis en las 4 franjas horarias siguientes, util para balancear flotas y anticipar picos de demanda en distritos concretos.
- Planificacion de recursos en movilidad urbana: con 4 fotogramas historicos de 32x32 se puede alimentar un sistema de asignacion de conductores o de precios dinamicos a corto plazo.
- Reproduccion de benchmarks academicos: investigadores que comparan metodos de prediccion espacio-temporal pueden cargar este checkpoint con `openstl_hub.py` y verificar las metricas reportadas (MSE 3,3954, MAE 45,52, SSIM 0,8321, PSNR 31,14).
- Prototipado rapido en CPU: al tener solo 3,54 M de parametros y 0,057 GFLOPs, se puede ejecutar en un portatil sin GPU para validar pipelines de datos antes de escalar a modelos mayores.
- Educacion y docencia: sirve como ejemplo minimo de red convolucional para prediccion de video, con pesos verificados y log de entrenamiento incluido.
- Integracion en sistemas de simulacion de trafico: el modelo puede actuar como componente de prediccion a corto plazo dentro de simuladores de movilidad urbana que operen con rejillas de baja resolucion.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 50 epoch | 3,54 M | 0,057 G | 6347 | 3,3954 | 45,52 | 0,8321 | 31,14 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,54 M de parametros y activaciones de 32x32); cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU, en cualquier RTX o en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en GPU consumer: si, en todas (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` incluido; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 6347 FPS reportados en la documentacion de OpenSTL; en CPU la latencia sera mayor pero sigue siendo del orden de milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL DMVFN (este) | 3,54 M | 4 x 2 x 32 x 32 | MSE 3,3954 / SSIM 0,8321 | Apache-2.0 | Hugging Face (espejo) y GitHub OpenSTL |
| Otros metodos OpenSTL sobre TaxiBJ (p. ej. SimVP, PredRNN, ConvLSTM) | no disponible en la informacion proporcionada | 4 x 2 x 32 x 32 | no disponible | Apache-2.0 (OpenSTL) | GitHub OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible | rejilla TaxiBJ | no disponible | no disponible | repositorio original |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica con alternativas.

## Limitaciones y advertencias

- Modelo especifico de un unico dataset (TaxiBJ) y una unica resolucion (32x32); no generaliza a otras ciudades, resoluciones o tipos de series sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no procesa texto, imagenes generales ni audio.
- Las metricas no han sido re-medidas por el autor del espejo; proceden de la documentacion de OpenSTL.
- El checkpoint es un espejo no oficial; los autores originales pueden solicitar cambios o retirada.
- DMVFN es una reimplementacion de OpenSTL de un metodo de otro grupo; conviene citar tambien el paper original de DMVFN.
- Los datos de entrenamiento (TaxiBJ) tienen sus propios terminos de uso, que pueden restringir aplicaciones comerciales aunque el codigo sea Apache-2.0.
- Riesgo de alucinacion no aplica en el sentido de los LLM, pero si existe riesgo de predicciones poco fiables fuera del dominio de entrenamiento.
- No hay informacion sobre sesgos demograficos o geograficos mas alla de que el dataset se limita a Pekin.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_dmvfn_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
