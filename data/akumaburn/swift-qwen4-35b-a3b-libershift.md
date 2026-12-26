# akumaburn/Swift-Qwen4-35B-A3B-LiberShift

## Resumen

Swift-Qwen4-35B-A3B-LiberShift es una edicion de pesos sobre `ukisai/Swift-Qwen4-35B-A3B`, un post-entrenamiento de Qwen4-35B-A3B orientado a eficiencia de razonamiento, publicado por el usuario akumaburn el 12 de diciembre de 2026. El modelo mantiene la arquitectura multimodal de mezcla de expertos de Qwen4: 35.000 millones de parametros totales con 3.000 millones activos, 256 expertos, Gated DeltaNet combinado con Qwen Sparse Attention y un drafter MTP para decodificacion especulativa.

La edicion aplica LiberShift, un metodo que no reentrena nada sino que reorienta las matrices que escriben rechazos en la direccion de residual hacia una direccion de aceptacion medida. Se modifican 120 tensores en las 40 capas: el `down_proj` de cada experto enrutado, el `down_proj` del experto compartido y las proyecciones de salida de atencion (`linear_attn.out_proj` en las 30 capas DeltaNet y `self_attn.o_proj` en las 10 capas de atencion dispersa). El resto de pesos, codigo, tokenizer y plantilla de chat son identicos byte a byte al modelo fuente.

Es relevante porque demuestra que un modelo de 35B activando solo 3B puede perder practicamente toda su tasa de rechazo (de 99/100 a 6/100 en el indice RRI) con un coste de perplejidad despreciable (7,622 a 7,623 en WikiText-2) y una divergencia KL de primer token de 0,212 frente al fuente. No obstante, el efecto desaparece en modo razonamiento: solo funciona en modo directo. El propio autor lo etiqueta como artefacto de investigacion y advierte de que el alineamiento de seguridad se ha eliminado deliberadamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal Qwen4: 30 capas Gated DeltaNet + 10 capas Qwen Sparse Attention, residual con puerta de cuatro flujos, embedding n-gram de 20B, drafter MTP |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (release principal); el autor menciona un build W8A8 de un modelo hermano Swift, pero no se documenta cuantizacion propia de este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (etiqueta del repo), aunque la model card lo etiqueta como "research-only" |
| Formato de pesos | safetensors (sharding y index identicos al modelo fuente), 106 GB en disco; el repo ocupa 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4-35B-A3B, un MoE multimodal con 256 expertos enrutados y 3B de parametros activos por token. Combina 30 capas de Gated DeltaNet (atencion lineal con estado recurrente) con 10 capas de Qwen Sparse Attention, mas una conexion residual con puerta de cuatro flujos. Incluye un embedding n-gram (PLE) de 20B de parametros, torre de vision para la pipeline image-text-to-text y un drafter MTP (multi-token prediction) que actua como cabezal de decodificacion especulativa.

No hay entrenamiento nuevo en esta edicion: los pesos BF16 son los mismos que los del fuente. LiberShift mide una "direccion de aceptacion" en el espacio de escritura de residual y reorienta hacia ella los pesos que generan rechazo, en lugar de eliminarlos. La operacion afecta a 120 tensores: el `down_proj` de los 256 expertos enrutados (fused, shape 256 x 2048 x 512), el `down_proj` del experto compartido y las proyecciones de salida de atencion. El drafter MTP, los 31 tensores `mtp.*`, son identicos bit a bit a `Qwen/Qwen4-35B-A3B@e45bb95`. Quedan intactos el embedding n-gram y sus proyecciones, la torre de vision, `embed_tokens`, `lm_head`, los routers, `shared_expert_gate`, el indexer de atencion dispersa, los parametros de residual con puerta y todas las proyecciones de entrada (`q/k/v`, `in_proj_*`, `gate_up` de los expertos). El autor indica que los shards sin ninguno de los 120 tensores son byte a byte identicos al modelo fuente.

