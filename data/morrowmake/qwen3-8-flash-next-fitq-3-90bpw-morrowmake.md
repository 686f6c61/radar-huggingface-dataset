# Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake

## Resumen

Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake es una cuantizacion de tipo FITQ (mixed-precision trellis encoding) del modelo multimodal Qwen/Qwen3.8-Flash-Next, desarrollada por el usuario Morrowmake. El modelo base es un MoE hibrido multimodal de 48 capas que combina 36 capas Gated DeltaNet con 12 capas de atencion dispersa completa, 512 expertos enrutados por capa con top-10 activos, un experto compartido, mezcladores residuales de 4 flujos, una tabla n-gram de 51.2B parametros alojada en RAM del host y una torre de vision de 27 capas. Esta version cuantizada reduce el peso original en BF16 (480 GB) a un unico fichero `.fitq` de 114.09 GB, pensado para ejecutarse en 2 GPUs de 64 GB con `--tp 2 --vision`.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo multimodal MoE de gran tamano en hardware de 2x64 GB manteniendo una fidelidad muy alta respecto al original en BF16: la KL de distribucion propia es de 0.005738 frente a 0.006816 de EXL3, y la concordancia top-1 es del 97.10% frente al 96.85% de EXL3. Las capas densas (96 proyecciones de atencion y Gated DeltaNet, expertos compartidos, mezcladores, `lm_head`) se mantienen a 8 bpw, mientras que los expertos enrutados se asignan entre 3 y 6 bpw segun sensibilidad medida.

El checkpoint omite las capas MTP integradas y se complementa con un drafter independiente DFlash2 (611.7 MB) para decodificacion especulativa. La licencia es qwen-community-1.0, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido multimodal: 48 capas (36 Gated DeltaNet + 12 atencion dispersa completa), 512 expertos enrutados por capa con top-10 activos, experto compartido, mezcladores residuales de 4 flujos, torre de vision de 27 capas |
| Parametros totales | no disponible (el modelo base no declara el total en la informacion proporcionada; la tabla n-gram alberga 51.2B parametros en RAM del host) |
| Parametros activos | no disponible (top-10 de 512 expertos enrutados por capa, mas experto compartido; el total activo no se declara) |
| Longitud de contexto | no disponible (se evalua con GPQA Diamond a 64K, lo que sugiere soporte de al menos 64K) |
| Tipos de cuantizacion | FITQ mixed-precision trellis 3.90 bpw de media (expertos enrutados 3-6 bpw; atencion, Gated DeltaNet, expertos compartidos, mezcladores y `lm_head` a 8 bpw `plain8`; embeddings, tabla n-gram y pesos 2D de vision `int8row` 8-bit; normas y routers exactos) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | `.fitq` unico (114,090,305,600 bytes, 75,645 tensores); decodifica directamente a INT8 |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer hibrido multimodal con 48 capas: 36 capas Gated DeltaNet (atencion lineal con estado recurrente) y 12 capas de atencion dispersa completa. Cada capa contiene 512 expertos enrutados con top-10 activos mas un experto compartido, y el bloque incorpora mezcladores residuales de 4 flujos. La torre de vision tiene 27 capas y procesa entradas image-text-to-text. Ademas, el modelo incluye una tabla n-gram de 51.2B parametros que reside en RAM del host y no en VRAM.

El proceso de cuantizacion FITQ aplica codificacion trellis de precision mixta con asignacion de anchura por experto segun sensibilidad medida (3-6 bpw, ninguno por debajo de 3 bpw), calibracion Hessiana secuencial por capa sobre un corpus que incluye respuestas del propio modelo BF16 en codigo, matematicas, chat, uso de herramientas y razonamiento, sin solapamiento con los conjuntos de evaluacion. No se realizo fine-tuning de pesos, escalas ni normas. Las capas MTP integradas se omiten y se sustituyen por el drafter DFlash2 independiente para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento multimodal image-text-to-text gracias a la torre de vision de 27 capas.
- Razonamiento con esfuerzo configurable (`off` a `high`), segun los dominios de evaluacion reportados.
- Generacion de codigo: evaluado en MBPP+ con 81.10% Pass@1.
- Uso de herramientas y function calling: evaluado en BFCL v3 con 80.41% Live AST y cero cutoffs.
- Razonamiento cientifico de nivel avanzado: GPQA Diamond 64K con 90.66% avg@4 y 95.45% pass@4.
- Razonamiento matematico: dominio de evaluacion propio con KL de 0.002198 y top-1 del 98.49%.
- Soporte de decodificacion especulativa mediante drafter DFlash2 externo.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible de forma explicita, aunque se evalua "reasoning effort" de `off` a `high`.

