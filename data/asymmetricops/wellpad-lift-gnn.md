# asymmetricOps/wellpad-lift-gnn

## Resumen

`wellpad-lift-gnn` es un modelo de red neuronal de grafos (GNN) desarrollado por asymmetricOps para el mantenimiento predictivo y la deteccion de anomalias en sistemas de elevacion artificial (ESP, bombeo mecanico/SRP y gas lift) en pozos petroliferos de las cuencas Permian y Eagle Ford. Se trata de un modelo de dominio muy especifico, orientado a la inferencia en el borde (edge computing) sobre gateways industriales, no a la generacion de texto.

Tecnicamente es un Dense GraphSAGE construido con PyTorch Geometric (`DenseSAGEConv` sobre grafos con padding de hasta 80 nodos), disenado para exportacion limpia a ONNX (opset 15), TorchScript y ExecuTorch sin operaciones CUDA personalizadas. Su huella de artefacto es inferior a 10 MB en FP32 o cuantizacion dinamica QUInt8, con latencias objetivo por debajo de 10 ms.

Su relevancia radica en el nicho: un modelo compacto, exportable y de bajo consumo pensado para monitorizar activos fisicos en tiempo real desde hardware ARM64 o x86 de bajo perfil, con tres cabeceras de prediccion (clasificacion de fallo por nodo, nivel de riesgo del pad y score continuo de anomalia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dense GraphSAGE (`DenseSAGEConv`, PyTorch Geometric >= 2.5) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; grafos con padding de N_max = 80 nodos, 24 features por nodo |
| Tipos de cuantizacion | FP32 y QUInt8 (PTQ dinamica) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 15), TorchScript, ExecuTorch `.pte` |

## Arquitectura y entrenamiento

El modelo es una GNN de tipo GraphSAGE en variante densa (`DenseSAGEConv`), que opera sobre grafos acolchados (padded) de hasta 80 nodos con 24 features por nodo. La eleccion de la variante densa y del padding fijo busca compatibilidad limpia con `torch.onnx.export` (opset 15) y con ExecuTorch, evitando operaciones CUDA personalizadas que complicarian el despliegue en hardware de borde. La entrada de inferencia son tres tensores: `x` (features de nodo), `adj` (matriz de adyacencia) y `mask` (mascara de nodos validos).

El entrenamiento se realizo sobre el dataset sintetico `wellpad_scada_graph`: 24.000 instantaneas de grafo de wellpads, correspondientes a 120 pads de Permian/Eagle Ford, con un split a nivel de pad de 70/15/15. Los datos incorporan fisica de dominio: curva IPR de Vogel, leyes de afinidad y termicas de ESP, fisica de carga y relleno del dinamocardograma de SRP, casing heading de gas lift y un 2% de perdidas de registros Modbus. No se documenta el uso de RLHF/DPO (no aplica a este tipo de modelo) ni el numero de parametros.

## Capacidades

- Clasificacion de fallo a nivel de nodo en 6 clases: `normal`, `gas_lock_interference`, `mechanical_wear_part`, `flow_restriction_hydrate_sand`, `electrical_thermal_fault` y `sensor_drift`.
- Clasificacion del nivel de riesgo del pad en 4 clases: `Normal`, `Watch`, `Degraded` y `Critical`.
- Regresion de un score continuo de anomalia del pad en el rango [0, 1].
- Procesamiento de grafos de hasta 80 nodos con 24 features por nodo.
- Inferencia en tiempo real en hardware de borde (ARM64 y x86_64).
- Exportacion a ONNX, TorchScript y ExecuTorch para despliegue sin dependencias CUDA.
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales: es un modelo discriminativo de dominio especifico.

## Casos de uso

- Mantenimiento predictivo de bombas ESP: el modelo clasifica nodos con `gas_lock_interference` o `electrical_thermal_fault` a partir de las features SCADA, permitiendo programar intervenciones antes de una parada no planificada.
- Deteccion de desgaste mecanico en bombeo mecanico (SRP): a partir de la fisica del dinamocardograma incorporada en las features, identifica `mechanical_wear_part` y prioriza inspecciones.
- Monitorizacion de gas lift: detecta `flow_restriction_hydrate_sand` asociado a problemas de casing heading y restricciones de flujo.
- Priorizacion de pads por riesgo: la cabecera de 4 clases permite ordenar los pads de un campo por criticidad y asignar recursos de mantenimiento de forma dirigida.
- Deteccion de deriva de sensores: la clase `sensor_drift` permite separar fallos reales de equipos de lecturas erroneas de instrumentacion, reduciendo falsas alarmas.
- Despliegue en gateways de borde en campo: con huella inferior a 10 MB y latencia por debajo de 10 ms, el modelo puede ejecutarse en Jetson Orin Nano, NXP i.MX8M Plus o IPC x86 con carril DIN para inferencia local sin conectividad a la nube.
- Integracion en pipelines SCADA/Modbus: la tolerancia entrenada al 2% de perdida de registros Modbus lo hace adecuado para entornos industriales con telemetria imperfecta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Huella de artefacto inferior a 10 MB en ONNX FP32 o QUInt8 (PTQ dinamica), por lo que la VRAM necesaria para inferencia es minima (del orden de decenas de MB incluyendo runtime).
- Hardware objetivo declarado: ARM64 (NVIDIA Jetson Orin Nano, NXP i.MX8M Plus) y x86_64 en IPC con carril DIN.
- Cabe holgadamente en GPU de consumo; no requiere GPU dedicada y puede ejecutarse en CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), TorchScript y ExecuTorch (`.pte`).
- Latencia objetivo: inferior a 10 ms, con objetivo p99 inferior a 50 ms.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (GNN de mantenimiento predictivo para elevacion artificial en pozos).

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sinteticos (`wellpad_scada_graph`); el rendimiento en datos reales de campo no esta validado en la informacion disponible.
- Dominio geografico limitado a Permian y Eagle Ford; la transferencia a otras cuencas o tipos de activo no esta documentada.
- Solo soporta ingles como idioma declarado (no aplica a generacion de texto, pero limita la documentacion y etiquetas).
- Modelo discriminativo de tarea fija: no genera texto, no razona de forma general ni soporta tool calling.
- Capacidad de grafo acotada a N_max = 80 nodos y 24 features por nodo; pads mayores requeririan reconfiguracion.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantias, limitaciones de responsabilidad ni validacion regulatoria para entornos industriales criticos.
- No se han publicado metricas de precision, recall ni calibracion; cualquier uso en produccion requiere validacion propia contra datos reales.

## Enlaces

- Hugging Face: https://huggingface.co/asymmetricOps/wellpad-lift-gnn
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
