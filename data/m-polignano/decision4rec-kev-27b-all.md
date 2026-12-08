# m-polignano/decision4rec-kev-27b-all

## Resumen
Decision4Rec Kev-27B (all) es un adaptador LoRA de tipo modelo de decisión para sistemas de recomendación secuencial, desarrollado por m-polignano (Marco Polignano y colaboradores) en el marco del proyecto Decision4Rec. No es un modelo generativo al uso: se construye sobre el modelo base congelado Qwen/Qwen3.8-27B y añade un adaptador de rango 16 más una cabeza de puntero (pointer head) que, en un único forward pass, asigna una probabilidad a cada uno de los 30 mejores candidatos de un pool multiagente. Recibe como entrada el texto de los ítems, declaraciones del grafo de conocimiento del escenario y los agentes que propusieron cada candidato.

El modelo resuelve la fase de reranking dentro de un pipeline de recomendación: dado un conjunto acotado de candidatos ya recuperados, decide cuál es el más probable como siguiente elección del usuario. Se entrenó sobre 34.667 registros reales de elecciones de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam, optimizando la verosimilitud del ítem realmente elegido, sin usar salidas de modelos comerciales.

Su relevancia actual reside en la propuesta metodológica del paper (versión 2) sobre la "Evidence Gap Law": la información que aporta el modelo decae a medida que crece la evidencia disponible sobre el ítem objetivo, con una pendiente de -0,033 nats por década en el test de permutación agrupado (p = 0,0003). Es un artefacto de investigación especializado, no un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.8-27B congelado) + adaptadores LoRA de rango 16 en todas las capas lineales + cabeza de puntero |
| Parametros totales | 27B (modelo base); parametros entrenados: adaptadores LoRA rango 16 y cabeza de puntero (no se indica el recuento exacto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre catalogos de productos y juegos en ingles) |
| Licencia | Apache-2.0 (adaptador y cabeza); el modelo base conserva su propia licencia |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.8-27B congelado (revision 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0) y del adaptador ya publicado jaredpalmer/kev-27b (revision v1-lora) junto con su cabeza de puntero. Sobre esa base se entrenan adaptadores LoRA de rango 16 en todas las capas lineales más la cabeza de puntero. La formulación es de clasificación sobre candidatos: se leen los 30 mejores candidatos del pool, con texto de ítem, declaraciones del grafo de conocimiento del escenario y los agentes que encontraron cada candidato, y se devuelve una probabilidad por candidato en un único forward pass (protocolo System One, pregunta `choice`).

El entrenamiento usó 34.667 elecciones reales de usuarios de Amazon Video Games, Amazon Musical Instruments y Steam sobre los 30 mejores candidatos del pool (se descartaron 480 registros más largos). El objetivo fue la verosimilitud del ítem realmente elegido, sin emplear salidas de ningún modelo comercial. La receta: una época, learning rate 2e-5, esquema one-cycle, micro-batch 1 con 8 acumulaciones (8 registros por paso, 4.274 pasos), bf16, gradient checkpointing y semilla 0. Se entrenó con el trainer Kev (`kev.train`, commit 84847f0) en una NVIDIA DGX Spark durante unas 129 horas.

## Capacidades
- Clasificación y reranking de candidatos: asigna una probabilidad a cada uno de los 30 candidatos de un pool en un solo forward pass.
- Integración de señales heterogéneas: texto de ítem, declaraciones del grafo de conocimiento del escenario y trazabilidad de los agentes que propusieron cada candidato.
- Recomendación secuencial: modela la siguiente elección del usuario a partir de su historial.
- Protocolo System One con pregunta `choice` para la decisión final.
- No realiza recuperación de candidatos: solo ordena los que recibe.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible como capacidad propia (opera dentro de un pool multiagente, pero no orquesta agentes).
- Capacidades multilingües: no disponibles; entrenado sobre catálogos en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Reranking en sistemas de recomendación de e-commerce: dado un pool de 30 candidatos recuperados por un motor de búsqueda o un conjunto de agentes, el modelo devuelve la probabilidad de cada uno y permite reordenar el top-k final; es adecuado porque su salida está calibrada sobre elecciones reales de compra.
- Recomendación secuencial en catálogos de videojuegos: integra historial de compras y metadatos del grafo de conocimiento para predecir el siguiente título, con ganancias medidas sobre SASRecF+ en Video Games (+27,2% NDCG@10).
- Recomendación de instrumentos musicales: el dominio con mayor mejora reportada (+34,8% NDCG@10 frente a SASRecF+), útil en tiendas especializadas con catálogos de nicho.
- Reranking en plataformas de distribución de software (Steam): mejora moderada (+6,0%) pero con la ventaja de operar sobre un pool ya filtrado, lo que reduce el coste de inferencia.
- Evaluación de sistemas multiagente de recomendación: al recibir la identidad de los agentes que propusieron cada candidato, permite analizar qué combinaciones de agentes producen mejores decisiones.
- Investigación sobre leyes de escalado de evidencia: el modelo sirve para reproducir el estudio de la Evidence Gap Law y medir cómo decae la información añadida en función del historial previo del usuario.
- Transferencia a dominios no vistos: el paper reporta ganancias sobre el mejor baseline en escenarios nunca vistos en entrenamiento (CDs and Vinyl +49,2%, Toys and Games +50,6%, Software +6,1%), lo que lo hace útil como componente de reranking en catálogos nuevos.

