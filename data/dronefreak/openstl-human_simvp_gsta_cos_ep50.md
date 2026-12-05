# dronefreak/OpenSTL-human_simvp_gsta_cos_ep50

## Resumen

OpenSTL SimVP + gSTA sobre Human3.6M es un checkpoint de prediccion espacio-temporal de video, no un modelo de lenguaje. Lo publica el usuario `dronefreak` como espejo no oficial del peso `human_simvp_gsta_cos_ep50.pth` del release `human-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El modelo toma 4 fotogramas RGB de 256x256 y predice los 4 siguientes, es decir, una tarea de forecasting de video de 4 a 4 fotogramas.

La arquitectura combina SimVP (un encoder-decoder convolucional puro para prediccion espacio-temporal, sin recurrencia ni atencion) con gSTA (gated Spatio-Temporal Attention), un modulo de atencion espacio-temporal con compuertas que se inserta en el cuello de botella del SimVP. El checkpoint tiene 28,76 millones de parametros segun el fichero safetensors, aunque la documentacion de OpenSTL indica 11,3M para esa fila; el propio autor del espejo advierte de esta discrepancia.

Es relevante para quien trabaje en prediccion de movimiento humano, world models de video o reproduccion de resultados de OpenSTL, porque permite cargar el peso original en formato safetensors con un loader propio y verificar la inferencia sin depender del `.pth` de PyTorch. No es un modelo de proposito general: su alcance es el benchmark Human3.6M y la tarea concreta de prediccion de fotogramas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) + gSTA (gated Spatio-Temporal Attention) |
| Parametros totales | 28.775.171 (segun safetensors); la documentacion de OpenSTL indica 11,3M para esta fila |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de 4 fotogramas de entrada (4 x 3 x 256 x 256) y 4 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y `.pth` en fp32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); el dataset Human3.6M tiene licencia academica propia |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch `.pth` (`human_simvp_gsta_cos_ep50.pth`) |

## Arquitectura y entrenamiento

SimVP es un modelo convolucional puro para prediccion de video: un encoder que reduce la resolucion espacial, un translator en el espacio latente y un decoder que reconstruye los fotogramas futuros. No usa recurrencia ni mecanismos de atencion clasicos en su forma original, lo que lo hace rapido y facil de entrenar. La variante de este checkpoint incorpora gSTA, un bloque de atencion espacio-temporal con compuertas que se aplica en el cuello de botella para capturar dependencias de largo alcance entre parches y entre fotogramas.

El entrenamiento se realizo sobre Human3.6M (Ionescu et al., TPAMI 2014), un dataset de captura de movimiento humano con video RGB, durante 50 epocas con un scheduler de learning rate coseno. La shape de entrada y salida es 4 x 3 x 256 x 256. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplican en este tipo de modelo). El checkpoint es un espejo bit a bit del peso oficial: se elimino el prefijo `module.` del estado DDP, se genero un `config.json` con los hiperparametros del log y se verifico la carga estricta y un forward en CPU con OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: dado un tensor de 4 fotogramas RGB normalizados en [0, 1], genera los 4 fotogramas siguientes con la misma resolucion (256x256).
- Forecasting espacio-temporal: modela movimiento humano y consistencia temporal entre fotogramas consecutivos.
- Reconstruccion de secuencias de movimiento: util para interpolacion o extension de clips cortos.
- Inferencia por lotes: el loader devuelve un objeto `method` de OpenSTL que expone `_predict(x, y)` para lotes arbitrarios.
- Sin soporte de tool calling, function calling ni agentes: no es un modelo de lenguaje.
- Sin capacidades multilingues ni de texto: la entrada y la salida son tensores de imagen.
- Sin modo thinking, vision general, audio ni otras modalidades fuera del video RGB.

## Casos de uso

- Prediccion de movimiento humano en laboratorio: el modelo se usa para anticipar los siguientes 4 fotogramas de una secuencia de Human3.6M y comparar con el ground truth, lo que sirve para reproducir los resultados del benchmark y validar nuevos metodos de forecasting.
- Baseline en investigacion de world models: al ser un checkpoint de referencia de SimVP + gSTA, se emplea como linea base contra la que medir arquitecturas nuevas (Transformers, SSM, modelos hibridos) en la misma tarea 4 a 4.
- Aumento de datos para video: generar continuaciones plausibles de clips cortos de movimiento humano para aumentar datasets de entrenamiento de otros modelos de vision.
- Deteccion de anomalias en secuencias: comparar la prediccion del modelo con el fotograma real y usar el error (MSE, LPIPS) como senal de comportamiento anomalo en video de vigilancia o biomecanica.
- Prototipado de pipelines de video con OpenSTL: el loader `openstl_hub.py` permite integrar el checkpoint en scripts de evaluacion existentes sin gestionar el `.pth` original, util para CI de investigacion.
- Docencia y reproduccion de resultados: sirve para demostrar en clase como un modelo convolucional puro con atencion gSTA compite en prediccion de video, con un coste computacional bajo (52 FPS y 74,6 GFLOPs segun la documentacion).
- Compresion y transmision de video: la prediccion de fotogramas futuros se puede usar como predictor en codecs o en esquemas de transmision diferencial de bajo ancho de banda.

## Benchmarks y rendimiento

Resultados publicados en la documentacion de OpenSTL para la fila de 50 epocas (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 50 epoch | 11.3M | 74.6 | 52 | 108.4 | 1441.0 | 0.9834 | 34.08 | 0.03224 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos en este repositorio, ni mediciones propias del espejo. La discrepancia entre 11,3M (documentacion) y 28,76M (checkpoint real) no esta resuelta en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa unos 0,2 GB en disco; en fp32 con un lote de 1 la huella de pesos ronda los 115 MB, y la activacion para 4 x 3 x 256 x 256 es pequena, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para maximizar throughput, A100, H100 o RTX 4090. Para pruebas, una GTX 1650 o incluso CPU es suficiente.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre PyTorch y OpenSTL v0.3.0; tambien se puede cargar el `.pth` con `torch.load`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: la documentacion indica 52 FPS y 74,6 GFLOPs por inferencia en el hardware de referencia de OpenSTL; no se especifica la GPU empleada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP + gSTA (este) | 28,76M (checkpoint) / 11,3M (docs) | 4 -> 4 fotogramas 256x256 | Prediccion de video en Human3.6M | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP original (OpenSTL) | ~11M en la misma fila | 4 -> 4 fotogramas | Prediccion de video | Apache-2.0 | Release `human-weights` de OpenSTL |
| PredNet / ConvLSTM (baselines clasicos) | variable, tipicamente mayor | variable | Prediccion de video | variable | Multiples repositorios academicos |

No se dispone en la informacion proporcionada de una comparativa numerica con alternativas en la misma tarea; los datos de la tabla de benchmarks solo cubren este checkpoint.

## Limitaciones y advertencias

- Discrepancia de parametros: la documentacion de OpenSTL indica 11,3M y el checkpoint real tiene 28,76M; conviene verificar la configuracion antes de comparar resultados.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y las metricas no se han re-evaluado.
- Alcance muy limitado: solo predice 4 fotogramas de 256x256 en el dominio de Human3.6M; no generaliza a otros dominios sin reentrenamiento.
- Licencia del dataset: Human3.6M se distribuye bajo licencia academica tras registro y sus terminos pueden restringir el uso comercial del modelo entrenado, aunque los pesos sean Apache-2.0.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos, especialmente en movimientos rapidos o oclusiones.
- Sin soporte de texto ni de instrucciones: no se puede usar como asistente, chatbot ni para tareas de NLP.
- Sesgos: el dataset Human3.6M tiene un numero limitado de sujetos y acciones, por lo que el modelo hereda sus sesgos demograficos y de escenario.
- Para produccion: requiere fijar la version de OpenSTL (v0.3.0) y `timm<=0.6.11`; no hay garantias de compatibilidad con versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-human_simvp_gsta_cos_ep50
- Repositorio benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-Human3.6M
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `human-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/human-weights
- Dataset Human3.6M: http://vision.imar.ro/human3.6m
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
