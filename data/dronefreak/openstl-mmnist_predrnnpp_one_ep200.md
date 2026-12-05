# dronefreak/OpenSTL-mmnist_predrnnpp_one_ep200

## Resumen

OpenSTL-mmnist_predrnnpp_one_ep200 es un checkpoint de prediccion espacio-temporal entrenado sobre el benchmark Moving MNIST, publicado como espejo no oficial por el usuario dronefreak a partir del release oficial de pesos del proyecto OpenSTL (CAIRI AI Lab, Westlake University). Implementa el metodo PredRNN++, una red neuronal recurrente espacio-temporal disenada para predecir los siguientes fotogramas de una secuencia de video a partir de los observados. El checkpoint concreto resuelve la tarea 10 a 10: recibe 10 fotogramas de 1 canal y 64x64 pixeles y genera los 10 fotogramas siguientes.

No es un modelo de lenguaje ni un modelo generativo de proposito general: es un artefacto de investigacion para benchmarking de aprendizaje predictivo espacio-temporal. Su relevancia es acotada y practica: permite reproducir la linea base PredRNN++ de OpenSTL sin tener que reentrenar, con pesos identicos bit a bit a los del release original y un cargador (`openstl_hub.py`) que reconstruye la configuracion desde el log de entrenamiento.

Con 38,58 millones de parametros, arquitectura recurrente (no transformer), licencia Apache-2.0 y un unico dominio de entrenamiento (digitos MNIST en movimiento sintetico), debe tratarse como una referencia de benchmark y no como un componente listo para produccion en vision por computador real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PredRNN++ (red recurrente espacio-temporal con celdas ST-LSTM y memoria causal) |
| Parametros totales | 38.584.320 (38,58 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y PyTorch `.pth`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`mmnist_predrnnpp_one_ep200.pth`) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| FLOPs | 171,7 G |
| FPS | 38 |
| Epocas de entrenamiento | 200 (schedule OneCycle) |
| Tamano del repo | 0,3 GB |
| Libreria | PyTorch (OpenSTL v0.3.0, `timm<=0.6.11`) |

## Arquitectura y entrenamiento

PredRNN++ es una red recurrente espacio-temporal que apila celdas ST-LSTM con una unidad de memoria global que se propaga verticalmente entre capas y horizontalmente entre pasos temporales, ademas de un modulo de transicion en cascada para modelar dependencias de mayor plazo. La implementacion incluida es la reimplementacion de OpenSTL, no el codigo original de los autores del metodo. El modelo opera sobre tensores de video de forma fija (10 fotogramas de entrada, 10 de salida, 1 canal, 64x64), sin tokenizador ni atencion.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado combinando digitos MNIST que se desplazan y rebotan dentro del encuadre. No se documenta en la informacion disponible el numero exacto de tokens ni de muestras, ni si hubo etapas de RLHF/DPO (no aplicables a este tipo de modelo). El checkpoint es un espejo bit a bit del `.pth` oficial del release `mmnist-weights`; el autor anade `config.json` con los hiperparametros registrados en el log y un cargador que reconstruye el modelo con carga estricta. Las metricas no se han re-evaluado tras la conversion.

## Capacidades

