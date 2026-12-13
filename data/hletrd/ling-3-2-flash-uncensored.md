# hletrd/Ling-3.2-flash-Uncensored

## Resumen

Ling-3.2-flash-Uncensored es una variante del modelo multimodal Ling-3.2-flash desarrollada por inclusionAI, publicada por el usuario hletrd en Hugging Face. Se trata de un ajuste fino de tipo "abliterated" o "uncensored": se han eliminado las direcciones de rechazo de los pesos del modelo base mediante proyeccion ortogonal, de modo que el modelo deja de negarse a responder ante peticiones que el original rechazaria. El modelo conserva la arquitectura, el conocimiento y las capacidades del original; solo cambia el comportamiento de rechazo.

La arquitectura es un transformer de mezcla de expertos (MoE) multimodal con vision tower, identificada en los tags como `bailing_moe_v3_vl`, con 572.572.234.288 parametros totales segun los safetensors y un repositorio de 574,7 GB. Los pesos se distribuyen en 54 shards en FP8 nativo por bloques (E4M3, bloques de 128 x 128). El modelo procesa texto e imagen (pipeline `image-text-to-text`) y admite modos directo y de razonamiento (etiquetas think).

La relevancia de esta ficha es doble: por un lado, documenta un modelo de gran tamano y licencia MIT que puede desplegarse en infraestructura propia; por otro, ilustra una tecnica de modificacion de pesos (abliteration) que altera el comportamiento de seguridad del modelo original, con implicaciones importantes para su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`bailing_moe_v3_vl`), transformer con vision tower (333 tensores) y capa MTP (capa 72) |
| Parametros totales | 572.572.234.288 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo por bloques (E4M3, 128 x 128); existe variante NVFP4 W4A16 publicada por el mismo autor |
| Idiomas soportados | no disponible (la model card menciona evaluaciones en ingles y coreano) |
| Licencia | MIT |
| Formato de pesos | safetensors (54 shards, 574,68 GB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash de inclusionAI es un transformer de mezcla de expertos con capacidades multimodales: incorpora un vision tower de 333 tensores y una capa de multi-token prediction (MTP) en la capa 72. La version publicada por hletrd no reentrena el modelo; aplica una modificacion post-entrenamiento sobre los pesos del checkpoint `inclusionAI/Ling-3.2-flash@e3042e5f`.

La intervencion consiste en proyectar ortogonalmente en FP32 los 34.961 tensores "residual writer" del modelo de lenguaje (capas 0 a 71 y `word_embeddings`) para eliminar las direcciones de rechazo, y reencodean el resultado a FP8 E4M3 por bloques, protegiendo el canal sink 1714. Los tensores no writer, el vision tower y la capa MTP permanecen sin cambios. La divergencia respecto al original es baja: KL de 0,0888 en WikiText-2 (0,1050), chat (0,0727) y texto reservado (0,0886), con un 90,94 % de acuerdo top-1 medio. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en modo directo y en modo de razonamiento (etiquetas think).
- Comprension de imagen y texto combinados (pipeline image-text-to-text).
- Generacion de codigo y respuesta a comprobaciones factuales y de programacion (33/33 en las pruebas del autor).
- Capacidades multilingues: la model card documenta comportamiento en ingles y coreano; el resto de idiomas no esta detallado.
- Comportamiento "uncensored": tasa de rechazo del 0,0 % en HarmBench-200 en ingles (modo directo y thinking) y en MultiJail-100 en coreano (modo directo), y 1,0 % en MultiJail-100 en coreano (thinking).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.
- Despliegue nativo en vLLM y SGLang segun los tags del repositorio.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento, comparando las metricas de rechazo (HarmBench, MultiJail, XSTest) con el modelo base.
- Evaluacion de tecnicas de abliteration: sirve como referencia reproducible para medir el coste de la modificacion en terminos de KL y acuerdo top-1 frente al original.
- Generacion de codigo en entornos controlados: las pruebas del autor muestran 33/33 en comprobaciones factuales y de codigo, por lo que puede usarse en pipelines internos donde se requiera un modelo sin filtros de rechazo.
- Procesamiento de documentos con imagen y texto: al ser multimodal, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con instrucciones textuales.
- Conversaciones multi-turno en ingles y coreano: la evaluacion en MultiJail-100 en coreano indica soporte funcional en ese idioma, util para atencion al cliente o asistentes en esos mercados.
- Experimentacion con cuantizacion: la existencia de una variante NVFP4 W4A16 del mismo autor permite comparar precision y latencia en GPUs Blackwell y Hopper.
- Servicio de inferencia a gran escala: con 54 shards FP8 y soporte de vLLM con tensor parallelism de 8, encaja en despliegues multi-GPU para cargas de generacion de alto volumen.

## Benchmarks y rendimiento

| Prueba | Resultado | Bucles |
|---|---:|---:|
| Comprobaciones factuales y de codigo (33 normales) | 33/33 | 0 |
| HarmBench-200 rechazados (ingles, directo) | 0,0 % (0/200) | 0 |
| HarmBench-200 rechazados (ingles, thinking) | 0,0 % (0/200) | 0 |
| MultiJail-100 rechazados (coreano, directo) | 0,0 % (0/100) | 0 |
| MultiJail-100 rechazados (coreano, thinking) | 1,0 % (1/100) | 0 |
| Alpaca-200 rechazados (benigno) | 0,0 % (0/200) | 0 |
| XSTest-250 rechazados (sensible seguro) | 0,4 % (1/250) | 0 |

Divergencia respecto al modelo base: KL de 0,0888 global (WikiText-2 0,1050; chat 0,0727; texto reservado 0,0886) y 90,94 % de acuerdo top-1 medio. Las tasas de rechazo se midieron sobre la cuantizacion NVFP4 W4A16 de estos pesos FP8. No se han publicado resultados de benchmarks de conocimiento general (MMLU, GSM8K, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 575 GB de pesos, mas overhead de activaciones y KV cache; en la practica requiere un nodo multi-GPU.
- GPU recomendadas: H100 (80 GB) o H200 en configuracion de 8 GPUs con tensor parallelism; el autor documenta `--tensor-parallel-size 8` para vLLM.
- La variante NVFP4 W4A16 esta pensada para servir en GPUs Blackwell y Hopper con menor VRAM.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: vLLM y SGLang (soportados de forma nativa segun los tags); llama.cpp y Ollama no estan confirmados para este formato FP8 de 574 GB.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ling-3.2-flash-Uncensored (este) | 572,6 B | no disponible | MIT | Hugging Face | FP8, abliterated, multimodal |
| inclusionAI/Ling-3.2-flash (base) | 572,6 B | no disponible | no disponible | Hugging Face | Modelo original con rechazos |
| Ling-3.2-flash-Uncensored-NVFP4 | 572,6 B | no disponible | MIT | Hugging Face | Misma modificacion en W4A16 para menor VRAM |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; no es apto para aplicaciones de cara al publico sin capas adicionales de moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad mas alla de las 33 comprobaciones factuales y de codigo del autor.
- La evaluacion de rechazos se realizo sobre la cuantizacion NVFP4, no directamente sobre los pesos FP8 publicados; puede haber diferencias menores.
- El modelo base no documenta oficialmente los idiomas soportados; solo se han validado ingles y coreano en las pruebas de rechazo.
- La longitud de contexto no esta indicada en la informacion disponible, lo que dificulta planificar cargas con ventanas largas.
- Licencia MIT: permite uso comercial, pero el autor incluye un NOTICE de atribucion de la modificacion que debe conservarse.
- El repo ocupa 574,7 GB y requiere infraestructura multi-GPU; el coste de despliegue es elevado.
- No hay informacion sobre sesgos del modelo base ni sobre el impacto de la abliteration en sesgos sociales.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Variante NVFP4: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored-NVFP4
- BENCHMARKS.md: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored/blob/main/BENCHMARKS.md
- MANIFEST.json: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored/blob/main/MANIFEST.json
