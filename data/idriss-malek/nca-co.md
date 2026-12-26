# Idriss-Malek/NCA-CO

## Resumen

NCA-CO (Neural Cellular Automata for Combinatorial Optimization) es un conjunto de 21 checkpoints en PyTorch desarrollados por Idriss Malek y Abdessalam Ed-dib (NYU Tandon School of Engineering) que resuelven problemas de optimización combinatoria sobre grafos mediante autómatas celulares neuronales. En lugar de entrenar un solucionador distinto por instancia, cada modelo aprende una regla local de actualizacion compartida entre todos los nodos del grafo, que se aplica de forma iterativa hasta converger.

El repositorio cubre cuatro tareas: MaxCut, conjunto dominante minimo, conjunto independiente maximo y clique maximo, con checkpoints especificos para grafos Barabasi-Albert y grafos de cliques unidos aleatoriamente, en variantes small y large. La regla neuronal reutiliza unicamente 165.806 parametros en cada paso, lo que permite ejecutar la inferencia en CPU.

Su relevancia radica en que compite con heuristicas clasicas (descenso voraz, recocido simulado, muestreadores tipo Langevin) y con solucionadores neuronales, obteniendo el mejor o co-mejor resultado en 20 de 21 comparaciones ajustadas en tiempo en siete benchmarks, y con mejor transferencia a familias de grafos no vistas durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autómata celular neuronal (NCA) con atención sobre vecinos y MLP con compuertas |
| Parametros totales | 165.806 (compartidos en cada paso de actualización) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (opera sobre grafos; estado por nodo de 8 canales de salida y 64 ocultos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`seed_123.pt`, `seed_124.pt`, `seed_125.pt`) |
| Libreria | PyTorch |
| Pipeline HF | `graph-ml` |
| Tamano del repo | 0.0 GB (reportado por Hugging Face) |
| Tareas soportadas | MaxCut, minimum dominating set, maximum independent set, maximum clique |

## Arquitectura y entrenamiento

Cada vertice del grafo mantiene un estado mutable de 8 canales de salida y 64 canales ocultos. Cuatro cabezas de atencion agregan informacion de los vecinos usando pesos calculados a partir de caracteristicas de las aristas. Un MLP con compuertas de dos capas ocultas de anchura 256 actualiza las celdas que "disparan". Los mismos 165.806 parametros se reutilizan en cada paso de la dinamica celular, lo que hace que el coste computacional dependa del numero de aristas y de pasos, no de un modelo de gran tamano.

El entrenamiento es no supervisado: se minimiza el objetivo relajado tras 48 pasos de despliegue (rollout), sin etiquetas de solucion optima. Un pool persistente mezcla estados frescos con estados previamente evolucionados. El solucionador rastrea la mejor asignacion entre despliegues paralelos y reduce periodicamente la poblacion a la mitad.

## Capacidades

- Resolucion de MaxCut sobre grafos Barabasi-Albert en tamanos small y large.
- Resolucion de conjunto dominante minimo sobre grafos Barabasi-Albert.
- Resolucion de conjunto independiente maximo sobre grafos de cliques unidos aleatoriamente.
- Resolucion de clique maximo mediante busqueda de un conjunto independiente en el grafo complemento.
- Aprendizaje no supervisado de una regla local de actualizacion, sin etiquetas ni soluciones optimas durante el entrenamiento.
- Transferencia a familias de grafos no vistas durante el entrenamiento, con mejor comportamiento que otros solucionadores neuronales segun la model card.
- Evaluacion en presupuestos (budgets) rapido, medio y lento reutilizando el mismo checkpoint.
- No dispone de generacion de texto, codigo, vision, audio, tool calling ni capacidades conversacionales.

## Casos de uso

- Particionado de grafos en clusteres de computo: el checkpoint de MaxCut puede aplicarse sobre el grafo de comunicacion entre procesos para minimizar el trafico entre particiones, ejecutando la regla local de forma iterativa sobre los nodos del grafo de enlaces.
- Seleccion de nodos de cobertura en redes de sensores: el checkpoint de conjunto dominante minimo permite elegir el subconjunto minimo de nodos que cubre todas las conexiones, reduciendo el numero de dispositivos activos en una red de monitorizacion.
- Seleccion de conjuntos independientes para scheduling de recursos: el checkpoint de MIS sobre grafos RB puede emplearse para escoger tareas compatibles en una misma franja horaria cuando las incompatibilidades se modelan como aristas.
- Extraccion de comunidades densas: el checkpoint de clique maximo sobre el complemento del grafo sirve para identificar subconjuntos maximamente interconectados, por ejemplo grupos de colaboracion intensa en un grafo de coautorias.
- Prototipado e investigacion en aprendizaje para optimizacion: el codigo y los 21 checkpoints permiten reproducir los siete benchmarks y evaluar transferencia entre familias de grafos con un coste de entrenamiento reducido (165.806 parametros).
- Inferencia en entornos sin GPU: al ser modelos de pequeno tamano, la evaluacion puede lanzarse con `--device cpu` sobre grafos individuales o sobre los 500 grafos de test por seed, por ejemplo en notebooks o maquinas de desarrollo sin acelerador.

