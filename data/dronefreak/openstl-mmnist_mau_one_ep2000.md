# dronefreak/OpenSTL-mmnist_mau_one_ep2000

## Resumen

OpenSTL-mmnist_mau_one_ep2000 es un checkpoint de prediccion espacio-temporal de video perteneciente al benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University y publicado en la track de datasets y benchmarks de NeurIPS 2023. El modelo resuelve la tarea de forecasting de fotogramas sobre Moving MNIST: recibe 10 fotogramas consecutivos de 64x64 en escala de grises (digitos en movimiento) y predice los 10 siguientes. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un artefacto de investigacion para comparar metodos de aprendizaje predictivo espacio-temporal.

El checkpoint se etiqueta como MAU (Motion-Aware Unit), pero la model card advierte de un problema en el release original: el fichero `mmnist_mau_one_ep2000.pth` es byte-identico (mismo SHA-256) a `mmnist_mim_one_ep2000.pth` y su log corresponde a una ejecucion MIM. Es decir, el checkpoint MAU de 2000 epocas nunca se publico realmente y la fila correspondiente enlaza a un modelo MIM. Este repositorio es un espejo no oficial que anade pesos en safetensors, config y un loader, sin reevaluar metricas.

Su relevancia es acotada: sirve como referencia reproducible para pipelines de prediccion de video a baja resolucion, para estudiar la metodologia OpenSTL y como ejemplo de auditoria de artefactos de investigacion (el espejo documenta la discrepancia del release upstream). Con 38,04 M de parametros y licencia Apache-2.0, su interes practico esta en la investigacion, no en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal espacio-temporal (metodo MAU etiquetado; pesos efectivos corresponden a MIM segun la model card) |
| Parametros totales | 38.043.648 (38,04 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (secuencia fija de 10 fotogramas de entrada y 10 de salida) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision sobre digitos MNIST) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, .pth (PyTorch) |
| Entrada / salida | 10 x 1 x 64 x 64 → 10 x 1 x 64 x 64 |
| Framework | PyTorch (OpenSTL v0.3.0, timm <= 0.6.11) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la formulacion de prediccion espacio-temporal de OpenSTL: una secuencia de entrada de 10 fotogramas monocanal de 64x64 se procesa para predecir los 10 fotogramas siguientes, manteniendo la misma forma. La model card etiqueta el metodo como MAU (Motion-Aware Unit), pero advierte que los pesos del release son identicos a los de MIM (Memory In Memory), la reimplementacion de OpenSTL de un metodo de terceros. Por tanto, la arquitectura efectiva que se ejecuta al cargar el checkpoint es la de MIM, no la de MAU, y la atribucion debe hacerse tambien a los autores originales de MIM.

El entrenamiento declarado es de 2000 epocas con schedule OneCycle sobre Moving MNIST, un dataset sintetico generado a partir de digitos MNIST (Srivastava et al., ICML 2015). No hay informacion sobre numero de tokens, composicion del dataset mas alla de Moving MNIST, ni sobre RLHF/DPO (no aplica a esta tarea). La model card indica que las metricas de la tabla provienen de la documentacion de OpenSTL y no han sido re-medidas por el autor del espejo. El espejo verifica carga estricta y forward pass en CPU con OpenSTL v0.3.0, y round-trip bit-exacto a safetensors.

## Capacidades

- Prediccion de video a corto plazo: genera 10 fotogramas futuros de 64x64 en escala de grises a partir de 10 observados.
- Forecasting espacio-temporal sobre trayectorias de digitos en movimiento (Moving MNIST).
- Inferencia determinista por secuencia fija; no hay generacion condicionada por texto ni muestreo libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video monocanal de baja resolucion.
- Carga reproducible mediante `openstl_hub.py` con reconstruccion de argumentos desde el log de entrenamiento.

## Casos de uso

