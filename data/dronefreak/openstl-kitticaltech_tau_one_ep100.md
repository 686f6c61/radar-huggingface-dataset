# dronefreak/OpenSTL-kitticaltech_tau_one_ep100

## Resumen

OpenSTL TAU · KITTI → Caltech Pedestrian es un checkpoint de investigacion para prediccion espacio-temporal de video, concretamente para el metodo TAU (Temporal Attention Unit) dentro del framework OpenSTL. Lo desarrolla el grupo CAIRI AI Lab de la Westlake University y este repositorio es un espejo no oficial (mirror) del peso original `kitticaltech_tau_one_ep100.pth` publicado en la release `kitti-weights` del proyecto OpenSTL. El modelo resuelve una tarea concreta: dado un clip de 10 fotogramas de entrada de resolucion 128x160, predecir el siguiente fotograma (configuracion 10 → 1).

El checkpoint contiene 14,96 millones de parametros reales (el safetensors lo confirma), aunque la documentacion upstream de OpenSTL declara 44,7M para esta fila, una discrepancia que el propio autor del mirror senala explicitamente. Se entreno durante 100 epocas con schedule OneCycle sobre datos de KITTI raw y se evalua sobre Caltech Pedestrian, lo que lo convierte en una pieza util para reproducir resultados del benchmark OpenSTL en el escenario de conduccion y peatones.

Es relevante ahora porque OpenSTL se ha consolidado como benchmark de referencia (NeurIPS 2023 Datasets and Benchmarks Track) para aprendizaje predictivo espacio-temporal, y disponer de los pesos en safetensors con un loader verificado y carga estricta facilita su uso en pipelines modernos de PyTorch sin depender de los `.pth` originales. No es un modelo de lenguaje ni un modelo generativo de proposito general: es un modelo de vision para forecasting de video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TAU (Temporal Attention Unit), red convolucional espacio-temporal con atencion temporal, dentro del framework OpenSTL |
| Parametros totales | 14.964.163 (segun safetensors); la documentacion upstream declara 44,7M para esta fila |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de entrada fija de 10 fotogramas (10 x 3 x 128 x 160) |
| Tipos de cuantizacion | no disponible (pesos en precision original; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo OpenSTL); los datos de entrenamiento tienen terminos propios |
| Formato de pesos | safetensors (copia bit-identica) y `.pth` original de PyTorch |

## Arquitectura y entrenamiento

El modelo implementa el metodo TAU (Temporal Attention Unit), propuesto por el mismo grupo (Tan et al., CVPR 2023), sobre la base del framework OpenSTL. Se trata de una arquitectura convolucional espacio-temporal que procesa una secuencia de fotogramas y aplica mecanismos de atencion sobre la dimension temporal para modelar la evolucion de la escena; la salida es el siguiente fotograma predicho. La entrada tiene forma 10 x 3 x 128 x 160 y la salida 1 x 3 x 128 x 160.

El entrenamiento se realizo durante 100 epocas con schedule OneCycle sobre KITTI raw (Geiger et al., IJRR 2013) como conjunto de entrenamiento y se evalua sobre Caltech Pedestrian (Dollar et al., CVPR 2009). No se documentan en la informacion disponible detalles sobre numero de tokens, composicion exacta del dataset ni uso de RLHF/DPO (no aplica en un modelo de vision). La innovacion tecnica destacable es la propia unidad de atencion temporal de TAU, orientada a capturar dependencias de largo alcance entre fotogramas con un coste computacional contenido (80,0 GFLOPs y 55 FPS segun la documentacion upstream).

## Capacidades

- Prediccion de video: genera el siguiente fotograma a partir de una secuencia de 10 fotogramas de entrada.
- Forecasting espacio-temporal: modela la dinamica de la escena para anticipar movimiento de objetos y peatones.
- Vision por computador en escenarios de conduccion: entrenado con datos de KITTI, orientado a escenas de trafico.
- Evaluacion sobre peatones: validado en Caltech Pedestrian, util para tareas de deteccion y anticipacion de peatones.
- Inferencia en CPU y GPU: el loader verificado realiza forward pass en CPU con carga estricta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo linguistico).
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Prediccion de trayectorias de peatones: dado un clip de 10 fotogramas de una escena de calle, el modelo anticipa el siguiente fotograma y permite estimar el movimiento de peatones, util en sistemas de asistencia a la conduccion y en investigacion de seguridad vial.
- Reproduccion de benchmarks academicos: sirve para replicar la fila KITTI → Caltech Pedestrian del benchmark OpenSTL con carga estricta y pesos en safetensors, facilitando la comparacion con otros metodos del framework.
- Baseline para investigacion en forecasting de video: al ser un checkpoint de 14,96M parametros con 80 GFLOPs, es un punto de partida ligero para experimentos de prediccion espacio-temporal y para ablaciones sobre TAU.
- Prototipado de sistemas de anticipacion en vehiculos: el modelo puede integrarse en pipelines de percepcion para predecir el fotograma siguiente y alimentar modulos de planificacion o alerta en entornos simulados.
- Generacion de datos sinteticos de video: los fotogramas predichos pueden usarse para aumentar datasets de conduccion en tareas de deteccion o segmentacion, siempre respetando los terminos de KITTI.
- Docencia y divulgacion: por su tamano reducido (repo de 0,1 GB) y su licencia Apache-2.0, es adecuado para demostraciones de aprendizaje predictivo espacio-temporal en cursos de vision por computador.
- Validacion de infraestructura de despliegue: util para probar loaders, conversion a safetensors y forward passes en CPU/GPU antes de escalar a modelos mayores del mismo benchmark.

