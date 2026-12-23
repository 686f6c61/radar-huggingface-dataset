# Idriss-Malek/NCA-CO

## Resumen

NCA-CO (Neural Cellular Automata for Combinatorial Optimization) es un conjunto de 21 checkpoints de PyTorch entrenados para resolver problemas de optimización combinatoria sobre grafos: MaxCut, conjunto dominante mínimo, conjunto independiente máximo y clique máximo. Lo desarrollan Idriss Malek y Abdessalam Ed-dib, de la NYU Tandon School of Engineering, y se publica bajo licencia MIT en el repositorio `Idriss-Malek/NCA-CO` de Hugging Face.

El modelo no es un transformer de lenguaje, sino una red neuronal de autómata celular: cada vértice del grafo mantiene un estado mutable y lo actualiza repetidamente aplicando una regla local compartida por todos los nodos, con 165.806 parámetros reutilizados en cada paso. La innovación principal es que la regla se aprende sin etiquetas optimizando el valor esperado del objetivo al final de un rollout de 48 pasos, lo que permite movimientos que empeoran temporalmente la solución para alcanzar una energía final menor.

Su relevancia radica en que compite con heurísticas clásicas (descenso voraz, recocido simulado, muestreadores de Langevin) y con solvers neuronales previos, con mejor transferencia a familias de grafos no vistas. Según el abstract, obtiene el mejor o co-mejor resultado en 20 de 21 comparaciones ajustadas por tiempo en siete benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Neural Cellular Automata (NCA) con atención sobre vecinos y MLP con compuertas |
| Parametros totales | 165.806 (compartidos en todos los pasos y nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre grafos; la ventana efectiva depende del número de pasos del rollout, 48 en entrenamiento) |
| Tipos de cuantizacion | no disponible (checkpoints `.pt` de PyTorch en precisión de entrenamiento) |
| Idiomas soportados | no aplica (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`), 21 checkpoints: `seed_123.pt`, `seed_124.pt`, `seed_125.pt` por tarea y tamaño |

## Arquitectura y entrenamiento

Cada vértice del grafo tiene un estado mutable con 8 canales de salida y 64 canales ocultos. Cuatro cabezas de atención agregan información de los vecinos usando pesos calculados a partir de características de las aristas, y un MLP con compuertas de dos capas ocultas de anchura 256 actualiza las celdas que disparan. La misma regla de 165.806 parámetros se aplica en cada paso del rollout, de modo que el coste por paso es independiente del tamaño del grafo salvo por la agregación de vecinos.

El entrenamiento minimiza un objetivo relajado tras 48 pasos, sin etiquetas. Se usa un pool persistente que mezcla estados nuevos con estados previamente evolucionados, y el solver mantiene la mejor asignación entre rollouts paralelos, reduciendo periódicamente la población a la mitad mientras preserva candidatos diversos. El repositorio incluye configuraciones de entrenamiento (`configs/training.yaml`) y un diagrama del método.

## Capacidades

- Resolución de MaxCut sobre grafos Barabási–Albert de tamaño pequeño y grande.
- Resolución de conjunto dominante mínimo (MDS) sobre grafos Barabási–Albert.
- Resolución de conjunto independiente máximo (MIS) sobre grafos RB (cliques unidos por aristas aleatorias).
- Resolución de clique máximo mediante búsqueda de conjunto independiente sobre el grafo complementario.
- Regla local aprendida sin supervisión, con capacidad de aceptar movimientos que empeoran el objetivo intermedio.
- Transferencia a familias de grafos no vistas durante el entrenamiento, según el abstract.
- Ejecución en CPU o CUDA; el repositorio incluye un ejemplo con NetworkX para grafos propios.
- No dispone de generación de texto, tool calling, capacidades de agente ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Planificación de particiones en grafos de infraestructura: aplicar el checkpoint `maxcut-small` o `maxcut-large` para dividir redes de nodos en dos conjuntos maximizando aristas cortadas, útil en clustering espectral aproximado o asignación de recursos entre dos centros de datos.
- Selección de nodos centinela en redes de monitorización: usar `mds-small` o `mds-large` para elegir el conjunto dominante mínimo, por ejemplo sensores que cubran todos los nodos de una red de comunicaciones con el menor número de dispositivos.
- Detección de comunidades disjuntas: emplear `mis-small` o `mis-large` para obtener conjuntos independientes máximos, aplicable a selección de conjuntos de tareas sin conflictos o asignación de frecuencias sin interferencias.
- Búsqueda de subgrafos densos: usar `maxcl-small` sobre el complemento del grafo para localizar cliques máximos, útil en detección de grupos cohesivos en grafos de colaboración o en análisis de redes sociales.
- Integración en pipelines de optimización con restricciones de tiempo: el modelo reutiliza 165.806 parámetros y corre en CPU, por lo que puede incrustarse en un servicio que resuelva grafos de hasta cientos de nodos con presupuestos rápido, medio y lento usando el mismo checkpoint.
- Evaluación comparativa de heurísticas: servir como línea base neuronal reproducible (500 grafos de test por semilla, semillas 123, 124 y 125) frente a descenso voraz o recocido simulado en experimentos de investigación.
- Prototipado en entornos sin GPU: el comando de evaluación admite `--device cpu`, lo que permite ejecutar el solver en portátiles o contenedores sin acelerador para validar una instancia antes de escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El abstract afirma que NCA-CO logra el mejor o co-mejor resultado en 20 de 21 comparaciones ajustadas por tiempo en siete benchmarks frente a heurísticas clásicas y solvers neuronales, pero no se incluyen cifras concretas por tarea en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 165.806 parámetros el modelo en sí ocupa menos de 1 MB en punto flotante de 32 bits, por lo que el consumo dominado por el grafo y los estados intermedios es reducido.
- GPU recomendadas: no se especifican; el ejemplo oficial funciona en CPU y admite CUDA automáticamente al omitir `--device cpu`.
- Cabe en cualquier GPU consumer: sí, en la práctica cualquier GPU con CUDA, e incluso en CPU, dado el tamaño del modelo.
- Opciones de despliegue: ejecución directa con PyTorch a través del paquete `ncaco` del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. El repositorio menciona presupuestos rápido, medio y lento por grafo, pero no publica tiempos absolutos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / alcance | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NCA-CO | Neural Cellular Automata para optimización en grafos | 165.806 (compartidos) | Rollout de 48 pasos; grafos BA y RB | MIT | Hugging Face + GitHub |
| Heurísticas clásicas (descenso voraz, recocido simulado, Langevin) | No neuronales, basadas en búsqueda local y muestreo | no aplica | Depende de la implementación | Variable | Bibliotecas estándar |
| Solvers neuronales previos citados en el abstract | Redes neuronales que aprenden distribución sobre soluciones factibles | no disponible | no disponible | no disponible | no disponible |

La comparativa cuantitativa con alternativas concretas no está disponible en la información proporcionada; el abstract solo indica la comparación agregada de 20 de 21 victorias o empates ajustados por tiempo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse sobre familias Barabási–Albert y RB, el rendimiento en otras topologías puede degradarse, aunque el abstract afirma mejor transferencia que otros solvers neuronales.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el solver puede devolver soluciones subóptimas; el mecanismo de mejor asignación entre rollouts paralelos mitiga parcialmente este riesgo.
- Limitaciones de contexto o idioma: no hay idiomas; el alcance está limitado a los cuatro problemas implementados (MaxCut, MDS, MIS y clique máximo) y a los tamaños de grafo de los datasets `BA_small`, `BA_large`, `RB_small`, `RB_large` y `RB_small_compl`.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es mínima; el proyecto requiere Python 3.10 o superior, `uv` y la CLI de Hugging Face; el checkpoint debe coincidir con la tarea y el dataset (`seed_123.pt` con `--seed 123`).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Idriss-Malek/NCA-CO
- Checkpoints: https://huggingface.co/Idriss-Malek/NCA-CO/tree/main/models
- Configuraciones: https://huggingface.co/Idriss-Malek/NCA-CO/tree/main/configs
- Configuración de entrenamiento: https://huggingface.co/Idriss-Malek/NCA-CO/blob/main/configs/training.yaml
- Código fuente: https://github.com/Idriss-Malek/NCACO
- Diagrama del método: https://github.com/Idriss-Malek/NCACO/blob/main/assets/method.pdf
- Ejemplo con NetworkX: https://github.com/Idriss-Malek/NCACO/blob/main/examples/solve_graph.py
- Cita: https://github.com/Idriss-Malek/NCACO/blob/main/CITATION.cff
