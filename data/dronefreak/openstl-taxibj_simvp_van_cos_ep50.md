# dronefreak/OpenSTL-taxibj_simvp_van_cos_ep50

## Resumen

OpenSTL-taxibj_simvp_van_cos_ep50 es un checkpoint de prediccion espaciotemporal entrenado sobre el conjunto de datos TaxiBJ para pronostico de flujo de multitudes (crowd flow) en rejillas urbanas. No es un modelo de lenguaje: es un modelo de vision por video que, dadas 4 observaciones consecutivas de un mapa de flujo de 32x32 celdas con 2 canales, predice los 4 fotogramas siguientes. Emplea la arquitectura SimVP (Simplified Video Prediction) combinada con bloques VAN (Visual Attention Network) como extractor espacial, dentro del benchmark OpenSTL.

El checkpoint procede del release oficial `taxibj-weights` del proyecto OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en el track Datasets and Benchmarks de NeurIPS 2023. Este repositorio es un espejo no oficial que anade una copia bit-exacta en safetensors, un `config.json` con los hiperparametros registrados en el log de entrenamiento y un cargador (`openstl_hub.py`) para reconstruir el modelo sin depender del codigo original.

Es relevante por su tamano reducido (9,48 M parametros, 2,49 GFLOPs) y su alta velocidad de inferencia (1273 FPS segun la documentacion de OpenSTL), lo que lo hace adecuado como linea base reproducible para investigacion en prediccion espaciotemporal y para prototipos de pronostico de trafico a baja resolucion. Su licencia Apache-2.0 facilita su reutilizacion, aunque los terminos de los datos de entrenamiento (TaxiBJ) pueden imponer restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con extractor espacial VAN (Visual Attention Network); red convolucional/atencional espaciotemporal, no transformer de lenguaje |
| Parametros totales | 9.491.682 (9,48 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 2 x 32 x 32) y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no disponible (modelo no linguistico; sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`taxibj_simvp_van_cos_ep50.pth`) |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video que prescinde de modulos recurrentes o de atencion compleja: un encoder espacial comprime cada fotograma, un traductor intermedio modela la evolucion temporal y un decoder reconstruye los fotogramas futuros. En esta variante el extractor espacial es VAN, que introduce atencion espacial de tipo large-kernel sobre mapas convolucionales. La entrada es un tensor de forma (lote, 4, 2, 32, 32) y la salida (lote, 4, 2, 32, 32).

El entrenamiento se realizo durante 50 epocas con un scheduler de tasa de aprendizaje coseno sobre el dataset TaxiBJ (flujo de entrada y salida de pasajeros en rejillas de 32x32, dos canales). Los hiperparametros exactos se recogen en el `config.json` reconstruido a partir del log de entrenamiento. No se documenta en la informacion disponible el numero total de tokens o muestras procesadas, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). El checkpoint es una copia bit-exacta del `.pth` oficial; no se han re-evaluado las metricas.

## Capacidades

- Prediccion espaciotemporal de flujo de multitudes: genera los 4 fotogramas siguientes a partir de 4 observaciones de un mapa de 32x32 con 2 canales.
- Pronostico de trafico en rejillas urbanas: modela la dinamica de entrada y salida de pasajeros en celdas de la ciudad.
- Inferencia de alta velocidad: 1273 FPS segun la documentacion de OpenSTL, adecuada para experimentacion iterativa.
- Reconstruccion reproducible: el cargador `openstl_hub.py` reconstruye el modelo desde el log con carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo de razonamiento (thinking mode), vision general, audio ni generacion de texto.

## Casos de uso

- Linea base de investigacion en prediccion espaciotemporal: util para comparar nuevas arquitecturas contra SimVP+VAN en el benchmark TaxiBJ con las mismas condiciones (4 a 4 fotogramas, 50 epocas).
- Prototipado de pronostico de trafico urbano: permite estimar la evolucion del flujo de pasajeros en una rejilla de 32x32 a corto plazo y validar pipelines de datos antes de escalar a modelos mayores.
- Reproduccion de resultados academicos: el espejo bit-exacto y el `config.json` permiten verificar los numeros publicados en OpenSTL sin depender del codigo original.
- Educacion y demostraciones: su tamano (9,48 M parametros) y su rapidez permiten ejecutarlo en portatiles o CPU para ilustrar conceptos de prediccion de video.
- Integracion en sistemas de simulacion de movilidad: como modulo de prediccion a baja resolucion dentro de simuladores urbanos que necesiten estimaciones rapidas.
- Evaluacion de tecnicas de compresion o cuantizacion: al ser un modelo pequeno y bien documentado, sirve como banco de pruebas para medir el impacto de la cuantizacion en tareas de regresion espacio-temporal.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL (no re-medidos en este espejo):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 50 epocas | 9,48 M | 2,49 G | 1273 | 0,3125 | 14,96 | 0,9848 | 39,72 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa; el modelo (9,48 M parametros) ocupa aproximadamente 38 MB en FP32.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en CPU sin problema. Para lotes grandes, una RTX 4090 o A100 ofrece margen sobrado.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o integradas con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` del repositorio; requiere clonar OpenSTL v0.3.0 y `timm<=0.6.11`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 1273 FPS segun la documentacion de OpenSTL; la latencia por lote depende del hardware y no se detalla.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (fotogramas) | Metricas TaxiBJ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + VAN (este) | 9,48 M | 4 a 4 | MSE 0,3125; MAE 14,96 | Apache-2.0 | Hugging Face (espejo) |
| SimVP (variante base OpenSTL) | no disponible en la informacion | 4 a 4 | no disponible en la informacion | Apache-2.0 | OpenSTL |
| Otros metodos del benchmark OpenSTL (PredRNN, PhyDNet, etc.) | no disponible en la informacion | 4 a 4 | no disponible en la informacion | Apache-2.0 | OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas detalladas de otros metodos sobre TaxiBJ para esta configuracion concreta.

## Limitaciones y advertencias

- Modelo especializado: solo predice flujo de multitudes en rejillas de 32x32 con 2 canales; no es un modelo de proposito general ni de lenguaje.
- Resolucion fija: la entrada y la salida estan fijadas a 4 x 2 x 32 x 32; no admite otras resoluciones sin reentrenamiento.
- Horizonte corto: predice solo 4 fotogramas futuros; no esta disenado para pronosticos de largo plazo.
- Dependencia del dataset TaxiBJ: el rendimiento fuera de la distribucion de TaxiBJ (otras ciudades, otras escalas temporales) no esta garantizado y no se ha evaluado en este repositorio.
- Metricas no re-medidas: los valores de la tabla provienen de la documentacion de OpenSTL; este espejo no los ha verificado.
- Licencia de los datos: aunque el codigo y los pesos son Apache-2.0, los terminos del dataset TaxiBJ pueden restringir algunos usos; conviene revisarlos antes de un despliegue comercial.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los autores pueden solicitar cambios o retirada.
- Sin soporte de texto, vision general, audio, tool calling ni agentes: no debe evaluarse con los criterios habituales de los modelos de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-taxibj_simvp_van_cos_ep50
- Repositorio benchmark TaxiBJ en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-TaxiBJ
- Paper OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos TaxiBJ: https://github.com/chengtan9907/OpenSTL/releases/tag/taxibj-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-traffic
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper original de TaxiBJ (ST-ResNet, AAAI 2017): no disponible como enlace directo en la informacion proporcionada
