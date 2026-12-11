# hawt-k/Huihui-Qwen3.8-27B-abliterated-GGUF

## Resumen

Huihui-Qwen3.8-27B-abliterated-GGUF es una version "abliterated" (sin mecanismos de rechazo) del modelo Qwen/Qwen3.8-27B, publicada por el usuario hawt-k a partir del trabajo original de huihui-ai. La tecnica de abliteration elimina las direcciones de activacion asociadas a las respuestas de rechazo mediante una implementacion basada en transformers, sin emplear TransformerLens, y se presenta como una prueba de concepto tosca. El modelo conserva la arquitectura del Qwen3.8-27B original, con 27.320.697.856 parametros totales, y anade capacidades multimodales de imagen-texto segun el pipeline declarado (image-text-to-text).

El repositorio se distribuye en formato GGUF y esta pensado para inferencia local con llama.cpp, CUDA y Metal, incluyendo variantes de cuantizacion muy agresivas (ternary, 2-bit) orientadas a ejecucion on-device. La model card documenta multiples series derivadas (UD, UD-DW, GSQ-RCO, Ternary, Swift, Underdog-Saluki y patch-unsloth), cada una con distintos grados de ablacion de capas: en algunos casos solo se abliteran las capas 22 a 52 (indexacion base 0), mientras que en la version UD se abliteran las capas 17 a 52 y en la version inicial se conservaron las 15 primeras capas sin ablacion.

La relevancia actual del modelo reside en su enfoque: ofrece una alternativa sin rechazos sobre un modelo de 27B con contexto declarado de hasta 1M tokens mediante rope-scaling yarn, y explora tecnicas de cuantizacion extrema (ternario, 2-bit) con kernels de atencion hibrida propios. Es un artefacto experimental mas que un modelo de produccion, y su model card lo presenta explicitamente como validacion y prueba de concepto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.8-27B; la model card menciona atencion hibrida (hybrid-attention) en las variantes Ternary |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens con rope-scaling yarn (contexto original declarado 262.144) |
| Tipos de cuantizacion | BF16, Q8_0, Q8_0_L, Q6_K, Q6_K_L, Q5_K, Q4_K, Q3_K, Q2_K, Q2_K_L, UD-IQ1_S, ternario (PTQ1 convertido a Q2_K/Q3_K) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para vision); el modelo base se distribuye tambien en safetensors |
| Tamano del repo | 865,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer de 27.320.697.856 parametros. La modificacion principal es la abliteration: se identifican y eliminan las direcciones de activacion responsables de las respuestas de rechazo, aplicando el procedimiento sobre pesos concretos (token_embd, output, ffn_down, ssm_out, attn_output). La model card indica que el proceso se implementa sin TransformerLens y que, en las versiones mas recientes, solo se abliteran determinadas capas (por ejemplo, capas 17 a 52 o 22 a 52) para preservar el rendimiento del modelo original. Las capas iniciales se mantienen sin ablacion y los modulos MTP y visual no se modifican.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset) ni si hubo RLHF o DPO. La model card menciona atencion hibrida en las variantes Ternary y kernels especificos de atencion ternaria alojados en un fork de llama.cpp (PrismML-Eng/llama.cpp), lo que implica que las versiones ternarias no funcionan con llama.cpp estandar. Tambien se describe un metodo de cuantizacion no estandar: los pesos objeto de ablacion se convierten a Q8_0 o BF16 en las variantes K_L y Q8_0_L respectivamente, por lo que los tamanos de archivo no siguen el orden habitual (Q2_K_L puede ser mayor que Q3_K o Q4_K).

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con modulo mmproj para vision en llama.cpp.
- Razonamiento y generacion de codigo heredados del modelo base Qwen3.8-27B.
- Soporte de contexto largo de hasta 1M tokens mediante rope-scaling yarn.
- Funcionamiento sin mecanismos de rechazo (uncensored) gracias a la abliteration.
- Inferencia en GPU (CUDA), Apple Silicon (Metal) y entornos on-device con cuantizaciones de 2 bits y ternarias.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de un LLM sin rechazos y comparar sus respuestas con las del Qwen3.8-27B original, util para analizar que direcciones de activacion codifican los rechazos.
- Procesamiento de documentos largos: con contexto de hasta 1M tokens y rope-scaling yarn, puede resumir o extraer informacion de expedientes, libros o repositorios de codigo extensos en una sola pasada.
- Analisis de imagenes con descripcion textual: el modulo mmproj permite alimentar capturas, diagramas o documentos escaneados y obtener descripciones o extraccion de datos en texto.
- Evaluacion de cuantizaciones extremas: las variantes ternarias y de 2 bits sirven para medir la degradacion de calidad frente a BF16 en tareas concretas, con kernels de atencion hibrida dedicados.
- Despliegue local en estaciones de trabajo: la version BF16 con dos RTX 6000 Pro y llama-server documentada en la model card permite montar un servidor de inferencia privado con contexto de 1M tokens.
- Experimentacion con tecnicas de patch: la serie patch-unsloth permite aplicar la ablacion sobre las cuantizaciones de unsloth/Qwen3.8-27B-GGUF, de UD-IQ1_S a BF16, para reutilizar pesos ya descargados y ahorrar almacenamiento.
- Pruebas de pipelines multimodales on-device: las variantes de bajo bit permiten ejecutar el modelo en hardware con VRAM limitada para prototipos de asistentes visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repo ocupa 865,3 GB en total por incluir todas las variantes. La version BF16 requiere aproximadamente 55 GB solo para pesos (27,3B parametros a 2 bytes), mas cache KV y modulo visual.
- Configuracion documentada: 2x RTX 6000 Pro para BF16 con contexto de 1M tokens, llama-server con -ngl 99, flash attention activada, cache K/V en BF16 y batch de 4096.
- GPU recomendadas: RTX 6000 Pro (documentada), A100/H100 por capacidad de VRAM para BF16; las variantes Q4_K, Q3_K y Q2_K reducen el requisito y pueden caber en GPUs consumer de 24 GB, aunque no se especifica en la informacion disponible.
- Cabe en GPU consumer: las cuantizaciones de 2 bits y ternarias estan orientadas a on-device, pero no se detalla el hardware minimo.
- Opciones de despliegue: llama.cpp (llama-server) para GGUF; las variantes ternarias requieren el fork PrismML-Eng/llama.cpp y no funcionan con llama.cpp estandar. vLLM, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.8-27B-abliterated-GGUF | 27,3B | hasta 1M (yarn) | apache-2.0 | GGUF | Sin rechazos, multimodal, cuantizaciones extremas |
| Qwen/Qwen3.8-27B (base) | 27,3B | 262.144 original | no disponible | safetensors | Modelo original con rechazos y sin ablacion |
| unsloth/Qwen3.8-27B-GGUF | 27,3B | no disponible | no disponible | GGUF | Cuantizaciones UD compatibles con el patch del repo |
| prism-ml/Ternary-Bonsai-2-27B-gguf | 27B | no disponible | no disponible | GGUF ternario | Origen de la serie Ternary, requiere fork de llama.cpp |

