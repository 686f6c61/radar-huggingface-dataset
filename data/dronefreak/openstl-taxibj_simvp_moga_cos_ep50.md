# dronefreak/OpenSTL-taxibj_simvp_moga_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_moga_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ (flujos de multitudes de taxis en Pekin). El modelo combina la arquitectura SimVP (un codificador-decodificador convolucional puro para forecasting de video) con un backbone MogaNet como extractor de caracteristicas, y fue entrenado durante 50 epocas con un schedule de learning rate coseno. Lo publica el usuario dronefreak como espejo no oficial del release `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University.

El modelo no es un LLM ni un modelo generativo de proposito general: es un modelo de vision por computador especializado en predecir los siguientes 4 fotogramas de un flujo de multitudes a partir de 4 fotogramas observados, con una resolucion de 32x32 pixeles y 2 canales de entrada. Con 9,97 millones de parametros y un coste de 2,61 GFLOPs, esta disenado para ser rapido y ligero, no para razonamiento simbolico.

Su relevancia es la de servir como referencia reproducible y ligera para tareas de forecasting espacio-temporal (trafico, flujos de personas, meteorologia a corta escala) y como baseline del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track). El checkpoint incluye pesos en safetensors verificados bit a bit, configuracion y un loader (`openstl_hub.py`), lo que facilita su uso sin depender del codigo original de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con backbone MogaNet |
| Parametros totales | 9.972.106 (9,97 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada de 4 fotogramas (4 x 2 x 32 x 32) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es una arquitectura puramente convolucional para prediccion de video que prescinde de modulos recurrentes o de atencion: un encoder espacial comprime cada fotograma, un translator modela la evolucion temporal y un decoder reconstruye los fotogramas futuros. En esta variante el extractor de caracteristicas espaciales se sustituye por MogaNet, una familia de redes convolucionales modernas con modulos de agregacion multiorden que mejoran la eficiencia por parametro frente a ResNet o ConvNeXt en tareas de vision. La entrada es un tensor de forma `(batch, 4, 2, 32, 32)` con valores en [0, 1] y la salida es `(batch, 4, 2, 32, 32)`.

El entrenamiento se realizo sobre TaxiBJ durante 50 epocas con schedule coseno. No se detalla en la informacion disponible el numero exacto de tokens ni la composicion completa del dataset, aunque TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017) es un benchmark publico de flujos de multitudes en rejillas de 32x32 con dos canales (flujo de entrada y de salida). No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La innovacion tecnica principal es la combinacion SimVP + MogaNet dentro del framework OpenSTL, que unifica metodos de forecasting espacio-temporal bajo una misma interfaz de evaluacion.

## Capacidades

- Prediccion de los 4 fotogramas siguientes de un flujo espacio-temporal a partir de 4 fotogramas observados (forecasting 4 a 4).
- Modelado de dependencias espacio-temporales en rejillas de 32x32 con 2 canales.
- Inferencia rapida: 1005 FPS segun la model card, adecuada para escenarios de tiempo casi real.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso simbolico.
- No tiene capacidades multilingues, de vision general, audio ni thinking mode.
- Capacidad especial: forecasting de series espacio-temporales con reconstruccion visual (SSIM/PSNR) ademas de error numerico (MSE/MAE).

## Casos de uso

