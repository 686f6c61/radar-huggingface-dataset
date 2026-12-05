# dronefreak/OpenSTL-mmnist_simvp_s_poolformer_one_ep200

## Resumen

OpenSTL-mmnist_simvp_s_poolformer_one_ep200 es un checkpoint de prediccion espacio-temporal de fotogramas de video, no un modelo de lenguaje. Concretamente implementa la combinacion SimVP + PoolFormer dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en la track Datasets and Benchmarks de NeurIPS 2023. El modelo recibe 10 fotogramas consecutivos de 64x64 en escala de grises y predice los 10 siguientes, una tarea de forecasting video-a-video sobre el conjunto sintetico Moving MNIST.

El checkpoint tiene 37,12 millones de parametros y se entrena durante 200 epochs con un schedule OneCycle. El repositorio de Hugging Face es un espejo no oficial del peso original `mmnist_simvp_s_poolformer_one_ep200.pth` publicado en el release `mmnist-weights` de GitHub, convertido a safetensors de forma bit-exacta y acompanado de un cargador (`openstl_hub.py`) y un `config.json` reconstruido a partir del log de entrenamiento.

Su relevancia es acotada: sirve como referencia reproducible para investigacion en prediccion espacio-temporal, como baseline del benchmark OpenSTL y como pieza didactica para entender arquitecturas SimVP con bloques PoolFormer. No es un modelo generativo de proposito general ni soporta texto, codigo, vision semantica ni tool calling; su dominio es exclusivamente la extrapolacion de secuencias de digitos en movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con encoder/decoder basados en PoolFormer (red convolucional espacio-temporal sin atencion) |
| Parametros totales | 37.115.393 (37,12 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas (10 x 1 x 64 x 64) y salida de 10 fotogramas (10 x 1 x 64 x 64) |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_simvp_s_poolformer_one_ep200.pth`) |

## Arquitectura y entrenamiento

SimVP es un predictor espacio-temporal puro convolucional: un encoder reduce la resolucion espacial de cada fotograma, un modulo de transicion modela la dinamica temporal en el espacio latente y un decoder reconstruye los fotogramas futuros. En esta variante los bloques del encoder y decoder sustituyen las convoluciones por PoolFormer, que aplica pooling como mecanismo de mezcla de tokens en lugar de atencion. El resultado es un modelo ligero (37,12 M de parametros, 14,1 GFLOPs por muestra) que evita el coste cuadratico de los transformers de video.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se desplazan y rebotan en un lienzo de 64x64. Se usaron 200 epochs con schedule OneCycle. No se documenta en la informacion disponible el numero exacto de tokens ni el uso de RLHF/DPO (no aplicables a esta tarea). El checkpoint del repositorio es un espejo bit-exacto del peso oficial; las metricas reportadas provienen de la documentacion de OpenSTL y no han sido re-evaluadas por el autor del espejo.

## Capacidades

- Prediccion de video a corto plazo: dado un tensor de 10 fotogramas de 64x64 en un canal, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal determinista sobre secuencias sinteticas de digitos en movimiento.
- Inferencia en CPU y GPU con un unico forward pass (`method._predict(x, y)`), sin decodificacion autoregresiva.
- Carga estricta con OpenSTL v0.3.0 y verificacion bit-exacta del round trip safetensors.
- No soporta tool calling, function calling ni agentes.
- No soporta generacion de texto, codigo, matematicas ni razonamiento simbolico.
- No soporta vision semantica, audio ni modalidades distintas de video en escala de grises.
- No es multilingue ni procesa lenguaje natural.

## Casos de uso

- Baseline de investigacion en prediccion espacio-temporal: punto de partida reproducible para comparar nuevas arquitecturas (transformers de video, SSM, modelos hibridos) sobre Moving MNIST con las mismas metricas MSE, MAE, SSIM y PSNR.
- Docencia y divulgacion: ejemplo minimo y autocontenido para explicar como funciona un predictor video-a-video convolucional y como se evalua con SSIM/PSNR, sin necesidad de GPU de gama alta.
- Pruebas de infraestructura de despliegue: su tamano (0,3 GB de repo, 37 M de parametros) lo hace util para validar pipelines de carga de safetensors, inferencia en CPU y empaquetado en contenedores antes de pasar a modelos mayores.
- Validacion de conversiones de formato: sirve como caso de prueba para verificar que una herramienta de conversion PyTorch a safetensors produce pesos bit-exactos y que el cargador estricto funciona.
- Prototipado de sistemas de prediccion de trayectorias en entornos controlados: con datos sinteticos similares a Moving MNIST se puede evaluar la viabilidad de un enfoque convolucional antes de invertir en datasets reales.
- Benchmarking de hardware: con 14,1 GFLOPs y 341 FPS reportados, permite medir throughput y latencia de GPUs o CPUs en cargas de video de baja resolucion de forma estandarizada.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 200 epochs (no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epoch | 37,1 M | 14,1 G | 341 | 31,79 | 88,48 | 0,9271 | 22,03 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark (PredRNN, ConvLSTM, TAUS, etc.) para este checkpoint concreto; las tablas completas estan en el paper de OpenSTL (arXiv:2306.11249).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un batch de 1 (37 M de parametros ~ 150 MB de pesos, mas activaciones de 10 x 1 x 64 x 64).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona tambien en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo: GTX 1050, RTX 2060, RTX 3060, RTX 4090, asi como en iGPU modernas y en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `timm<=0.6.11`; carga via `huggingface_hub` y `openstl_hub.py`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 341 FPS reportados en la documentacion de OpenSTL (hardware no especificado en la informacion disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SimVP + PoolFormer (este) | 37,1 M | 10 x 1 x 64 x 64 | Moving MNIST 10 a 10 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| SimVP (variante base) | no disponible en la informacion | 10 x 1 x 64 x 64 | Moving MNIST 10 a 10 | Apache-2.0 | Release OpenSTL |
| PredRNN / ConvLSTM | no disponible en la informacion | 10 x 1 x 64 x 64 | Moving MNIST 10 a 10 | no disponible | Implementaciones en OpenSTL |

No se dispone en la informacion proporcionada de cifras comparativas de rendimiento entre estas variantes; deben consultarse las tablas del paper de OpenSTL.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice secuencias sinteticas de digitos MNIST en movimiento; no generaliza a video real, escenas naturales ni otras resoluciones.
- Entrada y salida fijas: 10 fotogramas de 64x64 en un canal; no admite otras formas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, codigo ni instrucciones.
- Riesgo de alucinacion en el sentido de generar trayectorias plausibles pero incorrectas cuando la dinamica se aleja de la distribucion de entrenamiento.
- Metricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR provienen de la documentacion de OpenSTL, no de una verificacion independiente del espejo.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; cambios o retirada pueden solicitarse via discussion.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos, que pueden limitar algunos usos.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; versiones mas recientes pueden romper la carga estricta.
- Sin soporte documentado de cuantizacion, exportacion a ONNX/TensorRT ni despliegue en servidores de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_poolformer_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Licencia Apache-2.0 (texto): https://www.apache.org/licenses/LICENSE-2.0
