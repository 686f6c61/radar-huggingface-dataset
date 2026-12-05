# dronefreak/OpenSTL-human_simvp_convnext_cos_ep50

## Resumen

OpenSTL-human_simvp_convnext_cos_ep50 es un checkpoint de prediccion de video espacio-temporal entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial de los pesos originales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision por computador especializado en pronosticar los 4 fotogramas siguientes a partir de 4 fotogramas observados, con resolucion de 256x256 píxeles y 3 canales RGB.

La arquitectura combina el esquema SimVP (SimVP: Simplified Video Prediction) con un backbone ConvNeXt como extractor de caracteristicas espaciales. El modelo cuenta con 31,39 millones de parametros y 157 GFLOPs por inferencia, y fue entrenado durante 50 epocas con un schedule de learning rate coseno. La entrada y la salida tienen la misma forma: 4 x 3 x 256 x 256.

Su relevancia es doble: por un lado, sirve como referencia reproducible del benchmark OpenSTL para la tarea de prediccion de movimiento humano; por otro, su publicacion en safetensors con un script de carga verificado (carga estricta y forward pass en CPU con OpenSTL v0.3.0) facilita su uso en pipelines de investigacion sin depender del formato .pth original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (CNN espacio-temporal) |
| Parametros totales | 31.392.771 (31,39 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder que comprime la secuencia de entrada, un modulo de traduccion espacio-temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante, el encoder y el decoder se apoyan en bloques ConvNeXt, lo que aporta convoluciones depthwise de kernel grande y normalizacion LayerNorm propias de esa familia. La entrada es una secuencia de 4 fotogramas RGB de 256x256 y la salida son los 4 fotogramas siguientes con la misma forma.

El entrenamiento se realizo durante 50 epocas con schedule coseno sobre Human3.6M (Ionescu et al., TPAMI 2014), un conjunto de captura de movimiento humano con licencia academica. No se dispone de informacion sobre el numero exacto de tokens o clips de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovacion principal es la combinacion SimVP + ConvNeXt dentro del benchmark OpenSTL, que estandariza la evaluacion de prediccion espacio-temporal.

## Capacidades

- Prediccion de video a corto plazo: genera 4 fotogramas futuros a partir de 4 fotogramas observados.
- Prediccion de movimiento humano: entrenado especificamente sobre secuencias de Human3.6M.
- Reconstruccion espacio-temporal: mantiene coherencia entre fotogramas consecutivos gracias al modulo de traduccion latente.
- Inferencia determinista: no genera multiples muestras; produce una unica prediccion por entrada.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video RGB.

## Casos de uso

- Prediccion de trayectorias humanas en video: dado un clip de 4 fotogramas de una persona, el modelo anticipa los 4 siguientes; util para analisis de movimiento en entornos controlados con camara fija.
- Investigacion en prediccion espacio-temporal: sirve como baseline reproducible del benchmark OpenSTL para comparar nuevas arquitecturas con las mismas metricas (MSE, MAE, SSIM, PSNR, LPIPS).
- Reproduccion de experimentos academicos: al incluir config.json y el log de entrenamiento, permite replicar el setup de 50 epocas con schedule coseno sin reentrenar desde cero.
- Generacion de interpolacion de video offline: puede emplearse para completar secuencias cortas en postproduccion cuando se dispone de fotogramas clave separados por 4 pasos.
- Validacion de pipelines de vision: su forma de entrada/salida fija (4x3x256x256) lo hace util para probar sistemas de carga, preprocesado y despliegue en CPU o GPU.
- Docencia y formacion: ejemplo didactico de arquitectura CNN espacio-temporal con backbone moderno (ConvNeXt) y de gestion de checkpoints en safetensors.
- Analisis de movimiento en rehabilitacion o deporte (con las cautelas de licencia de Human3.6M): estimacion de poses futuras a muy corto plazo en video monoculo.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 31,4 M | 157,0 | 33 | 113,4 | 1469,7 | 0,9828 | 33,86 | 0,03305 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints de OpenSTL en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una sola muestra (31,39 M de parametros, aproximadamente 125 MB de pesos, mas activaciones de 4x3x256x256).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU (el autor verifico un forward pass en CPU).
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y timm<=0.6.11; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: 33 FPS segun la documentacion de OpenSTL; no se dispone de mediciones de latencia por muestra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (ventana) | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + ConvNeXt (este) | 31,39 M | 4 -> 4 fotogramas 256x256 | Prediccion de video en Human3.6M | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (p. ej. PredRNN, PhyDNet, SimVP original) | no disponible en esta ficha | 4 -> 4 fotogramas | Prediccion espacio-temporal | Apache-2.0 (codigo) | Repositorio OpenSTL |
| SimVP sin ConvNeXt | no disponible | 4 -> 4 fotogramas | Prediccion espacio-temporal | Apache-2.0 (codigo) | Repositorio OpenSTL |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni mantiene conversaciones.
- Dominio muy restringido: entrenado exclusivamente sobre Human3.6M; el rendimiento fuera de ese dominio (otras camaras, escenas, iluminacion o resolucion) no esta garantizado.
- Ventana fija de 4 fotogramas de entrada y 4 de salida; no admite secuencias mas largas sin estrategias de ventana deslizante.
- Riesgo de predicciones borrosas o deriva temporal en movimientos rapidos o poco representados en el dataset.
- La licencia del codigo y los pesos es Apache-2.0, pero el dataset Human3.6M tiene su propia licencia academica que puede restringir usos comerciales; es necesario revisarla antes de desplegar en produccion.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; los cambios o retiradas pueden solicitarlos los autores.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion original.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse sobre un dataset academico de captura de movimiento, puede heredar sesgos de composicion demografica y de escena del mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_convnext_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos originales: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
