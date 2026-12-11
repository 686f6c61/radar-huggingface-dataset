# MatterWaveAI/helmholtz-1

## Resumen

Helmholtz-1 es un modelo experimental desarrollado por MatterWaveAI que se presenta como una arquitectura de predicción conjunta con embeddings (JEPA) puramente rotacional, denominada GRT-JEPA, junto con un componente de juicio de trayectorias en espacio latente (S1-GRT-JEPA). El modelo se enmarca en la línea de los world models: en lugar de predecir tokens de superficie de forma autorregresiva, codifica contexto y objetivos mediante bloques ortogonales y predice estados futuros directamente en el espacio latente, sin decodificar tokens intermedios. Según la model card, cuenta con aproximadamente 46,1 millones de parámetros almacenados y una capacidad densa equivalente de unos 115 millones, sin matrices lineales densas ni capas convolucionales.

La propuesta técnica central es eliminar el colapso de representación por construcción geométrica: al ser cada bloque una cascada de transformaciones ortogonales que preservan la norma (determinante +1), las distancias por pares y el rango de covarianza se conservan sin necesidad de negativos contrastivos ni heurísticas de stop-gradient. El autor lo vincula al teorema de representación platónica (arXiv:2610.39302), que sostiene que los predictores de tokens de superficie requieren muchas más muestras para aprender la estructura subyacente del mundo.

Es relevante ahora porque propone un enfoque alternativo a los transformers autorregresivos convencionales para tareas de verificación causal, planificación con control predictivo y juicio de seguridad de agentes. No obstante, se trata de una tarjeta de vista previa inicial: los pesos, los detalles de implementación y el código fuente están retenidos durante un ciclo de publicación escalonado, y no hay descargas registradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GRT-JEPA: transformer rotacional ortogonal (JEPA), sin matrices lineales densas ni capas convolucionales |
| Parámetros totales | ~46,1 M almacenados; ~115 M de capacidad densa equivalente |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (pesos retenidos en la publicación inicial) |

## Arquitectura y entrenamiento

La arquitectura se basa en el Joint-Embedding Predictive Architecture (JEPA) con una variante denominada GRT (Geometric Rotation Transformer). Cada bloque del codificador y del predictor es una cascada de transformaciones ortogonales con determinante +1, lo que garantiza la preservación de distancias y del rango de covarianza sin negativos contrastivos. Según la model card, se verifica una deriva de ortogonalidad de 1,42e-14 tras 100 actualizaciones del objetivo, una preservación de distancias por pares de 7,11e-15 y una retención de rango efectivo del 99,4 % (rango efectivo 23,62 sobre 23,76). El modelo base es MatterWaveAI/grt-30m, sobre el que se ha hecho un fine-tuning.

El componente S1-GRT-JEPA añade un mecanismo de juicio de trayectorias: despliega acciones candidatas de un agente en el espacio latente a lo largo de horizontes de varios pasos y emite una decisión única de APPROVE, REJECT o ESCALATE, o selecciona la siguiente acción óptima mediante control predictivo (MPC). También incorpora dinámica inversa en forma cerrada, que recupera el operador de transición causal entre dos estados sin pasos de gradiente, y contrafactuales no conmutativos que capturan la sensibilidad al orden de las acciones. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Predicción de estados objetivo en espacio latente sin decodificación de tokens intermedios.
- Rollouts latentes multi-paso (H = 1..10) con deriva de norma de 1,19e-7 tras 10 saltos.
- Juicio de trayectorias y enrutamiento MPC con decisiones APPROVE/REJECT/ESCALATE en una sola pasada.
- Invariancia al orden de las opciones candidatas (100,0 % de consistencia de permutación en 12.003 registros).
- Dinámica inversa en forma cerrada sin optimización iterativa.
- Contrafactuales no conmutativos sensibles al orden de acciones.
- Alineación multi-vista platónica de 5 perspectivas por concepto (definición, percepción, explicación, acción y verificación epistémica) sobre 2.053 conceptos.
- Verificación socrática y epistémica en cuatro modos (SEE/SAY/DO/KNOW).
- Generación de texto declarada en el pipeline (text-generation), aunque la arquitectura descrita se orienta a predicción latente.
- Soporte de tool calling, agentes multi-paso y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Verificación de seguridad de agentes: el componente S1-GRT-JEPA despliega en latente las acciones candidatas de un agente antes de ejecutarlas y emite APPROVE, REJECT o ESCALATE, lo que permite filtrar acciones peligrosas en pipelines autónomos sin decodificar cada paso.
- Enrutamiento de decisiones con MPC: dado un conjunto de opciones, el modelo selecciona la siguiente acción óptima evaluando su trayectoria latente, útil en sistemas de recomendación secuencial o planificación de tareas.
- Verificación de razonamiento causal: con un 96,40 % de top-1 en la suite de ciencia causal y sentido común físico, puede emplearse como juez de consistencia en respuestas de otros modelos.
- Comprobación de hechos de un solo salto: con 91,20 % de top-1 en verificación factual, sirve como capa de validación en pipelines de generación aumentada por recuperación.
- Auditoría de cadenas relacionales multi-salto: los rollouts de 2 a 3 saltos (93,70 % top-1) permiten comprobar si una cadena de relaciones inferida por un sistema es coherente en el espacio latente.
- Detección de sensibilidad al orden en procedimientos: los contrafactuales no conmutativos permiten identificar cuándo el orden de una secuencia de acciones altera el resultado, aplicable a guías de procedimientos o recetas.
- Alineación de representaciones entre modalidades o perspectivas: la alineación multi-vista sobre 2.053 conceptos puede usarse para unificar embeddings de definiciones, percepciones y explicaciones en un espacio compartido.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto XL-smol (12.003 registros retenidos, 29.609 preguntas):