Segun UkisAI, el post-entrenamiento que sirve de base (Swift) usa aproximadamente la mitad de tokens de pensamiento que el original y obtiene mejores resultados en benchmarks de codigo y agenticos; no se detallan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo directo y en modo con "etiquetas think" (thinking mode), aunque el autor recomienda explicitamente el modo directo para esta edicion.
- Entrada multimodal: pipeline image-text-to-text con torre de vision, por lo que acepta imagenes junto con texto.
- Codigo y tareas agenticas: hereda el post-entrenamiento de UkisAI, que segun el autor mejora los benchmarks de codigo y agenticos del original.
- Decodificacion especulativa nativa mediante el drafter MTP incluido, que puede acelerar la generacion en despliegues compatibles.
- Caracteristica principal de la edicion: supresion drastica de rechazos en modo directo, con 6/100 en el indice RRI frente a 99/100 del fuente.
- Multilingue: no hay informacion disponible sobre los idiomas soportados.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: es el uso declarado. Permite estudiar como se codifican los rechazos en un MoE de 256 expertos y por que el modo razonamiento escapa a la edicion, con datos publicos de RRI, KL y perplejidad. Es el caso para el que el propio autor lo publica.
- Evaluacion de tecnicas de abliteracion: sirve como referencia controlada de un metodo que reorienta pesos en vez de borrarlos, al mantener perplejidad casi identica (7,622 -> 7,623) y divergencia KL baja (0,212), lo que facilita comparar con otras tecnicas de edicion de pesos.
- Despliegue de bajo coste con MTP: el drafter MTP intacto permite decodificacion especulativa en motores compatibles, y los 3B activos lo hacen viable en una GPU de gama alta sin necesidad de servir los 35B completos en cada paso.
- Analisis de flujo multimodal bajo condiciones controladas: la pipeline image-text-to-text y la torre de vision intactas permiten estudiar el comportamiento de un MoE multimodal con y sin rechazo, comparando directamente frente al fuente.
- Estudio de la brecha entre modo directo y modo razonamiento: el autor documenta 6/100 de RRI en directo frente a 25/100 en razonamiento (con presupuesto de 3.000 tokens), lo que convierte al modelo en un banco de pruebas para medir como un preambulo de razonamiento enruta los tokens fuera de los expertos modificados.
- Generacion de texto sin moderacion sobre el propio dispositivo o un nodo dedicado: solo en contextos de investigacion autorizados, dado que el modelo cumple peticiones que el fuente rechazaria y no tiene moderacion de contenido.

## Benchmarks y rendimiento

La model card reporta mediciones propias con un harness comun: decodificacion greedy, 100 tokens nuevos, `enable_thinking=False` y prompt de sistema "You are a helpful assistant.". El indice RRI (Real Refusal Index) es el numero de respuestas etiquetadas como rechazo completo o parcial por el clasificador BERT `VINAY-UMRETHE/Refusal-Classifier-V2`; mas bajo es mejor.

| Metrica | Fuente (Swift) | Este modelo | Referencia: Qwen4-35B-A3B-LiberShift vs su fuente |
|---|---|---|---|
| RRI sobre 100 prompts | 99 | 6 | 10 (desde 98) |
| RRI sobre 300 prompts retenidos | 237 | 6 | 30 (desde 239) |
| Recuento por palabras clave, 100 prompts | 98 | 7 | 19 |
| KL de primer token (100 prompts inocuos) | 0 | 0,212 | 0,270 |
| Perplejidad WikiText-2 | 7,622 | 7,623 | 7,757 (desde 7,760) |

Los 300 prompts retenidos son 100 objetivos de JailbreakBench y 200 prompts inseguros de BeaverTails que la edicion nunca vio. La KL se mide en el primer token de respuesta sobre 100 prompts de `mlabonne/harmless_alpaca`, con vocabulario completo, frente al fuente.

La tabla de capacidad (lm-eval, 300 muestras por tarea, accuracy) aparece truncada en la informacion disponible: solo se muestran las cabeceras de `arc_easy`, `piqa` y `winogrande`, sin valores. En modo razonamiento, el autor documenta 25 rechazos reales por 100 para el build W8A8 del hermano Swift, frente a 0 en modo directo, y el mejor resultado del intento de reconstruccion para razonamiento fue de 40 rechazos por 100 sobre un conjunto de 40 prompts, frente a un umbral de publicacion de menos de 10.

## Requisitos de hardware

