# dronefreak/OpenSTL-kitticaltech_e3dlstm_one_ep100

## Resumen

OpenSTL-kitticaltech_e3dlstm_one_ep100 es un checkpoint de prediccion espacio-temporal de video basado en la arquitectura E3D-LSTM, publicado como espejo no oficial del release oficial de OpenSTL (CAIRI AI Lab, Westlake University). El modelo resuelve una tarea concreta de forecasting visual: dado un historico de 10 fotogramas RGB a resolucion 128x160, predice el siguiente fotograma (10 a 1). No es un modelo de lenguaje ni un modelo generativo de proposito general, sino un modelo de vision entrenado especificamente para el benchmark KITTI a Caltech Pedestrian del ecosistema OpenSTL.

El checkpoint cuenta con 54,89 millones de parametros, se distribuye en formato safetensors (copia bit-exacta del .pth original) y se entreno durante 100 epocas con un schedule OneCycle. Su relevancia es acotada pero clara: sirve como referencia reproducible para investigacion en prediccion de video, especialmente en conduccion autonoma y seguimiento de peatones, y como componente de pipelines de evaluacion comparativa frente a otros metodos de OpenSTL (ConvLSTM, PredRNN, SimVP, etc.).

Es importante subrayar que este repositorio es un espejo no oficial creado por el usuario dronefreak, con 0 descargas y 0 likes en el momento de la consulta, y que las metricas publicadas proceden de la documentacion de OpenSTL, no de una reevaluacion independiente. La licencia del codigo es Apache-2.0, pero los datos de entrenamiento (KITTI raw) tienen terminos no comerciales que condicionan el uso de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | E3D-LSTM (LSTM 3D con memoria convolucional, reimplementacion de OpenSTL) |
| Parametros totales | 54.886.400 (54,89 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 fotogramas x 3 canales x 128 x 160 |
| Tipos de cuantizacion | no disponible (solo pesos en fp32 safetensors/pth) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad linguistica) |
| Licencia | Apache-2.0 (codigo); datos de entrenamiento KITTI con terminos CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors y .pth (PyTorch) |
| Entrada / salida | 10 x 3 x 128 x 160 -> 1 x 3 x 128 x 160 |
| FLOPs | 1004 G |
| FPS (referencia) | 10 |
| Epocas de entrenamiento | 100, schedule OneCycle |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

E3D-LSTM es una variante de LSTM que incorpora operaciones convolucionales 3D en las compuertas y en el estado, lo que le permite modelar dependencias espaciales y temporales de forma conjunta en lugar de tratar cada fotograma como un vector plano. Esta implementacion es la que ofrece OpenSTL, que a su vez reimplementa el metodo original de otro grupo de investigacion; por tanto, conviene citar tambien el paper original de E3D-LSTM ademas del paper de OpenSTL. El modelo opera sobre tensores de 10 fotogramas de entrada a 128x160 y produce un unico fotograma futuro.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013), y la evaluacion se hace sobre Caltech Pedestrian (Dollar et al., CVPR 2009). No se documenta en la informacion disponible el numero exacto de tokens o fotogramas vistos, la composicion detallada del dataset ni si hubo etapas de refinamiento posteriores. Tampoco se reportan innovaciones adicionales como decodificacion especulativa o atencion lineal; el interes tecnico esta en la propia celda E3D-LSTM y en su integracion en el benchmark OpenSTL.

## Capacidades

- Prediccion de video a corto plazo: genera el siguiente fotograma a partir de 10 fotogramas observados.
- Forecasting espacio-temporal en dominios de conduccion y peatones (KITTI, Caltech Pedestrian).
- Modelado de movimiento y apariencia a resolucion 128x160 con 3 canales RGB.
- Evaluacion reproducible dentro del framework OpenSTL v0.3.0 (carga estricta verificada en CPU).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de texto.
- No dispone de modo thinking, vision general, audio ni otras modalidades fuera del video.
- No es un modelo de proposito general: su uso esta limitado a la tarea de prediccion de fotogramas para la que fue entrenado.

## Casos de uso