## Limitaciones y advertencias

- La abliteration es una prueba de concepto tosca segun la propia model card; puede degradar capacidades del modelo y no garantiza eliminar todos los rechazos.
- Al ser un modelo sin censura, puede generar contenido danino, ofensivo o ilegal; requiere filtros externos en cualquier despliegue real.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el contexto de 1M tokens puede aumentar la confusion si se introduce informacion irrelevante.
- Las variantes con ablacion parcial (capas 22-52 o 17-52) pueden presentar comportamientos inconsistentes entre capas ablacionadas y no ablacionadas.
- Las cuantizaciones ternarias y de 2 bits degradan la calidad y requieren software especifico (fork PrismML-Eng/llama.cpp); llama.cpp estandar no las ejecuta.
- El metodo de cuantizacion no estandar (Q2_K_L, Q8_0_L) altera los tamanos de archivo y puede confundir en la seleccion de variantes.
- No se especifican los idiomas soportados ni restricciones adicionales de la licencia apache-2.0 mas alla de las habituales.
- El repositorio es muy grande (865,3 GB) y las descargas y likes son cero, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/hawt-k/Huihui-Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio original de huihui-ai: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF
- Tecnica de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- Cuantizaciones unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Patch unsloth (README): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated-GGUF/tree/main/patch-unsloth
- Origen serie Ternary: https://huggingface.co/prism-ml/Ternary-Bonsai-2-27B-gguf
- Fork llama.cpp con kernels ternarios: https://github.com/PrismML-Eng/llama.cpp
- Origen serie GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- Origen serie Swift: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27B-GSQ-RCO-GGUF
- Origen serie Underdog-Saluki: https://huggingface.co/ConwayResearch/Underdog-Saluki-27B-1.0
