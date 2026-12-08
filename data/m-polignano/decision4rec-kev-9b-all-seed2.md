# m-polignano/decision4rec-kev-9b-all-seed2

## Resumen

Decision4Rec Kev-9B (seed 2) es un adaptador LoRA de tipo modelo de decisión para sistemas de recomendación secuencial, desarrollado por Marco Polignano y colaboradores en el marco del proyecto Decision4Rec. No es un modelo generativo al uso: se construye sobre el modelo base Qwen/Qwen3.5-9B-Base (congelado) y añade adaptadores LoRA de rango 16 en todas las capas lineales más una cabeza de puntero (pointer head). Su función es leer los 30 mejores candidatos de un pool multiagente —con texto de ítem, declaraciones del grafo de conocimiento del escenario y los agentes que propusieron cada candidato— y devolver una probabilidad por candidato en un único forward pass (protocolo System One, pregunta `choice`).

El modelo se entrena sobre 34.667 elecciones reales de usuarios de tres dominios de Amazon y Steam (Video Games, Musical Instruments y Steam), con el objetivo de maximizar la verosimilitud del ítem que el usuario eligió realmente, sin usar salidas de ningún modelo comercial. Se trata de la semilla 2 de las tres semillas del modelo de decisión principal de la versión 2 del artículo, y su relevancia radica en que confirma empíricamente la llamada "ley del vacío de evidencia" (Evidence Gap Law): la información que aporta el modelo de decisión decae a medida que crece la evidencia disponible sobre el ítem objetivo.

El modelo forma parte de un pipeline de reranking: no recupera candidatos, solo los ordena. Su licencia es Apache-2.0 para el adaptador y la cabeza, mientras que el modelo base mantiene su licencia propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B-Base congelado) + adaptadores LoRA de rango 16 en todas las capas lineales + pointer head |
| Parametros totales | 9B (modelo base); adaptadores LoRA y cabeza no cuantificados en la información disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre catálogos de productos y juegos en inglés) |
| Licencia | Apache-2.0 (adaptador y cabeza); el modelo base conserva su licencia propia |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint Qwen/Qwen3.5-9B-Base (revisión `68c46c4b3498877f3ef123c856ecfde50c39f404`), que permanece congelado, y del adaptador y pointer head ya publicados `jaredpalmer/kev-9b` como punto de partida. Sobre esa base se entrenan adaptadores LoRA de rango 16 en todas las capas lineales más una cabeza de puntero que produce una probabilidad por cada uno de los 30 candidatos del pool. La entrada combina el texto del ítem, las declaraciones del grafo de conocimiento del escenario y los agentes que encontraron cada candidato; la salida es una distribución de probabilidad sobre los candidatos en un solo forward pass (protocolo System One).

El entrenamiento usa 34.667 elecciones reales de usuarios (se descartaron 480 registros más largos) sobre los 30 mejores candidatos del pool, con una receta de una época, learning rate 5e-5, schedule one-cycle, micro-batch 1 con acumulación 8 (8 registros por paso, 4.274 pasos), bf16 y gradient checkpointing, semilla 2. Se ejecutó con el trainer `kev.train` (commit 84847f0) sobre una única NVIDIA RTX 3090 durante aproximadamente 21 horas. La innovación técnica destacable es el enfoque de "modelo de decisión" que separa la recuperación (pool multiagente) del reranking (este modelo), y la formulación de la Evidence Gap Law, que cuantifica cómo la información añadida por el modelo decae con la evidencia previa sobre el objetivo.

## Capacidades

