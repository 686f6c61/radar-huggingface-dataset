# kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ

## Resumen

Qwen4-35B-A3B-chimachima-kaiPTQ es una coleccion de checkpoints cuantizados en GGUF de baja precision del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 32.036.228.992 parametros totales (segun metadatos del Hub) y una designacion comercial de 35B-A3B, lo que indica un modelo de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. La cuantizacion se ha realizado con la herramienta propietaria kaiPTQ de kaitchup, disenada para el runtime kaiLLM.

La relevancia de esta publicacion radica en que ofrece versiones de 8,00 GB, 9,92 GB, 11,92 GB y 15,92 GB en GPU (excluyendo embeddings y tablas auxiliares), lo que permite ejecutar un modelo MoE de gran tamano en GPUs de consumo con 12-16 GB de VRAM. Los checkpoints emplean codigos trellis kaiPTQ para los expertos enrutados, compensadores BF16 pequenos y formatos GGUF de precision mixta para las capas densas, con una tabla n-gram (Engram) de 11,52 GB empaquetada en el segundo shard.

El modelo se distribuye bajo licencia Apache 2.0, con 6.903 descargas y 9 likes en el momento de la consulta, y esta etiquetado como compatible con endpoints conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); el autor indica expertos enrutados y capas densas, sin detalle del numero de capas ni dimensiones |
| Parametros totales | 32.036.228.992 (metadatos del Hub); designacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S (formato GGUF); expertos con codigos trellis kaiPTQ y compensadores BF16; token_embd en BF16 sin cuantizar |
| Idiomas soportados | No disponible (los datos de evaluacion mencionan texto web en ingles y multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en layout de 2 shards; incluye mmproj-BF16.gguf (vision encoder, 0,90 GB) y MTP drafter Q8_0 opcional (2,01 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de Qwen, con 32.036 millones de parametros totales y una nomenclatura 35B-A3B que sugiere unos 3.000 millones de parametros activos por token. La model card no documenta el numero de capas, la dimension del modelo, la composicion del dataset de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco se detalla la longitud de contexto nativa ni el vocabulario.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion: los expertos enrutados usan codigos trellis kaiPTQ con pequenos compensadores en BF16, mientras que las capas densas emplean formatos GGUF de precision mixta ajustados de extremo a extremo contra el modelo BF16. El tensor token_embd.weight (1,02 GB) se mantiene sin cuantizar en BF16. Los checkpoints se empaquetan en el layout de dos shards de Unsloth: el shard 1 incluye el token_embd BF16 y un MTP Q8_0 integrado (0,92 GB), y el shard 2 incluye la tabla n-gram (Engram) IQ4_NL de 11,52 GB, intercambiable por Q5_1, Q8_0 o BF16. El encoder de vision (mmproj-BF16.gguf) y un drafter MTP independiente opcional se distribuyen por separado.

## Capacidades

- Generacion de texto conversacional y de instrucciones, segun el pipeline text-generation y la etiqueta conversational.
- Razonamiento y matemáticas: los benchmarks reportados incluyen GPQA Diamond, MMLU-Pro, SciCode y LiveCodeBench, lo que indica capacidad de razonamiento cientifico y resolucion de problemas.
- Generacion de codigo, incluyendo codigo de generacion de voxels 3D (evaluado en voxel-dev).
- Capacidad multimodal: el repositorio incluye un encoder de vision (mmproj-BF16.gguf, 0,90 GB), lo que sugiere soporte de entrada de imagenes.
- Decodificacion especulativa mediante un drafter MTP (Multi-Token Prediction) opcional en Q8_0.
- Capacidades agenticas: la evaluacion menciona "agentic S-Light" y "agentic coding", lo que indica soporte para flujos de varios pasos.
- Capacidades multilingues: la evaluacion incluye texto web en ingles y multilingue, aunque no se especifica la lista de idiomas.
- No se documenta explicitamente soporte de tool calling ni function calling en la model card.

## Casos de uso

- Despliegue en GPU de consumo: los checkpoints IQ2_XXS (8,00 GB) y IQ2_XS (9,92 GB) permiten ejecutar un MoE de 32.000 millones de parametros en GPUs con 12 GB de VRAM, como una RTX 3060 12GB o una RTX 4070, algo inviable con el modelo en BF16.
- Razonamiento cientifico y tecnico en local: el checkpoint Q3_K_S alcanza un 88,1% en GPQA Diamond, lo que lo hace adecuado para asistencia en preguntas de nivel doctoral en fisica, quimica y biologia en entornos sin conexion.
- Generacion de codigo en pipelines de desarrollo: los benchmarks LiveCodeBench y SciCode indican capacidad para tareas de programacion, y el formato GGUF permite integracion con llama.cpp o kaiLLM en herramientas de autocompletado local.
- Atencion al cliente automatizada: la etiqueta conversational y la naturaleza MoE (baja latencia por token al activar solo ~3B parametros) lo hacen apto para conversaciones multi-turno, siempre que el contexto nativo lo permita (dato no disponible).
- Analisis de imagenes en local: con el encoder de vision mmproj-BF16.gguf se puede procesar documentacion tecnica, capturas o diagramas en entornos con privacidad de datos.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden comparar los checkpoints chimachima con dondon, Unsloth UD-* e ISTA-DASLab GSQ-RCO usando las metricas KL@10 y EAR@10 publicadas, para estudiar el impacto de la cuantizacion en modelos MoE.
- Prototipado de agentes con decodificacion especulativa: el drafter MTP Q8_0 opcional (2,01 GB) permite acelerar la generacion en flujos agenticos de varios pasos, reduciendo la latencia en tareas de razonamiento extendido.

## Benchmarks y rendimiento

La model card publica evaluaciones held-out comparando los checkpoints chimachima con alternativas de dondon, Unsloth e ISTA-DASLab. Las metricas KL@10 y EAR@10 miden la concordancia con el modelo BF16 en razonamiento, codigo, matematicas, seguimiento de instrucciones, conversacion, libros y texto web en ingles y multilingue (hc2), razonamiento dificil y codigo agentico (hc2-L), y generacion de codigo de voxels 3D (voxel-dev), con KV cache BF16 y engram-BF16.

| Checkpoint | On-GPU GB | Shard 1 GB | hc2 KL@10 | hc2 EAR@10 | hc2-L EAR@10 | voxel-dev EAR@10 | GPQA Diamond (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| chimachima IQ2_XXS | 8,00 | 9,93 | 0,1957 | 85,81% | 85,21% | 87,80% | 80,6 |
| chimachima IQ2_XS | 9,92 | 11,85 | 0,2249 | 86,62% | 85,93% | 89,36% | 82,8 |
| chimachima Q2_K_S | 11,92 | 13,85 | 0,1530 | 89,21% | 88,49% | 91,85% | 85,4 |
| chimachima Q3_K_S | 15,92 | 17,85 | 0,0879 | 92,14% | 91,53% | 94,64% | 88,1 |
| dondon IQ2_XXS | 7,99 | 9,92 | 0,3170 | 81,15% | 80,73% | 85,18% | 73,2 |
| dondon IQ2_XS | 9,99 | 11,92 | 0,2160 | 84,83% | 84,36% | 88,95% | 81,8 |
| dondon Q2_K_S | 12,00 | 13,93 | 0,2176 | 86,37% | 85,71% | 90,63% | 88,1 |
| dondon Q3_K_S | 15,99 | 17,92 | 0,1046 | 90,57% | 89,97% | 93,83% | 87,4 |
| unsloth UD-IQ1_S | 8,97 | 9,75 | 0,3634 | 80,97% | 80,52% | 87,36% | 78,5 |
| unsloth UD-IQ2_XXS | 11,09 | 11,88 | 0,2524 | 84,69% | 84,06% | 90,11% | 83,8 |
| unsloth UD-IQ2_XS | 12,18 | 12,95 | 0,2170 | 86,08% | 85,45% | 91,16% | 86,6 |
| ISTA-DASLab GSQ-RCO-IQ2_S | 11,88 | 13,39 | 0,2612 | 85,39% | 84,62% | 90,66% | 87,6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte explicitamente de que los numeros deben verificarse de forma independiente antes de confiar en ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,00 GB (IQ2_XXS), 9,92 GB (IQ2_XS), 11,92 GB (Q2_K_S) y 15,92 GB (Q3_K_S) en GPU, excluyendo token_embd (1,02 GB BF16), la tabla Engram (11,52 GB IQ4_NL) y los pesos MTP.
- Tamano total en disco: el repositorio ocupa 231,0 GB, aunque cada checkpoint individual requiere descargar el shard 1 (9,93-17,85 GB) y el shard 2 (11,52 GB de Engram).
- GPU recomendadas: RTX 3060 12GB, RTX 4070, RTX 4080 o RTX 4090 para los checkpoints IQ2 y Q2_K_S; GPUs con 16-24 GB (RTX 4080/4090, A10, L4) para Q3_K_S. GPUs de datacenter (A100, H100) no son necesarias y estan sobredimensionadas para estos checkpoints.
- Cabe en GPU de consumo: si, los checkpoints IQ2_XXS, IQ2_XS y Q2_K_S caben en GPUs de 12-16 GB; Q3_K_S requiere al menos 16 GB.
- Opciones de despliegue: kaiLLM (runtime nativo de kaiPTQ) y llama.cpp (el autor recomienda el checkpoint dondon para llama.cpp nativo). No se menciona compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-chimachima-kaiPTQ | 32,04B totales (A3B) | No disponible | Apache 2.0 | GGUF (kaiPTQ) | Hugging Face, kaiLLM |
| Qwen4-35B-A3B-dondon-GGUF | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Hugging Face, llama.cpp nativo |
| Unsloth Qwen4-35B-A3B-GGUF (UD-*) | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Hugging Face |
| ISTA-DASLab GSQ-RCO | Mismo modelo base | No disponible | Apache 2.0 | GGUF | Hugging Face |

Las cuatro opciones son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que la comparativa relevante es de calidad frente a tamano. En el checkpoint de ~8 GB, chimachima IQ2_XXS obtiene un KL@10 de 0,1957 frente a 0,3170 de dondon IQ2_XXS y 0,3634 de Unsloth UD-IQ1_S, con un GPQA Diamond de 80,6% frente a 73,2% y 78,5% respectivamente. En ~12 GB, chimachima Q2_K_S logra un KL@10 de 0,1530 frente a 0,2176 de dondon Q2_K_S, aunque dondon obtiene un GPQA Diamond ligeramente superior (88,1% frente a 85,4%). En ~16 GB, chimachima Q3_K_S obtiene 0,0879 de KL@10 y 88,1% en GPQA Diamond, frente a 0,1046 y 87,4% de dondon Q3_K_S.

## Limitaciones y advertencias

- Riesgo de degradacion por cuantizacion: los checkpoints de 2 bits (IQ2_XXS, IQ2_XS) muestran una divergencia notable respecto al BF16 (KL@10 de 0,1957-0,2249), lo que puede afectar a tareas sensibles a la precision.
- Dependencia de runtime: los checkpoints estan disenados para kaiLLM; para llama.cpp nativo el autor remite a otra publicacion (dondon). No se garantiza compatibilidad con vLLM, TGI u Ollama.
- Dependencia de la tabla Engram: el shard 2 incluye una tabla n-gram de 11,52 GB que debe descargarse y cargarse; sin ella el modelo puede no funcionar correctamente.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser una cuantizacion del modelo base, hereda los sesgos de Qwen4-35B-A3B, que no se documentan aqui.
- Alucinacion: no se reportan tasas de alucinacion; el autor recomienda evaluar el modelo de forma independiente antes de confiar en los numeros publicados.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas no estan documentadas en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben cumplirse las obligaciones de atribucion y aviso de licencia; el modelo base Qwen4-35B-A3B puede tener condiciones adicionales no detalladas aqui.
- Caveat de produccion: los benchmarks publicados son evaluaciones de concordancia con BF16 (KL@10, EAR@10) y no sustitutos de evaluaciones de tarea final; el GPQA Diamond se reporta sin intervalo de confianza ni protocolo detallado.
- Repositorio de gran tamano: 231,0 GB en total, lo que exige planificar el almacenamiento y la descarga selectiva de shards.

## Enlaces

- Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint alternativo para llama.cpp (dondon): https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Runtime kaiLLM: https://github.com/the-kaitchup/kaiLLM
- Tabla Engram de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper de referencia (arxiv:2505.22988): https://arxiv.org/abs/2505.22988
- Paper de referencia (arxiv:2406.11235): https://arxiv.org/abs/2406.11235