## Casos de uso

- Servicio de inferencia multimodal en produccion con 2 GPUs de 64 GB: el checkpoint esta dimensionado para `--tp 2 --vision` con un footprint de pesos en GPU de 57.52 GiB (unos 38.20 GiB por tarjeta), lo que permite desplegar el modelo completo en un nodo de 2x64 GB sin recurrir a CPU offload de los pesos principales.
- Razonamiento cientifico asistido: con 90.66% en GPQA Diamond a 64K, el modelo es adecuado para tareas de pregunta-respuesta experta sobre documentos largos, aprovechando la ventana de contexto extendida.
- Generacion de codigo en pipelines de CI/CD: su 81.10% en MBPP+ y el soporte de tool calling (80.41% en BFCL v3) permiten integrarlo en flujos de revision automatica, generacion de tests y correccion de parches.
- Agentes multi-paso con uso de herramientas: la combinacion de razonamiento con esfuerzo configurable, function calling y contexto largo lo hace apto para orquestacion de agentes que encadenan llamadas a APIs.
- Procesamiento de documentos con imagen y texto: al ser image-text-to-text, puede extraer y razonar sobre informacion de capturas, diagramas o formularios combinados con texto largo.
- Analisis de matematicas y reasoning sobre contextos extensos: el dominio de matematicas muestra la KL mas baja (0.002198) y top-1 del 98.49%, lo que lo hace fiable para calculo simbolico y resolucion de problemas paso a paso.
- Despliegue con decodificacion especulativa: emparejado con el drafter DFlash2 (611.7 MB) se reduce la latencia de generacion en cargas interactivas de chat.

## Benchmarks y rendimiento

| Metrica | BF16 original (480 GB) | EXL3 (114.19 GB) | FITQ 3.90 bpw (114.09 GB) |
|---|---:|---:|---:|
| MBPP+ (730 items, Pass@1) | 81.37% | 81.10% | 81.10% (592/730) |
| BFCL v3 (1,695 items, Live AST) | 79.82% | 80.83% | 80.41% (0 cutoffs) |
| GPQA Diamond 64K (792 respuestas, avg@4 / pass@4) | 91.41% / 94.95% | no disponible | 90.66% / 95.45% |
| KL propia (7 dominios, 6.48M tok) | 0.0000 | 0.006816 | 0.005738 (−15.81% vs EXL3) |
| Top-1 propia | 100.0% | 96.85% | 97.10% |
| Flips propios (`p >= 0.70` / `0.90`) | 0 / 0 | 1,378 / 272 | 1,151 / 221 (−16.5% / −18.8%) |
| KL externa (240 docs, 968.6K tok asst) | 0.0000 | 0.027331 | 0.022893 (−16.24% vs EXL3) |
| Top-1 externa | 100.0% | 95.39% | 95.78% |
| Flips externos (`p >= 0.90`, tok asst) | 0 | 790 | 488 (−38.2% vs EXL3) |
| Cola KL externa (`p99` / `p99.9`, todas pos) | 0 / 0 | 0.419 / 1.422 | 0.342 / 1.153 (6/6 menor) |
| Victorias por documento vs EXL3 (asst / todas pos) | no disponible | 58 / 49 de 240 | 182 / 191 de 240 (75.8% / 79.6%) |

