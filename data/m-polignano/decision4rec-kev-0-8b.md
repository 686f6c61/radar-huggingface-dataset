# m-polignano/decision4rec-kev-0.8b

## Resumen

Decision4Rec Kev-0.8B es un modelo de decisión (pool decision model) entrenado como adaptador LoRA de rango 16 sobre el modelo base congelado `Qwen/Qwen3.5-0.8B-Base`. Forma parte de la arquitectura Decision4Rec-Full, un framework de recomendación secuencial multiagente que recombina la lista de candidatos de un pool de agentes con declaraciones de un grafo de conocimiento y un puntero (pointer head) que devuelve, en un único forward pass, una probabilidad por candidato. El autor es Marco Polignano, con coautoría de Het Darshan Mehta, Pasquale Lops, Ernesto William De Luca y Giovanni Semeraro (2026).

El modelo resuelve el problema de reranking final en sistemas de recomendación secuencial: recibe los 30 mejores candidatos del pool, el texto de cada ítem, las declaraciones del grafo de conocimiento del escenario y qué agente encontró cada candidato, y emite una probabilidad por candidato bajo el protocolo "System One" (`choice` question). Se entrena con 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, optimizando la verosimilitud del ítem realmente elegido a continuación, sin usar salidas de modelos comerciales.

Su relevancia actual radica en que la versión 2 del paper demuestra que el bloque Decision4Rec-Full mejora NDCG@10 entre un +6,0 % y un +34,8 % frente a la referencia más fuerte (SASRecF+) en cuatro dominios con usuarios reservados, y que el modelo de 0,8B aporta información adicional medible (0,022 nats por elección de media) pese a su tamaño reducido. El modelo base tiene aproximadamente 0,8 mil millones de parámetros; el repositorio del adaptador ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 16) sobre transformer decoder congelado `Qwen/Qwen3.5-0.8B-Base` (revisión `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`), más pointer head |
| Parametros totales | Aproximadamente 0,8B (modelo base); el adaptador LoRA y la cabeza se distribuyen aparte (repo de 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Estados de hasta 1.792 tokens durante el entrenamiento |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrenado sobre catálogos de productos y juegos en inglés según la model card) |
| Licencia | Apache-2.0 para adaptador y cabeza; el modelo base conserva su licencia (Qwen3.5) |
| Formato de pesos | safetensors (biblioteca `peft`) |

## Arquitectura y entrenamiento

El modelo se construye congelando el modelo base `Qwen/Qwen3.5-0.8B-Base` y añadiendo adaptadores LoRA de rango 16 en todas las capas lineales, junto con una pointer head que asigna una probabilidad a cada uno de los candidatos. El punto de partida es el adaptador y la pointer head publicados como `jaredpalmer/kev-0.8b`. La entrada sigue el formato generado por Decision4Rec: un estado con el historial de usuario y declaraciones del grafo de conocimiento, y una pregunta `choice` con los candidatos y sus líneas "found by" (el agente que encontró cada candidato). La salida es una probabilidad por candidato en un solo forward pass.

El entrenamiento emplea 34.667 elecciones reales de usuarios de tres dominios (Amazon Video Games, Amazon Musical Instruments y Steam), descartando 480 registros que excedían la longitud de estado, y optimiza la verosimilitud del ítem realmente elegido a continuación sin usar salidas de modelos comerciales. La receta es de una época, learning rate 1e-4, esquema one-cycle, micro-batch de 8 (8 registros por paso), autocast bf16, gradient checkpointing y estados de hasta 1.792 tokens. El entrenador es `kev.train` (repositorio Kev, commit 84847f0).

## Capacidades

- Reranking de candidatos: recibe una lista de hasta 30 candidatos y asigna una probabilidad a cada uno en un único forward pass.
- Clasificación sobre texto: pipeline `text-classification`; la cabeza es una pointer head sobre la representación del modelo.
- Integración de señales heterogéneas: texto del ítem, declaraciones del grafo de conocimiento del escenario y metadatos de qué agente encontró cada candidato ("found by").
- Recomendación secuencial: el estado incluye el historial de compras/consumo del usuario.
- Modo de decisión "System One" del protocolo del proyecto (`choice` question).
- No soporta tool calling, agentes ni razonamiento multi-paso como capacidades del modelo; el modelo actúa como componente final de decisión dentro de un sistema de agentes externo.
- Multilingüe: no disponible; el entrenamiento se realiza sobre catálogos en inglés.

