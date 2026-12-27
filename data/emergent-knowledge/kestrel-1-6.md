# Emergent-Knowledge/kestrel-1.6

## Resumen

Kestrel 1.6 es un modelo de lenguaje base en ingles de 98.099.890 parametros desarrollado por Emergent Knowledge, disenado como un small language model con arquitectura hibrida de atencion y recurrencia. El modelo profundiza el computo efectivo hasta 36 capas ejecutadas manteniendo el recuento total de parametros por debajo de los 100 millones, lo que permite ejecutarlo en CPU, CUDA o Apple Silicon con pesos FP32 de aproximadamente 393 MB.

La propuesta tecnica combina capas recurrentes KDA+ (Kernelized Delta Attention) con capas de atencion agrupada por consultas y residuales de atencion por bloques, una variante de la familia de modelos recurrentes-atencion hibridos. En la suite publica del Open SLM Leaderboard obtiene 31,67 en el indice agregado de tres benchmarks y 62,70% en ArithMark-3, mejorando 1,21 puntos respecto a Kestrel 1.5 y 3,22 puntos respecto a Kestrel 1.1.

Es relevante porque demuestra que un modelo de menos de 100 millones de parametros puede ganar capacidad efectiva mediante reutilizacion de capas (looping) en lugar de escalar parametros, y porque se distribuye con licencia Apache 2.0 y pesos safetensors compatibles con la libreria transformers, lo que facilita su uso en investigacion y en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido recurrente-atencion (looped recurrent-attention), 24 capas fisicas con 12 capas repetidas una vez (36 capas efectivas) |
| Parametros totales | 98.099.890 (embeddings atados) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (evaluado en FP32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, con custom_code) |

Detalles adicionales de arquitectura facilitados por el autor:

| Componente | Especificacion |
|---|---|
| Ancho oculto | 512 |
| Capas fisicas / efectivas | 24 fisicas, 36 ejecutadas (capas 6 a 17 repetidas una vez) |
| Capas recurrentes | 16 fisicas (24 ejecutadas), KDA+ con 4 cabezas de ancho 128 |
| Capas de atencion | 8 fisicas (12 ejecutadas), 8 cabezas de consulta y 2 de clave/valor de ancho 64 |
| Capas feed-forward | SwiGLU con ancho intermedio de 1.536 |
| Residuales | Block Attention Residuals en grupos de 3 capas |
| Memoria | Tablas exactas de bigramas (98.304) y trigramas (16.384) de ancho 32 con fallback composicional en fallo de coincidencia |
| Tokenizador | ByteLevel BPE de 8.192 tokens |

## Arquitectura y entrenamiento

Kestrel 1.6 es un hibrido recurrente-atencion de 24 capas fisicas cuyo bloque central (capas 6 a 17) se ejecuta dos veces, alcanzando 36 capas efectivas. En la segunda pasada utiliza normas de revisita dedicadas y consultas de enrutamiento por profundidad. Cada grupo de tres capas fisicas combina dos capas recurrentes KDA+ con una capa de atencion agrupada por consultas. Los embeddings de entrada y salida estan atados. Ademas incorpora tablas exactas de bigramas y trigramas de ancho 32 con un mecanismo de fallback composicional cuando no hay coincidencia, lo que anade memoria n-grama a la arquitectura neuronal.

El modelo se apoya en investigacion abierta previa: Gated DeltaNet-2 (arXiv:2605.22791) y Attention Residuals (arXiv:2603.15031), segun los agradecimientos de la model card. Los residuales de bloque se aplican en grupos de tres capas. No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; el autor lo describe como un modelo base y no como un modelo de chat alineado para instrucciones. Tampoco se detalla si hubo etapas de pretraining, midtraining o continual pretraining diferenciadas, ni el uso de decodificacion especulativa.

## Capacidades

- Generacion de texto y completion autoregresivo en ingles; el autor lo presenta como modelo base para completion y research.
- Razonamiento basico y respuesta a preguntas de conocimiento comun, medido con ARC-Easy, ARC-Challenge, HellaSwag y PIQA.
- Aritmetica y operaciones numericas de baja complejidad, evaluadas con ArithMark-3 (62,70%).
- Contexto de 4.096 tokens, suficiente para prompts y documentos cortos.
- Ejecucion en PyTorch estandar en CPU, CUDA o Apple Silicon sin extensiones nativas, segun la model card.
- Soporte de custom_code con trust_remote_code; el autor recomienda revisar el codigo del modelo antes de habilitarlo.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito segun la informacion disponible.
- No es un modelo de chat ni de seguimiento de instrucciones; no se documenta soporte multilingue distinto del ingles.

## Casos de uso

- Experimentacion academica con arquitecturas recurrentes-atencion: su tamano de 98,1 millones de parametros y su codigo en PyTorch permiten entrenar, ablacionar e inspeccionar variantes del esquema de looping de capas en una sola GPU de gama media.
- Completion de texto en entornos con hardware limitado: con 393 MB de pesos FP32 cabe en CPU domestica o en Apple Silicon, lo que lo hace util para prototipos de autocompletado local sin dependencia de nube.
- Investigacion sobre memoria n-grama en modelos neuronales: las tablas exactas de bigramas y trigramas integradas permiten estudiar como la memoria discreta interactua con el modelo neuronal en tareas de continuacion.
- Evaluacion comparativa de small language models: sirve como punto de referencia en suites del estilo Open SLM Leaderboard para medir el efecto del profundizacion efectiva frente al escalado de parametros.
- Generacion de datos sinteticos de bajo coste en ingles: puede producir continuaciones de texto de dominio general para tareas de destilacion o aumento de datos, con revision humana posterior por su tasa de error factual.
- Demostraciones educativas de inferencia con transformers: su carga en FP32 sin extensiones y su tokenizador BPE de 8.192 tokens lo hacen adecuado para talleres sobre ejecucion de modelos de lenguaje.
- Base para fine-tuning ligero: al ser un modelo base con licencia Apache 2.0 y pesos safetensors, puede adaptarse con LoRA o ajuste completo a dominios especificos con presupuestos de computo reducidos.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados zero-shot en FP32 en la suite del Open SLM Leaderboard con las mismas particiones y reglas de puntuacion que las versiones anteriores de Kestrel. ARC-Easy, ARC-Challenge, HellaSwag y PIQA se puntuan por verosimilitud de continuacion normalizada por longitud de caracteres; ArithMark-3 con prompts oficiales normalizados por numero de tokens de continuacion.

