# dronefreak/OpenSTL-mmnist_cifar_mim_one_ep200

## Resumen

OpenSTL MIM · Moving MNIST-CIFAR (10 → 10 frames) es un checkpoint de prediccion espacio-temporal entrenado con el metodo MIM dentro del framework de benchmarking OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. No es un modelo de lenguaje: es un modelo de vision para video-prediction que, dada una secuencia de 10 fotogramas de entrada, genera los 10 fotogramas siguientes. El repositorio es un espejo no oficial del peso original `mmnist_cifar_mim_one_ep200.pth` publicado en la release `mmnist-cifar-weights` de OpenSTL, convertido a safetensors de forma bit-exacta.

El modelo opera sobre tensores de forma 10 × 3 × 64 × 64 (entrada) y 10 × 3 × 64 × 64 (salida), con 38,76 millones de parametros y 183,0 GFLOPs por inferencia. Esta entrenado especificamente sobre el benchmark Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL combinando digitos de MNIST con imagenes de CIFAR-10, por lo que su dominio de aplicacion es muy acotado.

Su relevancia es la de un artefacto de investigacion reproducible: sirve para validar implementaciones de OpenSTL, reproducir las cifras del paper NeurIPS 2023 Datasets and Benchmarks Track y como linea base para comparar metodos de prediccion espacio-temporal. No esta pensado para uso en produccion ni para tareas fuera de su distribucion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (reimplementacion en OpenSTL; red espacio-temporal para prediccion de video) |
| Parametros totales | 38.764.544 (38,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; secuencia fija de 10 fotogramas de entrada y 10 de salida |
| Tipos de cuantizacion | no disponible (pesos en safetensors y .pth en precision original) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y PyTorch (.pth) |
| Entrada / salida | 10 × 3 × 64 × 64 → 10 × 3 × 64 × 64 |
| FLOPs | 183,0 GFLOPs |
| FPS | 37 |
| Epocas de entrenamiento | 200 (schedule OneCycle) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El checkpoint corresponde al metodo MIM integrado en OpenSTL, un framework de benchmarking de aprendizaje predictivo espacio-temporal. OpenSTL reimplementa distintos metodos bajo una interfaz comun y los evalua sobre un conjunto homogeneo de benchmarks; MIM es, segun la propia model card, la reimplementacion de OpenSTL de un metodo de otro grupo, por lo que la autoria intelectual del metodo corresponde a sus autores originales. La entrada y la salida son tensores de video de 10 fotogramas a resolucion 64 × 64 con 3 canales.

El entrenamiento se realizo durante 200 epocas con schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico que OpenSTL genera combinando digitos de MNIST con imagenes de CIFAR-10. No se documentan en la informacion disponible el numero de tokens ni la composicion exacta del dataset, ni si hubo tecnicas de RLHF o ajuste por preferencias (no aplicables a este tipo de modelo). El espejo anade `model.safetensors`, un `config.json` con los hiperparametros registrados en el log, un loader (`openstl_hub.py`) y el GIF de portada; el `.pth` y el `.log` originales se mantienen sin cambios. Se verifico la conversion bit-exacta, la carga estricta y un forward en CPU con OpenSTL v0.3.0, pero las metricas no se reevaluaron.

## Capacidades

- Prediccion de video a corto plazo: dado un clip de 10 fotogramas, genera los 10 fotogramas siguientes.
- Forecasting espacio-temporal sobre escenas sinteticas de digitos en movimiento sobre fondos CIFAR-10.
- Reconstruccion visual de trayectorias de objetos simples con resolucion 64 × 64.
- Evaluacion reproducible de metodos de prediccion espacio-temporal mediante la interfaz de OpenSTL.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales fuera del video sintetico.

## Casos de uso

- Reproduccion de resultados del paper de OpenSTL: cargar el checkpoint con `openstl_hub.load_openstl` y ejecutar `_predict` para verificar las cifras publicadas (MSE 48,63; MAE 213,44; SSIM 0,9521; PSNR 25,08) en el benchmark Moving MNIST-CIFAR.
- Linea base para comparar metodos: usar este MIM como referencia frente a otras arquitecturas del framework (ConvLSTM, SimVP, PredRNN, etc.) sobre el mismo dataset y la misma particion 10 → 10.
- Validacion de pipelines de conversion de pesos: el repositorio sirve para comprobar la equivalencia bit-exacta entre `.pth` y `safetensors` y la carga estricta en OpenSTL v0.3.0.
- Docencia e investigacion en prediccion de video: escenario controlado y de bajo coste computacional (38,76 M de parametros, 183 GFLOPs) para ilustrar tareas de forecasting espacio-temporal.
- Pruebas de integracion en entornos de investigacion: verificar que una instalacion de OpenSTL, `timm<=0.6.11` y las dependencias de Hugging Face funcionan correctamente antes de escalar a otros checkpoints.
- Generacion de visualizaciones cualitativas: producir comparativas ground truth vs prediccion para figuras de articulos o demos, como el GIF incluido en el repositorio.
- Benchmarking de hardware: con 37 FPS de referencia, medir throughput y latencia de GPUs o CPUs en una carga de trabajo de vision acotada.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no reevaluados en el espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|---|---|---|---|---|---|---|---|
| 200 epocas | 38,8 M | 183,0 G | 37 | 48,63 | 213,44 | 0,9521 | 25,08 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 38,76 M de parametros en fp32 los pesos ocupan aproximadamente 155 MB, y un batch de inferencia cabe holgadamente en menos de 1 GB, aunque la cifra exacta no esta documentada.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo se verifico con un forward en CPU. Para throughput alto, una RTX 4090 o una A100 estan sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: el loader oficial es `openstl_hub.py` sobre OpenSTL v0.3.0 con PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 37 FPS de referencia segun la documentacion de OpenSTL; no se han publicado mediciones de latencia por batch en la informacion disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints de OpenSTL (por ejemplo, otras variantes de MIM o metodos alternativos sobre Moving MNIST-CIFAR) con los que establecer una comparativa numerica fiable. Los modelos comparables serian otras arquitecturas del propio framework OpenSTL evaluadas sobre el mismo benchmark, pero sus cifras no se incluyen aqui.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL MIM (este) | 38,76 M | 10 frames in / 10 out | MSE 48,63 · SSIM 0,9521 | Apache-2.0 | Hugging Face (espejo) y release OpenSTL |
| Otros metodos OpenSTL | no disponible | no disponible | no disponible | Apache-2.0 (framework) | no disponible en esta ficha |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado exclusivamente sobre Moving MNIST-CIFAR sintetico; no generaliza a video real ni a otras resoluciones distintas de 64 × 64.
- No es un modelo de lenguaje ni multimodal general: no procesa texto, audio ni imagenes estaticas fuera del formato de clip especificado.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir trayectorias plausibles pero incorrectas en escenarios fuera de distribucion.
- Sin datos sobre sesgos: la informacion disponible no documenta analisis de sesgos; el dataset sintetico hereda las caracteristicas de MNIST y CIFAR-10.
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (MNIST, CIFAR-10 y la sintesis de OpenSTL) tienen sus propios terminos, que pueden restringir algunos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se reevaluaron y la autoria del metodo MIM corresponde a un tercero.
- Sin garantias de produccion: carece de soporte, mantenimiento y validacion fuera del entorno de investigacion de OpenSTL v0.3.0.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_mim_one_ep200
- Repositorio benchmark espejo: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
