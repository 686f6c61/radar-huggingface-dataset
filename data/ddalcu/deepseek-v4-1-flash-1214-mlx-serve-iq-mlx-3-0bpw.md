# ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-iQ-MLX-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por DeepSeek y publicado en Hugging Face bajo el identificador `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Esta ficha cubre la cuantizacion **iQ-MLX-3.0bpw** realizada por el usuario ddalcu para el runtime `mlx-serve` (y compatible con oMLX), pensada para ejecutarse en Macs con 256 GB de memoria unificada. El modelo base tiene 61.773.638.354 parametros en el checkpoint de pesos completos y una ventana de contexto nativa de 1.048.576 tokens.

La arquitectura es un transformer MoE con 40 capas, 384 expertos enrutados (6 activos por token) mas un experto compartido, hyper-connections de 4 flujos (4 x 5120), atencion dispersa comprimida con indexer y embeddings n-gram de tipo Engram en las capas 1 y 14. El checkpoint incluye ademas las etapas de borrador DSpark para decodificacion especulativa (activada por defecto) y la torre de vision de la release.

La relevancia de esta ficha concreta es que demuestra que un modelo de ~62.000 millones de parametros con contexto de 1M puede ejecutarse en hardware de consumo de gama alta (Apple Silicon de 256 GB) con una perdida de calidad medida y cuantificada frente al checkpoint original, lo que interesa a desarrolladores que necesitan evaluar el compromiso entre memoria, velocidad y fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con hyper-connections (4 flujos), atencion dispersa comprimida, Engram n-gram embeddings y etapas DSpark de decodificacion especulativa |
| Parametros totales | 61.773.638.354 (metadatos del Hub) |
| Parametros activos | No disponible en la informacion proporcionada (384 expertos enrutados, 6 activos por token, mas un experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M, nativo) |
| Tipos de cuantizacion | GPTQ 2/3-bit en expertos enrutados (3,00 bpw efectivo, escalas incluidas); trunk de atencion, experto compartido y Engram en 6-bit g64; `wo_a`, `indexer.wq_b`, trunk DSpark, `embed_tokens` y `lm_head` sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados, de los cuales se activan 6 por token, mas un experto compartido. Sobre ese trunk se anaden cuatro elementos diferenciales: hyper-connections con un residual de 4 flujos de 5120 dimensiones mezclados por bloque mediante un split normalizado con Sinkhorn (la atencion colapsa los flujos con la mezcla FFN de la capa anterior y la cabeza con la ultima mezcla FFN); atencion dispersa comprimida, donde cada capa lee una ventana de 128 tokens mas los 512 mejores bloques comprimidos seleccionados por un indexer pequeno, con K/V y claves del indexer compartidas entre capas; embeddings n-gram Engram, que en las capas 1 y 14 realizan busquedas hash de n-gramas (hasta 4) en tablas de aproximadamente 384 millones de filas cada una (8 cabezas x 256 dimensiones), con coste en bytes leidos y no en computo; y DSpark, tres etapas de borrador en paralelo por bloques (bloques de 5 tokens) incluidas en el checkpoint para decodificacion especulativa.

Esta cuantizacion concreta aplica GPTQ sobre Hessianas recogidas de las propias activaciones del checkpoint 1214. Los expertos enrutados quedan en 3,00 bpw efectivo y el trunk (atencion, experto compartido y proyecciones Engram) en 6-bit g64. La model card no proporciona datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Respecto a la version 1017, la arquitectura, `config.json` y tokenizer son identicos, pero los pesos son nuevos (incluidas las tablas Engram) y el chat template cambia: los resultados de herramientas enviados como bloques de contenido permanecen como bloques en lugar de unirse en texto, los mensajes de asistente pueden llevar `content_blocks` y un bloque de texto con el marcador de imagen es ahora un error.

## Capacidades

