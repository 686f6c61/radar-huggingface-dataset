# dronefreak/OpenSTL-mmnist_mim_one_ep2000

## Resumen

OpenSTL-mmnist_mim_one_ep2000 es un checkpoint de prediccion espacio-temporal entrenado sobre el conjunto de datos sintetico Moving MNIST, publicado como espejo no oficial de los pesos del benchmark OpenSTL (CAIRI AI Lab, Westlake University). No es un modelo de lenguaje: es un modelo de vision para forecasting de video que recibe 10 fotogramas de 64x64 en escala de grises y predice los 10 fotogramas siguientes. El checkpoint corresponde al metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, con 38,04 millones de parametros y 2000 epocas de entrenamiento.

El modelo resuelve el problema de la prediccion de secuencias de video cortas y de baja resolucion, un caso de uso de investigacion en aprendizaje espacio-temporal. Su relevancia es acotada: sirve como referencia reproducible para comparar metodos de prediccion de video y para validar pipelines de OpenSTL, no para aplicaciones de produccion generales. La arquitectura es una red neuronal recurrente convolucional (no transformer) adaptada a forecasting de marcos.

El checkpoint se distribuye en formato safetensors con una copia bit-identica del .pth original, e incluye un script de carga (`openstl_hub.py`) y el log de entrenamiento. La licencia es Apache-2.0, heredada de OpenSTL. El autor advierte de un problema en el release upstream: el checkpoint MAU de 2000 epocas es byte-identico al MIM, por lo que ese peso nunca se publico realmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), red recurrente convolucional espacio-temporal |
| Parametros totales | 38.043.648 (38,04 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas de 1x64x64, salida de 10 fotogramas de 1x64x64 |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |

## Arquitectura y entrenamiento

MIM (Memory In Memory) es un metodo de prediccion espacio-temporal que combina modulos recurrentes convolucionales con mecanismos de memoria para modelar la evolucion de secuencias de video. OpenSTL lo reimplementa como parte de su benchmark unificado. La entrada es un tensor de forma (batch, 10, 1, 64, 64) con valores en [0, 1] y la salida es (batch, 10, 1, 64, 64). El modelo tiene 38,04 M de parametros y consume 179,2 GFLOPs por inferencia segun la documentacion de OpenSTL.

El entrenamiento se realizo sobre Moving MNIST (Srivastava et al., ICML 2015), un dataset sintetico generado a partir de digitos MNIST que se mueven por el plano con rebotes. Se entrenaron 2000 epocas con un schedule OneCycle. No se documentan fases de RLHF ni DPO (no aplican a este tipo de modelo). Los resultados reportados en la model card proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo.

## Capacidades

- Prediccion de fotogramas futuros: dado un clip de 10 fotogramas de 64x64 en escala de grises, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre secuencias sinteticas de digitos en movimiento.
- Inferencia por lotes en CPU y GPU mediante PyTorch.
- Carga estricta verificada con OpenSTL v0.3.0 (forward en CPU comprobado).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras modalidades.

## Casos de uso

- Validacion de pipelines OpenSTL: sirve para comprobar que la instalacion de OpenSTL v0.3.0, la carga de pesos y el forward funcionan correctamente antes de entrenar modelos propios.
- Reproduccion de resultados del benchmark: permite replicar la fila MIM de 2000 epocas en Moving MNIST (MSE 14,73, MAE 52,31, SSIM 0,9678, PSNR 25,99) para comparar con otras implementaciones.
- Baseline en investigacion de prediccion de video: punto de partida cuantitativo para evaluar metodos nuevos sobre el mismo dataset y protocolo 10 a 10.
- Docencia y experimentacion: ejemplo compacto (38 M de parametros) de red recurrente convolucional espacio-temporal que cabe en cualquier GPU consumer.
- Pruebas de infraestructura de inferencia: al ser un modelo pequeno y determinista, resulta util para validar entornos de despliegue PyTorch, contenedores o GPUs antes de pasar a modelos mayores.
- Estudio de limitaciones de modelos recurrentes: analisis de deriva y perdida de nitidez en predicciones a largo plazo sobre secuencias sinteticas.

## Benchmarks y rendimiento

Resultados reportados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 38,0 M | 179,2 G | 37 | 14,73 | 52,31 | 0,9678 | 25,99 |

No se han publicado en la informacion disponible resultados comparativos con otros metodos del benchmark (PredRNN, ConvLSTM, SimVP, etc.) para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo tiene 38 M de parametros (unos 152 MB en FP32) y procesa clips de 10x1x64x64, por lo que cabe holgadamente en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU; no requiere A100 ni H100.
- Cabe en GPU consumer: si, sin restricciones practicas.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje).
- Latencia y throughput: 37 FPS segun la documentacion de OpenSTL; no se especifica el hardware de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada/salida | Contexto temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 38,0 M | 10x1x64x64 a 10x1x64x64 | 10 fotogramas | Apache-2.0 | Hugging Face (espejo) |
| Otros metodos OpenSTL (PredRNN, ConvLSTM, SimVP) | variable, no disponible en la informacion | mismo protocolo Moving MNIST | 10 fotogramas | Apache-2.0 | GitHub OpenSTL |
| Modelos de video generativo (p. ej. difusion) | cientos de millones a miles de millones | resolucion y duracion mayores | variable | variable | Hugging Face |

No se dispone de datos de rendimiento de los metodos alternativos en la informacion proporcionada para una comparacion numerica directa.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona bien sobre secuencias tipo Moving MNIST (digitos blancos sobre fondo negro, 64x64); no generaliza a video real.
- Resolucion y duracion fijas: entrada de 10 fotogramas de 64x64 en escala de grises; no admite otras formas sin reentrenamiento.
- Riesgo de desenfoque y deriva en predicciones a largo plazo, habitual en modelos recurrentes convolucionales.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta instrucciones.
- El autor advierte de un error en el release upstream: `mmnist_mau_one_ep2000.pth` es byte-identico a `mmnist_mim_one_ep2000.pth`, por lo que el checkpoint MAU de 2000 epocas no existe realmente.
- Los pesos son un espejo no oficial; no hay afiliacion ni respaldo de los autores de OpenSTL.
- Los datos de entrenamiento (Moving MNIST) tienen sus propias condiciones de uso, que pueden restringir ciertos usos pese a la licencia Apache-2.0 del codigo y pesos.
- Metricas no re-evaluadas por el autor del espejo: proceden de la documentacion de OpenSTL.
- Uso comercial tecnicamente permitido por Apache-2.0, pero sin valor practico fuera de investigacion y docencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_mim_one_ep2000
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos Moving MNIST: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Dataset Moving MNIST (Srivastava et al., ICML 2015): no disponible enlace directo en la informacion proporcionada.