## Benchmarks y rendimiento

Resultados publicados en la documentacion upstream de OpenSTL (no re-medidos por el autor del mirror):

| Setting | Parametros | FLOPs | FPS | MSE | MAE | SSIM | PSNR | LPIPS |
|---|---|---|---|---|---|---|---|---|
| 100 epocas | 44,7M (docs) / 14,96M (checkpoint) | 80,0G | 55 | 131,1 | 1507,8 | 0,9456 | 27,83 | 0,05494 |

Nota: existe una discrepancia documentada entre los 44,7M que declara la documentacion y los 14,96M reales del checkpoint. Las metricas no han sido re-evaluadas en este mirror.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 14,96M parametros en FP32 el peso ocupa aproximadamente 60 MB, y la activacion para un lote de 1 con entrada 10 x 3 x 128 x 160 es del orden de decenas de MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. El modelo no aprovecha especialmente GPUs de gran escala.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: PyTorch nativo con el loader `openstl_hub.py` proporcionado, o el codigo de OpenSTL v0.3.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: 55 FPS segun la documentacion upstream; en CPU la inferencia es viable pero mas lenta, sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSTL TAU (este) | 14,96M (checkpoint) | 10 fotogramas 128x160 | Prediccion de video KITTI → Caltech | Apache-2.0 | Hugging Face (mirror) |
| Otros metodos OpenSTL (SimVP, PredRNN, ConvLSTM, etc.) | variable por metodo | variable | Mismo benchmark | Apache-2.0 | Repo OpenSTL y releases |
| TAU original (Tan et al., CVPR 2023) | 44,7M segun docs | variable | Forecasting espacio-temporal | Apache-2.0 | Codigo en OpenSTL |

No se dispone en la informacion proporcionada de comparativas numericas con modelos externos al framework OpenSTL; los metodos alternativos del propio benchmark son la referencia natural.

## Limitaciones y advertencias

- Discrepancia de parametros: la documentacion declara 44,7M y el checkpoint contiene 14,96M; conviene verificar antes de citar cifras.
- Sesgos de dominio: entrenado con KITTI raw (escenas de conduccion alemanas) y evaluado en Caltech Pedestrian; el rendimiento puede degradarse en otros dominios, condiciones meteorologicas o camaras distintas.
- Riesgo de alucinacion visual: como modelo predictivo, puede generar fotogramas plausibles pero incorrectos en escenas complejas o con oclusiones.
- Restricciones de datos: KITTI raw tiene licencia CC BY-NC-SA 3.0 (no comercial), por lo que el uso comercial de estos pesos debe revisarse aunque el codigo sea Apache-2.0.
- Entrada fija: solo acepta la configuracion 10 → 1 con resolucion 128x160; no es adaptable a otras ventanas sin reentrenamiento.
- Sin soporte linguistico ni de agentes: no debe emplearse en tareas de texto, tool calling o razonamiento multi-paso.
- Mirror no oficial: no esta afiliado ni respaldado por los autores de OpenSTL; las metricas no han sido re-evaluadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/OpenSTL-kitticaltech_tau_one_ep100
- Repo del benchmark en HF: https://huggingface.co/dronefreak/OpenSTL-KittiCaltech
- Paper OpenSTL (NeurIPS 2023 D&B): https://arxiv.org/abs/2306.11249
- Codigo OpenSTL: https://github.com/chengtan9907/OpenSTL
- Release de pesos kitti-weights: https://github.com/chengtan9907/OpenSTL/releases/tag/kitti-weights
- Licencia OpenSTL v0.3.0: https://github.com/chengtan9907/OpenSTL/blob/OpenSTLv0.3.0/LICENSE
