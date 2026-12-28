# jeongwhanchoi/NodePFN

## Resumen

NodePFN es un checkpoint preentrenado de un modelo de redes neuronales para grafos basado en el paradigma de prior-data fitted networks (PFN), desarrollado por Jeongwhan Choi, Jongwoo Kim, Woosung Kang y Noseong Park (KAIST) y presentado en el paper de ICLR 2026 "Learning Posterior Predictive Distributions for Node Classification from Synthetic Graph Priors". El modelo resuelve el problema de la clasificacion de nodos en grafos: se preentrena una sola vez sobre grafos sinteticos y, en una unica pasada hacia delante (forward pass), clasifica los nodos de un grafo nuevo a partir de sus nodos etiquetados, sin necesidad de entrenamiento adicional sobre ese grafo.

La arquitectura consta de 12 capas, anchura 512 y 4 cabezas de atencion, con aproximadamente 29 millones de parametros. Admite hasta 100 caracteristicas por nodo y hasta 20 clases. Su relevancia radica en que elimina el coste de entrenamiento por grafo (in-context learning sobre grafos), lo que lo hace atractivo para escenarios con muchos grafos pequenos o cambiantes donde reentrenar un GNN clasico por tarea no es viable.

El checkpoint ocupa 116 MB y se distribuye bajo licencia MIT, con el codigo y el paquete `nodepfn` disponibles publicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de grafos tipo prior-data fitted network (PFN), 12 capas, anchura 512, 4 cabezas de atencion |
| Parametros totales | Aproximadamente 29 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el limite practico lo marca el numero de nodos del grafo, con coste de atencion cuadratico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de graph ML, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`checkpoint_epoch_30.ckpt`, 116 MB), requiere carga con `weights_only=False` |

## Arquitectura y entrenamiento

NodePFN sigue el enfoque de prior-data fitted networks aplicado a grafos. La red es un transformer de 12 capas con anchura 512 y 4 cabezas de atencion que procesa conjuntamente las caracteristicas de los nodos, la estructura del grafo (`edge_index`) y las etiquetas de los nodos de entrenamiento, produciendo predicciones para los nodos no etiquetados en una sola pasada. La implementacion se construye sobre el framework TabPFN v1 de PriorLabs.

El entrenamiento se realiza exclusivamente sobre grafos sinteticos generados a partir de un prior, de modo que el modelo aprende a aproximar la distribucion predictiva posterior para clasificacion de nodos. No se reporta en la informacion disponible el numero de tokens, el volumen de grafos sinteticos ni si se emplearon tecnicas de RLHF o DPO (no aplicables en este dominio). El checkpoint publicado corresponde a la epoca 30 de entrenamiento (`checkpoint_epoch_30.ckpt`), con SHA-256 `6c2da16cedd2646e81b3e6e36ff71f269fcb5d63d04537a25c603bf407d7a961`, verificado automaticamente por el paquete `nodepfn` tras la descarga.

## Capacidades

- Clasificacion de nodos en grafos mediante inferencia en una sola pasada, sin entrenamiento sobre el grafo objetivo (in-context learning).
- Aprendizaje en contexto a partir de un subconjunto de nodos etiquetados (`train_idx`); las etiquetas fuera de ese conjunto se ignoran.
- Soporte de hasta 20 clases y hasta 100 caracteristicas por nodo.
- Entrada de grafo mediante `edge_index` con forma `(2, num_edges)`.
- Ejecucion en CPU o GPU (`device="cpu"` o `"cuda"`).
- Carga de checkpoints locales mediante `base_path`.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso, al no ser un modelo de lenguaje.

## Casos de uso

