# MaskYuan/Q80T-Q122T-Preview

## Resumen

Q80T-Q122T-Preview es un repositorio de cuantizacion publicado por MaskYuan (bajo la linea QuantFirefly / Intrinsic Bits Research) que agrupa cuatro checkpoints derivados de modelos Qwen: Q80, Q122, Q80T y Q122T. El ID concreto de esta ficha corresponde al checkpoint Q122T, una version preliminar orientada a razonamiento ("thinking") construida a partir de Qwen3.5-122B-A10B. El problema que resuelve es el de hacer ejecutable un modelo MoE de gran tamano en una unica GPU comercial, manteniendo los expertos enrutados en memoria local mediante codificacion EXL3 en lugar de descargarlos dinamicamente.

La propuesta tecnica se basa en codificar las proyecciones gate, up y down de cada experto con los codigos trellis de EXL3, consiguiendo ratios de compresion de 6,35x a 7,85x frente a las mismas matrices en BF16. En Q122T se emplean 2,5 bits por peso enrutado de forma uniforme en todas las capas y una cache KV de 4 bits con una ventana de contexto de 262.144 tokens. El modelo base al que apunta la ficha es Qwen3.5-122B-A10B, lo que sugiere una arquitectura MoE con 122.000 millones de parametros totales y aproximadamente 10.000 millones activos por token, aunque el autor no desglosa esas cifras en la documentacion.

Es relevante ahora porque las evaluaciones publicadas muestran resultados de razonamiento cercanos al padre en BF16: a 32.768 tokens de salida, Q122T resuelve 1.212 de 1.441 problemas frente a 1.220 del BF16, una diferencia de -0,56 puntos porcentuales, con un tamano de repositorio de 121,3 GB y ejecucion en una RTX 4090 de 48 GB. La licencia Apache 2.0 facilita su adopcion, aunque el modelo es un preview con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con expertos enrutados cuantizados en EXL3 |
| Parametros totales | No disponible en la model card; el checkpoint deriva de Qwen3.5-122B-A10B |
| Parametros activos | No disponible en la model card; el nombre del modelo base sugiere ~10B activos |
| Longitud de contexto | 262.144 tokens (cache KV de 4 bits) |
| Tipos de cuantizacion | EXL3 trellis: 2,5 bits por peso enrutado uniforme en todas las capas; cache KV de 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (seis shards), ejecutable con ExLlamaV3 |

## Arquitectura y entrenamiento

Cada checkpoint es un modelo MoE con expertos enrutados almacenados en memoria de GPU: los parametros de gate, up y down de cada experto se codifican con los codigos trellis de EXL3 antes de la inferencia, de modo que el modelo lee los expertos seleccionados de su propia memoria cada vez que cambia la ruta. Segun la model card, en el caso de un modelo de 80B, un token usa 10 de 512 expertos enrutados por capa, y almacenar el conjunto completo en BF16 a lo largo de 48 capas ocuparia 154,62 GB; con EXL3 se reduce a 19,71 GB en Q80. Q122T aplica 2,5 bits a todos los expertos enrutados de cada capa, mientras que Q122 usa 4 bits en la primera capa, 3 en las tres siguientes y 2 en el resto, y Q80T emplea 2,5 bits en las cuatro primeras y cuatro ultimas capas y 2 en las 40 centrales.

En Q122T el adaptador de salida de rango 16 necesario para Q80T queda ya fusionado dentro de los seis shards. Los checkpoints de la familia Q80/Q122 combinan cache KV de 2 o 3 bits con escalado YaRN sobre la ventana base de 262.144 tokens; Q122 usa un factor YaRN de 6x, Q80 de 3,25x. Los dos checkpoints "T" (thinking) emplean cache KV de 4 bits y una ventana de 262.144 tokens. La model card no documenta el numero de tokens de entrenamiento, la composicion del dataset ni tecnicas de RLHF o DPO, ya que este repositorio se centra en cuantizacion e inferencia acelerada y no en el entrenamiento del modelo base.

## Capacidades

- Generacion de texto y razonamiento: los checkpoints T estan orientados explicita­mente a modo "thinking", con etiquetas think segun la model card.
- Contexto largo: ventana de 262.144 tokens con cache KV cuantizada; Q122 recupera un objetivo en 1.572.352 tokens de entrada sobre una L40S, y Q122T amplia la ventana mas alla de los 64K de salida observados en las pruebas.
- Respuestas con salida extensa: evaluado con un limite de salida de 32.768 tokens, 48K y 64K.
- Recuperacion multi-clave y manejo de entrada muy larga: mejora en multi-key retrieval que compensa perdidas en agregacion de palabras y seguimiento de variables en RULER.
- Razonamiento matematico y de problemas generales: 1.212 de 1.441 problemas resueltos en la evaluacion de thinking, con 2 problemas de programacion adicionales resueltos a 64K.
- Ejecucion en una unica GPU comercial: todos los expertos enrutados permanecen en memoria local.
- Instrucciones y conversacion: el modelo base Qwen3-Next-80B-A3B-Instruct apunta a formato instruct, aunque la model card no detalla parametros de chat template.
- Idiomas: no disponible.
- Tool calling y function calling: no documentado explicitamente; no disponible.
- Vision y audio: no disponibles.
- Modo agente multi-paso: no documentado de forma explicita; no disponible.

