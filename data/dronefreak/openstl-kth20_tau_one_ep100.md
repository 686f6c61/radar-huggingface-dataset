# dronefreak/OpenSTL-kth20_tau_one_ep100

## Resumen

OpenSTL-kth20_tau_one_ep100 es un checkpoint de prediccion espacio-temporal (video prediction) basado en el metodo TAU (Temporal Attention Unit), entrenado sobre el conjunto de datos KTH Actions para la tarea de predecir 20 fotogramas futuros a partir de 10 fotogramas observados. Lo desarrolla el grupo CAIRI AI Lab de la Westlake University dentro del proyecto OpenSTL, un benchmark integral de aprendizaje predictivo espacio-temporal presentado en NeurIPS 2023 (Datasets and Benchmarks Track). Este repositorio concreto es un espejo no oficial creado por el usuario dronefreak que convierte el checkpoint original `kth20_tau_one_ep100.pth` a safetensors de forma bit-exacta.

El modelo resuelve un problema de vision por computador: dado un clip de video de 10 fotogramas en escala de grises de 128x128 pixeles, genera los 20 fotogramas siguientes. No es un modelo de lenguaje ni un transformer generativo de texto; es una red neuronal convolucional recurrente con atencion temporal, disenada especificamente para forecasting espacio-temporal. Con 14,96 millones de parametros y un coste de 73,8 GFLOPs por inferencia, es un modelo ligero orientado a investigacion y prototipado.

Su relevancia actual es acotada: sirve como referencia reproducible para experimentos de prediccion de video, como baseline en comparativas de metodos espacio-temporales y como ejemplo de empaquetado limpio de checkpoints de investigacion en safetensors con cargador propio. No esta pensado para produccion general ni para tareas fuera del dominio KTH.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional recurrente con atencion temporal, dentro del framework OpenSTL |
| Parametros totales | 14.962.881 (14,96 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 10 fotogramas x 1 canal x 128 x 128 |
| Tipos de cuantizacion | no disponible (checkpoint en precision original, sin variantes GGUF/INT8 publicadas) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento KTH Actions con terminos propios (uso no comercial segun los autores del dataset) |
| Formato de pesos | safetensors (`model.safetensors`) y PyTorch (`kth20_tau_one_ep100.pth`) |
| Entrada / salida | 10 x 1 x 128 x 128 entrada; 20 x 1 x 128 x 128 salida |
| FLOPs por inferencia | 73,8 G |
| FPS reportado | 55 |
| Epocas de entrenamiento | 100, schedule OneCycle |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

TAU (Temporal Attention Unit) es un metodo de prediccion espacio-temporal presentado por Tan et al. en CVPR 2023. Combina un extractor convolucional por fotograma con un modulo de atencion temporal que agrega informacion a lo largo del eje temporal, seguido de un decodificador que reconstruye los fotogramas futuros. El checkpoint sigue la implementacion de OpenSTL v0.3.0 y se carga mediante el cargador `openstl_hub.py` incluido en el repo, que reconstruye los argumentos del modelo a partir del log de entrenamiento y realiza una carga estricta.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KTH Actions (Schuldt, Laptev y Caputo, ICPR 2004), un dataset de reconocimiento de acciones humanas con seis clases (andar, trotar, correr, boxear, aplaudir y saludar) en video en escala de grises. No se documenta en la informacion disponible el numero exacto de tokens o clips vistos, la composicion detallada del dataset ni si hubo tecnicas de refinamiento posteriores (RLHF/DPO no aplican a este tipo de modelo). El espejo verifica round-trip bit-exacto a safetensors, carga estricta y forward pass en CPU con OpenSTL v0.3.0; las metricas no se re-evaluaron.

## Capacidades

- Prediccion de video a corto plazo: genera 20 fotogramas futuros a partir de 10 observados en clips de 128x128 en escala de grises.
- Forecasting espacio-temporal sobre movimiento humano: entrenado especificamente en las seis acciones de KTH.
- Inferencia determinista por clip: no hay muestreo estocastico ni modo de "pensamiento".
- Carga estricta y reproducible: safetensors bit-exacto respecto al `.pth` original, con cargador propio.
- Ejecucion en CPU y GPU: el forward pass esta verificado en CPU; el tamano permite inferencia en hardware modesto.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No soporta vision general (VQA, deteccion, segmentacion): su unica tarea es la prediccion de fotogramas.

## Casos de uso

- Baseline en investigacion de prediccion de video: util para comparar nuevos metodos espacio-temporales contra TAU en el protocolo estandar de KTH 10 a 20 fotogramas, con metricas MSE, MAE, SSIM, PSNR y LPIPS reproducibles.
- Prototipado de vigilancia y analisis de movimiento: dado que KTH contiene acciones humanas, sirve para experimentos controlados de prediccion de movimiento en camaras fijas antes de escalar a datasets propios.
- Docencia y demos de forecasting espacio-temporal: el modelo es ligero (15 M de parametros) y cabe en CPU, lo que facilita tutoriales y cuadernos interactivos.
- Validacion de pipelines de empaquetado de checkpoints: el repo ejemplifica la conversion `.pth` a safetensors con verificacion bit-exacta y cargador reproducible, util como plantilla para otros checkpoints de investigacion.
- Pruebas de integracion en frameworks de inferencia: sirve para validar despliegues con PyTorch nativo y medir latencia y throughput (55 FPS reportados) en hardware concreto.
- Generacion de datasets sinteticos de video corto: los 20 fotogramas predichos pueden usarse como augmentacion o como datos sinteticos en experimentos de aprendizaje autosupervisado, siempre con cautela por la baja resolucion y el dominio limitado.
- Investigacion en compresion y eficiencia: con 73,8 GFLOPs por clip, es un banco de pruebas para tecnicas de cuantizacion y pruning en modelos de video.

## Benchmarks y rendimiento

Resultados reportados en la documentacion de OpenSTL para el checkpoint de 100 epocas (no re-medidos en este espejo):

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 15,0 M | 73,8 G | 55 | 45,32 | 421,7 | 0,9086 | 27,10 | 0,22856 |

No se han publicado en la informacion disponible comparaciones numericas con otros metodos en este repositorio; para ello debe consultarse el paper de OpenSTL (arXiv:2306.11249) y el paper de TAU.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un clip de entrada (15 M de parametros mas activaciones de 10x1x128x128 y 20x1x128x128); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). No requiere GPU de datacenter.
- CPU: el forward pass esta verificado en CPU; es viable para demos y pruebas unitarias, con latencia mayor que en GPU.
- Opciones de despliegue: PyTorch nativo con el cargador `openstl_hub.py` y OpenSTL v0.3.0; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 55 FPS reportados por la documentacion de OpenSTL; no se especifica el hardware de medida.
- Almacenamiento: repo de 0,1 GB, trivial de descargar y versionar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 14,96 M | 10 x 1 x 128 x 128 | Video prediction KTH 10 a 20 | Apache-2.0 (datos con terminos propios) | Hugging Face (espejo) y release original |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | Variable (del orden de millones) | Mismo protocolo KTH 10 a 20 | Video prediction | Apache-2.0 | Repo OpenSTL y releases |
| PredRNN / ConvLSTM clasicos | Decenas de millones | Configurable | Video prediction | Varía por implementacion | Repos originales |
| VideoMAE / modelos de video a gran escala | Cientos de millones | Clips mayores | Reconocimiento y representacion | Varía | Hugging Face |

