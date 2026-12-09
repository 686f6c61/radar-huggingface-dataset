# hletrd/Qwen3.5-4B-Uncensored-GGUF

## Resumen

Qwen3.5-4B-Uncensored-GGUF es una distribucion cuantizada en formato GGUF del modelo Qwen/Qwen3.5-4B, publicada por el usuario hletrd. El modelo base es un transformer multimodal de 4.205.751.296 parametros (aproximadamente 4,2 mil millones) desarrollado por el equipo Qwen de Alibaba, orientado a tareas de imagen-a-texto y conversacion. Esta version aplica una tecnica de "abliteration": se elimina una direccion de rechazo por capa de los pesos que escriben en el flujo residual, con el objetivo de reducir la tasa de respuestas negativas ante peticiones consideradas sensibles.

La relevancia de esta ficha radica en que combina dos aspectos poco habituales: por un lado, un modelo multimodal de tamano compacto (4B) que cabe en GPUs de consumo; por otro, una modificacion de pesos que altera el comportamiento de seguridad del modelo original. El autor reporta que la tasa de rechazo en HarmBench-200 pasa del 96,0 % en el modelo original al 0,0 % en la version modificada, manteniendo el 0,0 % en Alpaca-100. La licencia declarada es Apache-2.0, heredada del modelo base.

El repositorio incluye cinco cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M e IQ4_XS) mas una importance matrix, con un tamano total de 16,3 GB. La cuantizacion mas pequena, IQ4_XS, ocupa 2,55 GB, lo que permite su despliegue en GPUs consumer con 4 GB o mas de VRAM. El modelo esta pensado para ejecutarse con llama.cpp y es compatible con endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles de capas y atencion no disponibles |
| Parametros totales | 4.205.751.296 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.5-4B es un transformer multimodal de 4,2B parametros disenado para tareas de imagen-a-texto, segun la etiqueta de pipeline del repositorio. No se dispone en la informacion proporcionada de detalles sobre el numero de capas, la dimension oculta, el mecanismo de atencion ni la composicion del dataset de entrenamiento del modelo original. Tampoco se indica si el entrenamiento incluyo RLHF, DPO u otras fases de alineacion.

La modificacion aplicada por hletrd consiste en eliminar una direccion de rechazo por capa de los pesos que escriben en el flujo residual. Segun la model card, se elimina una direccion proyectada sobre la media de peticiones inocuas por capa, con 46 canales de norma alta puestos a cero en las capas 6 a 27 (escala 0,9, 44 tensores). Los embeddings y la cabeza del modelo de lenguaje no se modifican. La cuantizacion se realizo con una importance matrix propia (archivo .imatrix de 6,26 MB) y se publicaron cinco variantes con distintos niveles de compresion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite entrada de imagenes junto a prompts textuales.
- Razonamiento y respuesta a instrucciones heredadas del modelo base Qwen3.5-4B.
- Comportamiento "uncensored": la tasa de rechazo medida en HarmBench-200 es del 0,0 %, frente al 96,0 % del modelo original.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp con soporte de plantillas Jinja (--jinja).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes o modo thinking en la documentacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo, comparando las tasas de rechazo del original (96,0 % en HarmBench-200) con las de la version modificada (0,0 %).
- Despliegue local en equipos de desarrollo: con la cuantizacion IQ4_XS (2,55 GB) el modelo cabe en GPUs consumer de 4 GB de VRAM, lo que facilita pruebas offline sin depender de APIs externas.
- Prototipado de aplicaciones multimodales: al aceptar entrada de imagen y texto, sirve para experimentar con pipelines de vision-lenguaje en entornos con recursos limitados.
- Generacion de contenido creativo sin filtros: util para proyectos de escritura, guiones o narrativa donde se requiere evitar rechazos del modelo base, siempre con supervision humana.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas de divergencia KL y acuerdo top-1 frente al BF16 original, lo que permite seleccionar la variante adecuada segun el equilibrio tamano-calidad (por ejemplo, Q4_K_M con KL de 0,0233 y top-1 del 92,96 %).
- Educacion y demostraciones tecnicas: la ejecucion con llama-cli y una unica linea de comando simplifica talleres y demos sobre cuantizacion y modificacion de pesos.
- Analisis de sesgos y contenido danino en entornos controlados: al eliminar los rechazos, el modelo puede emplearse para generar conjuntos de datos de prueba sobre los que entrenar clasificadores de seguridad.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking off, decodificacion greedy, 96 tokens) sobre HarmBench (200 prompts) y Alpaca (100 prompts):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3.5-4B) | 96,0 % | 0,0 % |
| Uncensored BF16 (pl-mid-a09) | 0,0 % | 0,0 % |

Divergencia KL media y acuerdo top-1 frente a los pesos BF16 originales de Qwen/Qwen3.5-4B en fragmentos de 512 tokens:

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,48 GB | 0,0026 | 97,94 % | 0,0021 | 97,66 % |
| Q6_K | 3,46 GB | 0,0055 | 96,72 % | 0,0047 | 96,46 % |
| Q5_K_M | 3,09 GB | 0,0085 | 95,71 % | 0,0078 | 95,17 % |
| Q4_K_M | 2,74 GB | 0,0233 | 92,96 % | 0,0234 | 92,53 % |
| IQ4_XS | 2,55 GB | 0,0320 | 91,60 % | 0,0315 | 91,48 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card indica que la seccion de capacidad frente al base se anadira cuando haya resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB para IQ4_XS (2,55 GB de pesos), 3,2 GB para Q4_K_M (2,74 GB), 3,5 GB para Q5_K_M (3,09 GB), 3,9 GB para Q6_K (3,46 GB) y 5 GB para Q8_0 (4,48 GB), sin contar el contexto KV cache.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para las cuantizaciones IQ4_XS y Q4_K_M; 6 GB o mas para Q8_0. No se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada.
- Cabe en GPU consumer: si, al menos las variantes IQ4_XS, Q4_K_M, Q5_K_M y Q6_K en tarjetas de 4-6 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server) con soporte de --jinja y -ngl para descarga de capas en GPU. El tag endpoints_compatible sugiere compatibilidad con endpoints, aunque no se detalla cuales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.5-4B-Uncensored-GGUF | 4,2B | no disponible | Apache-2.0 | GGUF | Version abliterated, tasa de rechazo 0,0 % en HarmBench |
| Qwen/Qwen3.5-4B (base) | 4,2B | no disponible | Apache-2.0 | safetensors (BF16) | Modelo original, tasa de rechazo 96,0 % en HarmBench |
| Otras variantes uncensored de Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales (mismo tamano o misma tarea) en la documentacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo puede aumentar la probabilidad de generar contenido danino, ilegal o inseguro; el modelo no debe desplegarse en produccion sin filtros externos y supervision humana.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; no se han publicado evaluaciones de fidelidad factual en la informacion disponible.
- El modelo solo declara soporte de ingles (en); el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no se especifica; el ejemplo de ejecucion usa 8192 tokens, pero no se confirma como maximo.
- Aunque la licencia es Apache-2.0, la modificacion de pesos puede tener implicaciones legales o de responsabilidad segun la jurisdiccion; el autor incluye un archivo NOTICE con los cambios.
- La cuantizacion introduce perdida de calidad: IQ4_XS presenta un acuerdo top-1 del 91,60 % frente al BF16, lo que puede afectar a tareas sensibles a la precision.
- No hay informacion sobre tool calling, agentes o modo thinking; no se debe asumir su disponibilidad.
- El modelo tiene solo 1 like y 4885 descargas en el momento de la ficha, lo que indica una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3.5-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