## Casos de uso

- Analisis de documentos de cientos de miles de tokens en una GPU unica: la ventana de 262.144 tokens con cache KV de 4 bits, mas la capacidad de recuperar un objetivo en 1.572.352 tokens en Q122, permite procesar libros completos, bases de codigo o registros de auditoria en una RTX 4090 de 48 GB o una L40S.
- Razonamiento complejo con salida estructurada larga: los checkpoints T estan pensados para problemas que requieren cadenas de razonamiento de decenas de miles de tokens, con 1.094/1.212 problemas resueltos segun Q80T/Q122T a 32.768 tokens de salida.
- Despliegue económico en una unica GPU comercial: al mantener todos los expertos enrutados en memoria local y sumar un factor de compresion de 6,35x a 7,85x respecto a BF16, se evita el coste de un nodo multi-GPU o una instancia de H100.
- Servicio de inferencia multi-cliente con throughput alto: en una RTX 4090 de 48 GB, Q122 alcanza 660,84 tok/s de decodificacion agregada en 64 peticiones con prompts y salidas de 256 tokens, y 604,52 tok/s de extremo a extremo, lo que encaja en un servidor de desarrollo o una prueba de carga interna.
- Evaluacion de codigo asistido en el editor: la model card reporta la resolucion de problemas de programacion adicionales a 64K, lo que resulta util para asistentes de completado y revision de parches con contexto de repositorio muy larga.
- Sumarizacion y extraccion de datos sobre corpus regulatorios o financieros: los documentos extensos requieren recuperacion multi-clave, capacidad en la que Q122 gana terreno frente al BF16.
- Motor de busqueda interno con reranking generativo: el modelo puede usarse como evaluador de relevancia sobre fragmentos largos, ya que la cuantizacion permite co-locar en GPU el modelo y la cache a gran escala.

## Benchmarks y rendimiento

| Evaluacion | Q80 | Q122 | Q80T | Q122T | BF16 |
|---|---|---|---|---|---|
| Recuperacion de objetivo a N tokens de entrada | 851.944 tokens (RTX 4090) | 1.572.352 tokens (L40S) | no disponible | no disponible | no disponible |
| RULER 13 tareas a 512K | no disponible | 79,74 % | no disponible | no disponible | 81,15 % (H100 sharded) |
| Razonamiento, limite de salida 32.768 tokens | no disponible | no disponible | 1.094/1.441 | 1.212/1.441 | 1.133 (padre de Q80T) y 1.220 (padre de Q122T) |
| Diferencia vs BF16 (puntos porcentuales) | no disponible | no disponible | -2,71 | -0,56 | referencia |
| Salida a 48K | no disponible | no disponible | +10 frente a 32.768 | +10 frente a 32.768 | no disponible |
| Salida a 64K | no disponible | no disponible | total sin cambios | +2 problemas de programacion | no disponible |

Throughput medido en una RTX 4090 de 48 GB con ExLlamaV3 1.7.0, prompts de 1.024 tokens y salidas de 256 tokens:

| Modelo | GPU | KV · concurrencia · rq | Wall (tok/s) | Decode (tok/s) | Span (tok/s) |
|---|---|---|---|---|---|
| Q80 | RTX 4090 48 GB | Q2 · 24 · — | 588,75 | — | 1.066,65 |
| Q80T | RTX 4090 48 GB | Q2 · 24 · — | 573,19 | — | 1.028,15 |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 2048 | 407,41 | 487,58 | — |
| Q122 | RTX 4090 48 GB | Q2 · 64 · 4096 | 407,53 | 484,43 | — |
| Q122T | RTX 4090 48 GB | Q2 · 48 · 2048 | 365,90 | 433,07 | — |
| Q122 | L40S 45 GB | Q2 · 48 · 4096 | 365,50 | 428,00 | — |