- Reranking de candidatos: recibe hasta 30 candidatos con su texto, declaraciones de grafo de conocimiento y agentes de origen, y devuelve una probabilidad por candidato en un único forward pass.
- Clasificación/ranking de ítems en recomendación secuencial (pipeline `text-classification`).
- Integración en sistemas multiagente de recomendación como etapa de decisión final.
- Modelado de evidencia: su contribución es mayor en dominios dispersos (pocas compras previas del objetivo) y menor en dominios densos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad generativa; su rol es la decisión final dentro de un pipeline multiagente.
- Capacidades multilingües: no disponible; entrenado sobre catálogos en inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Reranking en recomendadores secuenciales de e-commerce: dado un pool de 30 candidatos generado por varios agentes (modelos de recuperación, filtros de popularidad, etc.), el modelo devuelve la probabilidad de que el usuario elija cada uno y permite reordenar la lista final; es adecuado porque su entrenamiento se hizo exactamente sobre ese formato de entrada.
- Sistemas de recomendación multiagente: actúa como árbitro final que pondera las propuestas de distintos agentes usando la información de qué agente encontró cada candidato, lo que permite explotar el consenso y la diversidad de fuentes.
- Recomendación en dominios con historial escaso (cold-start o usuarios nuevos): la Evidence Gap Law muestra que la ganancia del modelo es mayor cuando hay poca evidencia previa sobre el objetivo, por lo que es especialmente útil en catálogos grandes con usuarios poco activos.
- Integración de grafos de conocimiento en recomendación: al consumir declaraciones del grafo del escenario, permite enriquecer el ranking con atributos estructurados de los ítems sin reentrenar el recuperador.
- Evaluación offline de pipelines de recomendación: sirve como componente de referencia para medir ganancias de NDCG@10 frente a baselines como SASRecF+ en dominios reservados.
- Despliegue de servicios de ranking de baja latencia: al resolver la decisión en un solo forward pass (System One), evita generación autoregresiva y permite servir el ranking con un único paso de inferencia.
- Investigación en teoría de la decisión aplicada a recomendación: permite reproducir y extender la Evidence Gap Law con las tres semillas publicadas.

## Benchmarks y rendimiento

Resultados de NDCG@10 en 10.000 usuarios reservados por dominio (nunca usados en desarrollo), con p < 0,01 corregido por Holm en cada fila:

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instruments | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Scientific (no usado en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

En tres escenarios nunca vistos en entrenamiento las ganancias sobre la mejor referencia son +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software).

Evidence Gap Law (pendiente de la información añadida sobre log10(1 + compras previas del objetivo), en nats por década, media de las tres semillas):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Pooled |
|---|---|---|---|---|---|---|---|
| Kev-9B (media 3 semillas) | -0,074 | -0,051 | -0,075 | -0,139 | +0,020 | +0,028 | -0,049 (p = 0,0001) |

La pendiente es negativa en los dominios dispersos y positiva o plana en MovieLens-1M, donde la mayoría de objetivos son bien conocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 9B parámetros, por lo que en bf16 requiere del orden de 18 GB solo para pesos, más el pool de 30 candidatos y el grafo de conocimiento.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX 3090 (24 GB) durante unas 21 horas; para inferencia se recomienda al menos una GPU de 24 GB.
- ¿Cabe en GPU consumer? Sí, en GPUs de 24 GB o más (RTX 3090, RTX 4090) si se dispone de cuantización o de suficiente memoria para el contexto del pool; no se detallan configuraciones de cuantización.
- Opciones de despliegue: el autor documenta el servidor `kev.serve` (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-9b-all-seed2 --port 8009`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec Kev-9B (seed 2) | 9B base + LoRA r16 | no disponible | Reranking de 30 candidatos en un forward pass | Apache-2.0 (adaptador) | Hugging Face |
| Decision4Rec Kev-9B (seed 0) | 9B base + LoRA r16 | no disponible | Idéntico, semilla 0 | Apache-2.0 (adaptador) | Hugging Face (`m-polignano/decision4rec-kev-9b-all`) |
| SASRecF+ | no disponible | no disponible | Recomendación secuencial (referencia del paper) | no disponible | Referencia del paper |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | LLM generativo base (sin adaptar a recomendación) | licencia propia del base | Hugging Face |

## Limitaciones y advertencias

- Entrenado sobre catálogos de productos y juegos en inglés; el rendimiento en otros idiomas no está documentado.
- Los dominios densos con historiales largos (MovieLens) ganan menos o incluso revierten la tendencia de la Evidence Gap Law.
- El modelo solo ordena los candidatos que recibe: no recupera ítems por sí mismo, por lo que su calidad depende del pool multiagente aguas arriba.
- Riesgo de sesgo heredado de los datasets de Amazon y Steam (sesgos de popularidad, cobertura desigual de catálogo).
- Riesgo de alucinación no aplica en el sentido generativo habitual, pero sí de calibración incorrecta de probabilidades fuera de la distribución de entrenamiento.
- Restricciones de licencia: el adaptador y la cabeza son Apache-2.0, pero el modelo base Qwen3.5-9B-Base conserva su propia licencia, que debe respetarse en uso comercial.
- Los datos de entrenamiento provienen de datasets de investigación públicos y no se redistribuyen con el modelo.
- El repositorio tiene un tamaño de 0,2 GB, coherente con un adaptador LoRA, no con un modelo completo; requiere descargar el base por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-9b-all-seed2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Trainer Kev: https://github.com/jaredpalmer/kev
- Semilla 0 del modelo: https://huggingface.co/m-polignano/decision4rec-kev-9b-all
