# mohsenvand/cold-attention-clrs30-eleven

## Resumen

Cold-attention-clrs30-eleven es un modelo de investigación desarrollado por el autor de GitHub NeoVand (mohsenvand) que implementa la arquitectura de "cold attention" descrita en el artículo "Attention at absolute zero" (arXiv:2611.11937). No es un modelo de lenguaje: es un modelo de razonamiento algorítmico entrenado sobre once tareas del conjunto CLRS-30 de DeepMind, orientado a resolver problemas sobre grafos y secuencias que requieren cadenas largas de pasos o resultados numéricos exactos (DFS, SCC, ordenación topológica, MST-Prim, Bellman-Ford, caminos más cortos en DAG, MST-Kruskal, planificación de tareas, longitud de LCS, BST óptimo y Quickselect).

El modelo se compone de cuatro bloques compartidos de cold attention, donde cada tarea conserva únicamente su propio codificador de entrada y sus cabezas de lectura. La innovación central es el estudio de profundidad: si un bloque mantiene la capacidad de duplicar su alcance en grafos más profundos que los vistos en entrenamiento. Cada entrada de n elementos se lee tras ceil(log2 n) + 3 bucles (lectura registrada) y cuatro bucles más tarde (lectura de profundidad usada en las figuras del artículo).

Es relevante para investigadores en razonamiento algorítmico y generalización de longitud, no para aplicaciones de NLP. El repositorio es de 0.0 GB, con 0 descargas y 0 likes, lo que sugiere que es un artefacto de investigación reciente (creado en noviembre de 2026) más que un modelo listo para producción. La implementación está en JAX con pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cold attention con cuatro bloques compartidos (transformer-like con atención iterada sobre grafos) |
| Parámetros totales | 146.424 (bloque census solo, warm/); 309.360 (warm_plus_warm/); warm_plus_cold y warm_plus_cold_tied no disponibles en la información proporcionada |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entradas de grafos de n nodos, con n variable; se leen tras ceil(log2 n) + 3 bucles) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo no lingüístico; opera sobre estructuras de grafos y secuencias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería JAX) |

## Arquitectura y entrenamiento

La arquitectura se basa en bloques de cold attention compartidos entre once tareas de CLRS-30. Cada tarea mantiene su propio codificador de entrada y sus cabezas de lectura, mientras que los bloques que ejecutan los algoritmos son comunes. El modelo se entrena con 30.000 actualizaciones; en cada actualización se procesa un lote de 32 entradas de cada tarea y se suman las pérdidas. El número de bucles de atención es ceil(log2 n) + 3 más un sorteo entre 0 y 3 por actualización. Se usa AdamW con learning rate 0.001, 2.000 pasos de warm-up, decaimiento coseno hasta el 1% y weight decay 0.01. Los parámetros liberados son la media de las instantáneas desde la mitad del entrenamiento, una cada 1.000 actualizaciones.

Los datos de entrenamiento provienen de la librería dm-clrs 2.0.3, excepto para Bellman-Ford, MST-Prim, SCC y ordenación topológica, donde se usan pools construidos específicamente para el estudio. Un 25% de las entradas de entrenamiento de esas tareas tienen 24, 28 o 32 nodos. La variante warm_plus_warm añade un segundo bloque census junto al primero, con su propia embedding y cabezas de lectura por tarea; en cada bucle el segundo bloque se ejecuta primero y su estado normalizado llega al primero mediante un mapa lineal que empieza en cero, y el segundo nunca lee al primero. Las respuestas suman las lecturas de ambos bloques. La innovación destacable es el estudio de profundidad: comprobar si un bloque mantiene la capacidad de duplicar su alcance en grafos más profundos que los de entrenamiento.

## Capacidades