No se han publicado resultados individuales de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 121,3 GB en total, pero la model card indica que Q80 usa 19,71 GB de expertos enrutados y Q80T 20,51 GB; el resto de pesos (atención, embeddings, adaptadores) suma el total. El checkpoint Q122T esta dimensionado para caber en una RTX 4090 de 48 GB.
- GPU recomendadas: RTX 4090 de 48 GB (donde esta medido el throughput) y L40S de 45 GB; el modelo base BF16 se evalua en H100 con particiones (sharded).
- Cabe en GPU de consumidor: si, en la RTX 4090 de 48 GB para la variante EXL3; no en una 4090 de 24 GB segun los datos disponibles.
- Opciones de despliegue: ExLlamaV3 1.7.0 (el runtime de referencia para los pesos EXL3); el repo incluye un demo en `release/demo.py` que gestiona el adaptador de Q80T y el checkpoint fusionado de Q122T. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentacion disponible.
- Latencia y throughput: Q122T en RTX 4090 48 GB y 48 peticiones concurrentes alcanza 365,90 tok/s (wall) y 433,07 tok/s de decodificacion; Q80 alcanza 588,75 tok/s con 24 concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Q122T (este repo) | Derivado de 122B-A10B | 262.144 tokens, cache KV de 4 bits | 1.212/1.441 problemas a 32.768 tokens de salida; 407,53 tok/s wall en RTX 4090 48 GB | Apache 2.0 | Hugging Face, 121,3 GB, 0 descargas |
| Q80T (mismo repo) | Derivado de 80B-A3B | 262.144 tokens, cache KV de 4 bits | 1.094/1.441; 573,19 tok/s wall en RTX 4090 48 GB | Apache 2.0 | Mismo repo, con adaptador rank-16 en `head/` |
| Q122 (mismo repo, no thinking) | Derivado de 122B-A10B | 262.144 tokens, YaRN 6x | 79,74 % en RULER 13 tareas a 512K frente a 81,15 % BF16; 660,84 tok/s decode agregado | Apache 2.0 | Mismo repo, shards |
| Qwen3.5-122B-A10B (modelo base) | ~122B totales, ~10B activos | No disponible en la informacion | 1.220 problemas a 32.768 tokens; 81,15 % en RULER 512K | No disponible en la informacion | Referenciado como modelo base |
| FreeQuant-FP8 dinámico / EXL3 oficial de Qwen | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |

La comparativa se limita a los cuatro checkpoints del propio repositorio porque la informacion proporcionada no describe modelos externos comparables con cifras verificables.

## Limitaciones y advertencias

- Es un preview: los checkpoints Q80T y Q122T estan etiquetados como "Preview" y el repositorio tiene 0 descargas y 0 likes, por lo que la validacion externa es practicamente inexistente.
- Dependencia de runtime: los pesos ESTAN codificados en EXL3 y solo son ejecutables con ExLlamaV3; no hay pesos en safetensors estandar, GGUF ni vLLM desplegables directamente. El checkpoint Q80T exige ademas su adaptador rank-16 en `head/`.
- Perdida frente al BF16 documentada: -0,56 puntos porcentuales en Q122T y -2,71 en Q80T a 32.768 tokens de salida; en RULER a 512K, Q122 cae de 81,15 % a 79,74 %.
- Riesgo de alucinacion: no documentado de forma especifica, pero los modelos base Qwen y los checkpoints cuantizados presentan ese riesgo; la cuantizacion a 2,5 bits puede degradar tareas no cubiertas por las evaluaciones publicadas.
- Idiomas soportados: la model card no los especifica; solo el README y las notas estan disponibles en ingles y chino, pero eso no implica que el modelo haya sido validado para ninguno de ellos.
- Licencia: Apache 2.0, por lo que no hay restricciones explicitas para uso comercial siempre que se respete la atribucion, pero el codigo de EXL3 puede tener sus propias condiciones (no verificables en la informacion disponible).
- Datos de evaluacion parciales: faltan resultados por modelo individual de Q80, Q122 y de los checkpoints T en RULER 512K, y no hay MMLU, HumanEval ni GSM8K.
- Constructor: MaskYuan, no Intrinsic Bits Research; el repositorio principal referenciado es `IntrinsicBitsResearch/QuantFirefly`, lo que puede reflejar que el usuario MaskYuan es solo un espejo o contribuidor y no el equipo que presenta los resultados.
- Tamano del repositorio: 121,3 GB, lo que condiciona el ancho de banda y el almacenamiento en entornos on-premise.

## Enlaces

- Hugging Face: https://huggingface.co/MaskYuan/Q80T-Q122T-Preview
- Repositorio principal de la familia: https://huggingface.co/IntrinsicBitsResearch/QuantFirefly
- ExLlamaV3 y documentacion EXL3: https://github.com/turboderp-org/exllamav3/blob/master/doc/exl3.md
- Graficos interactivos de throughput: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/?lang=en#bench
- Informe tecnico bilingue: https://kelvinfkr.github.io/IntrinsicBitsResearch-QuantFirefly/report.pdf?v=1219
- README de contexto largo (ingles): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.md
- README de contexto largo (chino): https://huggingface.co/IntrinsicBitsResearch/QuantFirefly/blob/main/long-context/README.zh.md
- Modelo base Qwen3.5-122B-A10B: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Modelo base Qwen3-Next-80B-A3B-Instruct: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Repositorio de demostracion referenciado: `release/demo.py` inside the repo