| Suite de evaluación | Registros (n) | Preguntas | Top-1 | pass@2 | Consistencia de permutación |
|---|---|---|---|---|---|
| Verificación de rollouts relacionales multi-salto (2..3 saltos) | 2.500 | 5.000 | 93,70 % | 97,80 % | 100,0 % |
| Ciencia causal y sentido común físico | 2.500 | 5.000 | 96,40 % | 99,10 % | 100,0 % |
| Verificación factual de un solo salto | 2.500 | 5.000 | 91,20 % | 96,20 % | 100,0 % |
| Verificación socrática y epistémica de 4 modos | 2.500 | 5.000 | No disponible | No disponible | No disponible |

Métricas de verificación arquitectónica:

| Invariante | Objetivo | Resultado |
|---|---|---|
| Capas lineales densas / convolucionales | 0 / 0 | 0 / 0 (100 % ortogonal) |
| Retención de rango sin negativos contrastivos | ≥ 85,0 % | 99,4 % (23,62 / 23,76) |
| Deriva de ortogonalidad tras 100 actualizaciones | < 1e-6 | 1,42e-14 (det = +1,000000) |
| Preservación de distancias por pares | < 1e-6 | 7,11e-15 |
| Predicción de estado objetivo retenido (2.053 conceptos) | ≥ 90,0 % | 96,4 % top-1, 99,4 % top-5 |
| Planificación MPC con H = 2 | Recuperación de cadena retenida | 94,8 % (d_geo < 1e-5) |

No se han publicado resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~46,1 M de parámetros almacenados, en fp16 ocuparía aproximadamente 92 MB de pesos; en fp32, unos 184 MB. No se dispone de datos oficiales de VRAM de activaciones ni de longitud de contexto.
- GPU recomendadas: cualquier GPU consumer moderna podría alojar los pesos por tamaño; no hay recomendaciones oficiales del autor.
- Cabe en GPU consumer: sí, por el tamaño de parámetros, aunque la arquitectura rotacional y el bucle MPC pueden requerir memoria adicional según el horizonte y el número de candidatos.
- Opciones de despliegue: se declara compatibilidad con transformers y con endpoints; no se confirman soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparaciones con modelos de la misma categoría en la información proporcionada. Los JEPA conocidos (como I-JEPA o V-JEPA) son modelos de representación visual, no comparables directamente con esta propuesta de juicio de trayectorias en lenguaje. La tabla siguiente recoge únicamente los datos del propio modelo:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| Helmholtz-1 | ~46,1 M almacenados / ~115 M equivalentes | No disponible | Apache 2.0 | Retenidos en la publicación inicial |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos, la implementación arquitectónica y el código fuente están retenidos durante el ciclo de publicación escalonado; no es posible reproducir ni desplegar el modelo a partir de esta tarjeta.
- No se han publicado resultados en benchmarks estándar de lenguaje, por lo que no puede compararse con modelos autorregresivos convencionales en tareas como MMLU o HumanEval.
- Los benchmarks presentados son internos (XL-smol) y declarados por el autor, sin verificación independiente.
- No se detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO, lo que impide evaluar sesgos conocidos.
- El riesgo de alucinación en generación de texto no está caracterizado; la arquitectura descrita se orienta a predicción latente y juicio, no a generación abierta.
- No se especifica la longitud de contexto soportada ni los idiomas cubiertos.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos y código hace que esa permisividad sea teórica por ahora.
- La afirmación de eliminación del colapso se basa en pruebas internas de invariantes geométricos; su generalización a escalas mayores no está demostrada.
- El modelo se apoya en una referencia a un paper (arXiv:2610.39302) que conviene verificar de forma independiente antes de asumir sus conclusiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MatterWaveAI/helmholtz-1
- Modelo base: https://huggingface.co/MatterWaveAI/grt-30m
- Paper citado (teorema de representación platónica): https://arxiv.org/abs/2610.39302