- Clasificacion rapida de nodos en grafos pequenos y medianos: el modelo predice etiquetas en una sola pasada a partir de unos pocos nodos etiquetados, lo que resulta adecuado cuando no hay tiempo ni datos para entrenar un GNN desde cero.
- Deteccion de fraude en redes de transacciones: con hasta 100 caracteristicas por nodo y 20 clases, se puede clasificar cada nodo (cuenta o transaccion) usando un subconjunto etiquetado, sin reentrenar por cada nueva red.
- Clasificacion de entidades en grafos de citas o colaboracion: el modelo asigna categorias a nodos no etiquetados aprovechando la estructura de aristas y las caracteristicas disponibles.
- Prototipado e investigacion en graph ML: sirve como linea base preentrenada para comparar metodos de clasificacion de nodos sin invertir en entrenamiento por dataset.
- Sistemas de recomendacion basados en grafos bipartitos pequenos: clasificacion de nodos de usuario o item con caracteristicas reducidas mediante SVD truncado si superan las 100 dimensiones.
- Analisis de redes biologicas o de interaccion proteina-proteina de tamano moderado: clasificacion de nodos con etiquetas escasas en un unico forward pass.
- Evaluacion de pipelines de datos en produccion: al no requerir entrenamiento, se puede integrar en flujos donde el grafo cambia con frecuencia y solo se dispone de etiquetas parciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 116 MB (aproximadamente 29M parametros en precision completa); en FP32 el modelo ocupa del orden de 116 MB y en FP16/BF16 alrededor de 58 MB, a lo que se suma la memoria de las activaciones, que crece de forma cuadratica con el numero de nodos por el coste de atencion.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente para grafos pequenos; para grafos mayores se recomienda A100, H100 o RTX 4090 por su mayor memoria y ancho de banda.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4070 o RTX 4090, siempre que el grafo no sea demasiado grande.
- Opciones de despliegue: paquete Python `nodepfn` (`pip install nodepfn`) con `NodePFNClassifier`; soporta CPU y CUDA. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. El autor advierte de que los resultados pueden variar ligeramente segun GPU, version de CUDA y versiones de librerias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / limite | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NodePFN | ~29M | Hasta 100 features y 20 clases; coste de atencion cuadratico en nodos | PFN para grafos, in-context learning | MIT | Hugging Face + GitHub |
| TabPFN v1 (base) | No disponible | Tablas, no grafos | PFN para datos tabulares | No disponible en la informacion | GitHub PriorLabs |
| GNN clasicos (GCN, GAT) | Depende del modelo | Sin limite fijo de features/clases | Entrenamiento supervisado por grafo | Variable | Multiples implementaciones |

La comparativa se limita a estas referencias porque no se dispone de datos de rendimiento publicados de NodePFN frente a alternativas.

## Limitaciones y advertencias

- Maximo de 20 clases: si el problema tiene mas, es necesario reducir o reformular la tarea.
- Maximo de 100 caracteristicas por nodo: las entradas con mas dimensiones deben reducirse previamente, por ejemplo con SVD truncado.
- El coste de atencion crece de forma cuadratica con el numero de nodos, por lo que los grafos grandes no estan soportados actualmente.
- Los resultados pueden variar ligeramente segun GPU, version de CUDA y versiones de librerias.
- El checkpoint es un fichero de PyTorch que almacena su configuracion como pickle y debe cargarse con `weights_only=False`, lo que implica un riesgo de seguridad si se carga un fichero no verificado; el paquete `nodepfn` comprueba el SHA-256 tras la descarga.
- No se reportan sesgos conocidos ni tasas de alucinacion en la informacion disponible, aunque al ser un modelo de clasificacion no genera texto y el riesgo de alucinacion no aplica en el sentido habitual.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion y sin garantia.
- Al entrenarse solo con grafos sinteticos, el rendimiento en grafos reales con distribuciones muy distintas al prior puede degradarse; no se aportan datos cuantitativos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/jeongwhanchoi/NodePFN
- Codigo en GitHub: https://github.com/jeongwhanchoi/NodePFN
- Paper (OpenReview, ICLR 2026): https://openreview.net/forum?id=FmxRzlu0rT
- Framework base TabPFN v1: https://github.com/PriorLabs/TabPFN/tree/tabpfn_v1/
