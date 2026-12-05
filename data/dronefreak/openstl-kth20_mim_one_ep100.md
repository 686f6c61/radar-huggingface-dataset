# dronefreak/OpenSTL-kth20_mim_one_ep100

## Resumen

OpenSTL-kth20_mim_one_ep100 es un checkpoint de prediccion espacio-temporal de video entrenado con el metodo MIM (Memory In Memory) dentro del benchmark OpenSTL, desarrollado por el CAIRI AI Lab de la Westlake University. El modelo resuelve una tarea concreta de forecasting: dado un clip de 10 fotogramas de 128x128 en escala de grises, predice los 20 fotogramas siguientes de la accion humana correspondiente. No es un modelo de lenguaje ni un generador de video generalista, sino un modelo de vision especifico para series temporales visuales.

El checkpoint es un espejo no oficial del peso original `kth20_mim_one_ep100.pth` publicado en el release `kth20-weights` del repositorio OpenSTL, convertido a safetensors de forma bit-exacta y acompanado de un cargador (`openstl_hub.py`) y un `config.json` con los hiperparametros registrados. Cuenta con 39,81 millones de parametros y un tamano de repositorio de 0,3 GB, por lo que es ligero y desplegable en hardware modesto.

Su relevancia es fundamentalmente como referencia reproducible: forma parte del benchmark OpenSTL presentado en NeurIPS 2023 (Datasets and Benchmarks Track) y permite evaluar y comparar metodos de prediccion espacio-temporal sobre el dataset KTH Actions. La licencia del codigo y los pesos es Apache-2.0, aunque los terminos del dataset de entrenamiento restringen el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MIM (Memory In Memory), reimplementacion en OpenSTL de un metodo de prediccion espacio-temporal |
| Parametros totales | 39.813.120 (39,81 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 (pesos y codigo); el dataset KTH Actions tiene terminos propios |
| Formato de pesos | safetensors y PyTorch `.pth` |

## Arquitectura y entrenamiento

MIM es un metodo de prediccion espacio-temporal que modela la evolucion de una secuencia visual a traves de modulos de memoria recurrentes sobre representaciones convolucionales. En esta implementacion de OpenSTL, el modelo recibe un tensor de forma 10 x 1 x 128 x 128 (10 fotogramas, un canal en escala de grises) y produce 20 x 1 x 128 x 128, es decir, 20 fotogramas futuros. El checkpoint corresponde a la configuracion `kth20_mim_one_ep100`, entrenada durante 100 epocas con un scheduler OneCycle.

El entrenamiento se realizo sobre el dataset KTH Actions (Schuldt, Laptev y Caputo, ICPR 2004), compuesto por videos de seis tipos de acciones humanas. No se dispone de informacion sobre el volumen exacto de tokens o clips utilizados ni sobre si se aplicaron tecnicas de RLHF o ajuste por preferencias, algo que no aplica a este tipo de modelo. La innovacion tecnica principal es la propia formulacion de memoria espacio-temporal de MIM, y su valor anadido en este repositorio es la conversion bit-exacta a safetensors con carga estricta verificada sobre OpenSTL v0.3.0.

## Capacidades

- Prediccion de video a corto plazo: genera 20 fotogramas futuros a partir de 10 fotogramas observados.
- Forecasting espacio-temporal sobre acciones humanas en escala de grises a 128x128.
- Inferencia determinista por fotograma, sin muestreo estocastico ni modo de pensamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: no procesa texto.
- No incorpora vision general, audio ni otras modalidades fuera del video en escala de grises.
- Carga estricta verificada en CPU con OpenSTL v0.3.0 mediante el loader incluido.

## Casos de uso

- Evaluacion de metodos de prediccion espacio-temporal: sirve como linea base reproducible para comparar nuevos modelos contra MIM sobre KTH Actions, usando las metricas MSE, MAE, SSIM, PSNR y LPIPS ya publicadas.
- Investigacion en memoria recurrente para video: permite estudiar como los modulos de memoria de MIM capturan la dinamica de acciones humanas en secuencias cortas.
- Reproduccion de resultados del benchmark OpenSTL: el checkpoint y el log permiten reconstruir la configuracion exacta y validar la carga estricta del modelo.
- Prototipado de vigilancia o analitica de movimiento en entornos controlados: con clips de 10 fotogramas en escala de grises se puede anticipar la evolucion de una accion humana, siempre que se respeten los terminos no comerciales del dataset.
- Docencia y formacion: modelo ligero (39,81 M de parametros) que cabe en CPU y permite explicar pipelines de forecasting visual sin infraestructura pesada.
- Pruebas de integracion en pipelines de vision: el loader `openstl_hub.py` facilita incorporar el modelo a scripts de evaluacion o a sistemas de comparacion automatizada de checkpoints.

## Benchmarks y rendimiento

Resultados publicados en la model card (procedentes de la documentacion de OpenSTL, no re-medidos):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 39,8 M | 1099,0 G | 17 | 40,73 | 380,8 | 0,9025 | 27,78 | 0,18808 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos del benchmark.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precision original, dado el tamano de 39,81 M de parametros y entradas de 10 x 1 x 128 x 128.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no requiere A100 ni H100. Una RTX 4090 o una GPU consumer de gama media son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: PyTorch con OpenSTL v0.3.0 (rama `OpenSTLv0.3.0`), `timm<=0.6.11`, `huggingface_hub` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 17 FPS segun la tabla de resultados de la model card (medicion del benchmark, no re-medida en este repositorio).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros checkpoints (por ejemplo, variantes de PredRNN, ConvLSTM o SimVP dentro de OpenSTL) que permitan una comparativa con cifras verificables. La comparativa queda como no disponible.

## Limitaciones y advertencias

- El dataset KTH Actions tiene terminos de uso no comercial segun sus autores; conviene revisarlos antes de cualquier uso comercial de estos pesos.
- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL.
- Las metricas no han sido re-evaluadas en este repositorio; proceden de la documentacion de OpenSTL.
- Dominio muy restringido: solo acciones humanas en escala de grises a 128x128 y horizontes de 20 fotogramas; no generaliza a video en color, escenas complejas ni otros dominios.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta herramientas ni agentes.
- Riesgo de alucinacion en el sentido de predicciones visuales plausibles pero incorrectas; no hay mecanismo de calibracion de incertidumbre documentado.
- La licencia Apache-2.0 cubre codigo y pesos, pero no sustituye a los terminos del dataset de entrenamiento.
- No se documentan sesgos especificos, aunque el dataset KTH esta limitado a un conjunto reducido de acciones y condiciones de grabacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_mim_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repositorio benchmark OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos `kth20-weights`: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones `vis-video`: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
