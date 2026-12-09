# asymmetricOps/pipeline-leak-gnn

## Resumen

`pipeline-leak-gnn` es una red neuronal sobre grafos (GNN) desarrollada por asymmetricOps para la localización de fugas en redes de recolección de gas y petroleo y el diagnostico de fallos en compresores y valvulas. El modelo opera sobre la topologia de la red de tuberias representada como grafo: cada nodo es una estacion, valvula o compresor, y cada arista dirigida es un tramo de tuberia con atributos fisicos. Resuelve un problema de deteccion de anomalias y localizacion sobre datos SCADA, un caso de uso industrial con requisitos estrictos de latencia y despliegue en hardware limitado.

Tecnicamente es un modelo `GINEConv` disperso construido con PyTorch Geometric (>= 2.5), usando `edge_index` en formato COO y `edge_attr`, sin `SparseTensor` ni operaciones CUDA personalizadas, lo que facilita su exportacion a ONNX y TorchScript. Esta pensado para ejecutarse en gateways RTU y ordenadores industriales de estaciones compresoras sobre ARM64 y x86_64, con una latencia objetivo inferior a 25 ms y un p99 por debajo de 50 ms.

El modelo se entreno sobre 18.000 instantaneas sinteticas de redes de recoleccion (60 topologias de entre 25 y 115 nodos) generadas con fisica de flujo Darcy-Weisbach/Weymouth, velocidades de onda de presion negativa y balances de masa. Es relevante por su enfoque en edge AI industrial y por combinar tres cabeceras de prediccion (probabilidad de fuga por arista, posicion fraccional de la fuga y clasificacion de fallo por nodo en seis clases) en un unico modelo exportable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Graph Neural Network (GINEConv disperso, PyTorch Geometric) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos; topologias de 25 a 115 nodos en entrenamiento) |
| Tipos de cuantizacion | ONNX FP32, ONNX QUInt8 (PTQ dinamica), TorchScript |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset >= 16), TorchScript; pesos PyTorch via pytorch_geometric |
| Hardware objetivo | ARM64 / x86_64 (IPC de estacion compresora, gateways RTU) |
| Latencia de inferencia | < 25 ms objetivo; p99 < 50 ms |
| Dimension de features de nodo | 16 (segun ejemplo de inferencia) |
| Dimension de features de arista | 8 (segun ejemplo de inferencia) |

## Arquitectura y entrenamiento

El modelo emplea capas `GINEConv` (Graph Isomorphism Network with Edge features) sobre un grafo dirigido representado con `edge_index` en formato COO y atributos de arista `edge_attr`. La eleccion de operaciones puras de PyTorch y la ausencia de `SparseTensor` o kernels CUDA personalizados busca garantizar la exportabilidad a ONNX (con `dynamic_axes` para `num_nodes` y `num_edges`, de modo que el grafo puede variar en tamano en inferencia) y a TorchScript. El modelo expone tres cabeceras de salida: logits de fuga por arista, prediccion de posicion fraccional `x/L` en el tramo con fuga y logits de clasificacion de fallo por nodo en seis clases.

El entrenamiento se realizo sobre el dataset `pipeline_gathering_graph`, con 18.000 instantaneas sinteticas de redes de recoleccion en 60 topologias (25 a 115 nodos), con particion a nivel de red 70/15/15. La generacion de datos incorpora fisica de flujo Darcy-Weisbach y Weymouth, velocidades de onda de presion negativa (petroleo 1100 m/s, gas humedo 380 m/s, agua 1400 m/s), residuales de balance de masa y relaciones politropicas de compresores. La localizacion fraccional de la fuga se fundamenta en la fisica de tiempos de llegada de la onda de presion negativa. No se documenta en la informacion disponible el uso de RLHF, DPO ni el numero de tokens de entrenamiento (no aplica en el sentido de LLM).

## Capacidades

