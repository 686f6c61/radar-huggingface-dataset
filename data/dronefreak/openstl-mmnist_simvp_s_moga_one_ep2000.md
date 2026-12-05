# dronefreak/OpenSTL-mmnist_simvp_s_moga_one_ep2000

## Resumen

OpenSTL-mmnist_simvp_s_moga_one_ep2000 es un checkpoint de prediccion espacio-temporal de video entrenado sobre el benchmark Moving MNIST, publicado como espejo no oficial por el usuario dronefreak a partir de los pesos oficiales del proyecto OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es una red de vision por computador que recibe 10 fotogramas de 64×64 en escala de grises y predice los 10 fotogramas siguientes, resolviendo la tarea de *spatiotemporal forecasting* sobre secuencias sinteticas de digitos en movimiento.

La arquitectura combina el framework SimVP (un codificador-decodificador convolucional puro, sin recurrencia ni atencion) con el backbone MogaNet como extractor de caracteristicas espaciales. El modelo tiene 46,78 millones de parametros, consume 16,5 GFLOPs por inferencia y alcanza 255 FPS segun la documentacion de OpenSTL, con un MSE de 15,67, SSIM de 0,9661 y PSNR de 25,70 dB sobre el split de test de Moving MNIST.

Su relevancia es como referencia reproducible y ligera para investigacion en prediccion de video: el checkpoint se distribuye con pesos en safetensors verificados bit a bit, un `config.json` con los hiperparametros registrados y un cargador (`openstl_hub.py`) que reconstruye el modelo a partir del log de entrenamiento. Es util para validar pipelines de OpenSTL v0.3.0, no para aplicaciones de produccion reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP (encoder-decoder convolucional) con backbone MogaNet |
| Parametros totales | 46.793.961 (46,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas de 1×64×64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en FP32) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

SimVP es una arquitectura de prediccion de video completamente convolucional que prescinde de modulos recurrentes (LSTM, ConvLSTM) y de mecanismos de atencion. El modelo codifica la secuencia de entrada en un espacio latente comprimido, aplica una serie de bloques de traslacion temporal en ese espacio y decodifica la prediccion de los fotogramas futuros. En esta variante concreta, la extraccion de caracteristicas espaciales se delega en MogaNet, un backbone moderno de tipo CNN con modulacion de caracteristicas.

El entrenamiento se realizo durante 2000 epocas con un schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST que rebotan dentro de un lienzo de 64×64. La tarea es 10 → 10: diez fotogramas de observacion y diez de prediccion. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable al no tratarse de un modelo generativo de lenguaje. La innovacion principal es la simplicidad estructural de SimVP, que logra resultados competitivos frente a arquitecturas recurrentes con un coste computacional mucho menor.

## Capacidades

- Prediccion de fotogramas futuros en video: genera 10 fotogramas de 1×64×64 a partir de 10 fotogramas de entrada.
- Modelado de dinamica espacio-temporal en secuencias sinteticas de baja resolucion.
- Inferencia rapida: 255 FPS y 16,5 GFLOPs por pasada segun la documentacion de OpenSTL.
- Carga estricta y reproducible mediante `openstl_hub.py` con OpenSTL v0.3.0.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision de alta resolucion, audio ni otras modalidades.

## Casos de uso

- Validacion de pipelines de OpenSTL: sirve como checkpoint de referencia para comprobar que la instalacion de OpenSTL v0.3.0, `timm<=0.6.11` y el cargador funcionan correctamente antes de entrenar modelos propios.
- Reproduccion de resultados academicos: permite replicar las metricas publicadas (MSE 15,67, SSIM 0,9661) sobre Moving MNIST sin reentrenar, util para comparativas en papers.
- Docencia en prediccion de video: su tamano reducido (46,8 M de parametros) y su naturaleza convolucional lo hacen idoneo para explicar arquitecturas encoder-decoder espacio-temporales en cursos de vision por computador.
- Prototipado rapido de forecasting: como baseline ligero en experimentos de prediccion de secuencias antes de escalar a modelos mayores.
- Pruebas de integracion de inferencia en CPU: el forward pass verificado en CPU permite testear despliegues sin GPU.
- Benchmarking de hardware: con 16,5 GFLOPs y 255 FPS declarados, sirve para medir throughput de GPUs y CPUs en cargas convolucionales de vision.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos por el autor del espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 46,8 M | 16,5 G | 255 | 15,67 | 51,84 | 0,9661 | 25,70 |

No se han publicado en la informacion disponible resultados comparativos con otros checkpoints de OpenSTL ni con arquitecturas alternativas sobre el mismo split.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequenos, dado el tamano del modelo (46,8 M de parametros, ~187 MB en FP32) y entradas de 10×1×64×64.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha verificado el forward pass en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 2060, RTX 3060, RTX 4090), asi como en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: 255 FPS declarados en la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints de OpenSTL ni de arquitecturas comparables (ConvLSTM, PredRNN, PhyDNet) medidos sobre el mismo split con la misma configuracion, por lo que la comparativa cuantitativa se marca como no disponible.

| Aspecto | Este modelo (SimVP + MogaNet) | Alternativas en OpenSTL | no disponible |
|---|---|---|---|
| Parametros | 46,8 M | no disponible | no disponible |
| Contexto de entrada | 10 fotogramas 1×64×64 | no disponible | no disponible |
| MSE en Moving MNIST | 15,67 | no disponible | no disponible |
| Licencia | Apache-2.0 | Apache-2.0 (OpenSTL) | no disponible |
| Disponibilidad | Hugging Face (espejo no oficial) | release `mmnist-weights` en GitHub | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente sobre Moving MNIST, un dataset sintetico de digitos en movimiento; no generaliza a video real ni a otras resoluciones.
- Resolucion fija de 64×64 en escala de grises y horizonte fijo de 10 → 10 fotogramas; no admite otras configuraciones sin reentrenar.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Es un espejo no oficial: el autor declara no estar afiliado a los autores de OpenSTL ni a Westlake University.
- Las metricas no han sido re-evaluadas por el autor del espejo; proceden de la documentacion oficial de OpenSTL.
- Los datos de entrenamiento (MNIST/Moving MNIST) tienen sus propios terminos, que pueden restringir ciertos usos pese a la licencia Apache-2.0 del codigo y los pesos.
- Riesgo de alucinacion en el sentido de predicciones fisicamente inconsistentes en secuencias fuera de distribucion, aunque no aplica el concepto habitual de alucinacion en LLM.
- Sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_simvp_s_moga_one_ep2000
- Repositorio OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Repo benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