## Casos de uso

- Reranking final en un recomendador secuencial multiagente: Decision4Rec construye una lista de 30 candidatos con varios agentes y este modelo puntúa cada candidato, de modo que el sistema componente la lista final con las probabilidades producidas en un solo forward pass.
- Recomendación de productos en catálogos electrónicos: con estados de hasta 1.792 tokens, el modelo puede incorporar el historial de compras y declaraciones del grafo de conocimiento del catálogo para priorizar candidatos, como muestran las pruebas sobre Video Games y Musical Instruments.
- Recomendación de juegos y contenido en plataformas de videojuegos: Steam es uno de los dominios de entrenamiento, por lo que el modelo está ajustado a catálogos con secuencias de actividad del usuario y ítems de texto medio-largo.
- Reranking con contexto simbólico: al incorporar declaraciones del grafo de conocimiento, el modelo puede desempatar candidatos próximos usando relaciones del escenario (por ejemplo, afinidad entre categorías o accesorios para un instrumento), algo que un ranker puramente colaborativo no aprovecha.
- Evaluación experimental de sistemas de recomendación: el modelo sirve como pieza reproducible en investigación para medir la contribución de un decision model al ranking final (nats por elección añadidos sobre la lista del pool) frente a baselines como SASRecF+.
- Despliegue ligero en entornos de producción con restricciones de VRAM: al ser un adaptador LoRA sobre un modelo de 0,8B, el coste de memoria permite integrarlo en infraestructura de inferencia de gama media y evaluar su latencia dentro de un pipeline de reranking.
- Investigación sobre el Evidence Gap Law: el modelo permite medir cómo la información añadida decrece a medida que crece la evidencia previa sobre el objetivo, con pendientes negativas en dominios dispersos frente a resultados planos en MovieLens-1M.

## Benchmarks y rendimiento

La model card publica dos métricas propias del modelo: información añadida sobre la lista del pool (en nats por elección) y la pendiente del Evidence Gap Law, además de resultados de sistema completo (Decision4Rec-Full) con el modelo de 9B en la confirmación. No se informan MMLU, HumanEval, GSM8K ni benchmarks generales de texto.

Información añadida por este modelo a la lista del pool (2.000 usuarios de desarrollo, objetivo entre los 30 candidatos):

| Escenario | Nats/elección |
|---|---|
| Video Games | 0.049 |
| Musical Instruments | 0.013 |
| Steam | 0.023 |
| Industrial & Scientific | 0.041 |
| ML-1M | 0.000 |
| ML-1M enr. | 0.006 |
| Media | 0.022 |

Pendiente del Evidence Gap Law (nats por década de compras previas del objetivo):

| Escenario | Pendiente |
|---|---|
| Video Games | -0.015 |
| Musical Instruments | -0.008 |
| Steam | -0.029 |
| Industrial & Scientific | -0.073 |
| ML-1M | -0.001 |
| ML-1M enr. | +0.007 |
| Pooled | -0.020 (p = 0.0012) |

Resultados de desarrollo (versión 1) de Decision4Rec-Full con este modelo, NDCG@10 en 2.000 usuarios de desarrollo por dominio (ranking sobre catálogo completo, leave-one-out):

| Sistema | Video Games | Musical Instr. | Steam | Industrial & Sci. |
|---|---|---|---|---|
| Mejor baseline entrenado | 0.0622 | 0.0370 | 0.0790 | 0.0310 |
| Pool y ranker residual sin decision model | 0.0730 | 0.0468 | 0.0786 | 0.0386 |
| Con este modelo (fusionado) | 0.0741 | 0.0467 | 0.0802 | 0.0401 |

Confirmación con usuarios frescos (versión 2, con el modelo de decisión de 9B, 10.000 usuarios reservados, p < 0.01 con corrección de Holm):

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0.0478 | 0.0608 | +27.2 % |
| Musical Instr. | SASRecF+ | 0.0278 | 0.0375 | +34.8 % |
| Steam | SASRecF+ | 0.0613 | 0.0649 | +6.0 % |
| Industrial & Sci. (no visto en entrenamiento) | SASRecF+ | 0.0263 | 0.0326 | +23.9 % |