| Benchmark | Kestrel | Kestrel 1.1 | Kestrel 1.5 | Kestrel 1.6 |
|---|---:|---:|---:|---:|
| ARC-Easy | 56,86% | 57,79% | 61,91% | 63,05% |
| ARC-Challenge | 28,67% | 28,75% | 32,25% | 34,04% |
| HellaSwag | 41,93% | 43,40% | 44,35% | 44,88% |
| PIQA | 66,54% | 68,23% | 68,06% | 68,55% |
| ArithMark-3 | 42,00% | 45,30% | 62,50% | 62,70% |
| Intelligence Index (3-bench) | 26,45 | 28,45 | 30,46 | 31,67 |

El indice promedia tres puntuaciones ajustadas por azar de HellaSwag, PIQA y ARC, combinando ARC-Easy y ARC-Challenge con igual peso; ArithMark-3 se reporta por separado. El equipo del leaderboard reserva ArithMark-4, por lo que una puntuacion oficial que la incluya puede diferir de la reportada aqui.

## Requisitos de hardware

- VRAM estimada: en FP32, aproximadamente 393 MB de pesos (0,8 GB de repositorio); en BF16 o FP16, la mitad del peso de los parametros, alrededor de 196 MB; una cuantizacion de 8 bits o 4 bits reduciria aun mas el footprint, aunque el autor no publica cifras concretas de cuantizacion.
- GPU recomendadas: por su tamano, cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente. Se ha evaluado en FP32, por lo que A100, H100, RTX 4090 o RTX 3090 ofrecen margen de sobra; tambien es viable en GPU integradas y Apple Silicon.
- Cabe en GPU de consumo sin restricciones practicas: RTX 3060, RTX 4060, GTX 1650 y similares; en CPU, la carga FP32 de 393 MB es asumible en equipos de escritorio y portatiles actuales.
- Opciones de despliegue: transformers con AutoModelForCausalLM y AutoTokenizer, ambos con trust_remote_code=True. La informacion proporcionada no menciona soporte de vLLM, llama.cpp, Ollama ni TGI; el autor indica que el modelo corre en PyTorch estandar sin extensiones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El contexto de 4.096 tokens y el esquema de capas repetidas implican un coste de computo superior al de un modelo convencional de 24 capas, pero no se publican mediciones.

## Comparativa con modelos similares

La informacion disponible no incluye comparaciones con modelos de terceros; solo con versiones anteriores de la misma familia. Se presenta esa comparativa interna:

| Modelo | Parametros | Contexto | Intelligence Index (3-bench) | ArithMark-3 | Licencia |
|---|---|---:|---:|---:|---|
| Kestrel | 98.099.890 | 4.096 | 26,45 | 42,00% | Apache 2.0 |
| Kestrel 1.1 | No disponible | No disponible | 28,45 | 45,30% | Apache 2.0 |
| Kestrel 1.5 | No disponible | No disponible | 30,46 | 62,50% | Apache 2.0 |
| Kestrel 1.6 | 98.099.890 | 4.096 | 31,67 | 62,70% | Apache 2.0 |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no un modelo de chat: no sigue instrucciones de forma fiable y no debe desplegarse directamente como asistente conversacional sin fine-tuning.
- Riesgo de alucinacion elevado: el autor advierte explicitamente de que el texto generado puede contener errores factuales.
- Solo ingles: el campo language esta limitado a en, por lo que su rendimiento en castellano no esta soportado ni evaluado.
- Contexto corto de 4.096 tokens: no apto para tareas de documentos largos, recuperacion extensa ni agentes con historial amplio sin estrategias de troceado.
- Rendimiento absoluto bajo en tareas de razonamiento: 34,04% en ARC-Challenge y 44,88% en HellaSwag son cifras propias de un modelo de menos de 100 millones de parametros, lejos de modelos de varios miles de millones.
- Requiere trust_remote_code=True: implica ejecutar codigo del autor en el entorno local; la model card recomienda revisar el codigo antes de habilitarlo.
- Disponibilidad limitada como referencia: 6 descargas y 2 likes en el momento de la ficha, pocos datos independientes de validacion fuera del autor.
- La licencia Apache 2.0 permite uso comercial y modificacion, pero no incluye garantias ni clausulas de seguridad sobre sesgos, que no se documentan en la informacion proporcionada.
- Posible discrepancia en las puntuaciones por la retencion de ArithMark-4 por parte del equipo del leaderboard.

## Enlaces

- Hugging Face: https://huggingface.co/Emergent-Knowledge/kestrel-1.6
- Kestrel 1.5: https://huggingface.co/Emergent-Knowledge/kestrel-1.5
- Kestrel 1.1: https://huggingface.co/Emergent-Knowledge/kestrel-1.1
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Paper Gated DeltaNet-2: https://arxiv.org/abs/2605.22791
- Paper Attention Residuals: https://arxiv.org/abs/2603.15031
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
