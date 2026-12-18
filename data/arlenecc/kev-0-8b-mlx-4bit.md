# arlenecc/kev-0.8b-mlx-4bit

## Resumen

Kev-0.8B MLX 4-bit es un checkpoint cuantizado del modelo de decisión `jaredpalmer/kev-0.8b`, publicado por el usuario `arlenecc`. No es un modelo generativo al uso: lee un documento (el *state*) y responde preguntas tipadas sobre él —elección entre opciones (`choice`), probabilidad de que una afirmación sea cierta (`noul`) y puntuación sobre niveles ordenados (`score`)— devolviendo probabilidades calibradas en un único forward pass, sin generar texto.

El modelo base es un LoRA de rango 16 con una cabeza de puntero sobre una base Qwen3.5, bajo licencia Apache-2.0. Este repositorio contiene el resultado fusionado y cuantizado para `mlx-lm` a 4 bits con grupos de 32 elementos, manteniendo a 8 bits las proyecciones Gated DeltaNet y las proyecciones gate/up del MLP para preservar la calibración. El repo ocupa 0,7 GB (0,66 GB según la model card) y la cabeza de puntero (`head.safetensors`) permanece en float32.

Su relevancia práctica está en el despliegue en Apple Silicon: evita descargar el modelo base, aplicar el adaptador en cada carga y mantener pesos en bf16, y ofrece un formato listo para usar con `mlx-lm` y la librería AbstractCore, orientado a clasificación, enrutado y triaje con umbralización de probabilidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con proyecciones Gated DeltaNet (base Qwen3.5) más cabeza de puntero; adaptador LoRA de rango 16 fusionado |
| Parámetros totales | No disponible (el recuento del repo no está verificado; no debe inferirse del tamaño) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits, grupo 32; proyecciones Gated DeltaNet y gate/up del MLP en 8 bits; cabeza de puntero en float32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), más `head.safetensors` y `decision.json` |

## Arquitectura y entrenamiento

El modelo deriva de `jaredpalmer/kev-0.8b`, que combina una base Qwen3.5 con un adaptador LoRA de rango 16 y una cabeza de puntero. Este checkpoint fusiona el adaptador en los pesos base y aplica una cuantización selectiva para `mlx-lm`: 4 bits con grupos de 32 elementos en la mayoría de capas, pero 8 bits en las proyecciones Gated DeltaNet y en las proyecciones gate/up del MLP.

La receta se eligió midiendo cada candidato frente a los pesos bf16 sobre el conjunto de desarrollo público del autor (1.328 registros, 1.592 preguntas), evaluando acuerdo de argmax, desplazamiento medio y máximo de probabilidad, exactitud, Brier y ECE por grupo de módulos y tamaño de grupo. La sensibilidad a la cuantización se concentra en las proyecciones Gated DeltaNet y en el tamaño de grupo. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de documentos mediante preguntas tipadas: `choice` sobre opciones nombradas, `noul` (probabilidad de veracidad de una afirmación) y `score` sobre niveles ordenados.
- Probabilidades calibradas en un único forward pass, sin generación de texto.
- Enrutado y triaje con umbralización: las decisiones por debajo de un umbral pueden derivarse a revisión humana.
- Reutilización del estado del documento (caché KV) entre preguntas de una misma petición y entre peticiones consecutivas sobre el mismo documento.
- Servicio HTTP mediante `abstractcore serve` con el endpoint `POST /v1/decisions`.
- No dispone de tool calling, agentes, visión ni modo de razonamiento extendido (etiquetas think) según la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo lee el ticket y responde en una llamada a qué departamento asignarlo (`choice`), si requiere escalado urgente (`noul`) y el nivel de frustración (`score`), permitiendo enrutar automáticamente y derivar los casos inciertos a un humano.
- Clasificación de contratos y documentos largos: con documentos de hasta 6.300 tokens, la caché de estado permite responder varias preguntas sobre el mismo contrato en unos 0,1 s tras la primera lectura.
- Verificación de afirmaciones: usar preguntas `noul` para obtener la probabilidad de que una afirmación sobre un documento sea cierta y umbralizar según tolerancia al error.
- Enrutado de correos o formularios: asignar categorías predefinidas con `choice` y probabilidades por opción para alimentar sistemas de cola o CRM.
- Puntuación de riesgo o calidad: usar `score` sobre niveles ordenados para evaluar documentos según criterios definidos por el usuario.
- Despliegue local en Apple Silicon: integrar el modelo en aplicaciones macOS mediante `mlx-lm` y AbstractCore, con carga en segundos y sin depender de GPU dedicada.
- Filtrado previo en pipelines de datos: clasificar grandes volúmenes de documentos con un modelo de 0,66 GB antes de pasarlos a modelos mayores.

