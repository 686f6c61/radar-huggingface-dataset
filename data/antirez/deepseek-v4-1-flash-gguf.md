# antirez/deepseek-v4.1-flash-gguf

## Resumen

DeepSeek V4.1 Flash GGUF es una colección de cuantizaciones en formato GGUF del modelo DeepSeek V4.1 Flash, empaquetadas por el desarrollador Salvatore Sanfilippo (antirez) para su runtime DwarfStar (`ds4`). El objetivo es ejecutar los pesos del modelo en hardware Apple Silicon con memoria unificada limitada, incluyendo Macs de 128 GB, mediante cuantizaciones agresivas de 2 bits y streaming desde SSD. El repositorio también incluye codificadores de visión (0,90 GiB) que habilitan entrada de imágenes sobre Metal.

Las descargas principales se basan en el checkpoint 1214 e incluyen las variantes `ds41f-tq2`, `ds41f-q2` (340,60 GiB cada una, 151,77 GiB de pesos principales) y `ds41f-mxfp4` (467 GiB, 278 GiB de pesos principales). Cada GGUF de lenguaje incorpora 188,83 GiB de tablas Engram nativas en FP8 que DwarfStar lee directamente de disco sin mantenerlas residentes. El modelo se distribuye con licencia MIT y acumula 920.491 descargas y 88 likes en Hugging Face.

Es relevante porque demuestra una vía práctica de inferencia local de un modelo de frontera mediante cuantización TQ2 (códigos trellis) y decodificación desde SSD, con soporte de visión y un encode completo de las 266 tensores BF16 originales del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (pesos del modelo base DeepSeek V4.1 Flash; MoE con expertos enrutados según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de ejecución del autor) |
| Tipos de cuantizacion | TQ2, Q2 (`IQ2_XXS`/`Q2_K`/`Q8` mezclados), Q4 (`Q4_K`), MXFP4; encode de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

Desglose de descargas:

| Descarga | Tamano total | Pesos principales | Notas |
|---|---:|---:|---|
| `ds41f-tq2` | 340,60 GiB | 151,77 GiB | Códigos trellis en expertos enrutados, checkpoint 1214 |
| `ds41f-q2` | 340,60 GiB | 151,77 GiB | `IQ2_XXS` gate/up + `Q2_K` down, checkpoint 1214 |
| `ds41f-mxfp4` | 467 GiB | 278 GiB | Preserva pesos originales de expertos enrutados |

Cada GGUF de lenguaje incluye 188,83 GiB de tablas Engram nativas en FP8. Los pesos Q4 corresponden al checkpoint original y se conservan para instalaciones antiguas.

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base más allá de etiquetarlo como DeepSeek V4.1 Flash; la model card se centra en el empaquetado. Por los formatos y descripciones se infiere una arquitectura con expertos enrutados (hay separación entre "routed experts" y "shared experts"), proyecciones de atención cuantizadas a Q8, tensores de salida en Q8/F16/F32 y tablas Engram nativas en FP8 almacenadas aparte. La línea base procede de los checkpoints de DeepSeek (`deepseek-ai/DeepSeek-V4.1-Flash`, `-1017` y `-1214`).

El trabajo técnico de esta release está en la cuantización y el runtime. TQ2 aplica códigos trellis a los expertos enrutados y mantiene la codificación de 2 bits original donde obtiene mejor puntuación; los escalados de la proyección descendente se ajustaron una vez por capa y las correcciones van incluidas en el archivo. TQ2 usa tipos de tensor 128 y 129 de DwarfStar. Las variantes Q2 y Q4 se calibraron con la misma muestra de 8.192 tokens; Q4 emplea `Q4_K` en todos los expertos enrutados. Según el autor, TQ2 produce menor perplejidad que Q2 con el mismo tamaño de archivo. No se han publicado en esta información detalles de dataset, número de tokens de entrenamiento ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto conversacional con una ventana de 32.768 tokens en el ejemplo de ejecución.
- Procesamiento de imágenes mediante GGUF de visión dedicados (0,90 GiB) sobre Metal, con comando `/read image.png` en el CLI.
- Soporte de modo agente y servidor: los binarios `ds4-agent` y `ds4-server` aceptan `--vision`.
- Funcionamiento en dos Macs con paralelismo tensorial para mantener los expertos en memoria.
- Streaming de pesos desde SSD (`--ssd-streaming`), que permite ejecutar el modelo con menos memoria residente que el tamaño total del archivo.
- Arquitectura con expertos enrutados y expertos compartidos (capacidad de cómputo disperso).
- No se documentan en esta información capacidades de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local de un modelo de frontera en Mac de 128 GB: con `ds41f-tq2` y `--ssd-streaming` el modelo cabe en memoria unificada, permitiendo trabajar offline sin GPU dedicada.
- Asistente de visión en local: usando el encode `DeepSeek-V4.1-Flash-1214-Vision.gguf` con `ds4` o `ds4-server`, se pueden enviar imágenes a un servidor local para tareas de descripción, extracción de información o análisis documental.
- Servidor de API interno: `ds4-server` expone el modelo para aplicaciones internas con hasta 32.768 tokens de contexto, reduciendo el coste frente a APIs externas.
- Agente de código local: `ds4-agent` puede operar sobre repositorios en una máquina local, ejecutando instrucciones multi-paso sin salida a la nube.
- Distribución en clúster pequeño de Macs: con paralelismo tensorial entre dos Macs de 128 GB se mantienen en memoria los expertos y se evita el streaming, lo que reduce la latencia de disco.
- Experimentación con cuantizaciones: comparar perplejidad y calidad entre TQ2, Q2 y MXFP4 con el mismo runtime para elegir el equilibrio tamaño/calidad en producción.
- Integración de un checkpoint concreto (original, 1017 o 1214): la correspondencia entre fecha del GGUF de lenguaje y del encode de visión permite versionar de forma reproducible el modelo servido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica cualitativa proporcionada por el autor es que TQ2 obtiene menor perplejidad que Q2 con el mismo tamaño de archivo.