- Razonamiento algorítmico sobre grafos: DFS, SCC, ordenación topológica, MST-Prim, MST-Kruskal, Bellman-Ford, caminos más cortos en DAG.
- Razonamiento sobre secuencias: longitud de LCS, BST óptimo, Quickselect, planificación de tareas.
- Generalización de longitud: evaluación en grafos de 64, 96, 128 y 256 nodos, incluyendo cadenas y grafos de estilo librería.
- Multi-tarea: un único conjunto de bloques compartidos sirve para once tareas simultáneamente.
- Lectura iterada: cada entrada se lee tras ceil(log2 n) + 3 bucles y cuatro bucles más tarde (lectura de profundidad).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural, capacidades multilingües, visión ni audio.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Investigación en generalización de longitud: el modelo permite estudiar si los bloques de atención mantienen su alcance en grafos de 256 nodos cuando se entrenaron con grafos de hasta 64 nodos, usando las tablas de profundidad del artículo.
- Estudio de arquitecturas de atención compartida: sirve para comparar variantes warm, warm_plus_warm, warm_plus_cold y warm_plus_cold_tied con el mismo presupuesto de parámetros y evaluar el efecto de compartir bloques entre tareas.
- Reproducción de experimentos de CLRS-30: el paquete witness_clrs/ del repositorio permite reentrenar y evaluar las once tareas con los mismos hiperparámetros.
- Benchmark de razonamiento algorítmico: se puede usar como referencia para medir la precisión de otros modelos en DFS, SCC, ordenación topológica, MST y caminos más cortos sobre grafos de 64 a 256 nodos.
- Análisis de eficiencia de parámetros: con 146.424 parámetros compartidos en el bloque census, es adecuado para estudiar cuánta capacidad se necesita para resolver tareas algorítmicas exactas.
- Docencia e ilustración de atención iterada: el modelo y sus tablas de precisión por tarea permiten explicar cómo la atención repetida sobre un grafo puede resolver problemas de cadenas largas sin recurrencia explícita.
- Validación de pipelines de JAX/safetensors: al estar implementado en JAX con pesos en safetensors, sirve como caso de prueba para infraestructura de carga y ejecución de modelos JAX.

## Benchmarks y rendimiento

Resultados del bloque census solo (warm/), 146.424 parámetros compartidos, semilla 0, precisión de test en porcentaje:

| Tarea | test, lectura registrada | test, 4 bucles después | val |
|---|---:|---:|---:|
| DFS | 78,96 | 84,57 | 95,90 |
| SCC | 95,51 | 95,21 | 100,00 |
| Ordenación topológica | 99,58 | 99,56 | 100,00 |
| MST-Prim | 96,04 | 96,34 | 97,66 |
| Bellman-Ford | 98,34 | 98,29 | 99,22 |
| Caminos más cortos en DAG | 99,37 | 99,37 | 100,00 |
| MST-Kruskal | 98,75 | 98,86 | 100,00 |
| Planificación de tareas | 90,31 | 92,05 | 99,85 |
| Longitud de LCS | 94,62 | 94,96 | 99,85 |
| BST óptimo | 80,89 | 82,69 | 99,08 |
| Quickselect | 99,41 | 99,37 | 100,00 |

Precisión media de test sobre las once tareas: 93,80 (lectura registrada).

Estudio de profundidad, precisión en porcentaje leída tras ceil(log2 n) + 7 bucles (lectura de profundidad del artículo), parámetros promediados por pesos:

