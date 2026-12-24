# burrowdweller/spinfield-graph

## Resumen

`spinfield-graph` es un modelo de grafos desarrollado por el usuario de Hugging Face `burrowdweller`, orientado a la resolución de problemas NP-hard de optimizacion combinatoria sobre grafos: Max-Cut, coloración de grafos (3-Coloring y 4-Coloring) y otras tareas relacionadas. Su propuesta principal es sustituir el paso de mensajes de profundidad fija por una relajación física: cada nodo porta un vector de espín unitario en la esfera 3D S², y los nodos conectados se repelen magnéticamente mediante precesión y amortiguamiento LLG (Landau–Lifshitz–Gilbert) con equivarianza exacta SO(3).

El modelo combina dos componentes: un campo de repulsión físico con cero pesos aprendidos (fase Spin 0) y una perturbación neuronal minúscula de aproximadamente 84.000 parámetros (unos 340 KB de checkpoint) inicializada a cero, que añade correcciones de 1 y 2 saltos y ruptura global de frustraciones. Es equivariante exacto bajo permutaciones de nodos S_N (verificado por debajo de 1e-5) y funciona de forma nativa con cualquier tamaño de grafo.

Su relevancia ahora radica en que, entrenado exclusivamente con grafos de 16 y 24 nodos mediante una energia de corte diferenciable no supervisada (sin etiquetas de verdad), generaliza zero-shot a grafos de hasta 256 nodos, superando a Simulated Annealing de 40 barridos, a un MPNN 3 veces mayor y a un GraphTransformer 2 veces mayor en Max-Cut, y a DSATUR en coloración exacta para N=16, 32 y 64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Campo de espines 3D con repulsion fisica LLG sobre S² (SO(3)-equivariante) mas perturbacion neuronal de 1 y 2 saltos, con equivarianza exacta S_N |
| Parametros totales | ~84.000 (~84,0K; checkpoint ~340 KB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; opera sobre grafos de cualquier tamano N (evaluado hasta 256 nodos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo no linguistico) |
| Licencia | MIT |
| Formato de pesos | Checkpoint PyTorch (libreria pytorch); tamano del repo 0,0 GB |

## Arquitectura y entrenamiento

La arquitectura reemplaza el paso de mensajes de profundidad fija por una dinamica fisica iterativa. Cada nodo i tiene un espin unitario s_i en la esfera S² y recibe un campo magnetico B_i = -suma sobre vecinos j de s_j. La relajacion sigue precesion y amortiguamiento LLG exactos con equivarianza SO(3). En Max-Cut los espines conectados tienden a polos opuestos (180°); en 3-Coloring se añade una atraccion "easy-plane" hacia el ecuador para que tres espines mutuamente repelentes converjan a un triangulo equilatero (120°); en 4-Coloring, sin confinamiento ecuatorial, cuatro espines forman un tetraedro regular (109,47°). La fase Spin 0, sin pesos aprendidos, ya resuelve parte de los problemas. Sobre ella se ancla una correccion neuronal de ~84K parametros inicializada a cero, con informacion de 1 salto, 2 saltos ("amigo de enemigo") y ruptura global de frustraciones.

El entrenamiento se realizo exclusivamente con grafos de N en {16, 24} mediante una energia de corte diferenciable puramente no supervisada, sin etiquetas de verdad (zero ground-truth labels). No se mencionan RLHF, DPO ni datos textuales. Al ser un atractor dinamico iterativo, permite escalar el computo de inferencia en test-time mediante el numero de ticks (n_ticks = 16, 32, 64, 128, 160) sobre grafos mayores no vistos, sin reentrenar: en 3-Coloring con N=64 la tasa exacta subio de forma monotona 6,2% → 14,1% → 18,8% → 25,0% al pasar de 16 a 128 ticks.

## Capacidades

- Resolucion de Max-Cut sobre grafos de 16 a 256 nodos, con generalizacion zero-shot 16x respecto al tamano de entrenamiento.
- Coloracion de grafos: 3-Coloring y 4-Coloring exactos y aproximados sobre grafos de hasta 128 nodos.
- Equivarianza exacta bajo permutaciones de nodos (S_N, verificado por debajo de 1e-5) y bajo rotaciones SO(3), al no usar embeddings de ID de nodo.
- Escalado de computo de inferencia en test-time mediante numero de ticks de relajacion.
- Inferencia nativa a cualquier tamano de grafo sin reentrenamiento.
- Fase fisica con cero pesos (Spin 0) que aporta una base de calidad sin aprendizaje.
- No dispone de capacidades linguisticas, de vision, de audio ni de tool calling: es un modelo especifico de optimizacion combinatoria sobre grafos.

## Casos de uso

- Particionado de grafos para Max-Cut en planificacion de circuitos y asignacion de recursos: el modelo obtiene 84,56% en N=128 y 84,84% en N=256 zero-shot, por encima de SA de 40 barridos (83,38% / 83,75%), lo que lo hace apto para instancias medianas-grandes donde no se requiere optimalidad exacta.
- Asignacion de frecuencias o canales (coloracion) en redes de comunicaciones: para grafos de 16 a 64 nodos resuelve 3-Coloring y 4-Coloring con tasas exactas superiores a DSATUR (90,6% frente a 51,6% en N=32 para 3-Coloring), util cuando el grafo de conflictos es de tamano medio.
- Agrupamiento y particionado de cargas en sistemas distribuidos modelado como Max-Cut: un modelo 16x menor que alternativas neuronales (84K frente a MPNN de 251K o GraphTransformer de 168K) con checkpoint de 340 KB permite despliegue en entornos con recursos muy limitados.
- Generacion de soluciones iniciales para heuristicas exactas: la salida del modelo puede alimentar un paso de reparacion voraz de 15 barridos, que eleva las tasas exactas en N=64 a 45,3% (3-Coloring) y 46,9% (4-Coloring).
- Investigacion en modelos fisicos y equivariantes: sirve como referencia reproducible de un campo de espines SO(3)-equivariante entrenado de forma no supervisada, con codigo y pesos liberados bajo licencia MIT.
- Prototipado en entornos sin GPU de gran capacidad: por su tamano (checkpoint de ~340 KB, ~84K parametros) puede ejecutarse en CPU o en GPUs de consumo para grafos de hasta 64-128 nodos.

## Benchmarks y rendimiento

Los resultados son los reportados por el autor en la model card. No se proporcionan tablas de MMLU, HumanEval o GSM8K porque el modelo no es linguistico.

| Tarea | Tamano | SpinField-Graph | Simulated Annealing (40 barridos) | MPNN | GraphTransformer |
|---|---|---|---|---|---|
| Max-Cut (%) | N=128 | 84,56 | 83,38 | 82,70 (3x mayor) | 70,51 (2x mayor) |
| Max-Cut (%) | N=256 | 84,84 | 83,75 | no disponible | no disponible |
| 3-Coloring exacto (%) | N=16 | 92,2 (0 pesos) | no disponible | 251K: no disponible | 168K: no disponible |
| 3-Coloring exacto (%) | N=32 | 90,6 | no disponible | 54,7 | no disponible |
| 4-Coloring exacto (%) | N=32 | 89,1 | no disponible | 28,1 | no disponible |
| 3-Coloring +15 barridos (%) | N=64 | 45,3 | no disponible | no disponible | no disponible |
| 4-Coloring +15 barridos (%) | N=64 | 46,9 | no disponible | no disponible | no disponible |

Comparativas adicionales citadas por el autor: DSATUR obtiene 51,6% en N=32 (3-Coloring) y 42,2% en N=32 (4-Coloring); DSATUR+15sw obtiene 29,7% (3-Coloring) y 37,5% (4-Coloring) en N=64. En N=128 DSATUR mantiene tasas exactas de 15,6% (3-Coloring) y 18,8% (4-Coloring) frente a SpinField-Graph+15sw de 1,6% y 7,8%. En Maximum Independent Set, Min-Degree Greedy obtiene 47,07% en N=128 y 46,86% en N=256, por encima de SpinField-Graph (43,20%), MPNN (42,96%) y GraphTransformer (42,42%). En coloracion N=128 el modelo satisface el 98,9-99,5% de las aristas (99,1-99,6% con reparacion de 15 barridos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~84.000 parametros y checkpoint de ~340 KB, la huella de memoria es minima; la mayor parte del coste depende del tamano del grafo y del numero de ticks.
- GPU recomendadas: no se especifica ninguna. Por tamano, cualquier GPU consumer (por ejemplo RTX 4090) resulta sobrada; tambien cabe en CPU para grafos de hasta 128-256 nodos segun el numero de ticks.
- Cabe en GPU consumer: si, en cualquier GPU con soporte PyTorch, dado el tamano del modelo.
- Opciones de despliegue: PyTorch nativo (libreria declarada). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que por otra parte no aplican a un modelo no linguistico de grafos.
- Latencia y throughput estimados: no disponibles. El coste escala con N y con n_ticks (16 a 160 en los experimentos).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinField-Graph (este) | ~84K | Max-Cut, 3/4-Coloring | 84,56% Max-Cut N=128; 90,6% 3-Col N=32 | MIT | Hugging Face |
| MPNN (referencia del autor) | 251K (3x) | Max-Cut, Coloring | 82,70% Max-Cut; 54,7% 3-Col N=32 | no disponible | no disponible |
| GraphTransformer (referencia del autor) | 168K (2x) | Max-Cut, Coloring | 70,51% Max-Cut N=128; 0,0% Coloring N=64 | no disponible | no disponible |
| DSATUR (heuristica clasica) | 0 (algoritmica) | Coloring | 51,6% 3-Col N=32; 15,6% 3-Col N=128 | no disponible | estandar |
| Min-Degree Greedy (heuristica clasica) | 0 (algoritmica) | MIS | 47,07% MIS N=128 | no disponible | estandar |

## Limitaciones y advertencias

- En coloracion exacta con N=128, DSATUR supera al modelo (15,6% frente a 1,6% en 3-Coloring; 18,8% frente a 7,8% en 4-Coloring), aunque el modelo satisface el 98,9-99,5% de las aristas.
- En Maximum Independent Set el modelo queda por debajo de heuristicas clasicas (43,20% frente a 47,07% de Min-Degree Greedy en N=128). El propio autor senala que MIS es un problema de empaquetado asimetrico que no se mapea directamente a la repulsion antiferromagnetica simetrica en S².
- No rompe la NP-dureza ni garantiza solucion optima; las tasas exactas en grafos grandes son bajas sin post-procesado.
- Los resultados provienen de una model card de un autor individual sin revision por pares ni publicacion asociada citada; conviene validarlos de forma independiente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales.
- El modelo no procesa texto, idiomas ni vision; no aplican sesgos linguisticos, pero si los propios de la formulacion fisica en problemas asimetricos.
- El tamano de grafo y el numero de ticks determinan el coste computacional; para grafos grandes con muchas aristas el tiempo de relajacion crece.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/burrowdweller/spinfield-graph
- Modelo relacionado en ajedrez: https://huggingface.co/burrowdweller/spinfield-zero
- Modelo relacionado en rejillas 2D: https://huggingface.co/burrowdweller/spinfield-d4