- Prediccion de trayectorias de peatones en entornos urbanos: el modelo anticipa el siguiente fotograma de una secuencia de Caltech Pedestrian, lo que permite estudiar el movimiento a corto plazo de viandantes en sistemas de asistencia a la conduccion.
- Benchmarking de metodos espacio-temporales: sirve como referencia E3D-LSTM dentro de OpenSTL para comparar MSE, MAE, SSIM, PSNR y LPIPS frente a ConvLSTM, PredRNN o SimVP en el mismo split KITTI-Caltech.
- Investigacion en conduccion autonoma: util para prototipar modulos de prediccion visual de corto horizonte en pipelines academicos, siempre que se respeten los terminos no comerciales de KITTI.
- Docencia y reproduccion de resultados: el paquete incluye config.json, log de entrenamiento y loader openstl_hub.py, lo que facilita reproducir el forward pass y verificar la carga estricta de pesos.
- Generacion de visualizaciones cualitativas: el GIF incluido y la API de prediccion permiten producir comparativas ground truth vs prediccion para publicaciones o demos.
- Baseline en estudios de compresion o eficiencia: con 54,89 M de parametros y 1004 GFLOPs, es un punto de partida razonable para medir latencia y throughput en hardware modesto (10 FPS de referencia).
- Pruebas de integracion en frameworks de video: util para validar la compatibilidad de OpenSTL v0.3.0 con timm<=0.6.11 y con safetensors en entornos de investigacion.

## Benchmarks y rendimiento

Resultados publicados en la model card, procedentes de la documentacion de OpenSTL y no reevaluados por el autor del espejo:

| Setting | Params | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epoch | 54,9 M | 1004 G | 10 | 200,6 | 1946,2 | 0,9047 | 25,45 | 0,12602 |

No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros metodos de OpenSTL en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,22 GB en fp32 (54,89 M de parametros x 4 bytes); con activaciones y buffers de 10 fotogramas a 128x160, el consumo realista se situa en torno a 1-2 GB, aunque no se ha medido de forma oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre el caso con holgura.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante), y tambien en CPU para inferencia puntual.
- Opciones de despliegue: PyTorch nativo con el loader openstl_hub.py; OpenSTL v0.3.0 con timm<=0.6.11; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: la referencia oficial indica 10 FPS, es decir, unos 100 ms por fotograma predicho en el hardware usado por los autores (no especificado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL E3D-LSTM (este) | 54,89 M | 10 x 3 x 128 x 160 | Prediccion 10->1 en KITTI-Caltech | Apache-2.0 (datos NC) | Hugging Face (espejo no oficial) |
| ConvLSTM (OpenSTL) | no disponible en la informacion | mismo benchmark | Prediccion 10->1 | Apache-2.0 | Repo OpenSTL |
| PredRNN (OpenSTL) | no disponible en la informacion | mismo benchmark | Prediccion 10->1 | Apache-2.0 | Repo OpenSTL |
| SimVP (OpenSTL) | no disponible en la informacion | mismo benchmark | Prediccion 10->1 | Apache-2.0 | Repo OpenSTL |

No se dispone en la informacion proporcionada de cifras de parametros ni de metricas de los metodos alternativos para una comparacion cuantitativa rigurosa; se recomienda consultar la documentacion de OpenSTL para obtenerlas.

## Limitaciones y advertencias

- Es un espejo no oficial: no esta afiliado ni respaldado por los autores de OpenSTL, y el autor puede solicitar cambios o retirada.
- Las metricas no han sido reevaluadas; proceden de la documentacion de OpenSTL y deben tomarse como referencia, no como validacion independiente.
- Los datos de entrenamiento (KITTI raw) tienen licencia CC BY-NC-SA 3.0, lo que restringe el uso comercial de los pesos aunque el codigo sea Apache-2.0.
- El modelo solo predice un fotograma futuro (10->1); no soporta horizontes mas largos sin cambios en la configuracion.
- Resolucion fija de 128x160 y entrada RGB de 3 canales; no admite otras modalidades ni tamanos sin reentrenamiento.
- Sin capacidades de texto, tool calling ni agentes; no debe presentarse como modelo de lenguaje.
- Riesgo de degradacion en escenarios fuera de la distribucion de KITTI y Caltech Pedestrian (otras camaras, iluminacion, climatologia).
- No se documentan sesgos especificos, pero al entrenarse en un dataset de conduccion urbana puede heredar sesgos de composicion geografica y demografica.
- Riesgo de alucinacion visual: como todo modelo generativo de video, puede producir fotogramas plausibles pero incorrectos en zonas de oclusion o movimiento rapido.
- Dependencia de versiones concretas: OpenSTL v0.3.0 y timm<=0.6.11; otras versiones pueden romper la carga estricta.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_e3dlstm_one_ep100
- Repositorio benchmark en Hugging Face: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos KITTI: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Release de visualizaciones: https://github.com/chengtan9907/OpenSTL/releases/tag/vis-video
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- KITTI raw (Geiger et al., IJRR 2013): no disponible enlace directo en la informacion proporcionada
- Caltech Pedestrian (Dollar et al., CVPR 2009): no disponible enlace directo en la informacion proporcionada