- Prediccion de flujos de trafico urbano: dado un historico de 4 mapas de densidad de vehiculos en una rejilla 32x32, el modelo estima los 4 mapas siguientes, util para sistemas de gestion de trafico y alertas tempranas de congestion.
- Planificacion de aforo en eventos: estimar la evolucion de la densidad de personas en una zona a corto plazo (minutos) para dimensionar personal de seguridad y rutas de evacuacion.
- Baseline en investigacion de forecasting espacio-temporal: usar el checkpoint como referencia reproducible (MSE 0,3114) al comparar nuevos metodos sobre TaxiBJ en el framework OpenSTL.
- Prototipado rapido de pipelines de vision: con 9,97 M de parametros y 2,61 GFLOPs, se puede integrar en un servicio que procese video de baja resolucion en tiempo real en CPU o GPU de gama baja.
- Prediccion meteorologica a corta escala sobre rejillas: el mismo esquema 4 a 4 sirve para extrapolar mapas de precipitacion o temperatura de baja resolucion en prototipos academicos.
- Generacion de datos sinteticos de flujos: producir secuencias plausibles de densidad para aumentar datasets de entrenamiento de otros modelos o para simulacion.
- Evaluacion de infraestructura de inferencia: por su bajo coste, es util para medir throughput y latencia de frameworks (PyTorch, ONNX, TensorRT) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epoch | 9,96 M | 2,61 G | 1005 | 0,3114 | 15,06 | 0,9847 | 39,70 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos sobre el mismo split mas alla de los de este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 para un batch pequeno (9,97 M de parametros, entrada 4x2x32x32); con batch grande o FP16 el consumo sigue siendo minimo.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo y en CPU: la inferencia en CPU es viable para uso interactivo dado el bajo coste computacional (2,61 GFLOPs por muestra).
- Opciones de despliegue: PyTorch nativo (recomendado por el loader `openstl_hub.py`), exportacion a ONNX o TensorRT para produccion, TorchScript. No hay soporte nativo en vLLM, llama.cpp ni Ollama porque no es un modelo de lenguaje.
- Latencia y throughput estimados: 1005 FPS segun la model card (medido en el entorno de OpenSTL, no especificado en la ficha); en CPU el throughput sera ordenes de magnitud menor pero suficiente para prototipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | MSE (TaxiBJ 4 a 4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + MogaNet (este) | 9,97 M | 4 x 2 x 32 x 32 | 0,3114 | Apache-2.0 | Hugging Face (espejo) |
| SimVP (backbone original) | no disponible en esta ficha | 4 x 2 x 32 x 32 | no disponible | Apache-2.0 | OpenSTL release |
| ConvLSTM (baseline clasico) | no disponible | 4 x 2 x 32 x 32 | no disponible | variable | Multiples repos |
| PredRNN / PredRNN++ | no disponible | 4 x 2 x 32 x 32 | no disponible | variable | Multiples repos |

No se dispone en la informacion proporcionada de los valores numericos de los metodos alternativos sobre este mismo split; la comparativa cualitativa se limita a Senalar que SimVP + MogaNet es una variante convolucional sin recurrencia ni atencion, lo que la hace mas rapida que PredRNN o ConvLSTM a costa de menor modelado de dependencias de largo plazo.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: solo predice flujos espacio-temporales en rejillas 32x32 con 2 canales; no sirve para texto, codigo, vision general ni dialogo.
- Sin capacidades de lenguaje: no soporta instrucciones, tool calling ni agentes.
- Riesgo de alucinacion en sentido estricto no aplica, pero si de predicciones fisicamente implausibles fuera de la distribucion de TaxiBJ (otras ciudades, resoluciones o canales).
- Entrenado unicamente con datos de TaxiBJ (Pekin); el sesgo geografico y temporal del dataset limita la generalizacion a otros entornos.
- La licencia Apache-2.0 cubre el codigo y los pesos, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos que pueden restringir usos comerciales o de redistribucion.
- Es un espejo no oficial: el autor declara no estar afiliado a OpenSTL y los autores originales pueden solicitar cambios o retirada.
- Metricas no re-evaluadas por el autor del espejo: los valores de MSE, MAE, SSIM y PSNR provienen de la documentacion de OpenSTL y pueden no coincidir con una evaluacion independiente.
- Requiere versiones concretas del entorno (`OpenSTLv0.3.0`, `timm<=0.6.11`) para cargar el checkpoint de forma estricta; otras versiones pueden fallar.
- No hay informacion sobre cuantizacion, por lo que el despliegue en entornos con restricciones de precision requerira conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_moga_cos_ep50
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo espejo del benchmark TaxiBJ: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper original de MogaNet: no disponible en la informacion proporcionada
- Paper de TaxiBJ (ST-ResNet, AAAI 2017): no disponible como enlace directo en la informacion proporcionada
