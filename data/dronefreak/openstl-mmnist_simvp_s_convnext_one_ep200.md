# dronefreak/OpenSTL-mmnist_simvp_s_convnext_one_ep200

## Resumen

OpenSTL SimVP + ConvNeXt para Moving MNIST es un checkpoint de prediccion video-espaciotemporal entrenado sobre el benchmark Moving MNIST con la tarea de predecir 10 fotogramas futuros a partir de 10 fotogramas observados. No es un modelo de lenguaje: es una red convolucional pura para forecasting de video, publicada como espejo no oficial del peso `mmnist_simvp_s_convnext_one_ep200.pth` de la release `mmnist-weights` del proyecto OpenSTL (CAIRI AI Lab, Westlake University). El repositorio lo mantiene el usuario `dronefreak` y anade un `model.safetensors` bit-identico, un `config.json` con los hiperparametros registrados y un script de carga `openstl_hub.py`.

La arquitectura combina el esquema SimVP (un encoder-decoder convolucional con un modulo de traduccion intermedio) con bloques ConvNeXt como extractor espacial. El modelo tiene 37,31 millones de parametros, opera sobre tensores de forma 10 x 1 x 64 x 64 (fotogramas en escala de grises de 64 x 64) y consume 14,1 GFLOPs por inferencia, con una tasa declarada de 344 FPS.

Su relevancia es acotada y muy especifica: sirve como referencia reproducible para investigacion en prediccion de video, como baseline en comparativas de modelos espaciotemporales y como ejemplo didactico de integracion de pesos PyTorch con el ecosistema Hugging Face. No esta pensado para produccion general ni para tareas de vision del mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone ConvNeXt (encoder-decoder convolucional espaciotemporal) |
| Parametros totales | 37.313.921 (37,31 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32; el autor no publica variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` (ambos incluidos) |

## Arquitectura y entrenamiento

El modelo sigue el diseno SimVP: un encoder convolucional que comprime cada fotograma, un modulo de traduccion que modela la dinamica temporal en el espacio latente y un decoder que reconstruye los fotogramas futuros. En esta variante el extractor espacial se sustituye por bloques ConvNeXt, lo que aporta convoluciones depthwise de kernel 7x7 y normalizacion LayerNorm en lugar de las convoluciones estandar del SimVP original. La entrada es un tensor de 10 fotogramas en escala de grises de 64 x 64 con valores en [0, 1]; la salida es otro tensor de 10 fotogramas de la misma forma.

El entrenamiento se realizo durante 200 epocas con un scheduler OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un lienzo de 64 x 64 (Srivastava et al., ICML 2015). No hay informacion sobre el numero exacto de tokens o muestras, composicion del dataset mas alla de su origen sintetico, ni sobre fases de RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros a partir de 10 observados en secuencias de 64 x 64 en escala de grises.
- Forecasting espaciotemporal en dominios sinteticos: modela trayectorias de objetos simples (digitos en movimiento) con consistencia temporal.
- Reconstruccion de movimiento: aprende la dinamica de traslacion y oclusion parcial de objetos sobre fondo negro.
- Inferencia en CPU y GPU: el forward pass funciona sin CUDA, verificado por el autor con OpenSTL v0.3.0.
- Integracion con Hugging Face Hub: carga via `hf_hub_download` y el helper `openstl_hub.load_openstl`.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, thinking mode, vision general, audio ni ninguna capacidad propia de un LLM.

## Casos de uso

- Baseline en investigacion de prediccion de video: sirve como referencia reproducible para comparar nuevos modelos espaciotemporales sobre Moving MNIST, ya que el checkpoint, el log de entrenamiento y las metricas oficiales estan disponibles y son verificables.
- Reproduccion de experimentos academicos: permite reentrenar o hacer fine-tuning sobre el mismo dataset con la configuracion exacta registrada en `config.json`, algo util para validar resultados de papers.
- Docencia en vision por computador: ejemplo didactico de arquitectura encoder-decoder convolucional para forecasting, con pesos ligeros (0,3 GB) y ejecucion en CPU.
- Pruebas de integracion del ecosistema OpenSTL: validar que un pipeline propio carga correctamente pesos safetensors y ejecuta el forward pass con la API `_predict` antes de escalar a modelos mayores.
- Generacion de secuencias sinteticas de movimiento: util para aumentar datasets de trayectorias simples en tareas de tracking o deteccion de movimiento sobre dominios controlados.
- Prototipado rapido de pipelines de video-prediction: al ser un modelo pequeno (37 M de parametros), permite iterar sobre preprocesado, postprocesado y metricas (MSE, MAE, SSIM, PSNR) sin coste computacional relevante.

## Benchmarks y rendimiento

Resultados declarados por el autor, tomados de la documentacion de OpenSTL y no re-medidos en este repositorio:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 37,3 M | 14,1 G | 344 | 26,94 | 77,23 | 0,9397 | 22,74 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un batch de 1 (37 M de parametros, ~150 MB de pesos, mas activaciones de 10 x 1 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo no necesita A100 ni H100. Una RTX 4090, RTX 3060 o incluso una GTX 1650 son suficientes.
- Cabe en cualquier GPU consumer actual e incluso en CPU: el autor verifico el forward pass en CPU con OpenSTL v0.3.0.
- Opciones de despliegue: PyTorch nativo con el script `openstl_hub.py` del repositorio; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 344 FPS declarados en la documentacion de OpenSTL, sin especificar el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (frames) | MSE (Moving MNIST) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + ConvNeXt (este) | 37,3 M | 10 -> 10 | 26,94 | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP original (OpenSTL) | no disponible en la informacion | 10 -> 10 | no disponible en la informacion | Apache-2.0 | GitHub OpenSTL |
| PredRNN / PredRNN++ | no disponible en la informacion | 10 -> 10 | no disponible en la informacion | no disponible | Repositorios academicos |
| ConvLSTM | no disponible en la informacion | 10 -> 10 | no disponible en la informacion | no disponible | Multiples implementaciones |

No se dispone de datos comparativos verificados en la informacion proporcionada para el resto de modelos de la tabla; las cifras de PredRNN, ConvLSTM y SimVP original no se han podido contrastar.

## Limitaciones y advertencias

- Modelo de vision, no de lenguaje: no procesa texto, no responde a prompts y no tiene capacidades de razonamiento, codigo ni matematicas.
- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST sintetico (digitos en movimiento, 64 x 64, escala de grises); no generaliza a video real, color, alta resolucion ni escenas naturales.
- Sin evaluacion independiente: las metricas (MSE 26,94, SSIM 0,9397) proceden de la documentacion de OpenSTL y el autor no las ha re-medido; el espejo solo verifica la carga estricta y el forward pass.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el mantenimiento y la posible retirada dependen del usuario `dronefreak`.
- Dependencia de versiones: requiere `timm<=0.6.11` y la rama `OpenSTLv0.3.0`; versiones mas recientes pueden romper la carga.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes: al ser un modelo generativo de video, puede producir trayectorias imposibles u oclusiones erroneas en secuencias fuera de distribucion.
- Sin sesgos documentados de genero, raza o idioma por la naturaleza del dataset, pero el dataset sintetico no representa diversidad visual real.
- No apto para produccion en vision del mundo real sin reentrenamiento sobre el dominio objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_convnext_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