- Prediccion de fotogramas futuros en secuencias de video sinteticas de 10 a 10 fotogramas (64x64, escala de grises).
- Modelado de dinamica espacio-temporal: movimiento, trayectorias y oclusiones simples de objetos en el plano de la imagen.
- Inferencia determinista sobre tensores normalizados en [0, 1]; salida con la misma forma que la secuencia objetivo.
- Carga estricta en OpenSTL v0.3.0 y ejecucion en CPU verificada (forward pass correcto).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general, audio ni texto.
- No tiene capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Reproduccion de lineas base en investigacion: cargar el checkpoint con `openstl_hub.py` para obtener la referencia PredRNN++ de OpenSTL sin reentrenar, comparando nuevas propuestas con las mismas condiciones (MSE 22,06, SSIM 0,9509).
- Validacion de pipelines de evaluacion: usar el modelo como caso de prueba controlado para verificar que el codigo de metricas (MSE, MAE, SSIM, PSNR) y el preprocesado de Moving MNIST funcionan antes de pasar a modelos propios.
- Docencia y divulgacion: ilustrar el funcionamiento de redes recurrentes espacio-temporales y de la prediccion de video con un ejemplo reproducible y ligero (0,3 GB, ejecutable en CPU).
- Pruebas de integracion de OpenSTL: comprobar la compatibilidad de versiones (`timm<=0.6.11`, rama `OpenSTLv0.3.0`) en entornos nuevos antes de desplegar experimentos mayores.
- Benchmarking de hardware: medir latencia y throughput (referencia de 38 FPS y 171,7 G FLOPs) en distintas GPU para calibrar expectativas de modelos de prediccion de video mas grandes.
- Generacion de datos sinteticos de demostracion: producir secuencias de digitos en movimiento para prototipos de visualizacion o para pruebas de pipelines de video, siempre que el dominio sintetico sea aceptable.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no re-medidos por el autor del espejo:

| Metodo | Epocas | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 200 | 38,6 M | 171,7 G | 38 | 22,06 | 69,58 | 0,9509 | 23,65 |

No se han publicado en la informacion disponible resultados comparativos frente a otras variantes de OpenSTL (SimVP, ConvLSTM, MIM, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,58 M de parametros en fp32 el peso ocupa aproximadamente 150 MB, y un lote pequeno de 10x1x64x64 consume decenas de MB adicionales. Cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna sirve; para maximizar throughput, A100, H100, L40S o RTX 4090. Para pruebas funcionales basta una GTX 1650, RTX 3050 o similar.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas recientes; tambien se ha verificado ejecucion en CPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo). Para servir predicciones habria que envolver el forward pass en un servicio propio (FastAPI, TorchServe, etc.).
- Latencia y throughput: referencia de 38 FPS y 171,7 G FLOPs por muestra segun la documentacion de OpenSTL; la latencia real dependera del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PredRNN++ (este checkpoint) | 38,58 M | 10 → 10 fotogramas, 64x64 | Prediccion de video en Moving MNIST | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otras variantes de OpenSTL (SimVP, ConvLSTM, MIM, PredRNN) | no disponible en la informacion proporcionada | misma tarea y formato en el benchmark Moving MNIST | Prediccion de video | Apache-2.0 | Release `mmnist-weights` de OpenSTL |
| PredRNN++ original (Wang et al.) | no disponible | no disponible | Prediccion espacio-temporal | no disponible | Repositorio de los autores originales |

No se dispone en la informacion proporcionada de cifras de parametros, contexto o rendimiento de las alternativas para una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente con Moving MNIST sintetico (digitos en movimiento, 64x64, escala de grises); no generaliza a video real, color, alta resolucion ni escenas complejas.
- No es un modelo de lenguaje: no procesa texto, no responde a instrucciones y no admite tool calling ni razonamiento.
- Riesgo de alucinacion en el sentido de predicciones plausibles pero incorrectas: al ser un modelo determinista de regresion, puede difuminar o inventar trayectorias cuando la dinamica se aleja de la distribucion de entrenamiento.
- Secuencia fija: no admite longitudes de contexto variables sin modificar la configuracion; la ventana es 10 de entrada y 10 de salida.
- Es un espejo no oficial: el autor no esta afiliado a OpenSTL; las metricas no se han re-evaluado y la carga se ha verificado solo con OpenSTL v0.3.0 y `timm<=0.6.11`.
- Restricciones de licencia: los pesos son Apache-2.0, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos, que pueden limitar algunos usos; conviene revisarlos antes de un uso comercial.
- Credito obligado: PredRNN++ es un metodo de otro grupo de investigacion reimplementado por OpenSTL; hay que citar tanto el paper de OpenSTL como el de PredRNN++ original.
- Sin soporte de cuantizacion documentado ni herramientas de despliegue estandar (vLLM, llama.cpp, Ollama); la integracion en produccion requiere codigo propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_predrnnpp_one_ep200
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper de OpenSTL (NeurIPS 2023 Datasets and Benchmarks): https://arxiv.org/abs/2306.11249
- Codigo de OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