## Benchmarks y rendimiento

Resultados medidos sobre el conjunto de desarrollo público `public-pool-v6` (1.328 registros):

| Métrica | Valor |
|---|---|
| Exactitud | 0,754 (bf16: 0,763) |
| ECE | 0,024 |
| Acuerdo de argmax con bf16 | 0,960 |
| Desplazamiento medio de probabilidad (\|Δp\|) | 0,028 |
| Preguntas con desplazamiento > 0,10 | 4,2 % |
| Latencia por registro | 24 ms en M5 Max |

Rendimiento de la caché de estado (medido con la familia 8-bit de Kev-4B en M5 Max):

| Petición | Primera vez | Mismo documento de nuevo |
|---|---|---|
| Ticket de soporte de 100 tokens, tres preguntas | ~95 ms | ~45 ms |
| Contrato de 6.300 tokens, tres preguntas | ~1,4 s | ~0,1 s |

La velocidad de lectura del documento es de unas 3.000 tokens por segundo para Kev-4B y entre cuatro y cinco veces mayor para Kev-0.8B. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,7 GB (0,66 GB según la model card); el checkpoint 8-bit ocupa 0,8 GB.
- Diseñado para Apple Silicon mediante `mlx-lm`; no se indica soporte para CUDA.
- Cabe en cualquier Mac con Apple Silicon; no hay datos sobre GPU NVIDIA (A100, H100, RTX 4090).
- Despliegue con `mlx-lm` y la librería AbstractCore (`pip install "abstractcore[apple]"`), con descarga mediante `abstractcore models download mlx` y servicio HTTP con `abstractcore serve`.
- Latencia: 24 ms por registro en M5 Max; la lectura del documento domina el coste y la caché reduce las peticiones repetidas sobre el mismo documento.
- La caché de estado (`decision_prefix_cache_size`) es configurable: 0 la desactiva, 16 guarda más documentos; vive en memoria durante la vida del proveedor.

## Comparativa con modelos similares

| Modelo | Cuantización | Tamaño | Licencia | Notas |
|---|---|---|---|---|
| arlenecc/kev-0.8b-mlx-4bit | 4 bits (grupo 32), DeltaNet y gate/up en 8 bits | 0,66 GB | Apache-2.0 | Este checkpoint; exactitud 0,754 |
| AbstractFramework/kev-0.8b-mlx-8bit | 8 bits | 0,8 GB | Apache-2.0 | Indistinguible de bf16; preferible si se umbralizan probabilidades |
| AbstractFramework/kev-0.8b-mlx-4bit | 4 bits | No disponible | Apache-2.0 | Checkpoint compañero del mismo modelo |
| jaredpalmer/kev-0.8b | bf16 con LoRA no fusionado | No disponible | Apache-2.0 | Requiere el modelo base y fusionar el adaptador en cada carga |

## Limitaciones y advertencias

- La cuantización a 4 bits mueve un 4,2 % de las respuestas en más de 0,10 de probabilidad y reduce la exactitud de 0,763 a 0,754; si se umbralizan probabilidades, se recomienda el checkpoint 8-bit.
- Un modelo de decisión depende de su calibración; la cuantización agresiva (4 bits en todas las capas, grupo 64) degrada la calibración de forma significativa según la model card.
- El modelo no genera texto: solo responde preguntas tipadas definidas por el usuario.
- No hay datos disponibles sobre sesgos, idiomas soportados ni comportamiento fuera del conjunto de desarrollo público.
- Riesgo de alucinación no evaluado en la información disponible; las probabilidades deben tratarse como estimaciones calibradas con umbral de revisión humana.
- No se especifica longitud máxima de contexto; los documentos muy largos pueden no caber.
- La caché de estado reside en memoria durante la vida del proveedor, lo que implica consumo de memoria adicional si se aumentan los documentos cacheados.
- No hay datos de uso comercial más allá de la licencia Apache-2.0 heredada de los modelos base (Qwen3.5 y kev-0.8b).

## Enlaces

- Hugging Face: https://huggingface.co/arlenecc/kev-0.8b-mlx-4bit
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Checkpoint 8-bit: https://huggingface.co/AbstractFramework/kev-0.8b-mlx-8bit
- Checkpoint 4-bit compañero: https://huggingface.co/AbstractFramework/kev-0.8b-mlx-4bit
- Documentación de modelos de decisión en AbstractCore: https://github.com/lpalbou/AbstractCore/blob/main/docs/decision-models.md
- AbstractFramework: https://github.com/lpalbou/abstractframework
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Qwen3.5 (modelo base de origen): https://huggingface.co/Qwen/Qwen3.5