- Generacion de texto en ingles y chino, con soporte de razonamiento, codigo, matematicas y conocimiento general.
- Capacidades de agente y razonamiento multi-paso, con categorias de evaluacion dedicadas a agentes, herramientas y razonamiento en la model card.
- Soporte de tool calling y function calling, con un chat template actualizado que preserva los resultados de herramientas como bloques de contenido.
- Capacidades multimodales: el pack incluye la torre de vision de la release y el chat template gestiona marcadores de imagen.
- Modo de decodificacion especulativa DSpark activado por defecto, con etapas de borrador incluidas en el checkpoint.
- Contexto largo nativo de 1.048.576 tokens, con evaluaciones especificas para la categoria "long".
- Multilingue limitado a ingles y chino.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interaccion sin truncar, y con soporte de tool calling para consultar sistemas internos.
- Agentes autonomos de varios pasos: las categorias de evaluacion "agent" y "tools" de la model card indican que el modelo esta entrenado para encadenar llamadas a herramientas; puede integrarse en bucles de planificacion-ejecucion donde cada paso invoca APIs externas.
- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o resolucion de incidencias, con la ventaja de que el pack ocupa 205 GiB residentes y cabe en un Mac de 256 GB.
- Analisis de documentos largos: con 1M tokens de contexto puede procesar libros completos, expedientes o bases de codigo extensas en una sola pasada, sin necesidad de chunking ni recuperacion.
- Asistentes de investigacion con razonamiento: la categoria "reasoning" de las evaluaciones (KLD de 0,014 en Eval-B) sugiere buen comportamiento en tareas de razonamiento encadenado, util para analisis tecnico y cientifico.
- Despliegue local en Apple Silicon: gracias a la cuantizacion 3,0 bpw y al offload de las tablas Engram a SSD, el modelo puede ejecutarse en un Mac de 256 GB con 143,1 tok/s de decodificacion, lo que lo hace viable para prototipado y desarrollo sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el pack sirve como referencia para medir el impacto de la cuantizacion GPTQ en un MoE de 62.000 millones de parametros, con metricas KLD y top-1 publicadas frente al checkpoint lossless.

## Benchmarks y rendimiento

La model card publica evaluaciones de fidelidad frente al checkpoint original (Lossless, repack bit-exacto de los expertos FP4 y trunk FP8) sobre dos conjuntos de 46 ventanas de 2.048 tokens cada uno (11.776 posiciones puntuadas por conjunto), medidas con KLD sobre el vocabulario completo de 129.280 tokens y top-1 greedy.

| Metrica | Eval-B (chat, agente, codigo, herramientas, razonamiento, multilingue) | Eval-C (texto 1214) |
|---|---|---|
| KLD total | 0,1025 | 0,0989 |
| KLD assistant | 0,0228 | 0,0410 |
| KLD agent | 0,213 | 0,183 |
| KLD code | 0,043 | 0,030 |
| KLD tools | 0,043 | 0,101 |
| KLD reasoning | 0,014 | 0,025 |
| KLD chat | 0,059 | no disponible |
| KLD multilingual | 0,065 | no disponible |
| KLD design | no disponible | 0,022 |
| KLD know | no disponible | 0,096 |
| KLD long | no disponible | 0,073 |
| KLD multi | no disponible | 0,096 |
| KLD mediana | 0,00373 (p99 1,899) | 0,00809 (p99 1,818) |
| Perplejidad | 3,6022 vs 3,5485 original (+1,5%) | 3,4363 vs 3,3444 original (+2,7%) |
| Top-1 total | 92,78% | 91,34% |
| Top-1 assistant | 94,86% | 93,18% |

Rendimiento medido en un M5 Ultra de 256 GB con `mlx-serve`:

