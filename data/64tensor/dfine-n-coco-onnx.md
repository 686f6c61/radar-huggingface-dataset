# 64Tensor/dfine-n-coco-onnx

## Resumen

D-FINE-N (COCO) es un detector de objetos de tipo DETR en su variante nano, desarrollado originalmente por los autores de D-FINE (Yansong Peng y colaboradores, Universidad de Ciencia y Tecnologia de China) y exportado a ONNX por 64Tensor para su ejecucion en el navegador. El modelo parte de los pesos de `ustc-community/dfine-nano-coco` y resuelve la deteccion de objetos en tiempo real sobre las 80 clases de COCO, con una salida directa de 300 consultas sin necesidad de supresion no maxima (NMS).

La relevancia de esta ficha concreta no esta en el modelo base, sino en el proceso de exportacion: el autor documenta que una exportacion estandar falla en WebGPU y que la alternativa publica (`onnx-community/dfine_n_coco-ONNX`) arrojaba puntuaciones por debajo de 0,5 en sus pruebas. Esta version incorpora dos cambios en el grafo (eliminacion de `ceil_mode` en un MaxPool de stride 1 y conversion de una entrada 1-D en columna para tres MatMul del decodificador) que no alteran las salidas y permiten ejecucion correcta en ONNX Runtime Web sobre WebGPU y WASM.

El modelo esta pensado como detector por defecto de la libreria `@64tensor/retouch-ml` y se distribuye bajo licencia Apache-2.0, lo que facilita su integracion en aplicaciones web de edicion de imagen y vision por computador en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (DETR con refinamiento de distribucion fina), variante nano |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija 640x640) |
| Tipos de cuantizacion | no disponible (pesos exportados en float32) |
| Idiomas soportados | no aplica (deteccion de objetos, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

D-FINE es una familia de detectores basada en la arquitectura DETR que redefine la tarea de regresion como un refinamiento de distribucion fino (fine-grained distribution refinement). El modelo nano es la variante mas pequena de la familia y se entreno sobre el conjunto COCO para las 80 clases estandar. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no procede en un detector).

La innovacion tecnica relevante en esta ficha es la exportacion a ONNX: el autor elimina `ceil_mode` de un MaxPool con stride 1 (donde no tiene efecto sobre la salida) y reordena la segunda entrada 1-D de tres MatMul en `decoder/integral` como columna, con el objetivo de que el grafo sea compatible con WebGPU en ONNX Runtime Web. El script `export.py` reconstruye `model.onnx` byte a byte y lo verifica contra la implementacion en PyTorch.

## Capacidades

- Deteccion de objetos en imagenes RGB de 640x640, con 80 clases de COCO.
- Salida directa de 300 consultas con logits por clase y cajas normalizadas (centro x, centro y, ancho, alto en rango 0-1).
- No requiere NMS: basta con quedarse con la mejor clase de cada consulta por encima del umbral.
- Ejecucion en navegador mediante ONNX Runtime Web, tanto en WebGPU como en WASM.
- Exportacion reproducible y verificable contra PyTorch.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Edicion de imagen en el navegador: integrado como detector por defecto de `@64tensor/retouch-ml`, permite seleccionar objetos sobre los que aplicar retoques sin enviar la imagen a un servidor, gracias a la ejecucion local en WebGPU.
- Vision por computador en el cliente: aplicaciones web que necesitan detectar personas, vehiculos o animales en tiempo real sin backend, aprovechando los ~22 ms por inferencia en WebGPU en un M1 Max.
- Prototipado rapido de pipelines de deteccion: al estar en ONNX y ser reproducible, sirve para validar integraciones antes de pasar a un modelo mayor de la familia D-FINE.
- Demos y herramientas educativas: ejemplos interactivos de deteccion de objetos que se ejecutan en el navegador sin instalacion ni GPU dedicada, usando la ruta WASM (~230 ms por imagen).
- Filtrado previo en aplicaciones de captura de camara: deteccion de regiones de interes en el cliente para recortar o etiquetar antes de un procesamiento posterior.
- Automatizacion de etiquetado en flujos de anotacion: preanotacion de imagenes COCO-like en herramientas web, con umbral configurable sobre las 300 consultas de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 500 imagenes de COCO val2017:

| Metrica | D-FINE-N (esta exportacion) | YOLOX-nano |
|---|---|---|
| AP | 45,9 | 27,4 |
| AP50 | 63,4 | 43,1 |

Rendimiento de inferencia en Chrome sobre un Apple M1 Max, imagen 640x640:

| Backend | Tiempo por inferencia |
|---|---|
| WebGPU | ~22 ms |
| WASM (single-thread) | ~230 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un modelo nano con entrada fija 640x640 y pesos float32, la huella es reducida y apta para GPUs integradas y moviles.
- GPU recomendadas: cualquier GPU con soporte WebGPU (Apple M1/M2/M3, GPUs Intel/AMD/NVIDIA recientes en Chrome); en servidor, GPUs consumer como RTX 3060 o superiores son mas que suficientes.
- Cabe en GPU consumer: si, y tambien en hardware integrado y en el navegador.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WASM), ONNX Runtime en servidor, y cualquier runtime compatible con ONNX.
- Latencia y throughput: ~22 ms por imagen en WebGPU (M1 Max) y ~230 ms en WASM monohilo; el throughput depende del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | AP (COCO val2017) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| D-FINE-N (esta exportacion) | no disponible (nano) | 640x640 | 45,9 | Apache-2.0 | ONNX en HF |
| YOLOX-nano | no disponible | 640x640 | 27,4 | Apache-2.0 | PyTorch/ONNX |
| onnx-community/dfine_n_coco-ONNX | no disponible (nano) | 640x640 | no disponible (el autor reporta fallos en sus pruebas) | no disponible | ONNX en HF |
| D-FINE variantes mayores (S/M/L/X) | no disponible | 640x640 | no disponible en esta ficha | Apache-2.0 | HF (ustc-community) |

## Limitaciones y advertencias

- Modelo exclusivamente de vision: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- Limitado a las 80 clases de COCO; no detecta categorias fuera de ese conjunto.
- Entrada fija de 640x640 sin letterbox: las imagenes con relaciones de aspecto muy distintas pueden sufrir distorsion geometrica si no se preprocesan con cuidado.
- Riesgo de falsos positivos y negativos inherente a un detector nano; el umbral sobre la mejor clase de cada consulta debe calibrarse por aplicacion.
- No se han documentado sesgos especificos, pero al entrenarse en COCO hereda los sesgos de representacion de ese dataset.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright de los autores de D-FINE y de 64Tensor.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.
- La fecha de creacion indicada (2026-12-05) es posterior a la consulta; conviene verificar la integridad del artefacto antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/64Tensor/dfine-n-coco-onnx
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Repositorio D-FINE: https://github.com/Peterande/D-FINE
- Libreria del autor: https://github.com/64Tensor/retouch
- Paper D-FINE: https://arxiv.org/abs/2410.13842
- Exportacion alternativa: https://huggingface.co/onnx-community/dfine_n_coco-ONNX