- Reproduccion de benchmarks de prediccion espacio-temporal: cargar el checkpoint con OpenSTL v0.3.0 y comparar MSE/MAE/SSIM/PSNR frente a otros metodos del benchmark sobre Moving MNIST.
- Docencia e investigacion en video prediction: usar el modelo como linea base de 38 M de parametros para explicar arquitecturas espacio-temporales y evaluar tecnicas de forecasting a baja resolucion.
- Validacion de pipelines de carga de pesos: el repo incluye config, loader y verificacion de round-trip bit-exacto, util para probar flujos de safetensors y carga estricta en PyTorch.
- Auditoria de artefactos de investigacion: sirve como caso documentado de discrepancia entre etiqueta y contenido de un release (MAU vs MIM), util para disenar controles de integridad en publicaciones de modelos.
- Pruebas de integracion de OpenSTL: verificar instalacion, compatibilidad con timm <= 0.6.11 y forward pass en CPU antes de escalar a experimentos mayores.
- Generacion de secuencias sinteticas de digitos en movimiento para aumentar datos de entrenamiento de modelos de tracking o deteccion en entornos controlados.
- Prototipado de evaluacion visual: calcular SSIM/PSNR sobre predicciones para estudiar degradacion temporal en horizontes de 10 fotogramas.

## Benchmarks y rendimiento

Los datos proceden de la documentacion de OpenSTL y no han sido re-medidos por el autor del espejo. La fila de 2000 epocas corresponde, segun la advertencia de la model card, a una ejecucion MIM.

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 2000 epocas | 4,5M | 17,8G | 201 | 22,25 | 67,96 | 0,9511 | 23,68 |

Nota: la tabla upstream indica 4,5 M de parametros, mientras que el recuento real en safetensors es de 38,04 M; la discrepancia no se explica en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para una sola secuencia (38 M de parametros, ~152 MB de pesos) mas activaciones de la secuencia 10x1x64x64; en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Para lotes grandes, cualquier GPU moderna (RTX 3060 en adelante) es suficiente.
- Cabe en GPU consumer: si, en todas las gamas actuales e incluso en iGPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: 201 FPS segun la documentacion de OpenSTL (no re-medido); el hardware de referencia no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / secuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL mmnist_mau_one_ep2000 (este) | 38,04 M (recuento safetensors) | 10 → 10 fotogramas 64x64 | Video prediction Moving MNIST | Apache-2.0 | Hugging Face (espejo no oficial) |
| OpenSTL mmnist_mim_one_ep2000 | no disponible | 10 → 10 fotogramas 64x64 | Video prediction Moving MNIST | Apache-2.0 | Release OpenSTL (pesos identicos a este) |
| Otros metodos OpenSTL (p. ej. SimVP, PredRNN) | no disponible | 10 → 10 fotogramas 64x64 | Video prediction Moving MNIST | Apache-2.0 | Release OpenSTL |

La comparacion con modelos de lenguaje o generativos de proposito general no es pertinente: la categoria es prediccion espacio-temporal sobre un dataset sintetico de digitos.

## Limitaciones y advertencias

- El checkpoint etiquetado como MAU es byte-identico al de MIM; el modelo MAU de 2000 epocas no se publico realmente. Cualquier afirmacion sobre rendimiento MAU basada en este fichero es incorrecta.
- Las metricas de la tabla proceden de la documentacion upstream y no se han re-evaluado; pueden no corresponder al fichero cargado.
- Discrepancia entre los 4,5 M de parametros de la tabla y los 38,04 M del recuento real en safetensors.
- Dominio muy restringido: solo digitos MNIST en movimiento a 64x64 monocanal; no generaliza a video natural, color ni alta resolucion.
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni agentes.
- Riesgo de alucinacion en el sentido generativo no aplica, pero si hay riesgo de predicciones fisicamente implausibles fuera de la distribucion de Moving MNIST.
- Licencia Apache-2.0 para el codigo y los pesos, pero los datos de entrenamiento (Moving MNIST, derivado de MNIST) tienen sus propios terminos que pueden restringir ciertos usos.
- Es un espejo no oficial, sin afiliacion ni respaldo de los autores de OpenSTL; la atribucion debe incluir tambien a los autores originales de MIM.
- No apto para produccion: es un artefacto de investigacion sin garantias de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_mau_one_ep2000
- Repo del benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos mmnist: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-weights
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