- Deteccion de fuga por tramo de tuberia: probabilidad `p_leak(e)` en [0, 1] para cada arista dirigida del grafo.
- Localizacion fraccional de la fuga: prediccion de `x/L` en [0, 1] a lo largo del tramo afectado, basada en fisica de onda de presion negativa.
- Clasificacion de fallo por nodo en seis clases: `normal`, `pinhole_leak`, `rupture_npw`, `compressor_valve_leak`, `compressor_surge_fouling`, `block_valve_slam_plugged`.
- Procesamiento de grafos de tamano variable en inferencia gracias a `dynamic_axes` en la exportacion ONNX.
- Despliegue en edge: exportacion a ONNX FP32, ONNX QUInt8 (cuantizacion post-entrenamiento dinamica) y TorchScript.
- Inferencia de baja latencia (< 25 ms objetivo) apta para gateways RTU y ordenadores industriales.
- No soporta tool calling, agentes, vision, audio ni generacion de texto; es un modelo discriminativo sobre grafos.

## Casos de uso

- Deteccion temprana de fugas en redes de recoleccion de gas: el modelo procesa la topologia y los atributos de flujo/presion por tramo y devuelve una probabilidad de fuga por arista, permitiendo priorizar inspecciones en los tramos con mayor `p_leak`.
- Localizacion de fugas en campo: a partir de la prediccion `x/L`, el operador puede acotar la posicion de la fuga dentro de un tramo de tuberia y reducir el tiempo de busqueda con equipos de inspeccion.
- Diagnostico de compresores: la cabecera de clasificacion de nodo distingue entre fuga en valvula de compresor, surge y fouling, y bloqueo de valvula, permitiendo programar mantenimiento segun el tipo de fallo.
- Monitorizacion continua en edge: el modelo se despliega en ONNX Runtime sobre gateways RTU ARM64 en estaciones compresoras, con latencia inferior a 25 ms, sin depender de conectividad a la nube.
- Integracion SCADA: el modelo consume snapshots de red derivados de datos SCADA y emite alertas por tramo y por nodo que pueden integrarse en el sistema de supervision existente.
- Deteccion de roturas por onda de presion negativa: la clase `rupture_npw` y la localizacion fraccional permiten identificar roturas repentinas y su posicion a partir de los tiempos de llegada de la onda.
- Cuantizacion para hardware limitado: la version ONNX QUInt8 permite desplegar en gateways con recursos de CPU y memoria reducidos manteniendo el modelo en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara objetivos de latencia (< 25 ms, p99 < 50 ms) y formatos de exportacion, sin cifras de precision, recall, F1 ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo esta orientado a inferencia en CPU (ONNX Runtime con `CPUExecutionProvider`), no a GPU.
- GPU recomendadas: no aplica; el objetivo son gateways RTU y ordenadores industriales ARM64/x86_64.
- Cabe en hardware consumer y edge: si, por diseno; el modelo se exporta a ONNX FP32 y QUInt8 para ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (FP32 y QUInt8), TorchScript; construido con PyTorch Geometric >= 2.5.
- Latencia y throughput: latencia objetivo < 25 ms y p99 < 50 ms segun la model card; throughput no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de fugas sobre grafos ni resultados que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El modelo se entreno exclusivamente con datos sinteticos generados a partir de fisica de flujo; su rendimiento en redes reales con ruido de sensores, calibracion imperfecta o topologias no representadas no esta documentado.
- La particion de datos es a nivel de red (70/15/15), lo que reduce el riesgo de fuga de informacion entre conjuntos, pero no sustituye una validacion en campo.
- El idioma declarado es `en`; la documentacion y etiquetas estan en ingles.
- Es un modelo discriminativo sobre grafos: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe presentarse como un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Riesgo de falsos positivos y negativos en escenarios fisicos fuera de la distribucion de entrenamiento (presiones, caudales o fluidos distintos de los modelados); requiere validacion y umbrales calibrados antes de usarse como unica senal de alarma.
- No se documentan sesgos, pero la dependencia de la fisica simulada puede introducir sesgos sistematicos frente a comportamiento real de la red.
- La localizacion fraccional depende de la fisica de onda de presion negativa; en regimenes donde esa senal no es fiable (flujo bifasico complejo, tramos muy cortos) la prediccion puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asymmetricOps/pipeline-leak-gnn
- PyTorch Geometric: https://pytorch-geometric.readthedocs.io/
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de ONNX (opset y dynamic_axes): https://onnx.ai/onnx/
