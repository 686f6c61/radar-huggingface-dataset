# dronefreak/OpenSTL-taxibj_simvp_convmixer_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_convmixer_cos_ep50 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos TaxiBJ de flujo de multitudes, publicado como espejo no oficial de los pesos oficiales del proyecto OpenSTL. No es un modelo de lenguaje: es un modelo de vision por computador especializado en video-prediction, concretamente en pronosticar los siguientes 4 fotogramas de un mapa de flujo de taxis a partir de 4 fotogramas observados. Lo desarrolla el CAIRI AI Lab de la Westlake University en el marco del benchmark OpenSTL (NeurIPS 2023 Datasets and Benchmarks Track), y este repositorio concreto lo mantiene el usuario dronefreak como mirror con pesos en safetensors.

La arquitectura combina SimVP (un predictor espacio-temporal basado en un encoder-translator-decoder convolucional) con bloques ConvMixer, que aportan mezcla espacial y de canales mediante convoluciones depthwise. El modelo es extremadamente pequeno: 848.994 parametros (0,84 M) y 0,23 GFLOPs por inferencia, lo que lo hace apto para despliegue en CPU o en GPU de gama baja. Trabaja sobre tensores de forma 4 x 2 x 32 x 32 (4 pasos temporales, 2 canales, rejilla de 32 x 32) y fue entrenado durante 50 epocas con un schedule de learning rate coseno.