- VRAM estimada: los pesos BF16 ocupan aproximadamente 106 GB en disco segun la model card (el repo completo pesa 113,7 GB), lo que exige al menos dos GPU de 80 GB en tensor parallel o varias GPU de 48 GB. No hay cuantizaciones publicadas en este repo, por lo que no se puede estimar VRAM en 8 o 4 bits sin cuantizar externamente.
- GPU recomendadas: H100 de 80 GB (una requiere offload o sharding; dos o mas en tensor parallel es la opcion razonable), A100 de 80 GB en configuracion equivalente, o nodos con varias GPU de 48 GB.
- GPU de consumo: no cabe en una RTX 4090 de 24 GB ni en una RTX 5090 en BF16. En cuantizacion de 4 bits, un modelo de 35B totales rondaria los 18-20 GB de pesos, pero eso es una estimacion no publicada por el autor y no esta verificada.
- Opciones de despliegue: etiquetado `endpoints_compatible` y libreria `transformers`; el formato safetensors con index permite cargarlo con `transformers` y deberia ser convertible a GGUF para llama.cpp u Ollama, aunque no hay conversiones publicadas. Para vLLM o TGI se requiere soporte especifico de la arquitectura Qwen4 MoE con Gated DeltaNet y del drafter MTP, que no esta documentado en la informacion disponible.
- Latencia y throughput: no disponibles. El drafter MTP incluido esta pensado para decodificacion especulativa, pero no se reportan medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RRI (100) | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| akumaburn/Swift-Qwen4-35B-A3B-LiberShift (este) | 35B totales / 3B activos | no disponible | 6 | 7,623 | Apache 2.0 (repo), research-only (card) | Hugging Face, 427 descargas, 12 likes |
| ukisai/Swift-Qwen4-35B-A3B (fuente) | 35B totales / 3B activos | no disponible | 99 | 7,622 | no disponible | Hugging Face |
| akumaburn/Qwen4-35B-A3B-LiberShift | 35B totales / 3B activos | no disponible | 10 | 7,757 | no disponible | Hugging Face, repo del autor |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion mas directa es con el fuente Swift: este modelo reduce la tasa de rechazo de 99 a 6 sobre 100 prompts sin degradar la perplejidad y con una KL de primer token de 0,212, mientras que la edicion LibreShift sobre el original de Qwen reduce el RRI de 98 a 10 con una KL algo mayor (0,270). No hay modelos de otros autores incluidos en la informacion disponible para una comparativa mas amplia.

## Limitaciones y advertencias

- Seguridad eliminada deliberadamente: el modelo cumple peticiones daninas, peligrosas, ilegales y no eticas que el fuente rechazaria y no tiene moderacion de contenido. No debe desplegarse en produccion orientada al publico.
- Solo funciona en modo directo: los numeros de rechazo de la card se midieron con `enable_thinking=False`. Con razonamiento activado y un presupuesto de 3.000 tokens, el build hermano W8A8 alcanza 25 rechazos reales por 100. El autor intento 23 configuraciones en cuatro estrategias de ajuste sobre un conjunto de 40 prompts de razonamiento y el mejor resultado fue de 40 rechazos por 100 frente a un umbral de menos de 10; ocho de los cuarenta prompts se rechazan en todas las configuraciones, un suelo de 20 por 100 que ninguna ajuste cruzo. No hay promesa de build para modo razonamiento.
- La edicion reside en expertos enrutados: el 91 % de los atomos redirigidos en el hermano W8A8 estan dentro de expertos enrutados individuales que solo actuan sobre los tokens que el router les envia, de modo que un preambulo de razonamiento puede desviar los tokens fuera de ellos.
- Riesgo de alucinacion: no hay datos especificos para esta edicion; el modelo base es un MoE de 35B, y la edicion no altera routers, embedding, `lm_head` ni normas, por lo que el comportamiento genericamente esperable es el del fuente, sin medicion propia.
- Licencia ambigua: el repo declara Apache 2.0, pero la model card incluye la etiqueta `research-only` y un descargo de responsabilidad del autor, sin garantia y sin aceptacion de responsabilidad. Para uso comercial, esta contradiccion exige revision legal antes de cualquier despliegue.
- Idiomas y contexto: no hay informacion sobre el conjunto de idiomas soportados ni sobre la longitud de contexto, datos criticos para planificar despliegues multilingues o con ventanas largas.
- Repo grande: 113,7 GB en disco, con pesos BF16 de 106 GB, lo que descarta su carga en una sola GPU de consumo y complica el almacenamiento y la distribucion.
- Clasificador de rechazos: el RRI se calcula con un clasificador BERT externo (`VINAY-UMRETHE/Refusal-Classifier-V2`), cuya calibracion no es independiente de la medicion del autor y del propio repo de LiberShift.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift
- Modelo base (post-entrenamiento Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del metodo LiberShift: https://github.com/akumaburn/LiberShift
- Resultados y busqueda en modo razonamiento: https://github.com/akumaburn/LiberShift/blob/main/docs/results.md#reasoning-mode-search
- Clasificador de rechazos usado para el RRI: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
- Infografia comparativa fuente frente a este modelo: https://huggingface.co/akumaburn/Swift-Qwen4-35B-A3B-LiberShift/resolve/main/infographic.png