## Requisitos de hardware

- VRAM/memoria unificada: el diseño apunta a Macs de 128 GB con `--ssd-streaming` y `--ctx 32768`; no se indica el pico de memoria residente.
- En dos Macs de 128 GB con paralelismo tensorial se mantienen los expertos en memoria y se desactiva el streaming.
- GPU recomendadas: no se especifican modelos concretos; el runtime indicado es DwarfStar sobre Metal (Apple Silicon).
- Cabida en GPU consumer (RTX, etc.): no disponible en esta información.
- Almacenamiento: se exige un SSD local rápido porque DwarfStar lee de disco las filas de las tablas Engram (188,83 GiB) y, en modo streaming, parte de los pesos principales; el tamano de la descarga `ds41f-tq2`/`ds41f-q2` es de 340,60 GiB.
- Despliegue: DwarfStar (`ds4`, `ds4-agent`, `ds4-server`) con GGUF; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en esta información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepseek-v4.1-flash-gguf (TQ2/Q2) | no disponible | 32.768 (ejemplo) | GGUF cuantizado (2 bits) | MIT | Hugging Face, runtime DwarfStar |
| deepseek-v4.1-flash-gguf (MXFP4) | no disponible | 32.768 (ejemplo) | GGUF MXFP4 | MIT | Hugging Face, runtime DwarfStar |
| DeepSeek V4.1 Flash original (pesos completos) | no disponible | no disponible | pesos originales (checkpoint) | no disponible | Hugging Face (`deepseek-ai`) |
| DeepSeek V4 Flash | no disponible | no disponible | GGUF | no disponible | pesos no intercambiables según el autor |

No se dispone de datos comparativos de rendimiento con terceros modelos de tamaño similar en esta información.

## Limitaciones y advertencias

- La cuantización a 2 bits (TQ2/Q2) introduce degradación de calidad respecto a los pesos originales, aunque el autor reporta menor perplejidad que Q2 en TQ2; no se aportan cifras de pérdida.
- Las tablas Engram nativas en FP8 (188,83 GiB) obligan a acceso desde disco: sin SSD rápido la latencia puede degradarse gravemente.
- Los pesos no son intercambiables con DeepSeek V4 Flash ni con su drafter DSpark; usar archivos de checkpoints mixtos puede producir errores.
- El encode de visión debe coincidir en fecha con el GGUF de lenguaje; versiones desalineadas (por ejemplo, encode 1214 con GGUF 1017) no son compatibles.
- Las partes Q4 pertenecen al checkpoint original y solo se conservan para instalaciones antiguas; no siguen la numeración 1214.
- No hay datos de idiomas soportados ni de sesgos en la información disponible.
- Riesgo de alucinación del modelo base no cuantificado en esta documentación.
- El recuento de parámetros está sin verificar y no debe usarse para inferir tamaño de pesos ni requisitos de VRAM.
- La licencia MIT se acompaña de la nota de que se incluye "upstream MIT license"; conviene revisar los términos del modelo base de DeepSeek antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf
- Runtime DwarfStar: https://github.com/antirez/ds4
- Documentación de paralelismo tensorial: https://github.com/antirez/ds4/blob/main/docs/DISTRIBUTED.md
- PR de emparejamiento de checkpoints para visión: https://github.com/antirez/ds4/pull/1225
- Encode de visión 1214: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-1214-Vision.gguf
- Encode de visión 1017: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-1017-Vision.gguf
- Encode de visión original: https://huggingface.co/antirez/deepseek-v4.1-flash-gguf/resolve/main/DeepSeek-V4.1-Flash-Vision.gguf
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Checkpoint 1017: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint 1214: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