| Tarea | Grafos | warm | warm_plus_warm | warm_plus_cold | warm_plus_cold_tied |
|---|---|---:|---:|---:|---:|
| DFS | test oficial (64 nodos), 32 grafos | 84,6 | 82,6 | 83,3 | 82,0 |
| DFS | cadenas de 64 nodos, 32 grafos | 98,0 | 100,0 | 100,0 | 99,9 |
| DFS | grafos de 96 nodos, 8 grafos | 80,2 | 77,0 | 81,9 | 76,4 |
| DFS | grafos de 128 nodos, 8 grafos | 75,8 | 66,5 | 70,4 | 67,1 |
| DFS | grafos de 256 nodos, 4 grafos | 67,0 | 54,9 | 64,3 | 56,8 |
| SCC | test oficial (64 nodos), 32 grafos | 95,2 | 96,9 | 96,8 | 96,1 |
| SCC | cadenas de 64 nodos, 32 grafos | 100,0 | 100,0 | 100,0 | 100,0 |
| SCC | grafos profundos de 128 nodos, 32 grafos | 100,0 | 100,0 | 100,0 | 100,0 |
| SCC | grafos profundos de 256 nodos, 16 grafos | 100,0 | 100,0 | 100,0 | 100,0 |
| SCC | grafos estilo librería de 128 nodos, 32 grafos | 87,7 | 89,1 | 88,6 | 93,1 |
| Ordenación topológica | test oficial (64 nodos), 32 grafos | 99,6 | 99,8 | 99,7 | 100,0 |
| Ordenación topológica | cadenas de 64 nodos, 32 grafos | 100,0 | 100,0 | 100,0 | 100,0 |
| Ordenación topológica | grafos profundos de 128 nodos, 32 grafos | 100,0 | 100,0 | 100,0 | 99,9 |
| Ordenación topológica | grafos profundos de 256 nodos, 16 grafos | 99,9 | 99,9 | 99,9 | 99,9 |
| Ordenación topológica | grafos estilo librería de 128 nodos, 32 grafos | 99,2 | 99,3 | 99,4 | 99,7 |
| MST-Prim | test oficial (64 nodos), 32 grafos | 96,3 | 96,7 | 100,0 | 100,0 |
| MST-Prim | cadenas de 64 nodos, 32 grafos | 57,3 | 87,2 | 81,2 | 98,1 |
| MST-Prim | grafos profundos de 128 nodos, 32 grafos | 96,8 | 97,0 | 98,3 | 97,0 |
| MST-Prim | grafos profundos de 256 nodos, 16 grafos | 87,0 | 96,5 | 91,2 | 88,3 |
| MST-Prim | grafos estilo librería de 128 nodos, 32 grafos | 93,4 | 93,7 | 100,0 | 100,0 |
| Bellman-Ford | test oficial (64 nodos), 32 grafos | 98,3 | 98,8 | 98,6 | 98,6 |
| Bellman-Ford | cadenas de 64 nodos, 32 grafos | 50,9 | 64,9 | 77,3 | 96,8 |
| Bellman-Ford | grafos profundos de 128 nodos, 32 grafos | 84,1 | 96,4 | 98,7 | 99,6 |
| Bellman-Ford | grafos profundos de 256 nodos, 16 grafos | 77,3 | 85,5 | 94,2 | 98,2 |
| Bellman-Ford | grafos estilo librería de 128 nodos, 32 grafos | 96,7 | 97,7 | 97,1 | 97,6 |
| Caminos más cortos en DAG | test oficial (64 nodos), 32 grafos | 99,4 | 99,2 | 99,4 | 99,5 |
| Caminos más cortos en DAG | cadenas de 64 nodos, 32 grafos | 93,1 | 99,9 | 100,0 | 100,0 |
| MST-Kruskal | test oficial (64 nodos), 32 grafos | 98,9 | 99,2 | 100,0 | 100,0 |
| MST-Kruskal | cadenas de 64 nodos, 32 grafos | 98,2 | 98,3 | 100,0 | 100,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 146.424 parámetros (warm/) el modelo es minúsculo y cabría holgadamente en cualquier GPU, pero no se han publicado cifras de VRAM.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer sería suficiente, pero no se especifica.
- ¿Cabe en GPU consumer? Sí, por el reducido número de parámetros (146.424 en warm/, 309.360 en warm_plus_warm/), aunque no se detalla en la model card.
- Opciones de despliegue: JAX (librería declarada) con pesos en safetensors; el código está en el paquete witness_clrs/ del repositorio github.com/NeoVand/cold-attention. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (11 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cold-attention-clrs30-eleven (warm/) | 146.424 compartidos | n variable (grafos de 64 a 256 nodos) | 93,80 (test) | Apache 2.0 | Hugging Face |
| cold-attention-clrs30-eleven (warm_plus_warm/) | 309.360 compartidos | n variable | no disponible en la información | Apache 2.0 | Hugging Face |
| Modelos CLRS-30 de referencia (p. ej. los del paper original de CLRS) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría en la información proporcionada; la comparativa con modelos de NLP de gran escala no es aplicable porque este modelo no procesa lenguaje natural.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas en lenguaje natural ni soporta conversación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de NLP, pero el modelo puede producir respuestas incorrectas en grafos más profundos que los de entrenamiento (p. ej. DFS cae al 67,0% en grafos de 256 nodos con warm).
- Limitaciones de contexto o idioma: el modelo opera sobre grafos y secuencias de n elementos; no hay datos sobre idiomas porque no procesa lenguaje. El rendimiento decae en algunas tareas al aumentar la profundidad del grafo (DFS, Bellman-Ford en cadenas).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigación sin garantías de producción.
- Caveats para producción: 0 descargas y 0 likes en Hugging Face; tamaño del repo de 0.0 GB (posiblemente pesos no subidos o muy pequeños); una sola semilla por bloque; no se han publicado cifras de latencia, throughput ni VRAM; la información de la model card está truncada en la sección warm_plus_warm.

## Enlaces

- Hugging Face: https://huggingface.co/mohsenvand/cold-attention-clrs30-eleven
- Paper: https://arxiv.org/abs/2611.11937 (arXiv:2611.11937)
- Código: https://github.com/NeoVand/cold-attention
- Paquete witness_clrs: https://github.com/NeoVand/cold-attention/tree/main/witness_clrs