Desglose por dominio (KL propia, 6.48M tokens): razonamiento (effort `off`-`high`) 0.006269 (−24.22% vs EXL3, top-1 97.64%); codigo 0.003764 (−17.15%, top-1 97.57%); mixto 0.005664 (−16.40%, top-1 96.96%); matematicas 0.002198 (−16.22%, top-1 98.49%); chat 0.007399 (−13.28%, top-1 96.15%). La diferencia de GPQA Diamond 64K frente a BF16 (−0.76 pp) queda dentro del intervalo de confianza del 95% ([−2.53, +1.01]), con identicos 29/792 (3.66%) de cutoffs por longitud.

## Requisitos de hardware

- VRAM estimada: footprint de pesos en GPU de 57.52 GiB para el modelo principal; aproximadamente 38.20 GiB por tarjeta con `--tp 2` incluyendo vision y drafter. La tabla n-gram de 51.2B parametros permanece en RAM del host.
- GPU recomendadas: 2 GPUs de 64 GB (por ejemplo, A100 80GB o H100 en configuracion de 2 tarjetas; el autor indica explicitamente `--tp 2 --vision` sobre 2x64 GB).
- GPU de consumo: no cabe en GPUs de consumo de 24 GB ni 48 GB; requiere el esquema de 2x64 GB indicado.
- Opciones de despliegue: el formato `.fitq` decodifica directamente a INT8 y requiere el decodificador de referencia C99 del repositorio github.com/Morrowmake/fitq; no se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles en la informacion disponible.
- Latencia y throughput: no disponible; el autor recomienda emparejar con el drafter DFlash2 (611.7 MB) para decodificacion especulativa, lo que reduce latencia en generacion interactiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FITQ 3.90 bpw (este) | MoE 512 expertos top-10, 48 capas | al menos 64K (evaluado) | FITQ 3.90 bpw, 114.09 GB | qwen-community-1.0 | Hugging Face, 52 descargas |
| EXL3 | mismo base | no disponible | EXL3, 114.19 GB | qwen-community-1.0 | referenciado en benchmarks |
| Qwen3.8-Flash-Next BF16 | mismo base | no disponible | BF16, 480 GB | qwen-community-1.0 | Hugging Face (modelo base) |
| DFlash2 drafter | no disponible | no disponible | FITQ 6.00 bpw, 611.7 MB | qwen-community-1.0 | Hugging Face (complementario) |

Frente a EXL3, FITQ 3.90 bpw obtiene mejor KL propia (0.005738 vs 0.006816) y externa (0.022893 vs 0.027331), mejor top-1 (97.10% vs 96.85% propia; 95.78% vs 95.39% externa) y menos flips, con un tamano practicamente identico (114.09 GB vs 114.19 GB). No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una cuantizacion, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base Qwen3.8-Flash-Next, no documentados en la informacion disponible.
- Riesgo de alucinacion: aunque la fidelidad a la distribucion BF16 es alta (top-1 del 97.10% en dominio propio), existe un 2.9% de divergencia top-1 y 1,151 flips con `p >= 0.70` en el conjunto propio, y 488 flips con `p >= 0.90` en el externo.
- La licencia qwen-community-1.0 condiciona el uso comercial; es necesario revisar el fichero LICENSE incluido antes de desplegar en produccion.
- Requiere hardware especifico: 2 GPUs de 64 GB y el decodificador FITQ de referencia; no se documenta compatibilidad con runtimes habituales como vLLM, llama.cpp u Ollama.
- La tabla n-gram de 51.2B parametros debe residir en RAM del host, lo que impone requisitos de memoria del sistema no cuantificados en la informacion disponible.
- Las capas MTP integradas se omiten; sin el drafter DFlash2 no se dispone de decodificacion especulativa.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue sin validacion propia.
- El repositorio tiene solo 52 descargas y 1 like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-FITQ-3.90bpw-Morrowmake
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen3.8-Flash-Next-DFlash2-FITQ-6.00bpw-Morrowmake
- Repositorio del formato FITQ y decodificador C99: https://github.com/Morrowmake/fitq