## Benchmarks y rendimiento

Segun la model card, en siete benchmarks NCA-CO obtiene el mejor o co-mejor resultado en 20 de 21 comparaciones ajustadas por tiempo frente a las lineas base. No se han publicado en la informacion disponible las cifras concretas por benchmark (valores de cut, tamano de conjunto o tiempos), por lo que no se incluye tabla comparativa numerica.

## Requisitos de hardware

- VRAM estimada: no disponible; con 165.806 parametros por modelo, el peso en memoria de cada checkpoint es del orden de menos de 1 MB en float32, aunque el consumo real depende del tamano del grafo y del numero de despliegues paralelos.
- GPU recomendadas: no disponible en la documentacion; el ejemplo oficial funciona en CPU y usa CUDA automaticamente cuando esta disponible.
- Cabe en GPU de consumo: si, con cualquier GPU con soporte PyTorch; el ejemplo oficial ejecuta la evaluacion en CPU.
- Opciones de despliegue: el repositorio de GitHub `Idriss-Malek/NCACO` con Python 3.10+, `uv` y Hugging Face CLI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son modelos de grafos, no LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCA-CO | Autómata celular neuronal para optimizacion en grafos | 165.806 | Grafos BA y RB, tamanos small y large | MIT | Checkpoints en Hugging Face y codigo en GitHub |
| Solucionadores neuronales de optimizacion combinatoria (genericos) | Redes neuronales entrenadas para asignar masa a soluciones | no disponible | no disponible | no disponible | no disponible |
| Heuristicas clasicas (descenso voraz, recocido simulado, Langevin) | No neuronales, reglas disenadas a mano | no aplica | Independientes de familia de grafo | no aplica (algoritmos) | Implementaciones abiertas habituales |

No se dispone en la informacion proporcionada de resultados numericos que permitan comparar NCA-CO frente a modelos concretos.

## Limitaciones y advertencias

- Orientado exclusivamente a problemas de optimizacion sobre grafos; no es un modelo de lenguaje ni soporta generacion de texto, codigo, vision o audio.
- Los checkpoints estan entrenados para familias concretas de grafos (Barabasi-Albert para MaxCut y MDS; RB para MIS y clique maximo) en variantes small y large; el comportamiento fuera de esos regimenes no esta documentado.
- No hay datos publicados de sesgos ni de riesgo de alucinacion en el sentido de LLM; el riesgo relevante es la suboptimalidad de la solucion frente a heuristicas exactas o de mayor presupuesto.
- No se documentan tipos de cuantizacion ni rendimiento medido en hardware concreto.
- El idioma de la model card es el ingles; no se listan idiomas soportados porque el modelo no es linguistico.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del codigo y de los datos de evaluacion asociados en el repositorio de GitHub.
- La model card indica un total de 21 checkpoints pero la tabla que publica muestra siete directorios de tareas y concurrencias; conviene verificar los directorios disponibles antes de citar un numero concreto.
- El repositorio aparece con 0.0 GB reportados por Hugging Face; verificar el contenido real antes de clonar o descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Idriss-Malek/NCA-CO
- Paper en arXiv: https://arxiv.org/abs/2612.37874
- Paper en Hugging Face: https://huggingface.co/papers/2612.37874
- Web del proyecto: https://idriss-malek.github.io/NCACO/
- Codigo fuente: https://github.com/Idriss-Malek/NCACO
- Checkpoints: https://huggingface.co/Idriss-Malek/NCA-CO/tree/main/models
- Configuraciones: https://huggingface.co/Idriss-Malek/NCA-CO/tree/main/configs
- Citacion: https://github.com/Idriss-Malek/NCACO/blob/main/CITATION.cff
- Ejemplo con NetworkX: https://github.com/Idriss-Malek/NCACO/blob/main/examples/solve_graph.py