Su relevancia es la de un artefacto de referencia reproducible: permite validar pipelines de prediccion espacio-temporal y comparar metodos del benchmark OpenSTL sin reentrenar. No tiene capacidades de lenguaje, razonamiento ni generacion de texto, y su uso esta acotado al dominio del flujo de trafico en rejillas de 32 x 32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP + ConvMixer (encoder-translator-decoder convolucional con bloques ConvMixer) |
| Parametros totales | 848.994 (0,84 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 4 fotogramas de 2 x 32 x 32 |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors y .pth) |
| Idiomas soportados | no disponible (modelo no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal que sigue el esquema encoder-translator-decoder: un encoder convolucional comprime cada fotograma de entrada, un translator modela la evolucion temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante el translator incorpora bloques ConvMixer, que aplican convoluciones depthwise seguidas de convoluciones puntuales para mezclar informacion espacial y de canales sin atencion. El resultado es un modelo puramente convolucional, sin mecanismos de atencion ni estado recurrente explicito, lo que explica su bajo coste computacional (0,23 GFLOPs) y su alta tasa de fotogramas por segundo (4793 FPS segun la documentacion de OpenSTL).

El entrenamiento se realizo sobre TaxiBJ (Zhang, Zheng y Qi, ST-ResNet, AAAI 2017), un conjunto de mapas de flujo de entrada y salida de taxis en Pekin muestreados en rejillas de 32 x 32. La configuracion registrada es de 50 epocas con schedule coseno. No se documentan en la informacion disponible detalles sobre aumentacion de datos, composicion exacta del dataset ni tecnicas de regularizacion mas alla de lo indicado en el log de entrenamiento. El checkpoint es un mirror bit-identico del .pth oficial de la release taxibj-weights de OpenSTL, verificado con carga estricta y forward en CPU sobre OpenSTL v0.3.0.

## Capacidades

- Prediccion espacio-temporal de video: dado un tensor de 4 fotogramas de 2 x 32 x 32, genera los 4 fotogramas siguientes de la misma forma.
- Pronostico de flujo de multitudes en rejillas: modela la dinamica de entrada y salida de taxis en una cuadricula urbana de 32 x 32.
- Inferencia de alta velocidad: 4793 FPS segun la documentacion de OpenSTL, adecuada para escenarios de pronostico en tiempo casi real.
- Ejecucion en CPU: el reducido numero de parametros permite forward passes sin GPU.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Pronostico de demanda de trafico urbano: el modelo predice los siguientes 4 intervalos de flujo de taxis en una rejilla de 32 x 32, util para planificacion de flotas y asignacion de conductores en zonas con alta densidad.
- Validacion de pipelines de prediccion espacio-temporal: sirve como referencia reproducible para comprobar que un entorno OpenSTL carga pesos, preprocesa tensores y evalua metricas correctamente antes de entrenar modelos propios.
- Benchmarking de metodos: al ser un checkpoint oficial del benchmark OpenSTL, permite comparar MSE, MAE, SSIM y PSNR de nuevos metodos contra una linea base conocida sin reentrenar.
- Prototipado en entornos con recursos limitados: con 0,84 M de parametros y 0,23 GFLOPs, se puede ejecutar en CPU o en GPU de gama baja para demos y pruebas de concepto.
- Investigacion en prediccion de video: sirve como punto de partida para estudiar variantes de SimVP con distintos bloques (ConvMixer, Inception, ViT) y comparar el impacto arquitectonico en el mismo dataset.
- Sistemas de alerta temprana de congestion: integrado en un pipeline que alimente mapas de flujo cada pocos minutos, el modelo puede anticipar picos de demanda en zonas concretas de la rejilla.
- Docencia y reproduccion de resultados: permite reproducir las cifras publicadas en OpenSTL sobre TaxiBJ con un unico comando y sin acceso a los datos originales de entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos en este repositorio):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 0,84 M | 0,23 G | 4793 | 0,3634 | 15,63 | 0,9831 | 39,41 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ocupa aproximadamente 3,4 MB en float32 (848.994 parametros x 4 bytes) y las activaciones para un lote pequeno son minimas.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo no requiere A100, H100 ni RTX 4090, y funciona igual de bien en GTX 1050, RTX 3050 o inferiores.
- Cabe en cualquier GPU de consumo e incluso en CPU: el forward pass en CPU es viable para inferencia por lotes pequenos.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0, script openstl_hub.py incluido en el repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 4793 FPS segun la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvMixer (este) | 0,84 M | 4 x 2 x 32 x 32 → 4 x 2 x 32 x 32 | 4 fotogramas | Apache-2.0 | Hugging Face (mirror) |
| Otros metodos OpenSTL sobre TaxiBJ | no disponible | 4 x 2 x 32 x 32 | 4 fotogramas | Apache-2.0 | Repositorio OpenSTL |
| ST-ResNet (Zhang et al., 2017) | no disponible | rejilla TaxiBJ | multiples intervalos | no disponible | paper original |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento frente a ST-ResNet ni a otras variantes de OpenSTL sobre el mismo dataset.

## Limitaciones y advertencias

- Modelo de dominio especifico: solo predice flujo de taxis en rejillas de 32 x 32 sobre el dataset TaxiBJ; no generaliza a otras ciudades, resoluciones o modalidades sin reentrenamiento.
- No es un modelo de lenguaje: no genera texto, no razona, no responde preguntas y no soporta tool calling ni agentes.
- Riesgo de alucinacion en sentido estricto no aplica, pero si hay riesgo de predicciones fisicamente implausibles fuera de la distribucion de entrenamiento.
- Sesgos de los datos: TaxiBJ refleja patrones de movilidad de Pekin en un periodo concreto; el modelo hereda los sesgos espaciales y temporales del dataset.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (TaxiBJ) tienen sus propios terminos, que pueden restringir algunos usos.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas en este repositorio.
- Sin cuantizaciones documentadas: no se ofrecen versiones GGUF, ONNX ni int8; el despliegue esta pensado para PyTorch con OpenSTL v0.3.0 y timm <= 0.6.11.
- Dependencia de version: requiere la rama OpenSTLv0.3.0 y una version concreta de timm; versiones mas recientes pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_convmixer_cos_ep50
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper ST-ResNet (TaxiBJ, AAAI 2017): no disponible en la informacion proporcionada