| Metrica | Valor |
|---|---|
| Throughput de decodificacion (DSpark activado) | 143,1 tok/s (rango 140,7-150,3; sostenido 145,3 tok/s) |
| Decodificacion plana (R=1, sin DSpark) | 13,66 ms/paso (~73,2 tok/s) |
| Tiempo hasta el primer token | 174 ms (174-175) |
| Prefill, prompt repetido de 8,8k | 5.692 tok/s (5.688-5.703) |
| Prefill, texto no visto de ~6,8k | 2.778 tok/s (2.768-2.790) |
| Decodificacion concurrente x4 / x6 | 173,0 / 192,2 tok/s totales |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria residente: 205 GiB (204,8 GiB medidos) para este pack; la descarga ocupa 423 GB e incluye 189 GiB / 203 GB de tablas Engram que se leen desde SSD por token y no residen en RAM.
- Espacio libre necesario en disco: aproximadamente 215 GB en el SSD interno durante la carga.
- Hardware objetivo: Mac con 256 GB de memoria unificada (Apple Silicon); el pack Lossless alternativo requiere 288 GiB residentes y 477 GB de descarga, para Mac de 512 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el pack esta cuantizado en formato MLX y orientado a Apple Silicon.
- Opciones de despliegue: `mlx-serve` (comando `mlx-serve --model ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-iQ-MLX-3.0bpw --serve`) y oMLX (activando Engram SSD offload; sin el, oMLX carga los 189 GiB de tablas Engram en RAM).
- Recomendacion de almacenamiento: mantener el modelo en el SSD interno; en un disco externo se midio una perdida de aproximadamente el 27% en prefill.
- Latencia y throughput: 174 ms hasta el primer token, 143,1 tok/s de decodificacion con DSpark, 5.692 tok/s de prefill en prompt repetido de 8,8k y 2.778 tok/s en texto no visto de ~6,8k (M5 Ultra de 256 GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 iQ-MLX-3.0bpw (este pack) | 61.773.638.354 | 1.048.576 | MIT | Hugging Face, mlx-serve y oMLX | 205 GiB residentes, 423 GB de descarga; KLD 0,1025 en Eval-B |
| DeepSeek-V4.1-Flash-1214 MLX-Serve-Lossless | 61.773.638.354 | 1.048.576 | MIT | Hugging Face | 288 GiB residentes, 477 GB de descarga; repack bit-exacto de expertos FP4 y trunk FP8 |
| DeepSeek-V4.1-Flash-1214 (original) | 61.773.638.354 | 1.048.576 | MIT (segun el pack) | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) | Checkpoint de referencia en FP4/FP8; requiere hardware distinto a Apple Silicon |

No se dispone de datos de otros modelos comparables (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3,00 bpw efectivo introduce una degradacion medible: perplejidad +1,5% en Eval-B y +2,7% en Eval-C, con KLD total de 0,1025 y 0,0989 respectivamente; la categoria "agent" es la mas afectada (KLD 0,213 en Eval-B).
- El modelo solo soporta ingles y chino; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion en la informacion disponible.
- Sesgos conocidos: no se han documentado sesgos en la informacion proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` no se detalla en la informacion disponible y conviene verificarla antes de produccion.
- El pack esta atado al runtime MLX (`mlx-serve` y oMLX); no es directamente utilizable en vLLM, llama.cpp, Ollama o TGI.
- Las tablas Engram (189 GiB) se leen desde SSD por token; un disco externo penaliza el prefill aproximadamente un 27%, y en oMLX es obligatorio activar Engram SSD offload para evitar cargarlas en RAM.
- La carga requiere aproximadamente 215 GB libres; es necesario cerrar aplicaciones grandes antes de cargar el modelo.
- El chat template cambio en la version 1214: un bloque de texto con el marcador de imagen es ahora un error, y los resultados de herramientas como bloques de contenido no se unen en texto; las integraciones existentes deben adaptarse.
- El modelo base es de diciembre de 2026 (fechas de creacion y actualizacion del repo: 2026-12-16); el pack tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validacion comunitaria es minima.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-iQ-MLX-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack Lossless de referencia: https://huggingface.co/ddalcu/DeepSeek-V4.1-Flash-1214-MLX-Serve-Lossless
- Runtime mlx-serve: https://mlxserve.com