## Benchmarks y rendimiento
Los resultados publicados en la model card corresponden a Decision4Rec-Full con el modelo de decisión de 9B entrenado sobre los mismos 34.667 registros, no al adaptador de 27B. Se presentan como confirmación del marco sobre 10.000 usuarios reservados por dominio, con p corregida por Holm < 0,01 en todas las filas.

| Dominio | Referencia | NDCG@10 referencia | Decision4Rec-Full | Ganancia |
|---|---|---|---|---|
| Video Games | SASRecF+ | 0,0478 | 0,0608 | +27,2% |
| Musical Instr. | SASRecF+ | 0,0278 | 0,0375 | +34,8% |
| Steam | SASRecF+ | 0,0613 | 0,0649 | +6,0% |
| Industrial & Sci. (no usado en entrenamiento) | SASRecF+ | 0,0263 | 0,0326 | +23,9% |

Escenarios no vistos en entrenamiento: +49,2% (CDs and Vinyl), +50,6% (Toys and Games) y +6,1% (Software) sobre el mejor baseline.

Evidence Gap Law (pendiente de la información añadida sobre log10(1 + compras previas del objetivo), en nats por década, test de permutación agrupado):

| | Video Games | Musical Instr. | Steam | Industrial & Sci. | ML-1M | ML-1M enr. | Pooled |
|---|---|---|---|---|---|---|---|
| Este modelo | -0,062 | -0,034 | -0,053 | -0,146 | +0,042 | +0,053 | -0,033 (p = 0,0003) |

No se han publicado resultados de benchmarks específicos del adaptador de 27B (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- El adaptador en sí ocupa 0,5 GB en el repositorio, pero requiere cargar el modelo base Qwen3.8-27B completo para inferencia.
- VRAM estimada para el modelo base: aproximadamente 54 GB en bf16/fp16; en cuantización de 8 bits en torno a 27-30 GB; en 4 bits en torno a 15-18 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16 sin cuantizar; una RTX 4090 (24 GB) solo es viable con cuantización agresiva del modelo base.
- Cabe en GPU de consumo únicamente con cuantización de 4 bits y suficiente VRAM (RTX 3090/4090 de 24 GB o superiores).
- Despliegue: el autor proporciona un servidor propio mediante `kev.serve` (`uv run --extra serve python -m kev.serve --run m-polignano/decision4rec-kev-27b-all --port 8009`). No se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, dado que la cabeza de puntero y el flujo de decisión son específicos del framework Kev.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en una NVIDIA DGX Spark durante unas 129 horas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision4Rec Kev-27B (all) | 27B base + LoRA rango 16 | no disponible | Reranking de 30 candidatos | Apache-2.0 (adaptador) | Hugging Face, 41 descargas |
| Decision4Rec-Full (9B, mismo paper) | 9B | no disponible | Reranking de candidatos | no disponible | Usado en los benchmarks del paper |
| SASRecF+ | no disponible | no disponible | Recomendación secuencial | no disponible | Baseline de referencia del paper |
| jaredpalmer/kev-27b | 27B | no disponible | Modelo de decisión | no disponible | Hugging Face (punto de partida) |

No se dispone de datos de benchmarks del adaptador de 27B que permitan una comparación directa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Entrenado sobre catálogos de productos y juegos en inglés; el rendimiento en otros idiomas no está documentado.
- Solo ordena candidatos: no recupera ítems. Requiere un pipeline previo que genere el pool de 30 candidatos.
- En dominios densos con historiales largos (MovieLens) la ganancia es menor o incluso la pendiente de información añadida se vuelve positiva, según la Evidence Gap Law.
- El modelo base Qwen3.8-27B conserva su propia licencia, que puede imponer restricciones adicionales al uso comercial del conjunto.
- Los datos de entrenamiento provienen de datasets de investigación públicos que no se redistribuyen con el modelo; su uso en producción debe verificar los términos de dichos datasets.
- Riesgo de alucinación: no aplica en el sentido generativo habitual al ser un clasificador sobre candidatos, pero las probabilidades pueden estar mal calibradas en dominios alejados de los de entrenamiento.
- Sesgos: no documentados por el autor; al derivarse de historiales de compra reales, puede heredar sesgos de popularidad y de exposición del catálogo.
- El despliegue depende del framework Kev y de su servidor específico; no hay integración documentada con stacks estándar de inferencia.
- Modelo de investigación con 41 descargas y sin likes: soporte comunitario limitado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/m-polignano/decision4rec-kev-27b-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador de partida: https://huggingface.co/jaredpalmer/kev-27b
- Repositorio Decision4Rec: https://github.com/marcopoli/decision4rec
- Trainer Kev: https://github.com/jaredpalmer/kev