La comparacion numerica detallada con alternativas no esta disponible en la informacion proporcionada; debe consultarse el benchmark de OpenSTL para tablas completas.

## Limitaciones y advertencias

- Dominio muy restringido: solo predice movimiento humano en el estilo de KTH, en escala de grises y a 128x128; no generaliza a otros dominios sin reentrenamiento.
- Resolucion baja: 128x128 pixeles limita el detalle util para aplicaciones reales.
- Horizonte corto: 20 fotogramas futuros; no es un modelo de prediccion de largo plazo.
- Sin capacidades linguisticas ni de agente: no debe usarse para tareas de texto, tool calling o razonamiento.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos; las metricas reportadas (PSNR 27,10, SSIM 0,9086) indican error no despreciable.
- Licencia de datos: los autores de KTH declaran el dataset para uso no comercial; conviene revisar esos terminos antes de cualquier uso comercial de los pesos, aunque la licencia del codigo y los pesos sea Apache-2.0.
- Espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no se re-evaluaron y los cambios se limitan al empaquetado.
- Sin cuantizaciones publicadas: no hay variantes GGUF, INT8 ni ONNX en el repo; el despliegue eficiente requiere conversion propia.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kth20_tau_one_ep100
- Dataset KTH Actions en Hugging Face: https://huggingface.co/datasets/dronefreak/KTH-Actions
- Repo agregado OpenSTL-KTH: https://huggingface.co/dronefreak/OpenSTL-KTH
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KTH: https://github.com/chengtan9907/OpenSTL/releases/tag/kth20-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0 de OpenSTL: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
- Paper TAU (Tan et al., CVPR 2023): no disponible en la informacion proporcionada
- Dataset KTH Actions (Schuldt, Laptev y Caputo, ICPR 2004): no disponible enlace directo en la informacion proporcionada
