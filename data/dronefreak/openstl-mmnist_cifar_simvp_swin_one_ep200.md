# dronefreak/OpenSTL-mmnist_cifar_simvp_swin_one_ep200

## Resumen

OpenSTL-mmnist_cifar_simvp_swin_one_ep200 es un checkpoint de prediccion video-espaciotemporal entrenado con el framework OpenSTL (CAIRI AI Lab, Westlake University) sobre el benchmark sintetico Moving MNIST-CIFAR. No es un modelo de lenguaje: es un modelo de vision que recibe 10 fotogramas de 3x64x64 y predice los 10 fotogramas siguientes, combinando la arquitectura SimVP con un backbone Swin Transformer. El checkpoint aqui publicado es un espejo no oficial del release oficial de OpenSTL, con copia bit-identica en safetensors.

El modelo resuelve el problema de forecasting de video a corto plazo en un dominio controlado (digitos MNIST y objetos CIFAR-10 en movimiento sobre fondo negro). Con 46,1 millones de parametros y 16,4 GFLOPs por muestra, esta pensado como referencia reproducible para investigacion en aprendizaje predictivo espaciotemporal, no como modelo de produccion general. Su relevancia actual es la de un baseline ligero y bien documentado dentro del ecosistema OpenSTL, util para comparar metodos de prediccion de video.

La ficha se basa exclusivamente en la model card y los metadatos del repositorio; el autor no ha re-evaluado las metricas, que proceden de la documentacion de OpenSTL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SimVP con backbone Swin Transformer (prediccion espaciotemporal) |
| Parametros totales | 46.125.123 (46,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas de 3x64x64 |
| Tipos de cuantizacion | no disponible (pesos en FP32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| FLOPs | 16,4 G |
| FPS (inferencia) | 294 |
| Entrada / salida | 10 x 3 x 64 x 64 / 10 x 3 x 64 x 64 |

## Arquitectura y entrenamiento

SimVP es un predictor espaciotemporal que combina un encoder, un modulo de traduccion y un decoder; en esta variante el componente de modelado temporal/espacial se apoya en bloques Swin Transformer en lugar de las capas convolucionales puras del SimVP original. El modelo opera sobre secuencias de 10 fotogramas de entrada y genera 10 fotogramas de salida, todos de resolucion 3x64x64.

El entrenamiento se realizo durante 200 epocas con un schedule OneCycle sobre Moving MNIST-CIFAR, un dataset sintetico generado por OpenSTL a partir de digitos MNIST y objetos CIFAR-10. No se documenta el numero exacto de tokens ni la composicion detallada del dataset, ni si hubo fases de RLHF/DPO (no aplica en un modelo de vision). La innovacion principal es la integracion de Swin en el pipeline SimVP para capturar dependencias espaciales de mayor alcance.

## Capacidades

- Prediccion de video a corto plazo: dados 10 fotogramas observados, genera los 10 siguientes.
- Forecasting espaciotemporal en dominios sinteticos de baja resolucion (64x64).
- Modelado de movimiento de objetos y digitos sobre fondo uniforme.
- Inferencia en CPU y GPU mediante el loader `openstl_hub.py` incluido.
- Carga estricta verificada con OpenSTL v0.3.0 y forward pass en CPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla del video sintetico.

## Casos de uso

- Investigacion en prediccion de video: servir como baseline SimVP+Swin reproducible para comparar metodos de forecasting espaciotemporal dentro de OpenSTL.
- Reproduccion de resultados academicos: el checkpoint y el log permiten replicar la fila de 200 epocas de la tabla de resultados sin reentrenar.
- Docencia y tutoriales: ejemplo ligero (46 M de parametros) para explicar pipelines de prediccion de video con safetensors y PyTorch.
- Pruebas de integracion de loaders: validar el flujo `openstl_hub.py` y la carga estricta en entornos CI de proyectos de vision.
- Desarrollo de juguetes de demostracion: generar GIFs comparativos ground truth vs prediccion para articulos o blogs tecnicos.
- Benchmarking de hardware: medir throughput (294 FPS reportados) en distintas GPUs para caracterizar cargas de vision de baja resolucion.

## Benchmarks y rendimiento

Datos de la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 200 epoch | 46,1 M | 16,4 G | 294 | 57,11 | 207,45 | 0,9443 | 24,34 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos del benchmark Moving MNIST-CIFAR.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo (46 M de parametros en FP32, ~0,18 GB de pesos) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060/4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060 y superiores; tambien ejecuta en CPU.
- Opciones de despliegue: PyTorch nativo con OpenSTL v0.3.0 y `openstl_hub.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 294 FPS reportados en la documentacion de OpenSTL; la latencia concreta depende del hardware y no se especifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL SimVP+Swin (este) | 46,1 M | 10x3x64x64 | MSE 57,11 / SSIM 0,9443 | Apache-2.0 | Hugging Face (espejo no oficial) |
| SimVP original (OpenSTL) | no disponible | 10x3x64x64 | no disponible en esta ficha | Apache-2.0 | Repo OpenSTL |
| Otros metodos OpenSTL (PredRNN, SwinLSTM, etc.) | no disponible | 10x3x64x64 | no disponible en esta ficha | Apache-2.0 | Repo OpenSTL |

No se dispone de datos numericos de los modelos alternativos en la informacion proporcionada; la comparativa cuantitativa queda pendiente de consultar la tabla oficial de OpenSTL.

## Limitaciones y advertencias

- Dominio muy restringido: solo funciona bien en Moving MNIST-CIFAR (digitos y objetos sinteticos a 64x64); no generaliza a video real.
- No es un modelo de lenguaje ni multimodal general; no admite texto, audio ni imagenes fuera de la secuencia de video.
- Riesgo de alucinacion visual: al ser un modelo generativo de fotogramas, puede producir predicciones plausibles pero incorrectas en escenarios fuera de distribucion.
- Sesgos: heredados de los datasets MNIST y CIFAR-10 subyacentes (posibles sesgos de representacion en digitos y clases de objetos).
- Restricciones de licencia: el codigo y los pesos son Apache-2.0, pero los datos de entrenamiento (MNIST, CIFAR-10) tienen sus propios terminos que pueden limitar ciertos usos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; el autor original puede solicitar cambios o retirada.
- Metricas no re-evaluadas: los valores de MSE, MAE, SSIM y PSNR proceden de la documentacion de OpenSTL y no han sido verificados en este repositorio.
- Dependencia de versiones concretas: requiere OpenSTL v0.3.0 y `timm<=0.6.11`; otras versiones pueden romper la carga estricta.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-mmnist_cifar_simvp_swin_one_ep200
- Repo benchmark del autor: https://huggingface.co/dronefreak/OpenSTL-MovingMNIST-CIFAR
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos: https://github.com/chengtan9907/OpenSTL/releases/tag/mmnist-cifar-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
