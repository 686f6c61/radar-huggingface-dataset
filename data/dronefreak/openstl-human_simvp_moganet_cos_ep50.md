# dronefreak/OpenSTL-human_simvp_moganet_cos_ep50

## Resumen

OpenSTL-human_simvp_moganet_cos_ep50 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el conjunto de datos Human3.6M, publicado como espejo no oficial por el usuario dronefreak a partir del release `human-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve la tarea de forecasting de fotogramas: recibe 4 fotogramas RGB de 256x256 y predice los 4 siguientes, lo que lo situa en el ambito de la prediccion de movimiento humano y la modelizacion de secuencias espacio-temporales.

Tecnicamente es una red SimVP (Simple Video Prediction) con el modulo de atencion espacio-temporal gSTA (gated Spatio-Temporal Attention), no una MogaNet pese a la etiqueta del nombre del fichero. Con 8,62 millones de parametros y 63,6 GFLOPs, es un modelo muy ligero orientado a experimentacion e investigacion en prediccion de video, no a generacion de texto ni a tareas de lenguaje.

Su relevancia actual es acotada: sirve como referencia reproducible del benchmark OpenSTL para Human3.6M, con metricas publicadas (MSE 109,1, PSNR 34,05, SSIM 0,9834) y una licencia Apache-2.0 que facilita su reutilizacion, aunque los terminos del dataset de entrenamiento pueden restringir usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con modulo gSTA (gated Spatio-Temporal Attention); etiquetado como MogaNet en el nombre del checkpoint pero verificado como gSTA |
| Parametros totales | 8.622.339 (8,62 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch .pth en precision original) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`human_simvp_moganet_cos_ep50.pth`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SimVP, un encoder-decoder convolucional para prediccion de video, con el bloque gSTA como mecanismo de atencion espacio-temporal. Segun la model card, los pesos cargan estrictamente como la arquitectura gSTA (el log de entrenamiento indica `model_type: gsta`), por lo que la referencia a MogaNet en el nombre del checkpoint es un error de etiquetado del release original. La forma de entrada y salida es fija: 4 fotogramas de entrada y 4 de salida, con 3 canales y resolucion 256x256.

El entrenamiento se realizo durante 50 epocas con un schedule de learning rate coseno sobre el dataset Human3.6M (Ionescu et al., TPAMI 2014), un corpus de captura de movimiento humano con video multi-vista. No se documentan en la informacion disponible el numero exacto de tokens o muestras, la composicion del dataset ni si hubo fases de RLHF o DPO (no aplicables en un modelo de vision de este tipo). El checkpoint se distribuye con un `config.json` que recoge los hiperparametros del log y un script `openstl_hub.py` para reconstruir el modelo y cargar los pesos de forma estricta.

## Capacidades

- Prediccion de video a corto plazo: dado un contexto de 4 fotogramas, genera los 4 fotogramas siguientes.
- Modelizacion de movimiento humano: entrenado especificamente sobre secuencias de Human3.6M.
- Forecasting espacio-temporal con atencion gSTA sobre las dimensiones espacial y temporal.
- Inferencia en CPU y GPU (verificada una pasada forward en CPU con OpenSTL v0.3.0).
- Carga estricta de pesos y conversion bit-exacta entre `.pth` y safetensors.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni capacidades multilingues.

## Casos de uso

- Investigacion en prediccion de video: usar el checkpoint como baseline reproducible del benchmark OpenSTL sobre Human3.6M para comparar nuevas arquitecturas con las metricas publicadas (MSE, MAE, SSIM, PSNR, LPIPS).
- Prediccion de movimiento humano en entornos controlados: estimar la continuacion de una secuencia de pose o video capturada con camaras calibradas, util en laboratorios de vision por computador.
- Evaluacion de tecnicas de atencion espacio-temporal: el bloque gSTA permite estudiar el impacto de la atencion en tareas de forecasting de corto plazo frente a alternativas convolucionales.
- Prototipado de sistemas de analisis de video deportivo o biomecanico: con 8,62 M de parametros y 56 FPS, el modelo es lo bastante ligero para experimentar en tiempo real sobre hardware modesto.
- Docencia y formacion: ejemplo minimo y bien documentado de pipeline completo (descarga, reconstruccion del modelo, inferencia) para cursos de deep learning aplicado a video.
- Verificacion de reproducibilidad: el repositorio incluye hashes SHA-256 y una comprobacion de carga estricta, lo que lo hace util para auditar la integridad de checkpoints en flujos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epocas | 8,6 M | 63,6 | 56 | 109,1 | 1446,4 | 0,9834 | 34,05 | 0,03163 |

No se han publicado en la informacion disponible comparaciones directas con otros checkpoints del mismo benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 8,62 M de parametros y entradas de 4 x 3 x 256 x 256, cabe holgadamente en cualquier GPU consumer (menos de 1 GB en precision FP32 para los pesos, mas activaciones).
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3090, RTX 2080 o superiores, y tambien en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: inferencia directa con PyTorch y el script `openstl_hub.py` proporcionado; requiere OpenSTL v0.3.0 y `timm<=0.6.11`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: 56 FPS segun la documentacion de OpenSTL (no re-medido).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL-human_simvp_moganet_cos_ep50 (este) | 8,62 M | 4 fotogramas 256x256 | Prediccion de video Human3.6M | Apache-2.0 | Hugging Face (espejo no oficial) |
| Otros checkpoints OpenSTL (SimVP, PredRNN, etc.) | variable | variable | Prediccion espacio-temporal | Apache-2.0 | Release `human-weights` de OpenSTL |
| MogaNet (arquitectura original) | no disponible en la informacion | no disponible | Vision general | no disponible | Repositorio original |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint esta etiquetado como MogaNet pero es en realidad SimVP+gSTA; el nombre puede inducir a error.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- Entrenado exclusivamente sobre Human3.6M; su generalizacion a otros dominios de video no esta documentada.
- Los terminos de licencia de Human3.6M (registro academico) pueden restringir el uso comercial de modelos entrenados con el dataset; hay que revisarlos antes de cualquier despliegue en produccion.
- Las metricas no han sido re-evaluadas por el autor del espejo; se toman de la documentacion de OpenSTL.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Riesgo de alucinacion no aplicable en el sentido linguistico, pero si existe riesgo de predicciones visuales irreales en secuencias fuera de distribucion.
- Requiere versiones concretas de dependencias (OpenSTL v0.3.0, `timm<=0.6.11`), lo que puede complicar la integracion en entornos modernos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_moganet_cos_ep50
- Repositorio benchmark Human3.6M: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