En tres escenarios nunca vistos en entrenamiento, las ganancias sobre la mejor referencia son +49,2 % (CDs and Vinyl), +50,6 % (Toys and Games) y +6,1 % (Software).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente. Con un modelo base de aproximadamente 0,8B en bf16, la huella de pesos ronda los 1,6 GB, más el estado de hasta 1.792 tokens y la memoria de activaciones; el adaptador LoRA y la pointer head añaden una cantidad pequeña (el repo ocupa 0,1 GB).
- GPU recomendadas: no disponibles en la documentación. Por tamaño, el modelo es apto para GPU de gama media y consumer (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y para aceleradores de datacenter (A100, H100) si se integra en un servicio de inferencia masivo.
- Cabe en GPU consumer: sí, por tamaño del modelo (0,8B); no se aportan mediciones concretas de consumo.
- Opciones de despliegue: el soporte documentado es `kev.serve` del repositorio Kev (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-0.8b --port 8009`), consumido por Decision4Rec con un backend configurado (`configs/backends/kev-0.8b-rtm.yaml`). vLLM, llama.cpp, Ollama y TGI no están mencionados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas directas de este adaptador frente a otros decision models comparables en la información disponible. La model card sí permite situar el sistema completo frente a baselines de recomendación secuencial:

| Sistema | Tipo | NDCG@10 Video Games | NDCG@10 Steam | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec-Full con este modelo | Recomendador secuencial con decision model | 0.0741 | 0.0802 | Apache-2.0 (adaptador) | Hugging Face (adaptador) y GitHub |
| SASRecF+ | Baseline secuencial | No disponible por dominio en la versión 1 | No disponible por dominio en la versión 1 | No disponible | No disponible |
| Pool y ranker residual sin decision model | Recomendador secuencial sin decision model | 0.0730 | 0.0786 | No disponible | No disponible |

En la confirmación con usuarios reservados (modelo de 9B), la referencia SASRecF+ obtiene 0.0478 (Video Games), 0.0278 (Musical Instruments), 0.0613 (Steam) y 0.0263 (Industrial & Scientific).

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento usa catálogos en inglés de Amazon Video Games, Amazon Musical Instruments y Steam; puede heredar sesgos de popularidad y de composición de esos datasets.
- Dominios densos: en dominios con historiales largos y objetivos bien conocidos (MovieLens-1M) la información añadida es 0,000 nats, es decir, el modelo no aporta señal; el Evidence Gap Law muestra pendientes negativas en dominios dispersos.
- Alucinación: no aplica como generación abierta, ya que el modelo puntúa candidatos; el riesgo es de calibración de probabilidades, no de texto inventado.
- Limitaciones de contexto: los estados de entrenamiento llegan a 1.792 tokens; entradas más largas pueden degradar el rendimiento.
- Formato de entrada: el modelo espera las peticiones construidas por Decision4Rec (estado con historial de usuario y declaraciones; una pregunta `choice` con candidatos y líneas "found by"); otras peticiones funcionan pero no formaron parte del entrenamiento.
- Alcance funcional: solo rerankea candidatos ya dados; no recupera ítems del catálogo.
- Licencia: adaptador y cabeza bajo Apache-2.0, pero el modelo base conserva su licencia (Qwen3.5); verificar las condiciones antes de uso comercial en producción.
- Datos: los datasets de entrenamiento son públicos de investigación y no se redistribuyen en el repositorio; el adaptador no incluye los datos.
- Resultados de desarrollo: los resultados de la versión 1 provienen de los usuarios usados para diseñar el sistema; la confirmación independiente está en la sección de versión 2 y corresponde al modelo de 9B, no al de 0,8B.
- Idiomas: no se declaran idiomas soportados; no hay garantía de comportamiento fuera del inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-0.8b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base (revisión `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`)
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-0.8b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Repositorio Kev: https://github.com/jaredpalmer/kev (commit 84847f0)
- Cita del paper (Polignano et al., 2026): Decision4Rec: A Jev-Inspired Framework of Decision Models on Knowledge and Active Graphs for Multi-Agent Recommender Systems
