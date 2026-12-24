# kigimues/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

Repositorio de cuantizaciones GGUF no uniformes del modelo DeepSeek-V4.1-Flash-1214, un MoE disperso de 763.200 millones de parametros (384 expertos enrutados por capa, 6 activos por token) con codificador de vision y ventana de contexto de 1M de tokens. Las cuantizaciones las publica el usuario kigimues aplicando dos metodos desarrollados en IST-DASLab (Institute of Science and Technology Austria): GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization).

El interes practico de este repositorio es que sustituye la cuantizacion uniforme (un mismo tipo para todos los tensores) por una asignacion por tensor buscada con gradiente bajo una restriccion de presupuesto de tamano, empleando tipos escalares estandar compatibles con GGUF. Se ofrecen tres builds (IQ1_S a 1,50 bpw, IQ1_M a 1,75 bpw e IQ2_XXS a 2,00 bpw), con un backbone de 551,9B parametros repartido en cinco shards y una tabla Engram compartida de 196,6B parametros en IQ4_NL que se descarga una sola vez.

La relevancia inmediata es de acceso: el autor afirma que, con el runtime Strata, los tres builds se ejecutan en una sola GPU con 12 GB de VRAM, ya que las tablas Engram se leen de forma dispersa (una fila por token) y pueden permanecer mapeadas en disco. El repo figura como creado el 24 de diciembre de 2026 con 0 descargas y 0 likes, y un tamano total de 484,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso, 384 expertos enrutados por capa (6 activos por token), con codificador de vision y tablas Engram de lookup |
| Parametros totales | 763.200 millones (763,2B) segun la model card; 196.613.849.600 en los metadatos del Hub (coincide con el bloque Engram) |
| Parametros activos | 6 expertos de 384 por capa; numero total de parametros activos no disponible |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF de precision mixta no uniforme: builds IQ1_S (1,50 bpw), IQ1_M (1,75 bpw), IQ2_XXS (2,00 bpw); proyector de vision en BF16 o Q8_0; tabla Engram en IQ4_NL (4,50 bpw); borrador speculative en MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria gguf); shards del backbone en 5 ficheros, mas Engram, mmproj y dspark |
| Tamano del backbone | 103,84 GB (IQ1_S) / 121,04 GB (IQ1_M) / 138,81 GB (IQ2_XXS) |
| Tamano Engram (compartido) | 110,60 GB (IQ4_NL), igual en los tres builds |
| Tamano total descarga | 214,44 GB / 231,64 GB / 249,40 GB (GB = 10^9 bytes) |
| Ficheros auxiliares | `mmproj-...-BF16.gguf` (0,97 GB), `mmproj-...-Q8_0.gguf` (0,52 GB), `dspark-...-MXFP4.gguf` (8,51 GB) |

## Arquitectura y entrenamiento

DeepSeek-V4.1-Flash-1214 es un modelo Mixture-of-Experts disperso con 384 expertos enrutados por capa, de los que 6 se activan por token. Incorpora un codificador de vision que habilita el pipeline `image-text-to-text` y un bloque de tablas de lookup denominado Engram (196,6B parametros) que, a diferencia de los pesos de matmul, se consulta una fila por token. Los expertos enrutados concentran la mayor parte de parametros y, por tanto, del presupuesto de tamano en la cuantizacion; el reparto de precision se hace por capa, ya que GGUF no puede expresar un tipo distinto por experto.

La cuantizacion no es federal: GSQ realiza cuantizacion escalar de post-entrenamiento que aprende conjuntamente las asignaciones al grid por coordenada y las escalas por grupo mediante una relajacion Gumbel-Softmax, cerrando buena parte de la brecha entre cuantizacion escalar y vectorial en el rango de 2 a 3 bits manteniendo formatos escalares estandar como GGUF. RCO asigna uno de los K tipos de cuantizacion a cada uno de los N tensores bajo un presupuesto total de tamano, reformulando la restriccion como una variedad riemanniana suave en espacio logit para optimizar con gradiente sobre la perdida de tarea sin hiperparametros especificos de restriccion. Ambos metodos se describen en los papers arXiv:2604.18556 (GSQ) y arXiv:2605.00649 (RCO).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre procesos de RLHF o DPO aplicados al modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Razonamiento de varios pasos y resolucion de problemas con cadenas de pensamiento largas, favorecido por la ventana de 1M tokens.
- Procesamiento de imagenes: el pipeline es `image-text-to-text` y existe un proyector de vision (`mmproj`) en BF16 o Q8_0.
- Codigo y matematicas: la model card incluye graficas comparativas sobre LiveCodeBench v6, AIME25 y GPQA-Diamond.
- Decodificacion especulativa mediante el fichero borrador `dspark-...-MXFP4.gguf` (8,51 GB).
- Consulta dispersa de conocimiento mediante tablas Engram cargadas con `--ple` en llama.cpp.
- Capacidades multilingues: no disponible (los idiomas figuran como no disponibles).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita; el razonamiento multi-paso y el contexto de 1M tokens son compatibles con flujos agente, pero no se documenta integracion concreta.

## Casos de uso

- Analisis de documentos extensos (codebases, contratos, expedientes): la ventana de 1M tokens permite introducir libros completos o repositorios enteros en una sola llamada sin troceado ni RAG, reduciendo la perdida de contexto entre fragmentos.
- Asistente de codigo con vision: al aceptar imagen y texto, el modelo puede revisar capturas de interfaces, diagramas de arquitectura o errores renderizados junto al codigo, y devolver parches o explicaciones.
- Generacion y revision de codigo sobre LiveCodeBench-style: el modelo se evalua en LiveCodeBench v6, por lo que es adecuado para tareas de programacion competitiva y auditoria de funciones con pruebas unitarias.
- Resolucion de problemas matematicos complejos: las graficas de la model card incluyen AIME25, lo que apunta a uso en demostraciones matematicas de competicion y verificacion de derivaciones largas.
- Razonamiento cientifico de nivel doctorado: evaluado en GPQA-Diamond, sirve para preguntas de fisica, quimica y biologia que requieren varias inferencias encadenadas.
- Despliegue en entornos con VRAM muy limitada: segun el autor, con Strata el backbone cabe en una GPU de 12 GB al mantener las tablas Engram mapeadas en disco y leerlas de forma dispersa, lo que abre el uso de un MoE de 763B en hardware consumer.
- Experimentacion academica con cuantizacion de bajo bit: los builds IQ1_S/IQ1_M/IQ2_XXS permiten reproducir los resultados de GSQ y RCO en un MoE real de gran escala, comparando perdida de precision frente a bpw.
- Servicio de chat e imagen de baja latencia no demostrada: el borrador `dspark` en MXFP4 habilita decodificacion especulativa para reducir el tiempo por token en generacion autoregresiva.

## Benchmarks y rendimiento

La model card incluye una grafica comparativa (`assets/plots/DeepSeek-V4.1-Flash-1214-benchmarks_bars.png`) que contrasta el modelo base frente a las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6. Sin embargo, en la informacion proporcionada no se publican los valores numericos de esas graficas.

| Benchmark | Modelo base | IQ1_S | IQ1_M | IQ2_XXS |
|---|---|---|---|---|
| AIME25 | no disponible | no disponible | no disponible | no disponible |
| GPQA-Diamond | no disponible | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | no disponible | no disponible | no disponible |
| MMLU | no disponible | no disponible | no disponible | no disponible |
| HumanEval | no disponible | no disponible | no disponible | no disponible |
| GSM8K | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados numericos de benchmarks en la informacion disponible; solo consta la existencia de la grafica comparativa.

## Requisitos de hardware

- VRAM para inferencia: el backbone ocupa 103,84 GB (IQ1_S), 121,04 GB (IQ1_M) o 138,81 GB (IQ2_XXS) si se mantiene completo en memoria. Las tablas Engram (110,60 GB) no necesitan residir en VRAM: se leen de forma dispersa, una fila por token, y pueden quedar mapeadas en disco.
- Segun el autor, con Strata los tres builds se ejecutan en una unica GPU con 12 GB de VRAM; no se detalla el intercambio memoria-disco ni el impacto en latencia.
- GPU recomendadas: no disponible. Para mantener el backbone en VRAM se requeririan aceleradores de 128 GB o mas (H100 80 GB en multi-GPU, H200, B200), pero la informacion proporcionada no recomienda modelos concretos.
- GPU consumer: caben los modelos solo con el esquema de Strata (12 GB de VRAM), no en VRAM nativa. No se indica compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: llama.cpp (con `--ple` para cargar el fichero Engram) y Strata (https://github.com/Niko1221/Strata). No se mencionan vLLM, Ollama, TGI ni LM Studio.
- Latencia y throughput: no disponible.
- Almacenamiento: el repo completo suma 484,3 GB; cada build necesita 214,44 GB (IQ1_S), 231,64 GB (IQ1_M) o 249,40 GB (IQ2_XXS), con la tabla Engram compartida y descargable una sola vez.
- Espacio adicional para ficheros auxiliares: 0,97 GB o 0,52 GB de proyector de vision y 8,51 GB de borrador speculative MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B, MoE de 384 expertos (6 activos) | 1M | no disponible en la informacion | deepseek-ai/DeepSeek-V4.1-Flash-1214 en Hugging Face | Modelo de referencia sin cuantizar; vision y Engram |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Version anterior; el autor advierte que su fichero Engram tiene valores distintos y no es compatible |
| Build IQ1_S | 551,9B backbone + 196,6B Engram a 1,50 bpw | 1M | MIT | Este repositorio | 214,44 GB totales, el mas pequeno |
| Build IQ2_XXS | 551,9B backbone + 196,6B Engram a 2,00 bpw | 1M | MIT | Este repositorio | 249,40 GB totales, el mayor y mas fiel |

No se han proporcionado datos de calidad frente a otros cuantizadores (por ejemplo, cuantizaciones uniformes de llama.cpp de la comunidad) ni frente a modelos de tamano parecido, por lo que no es posible establecer una comparativa de rendimiento numerica.

## Limitaciones y advertencias

- Los builds de 1,50 y 1,75 bits por peso implican una perdida de fidelidad no cuantificada en la informacion disponible; la model card solo muestra una grafica sin valores numericos.
- El reparto de cuantizacion se hace por capa y no por experto, porque GGUF no puede expresar tipos distintos por experto; esto limita la granularidad de la asignacion.
- El fichero Engram es obligatorio, debe cargarse con `--ple` en llama.cpp y no es intercambiable con el de DeepSeek-V4.1-Flash-1017: usar el de la version equivocada produce valores incorrectos.
- Los tres planes de memoria y ejecucion en 12 GB de VRAM dependen de Strata; no se documenta su comportamiento con otros runtimes.
- Riesgo de alucinacion desconocido: no se aportan evaluaciones de fidelidad ni tasas de error.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas.
- La licencia del repositorio es MIT, pero la licencia del modelo base no figura en la informacion proporcionada; conviene verificar los terminos del modelo base antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes y una fecha de actualizacion inmediatamente posterior a la de creacion (24 de diciembre de 2026), lo que indica ausencia de validacion por parte de la comunidad.
- Los metadatos del Hub registran 196.613.849.600 parametros, que corresponden al bloque Engram, y no a los 763,2B del modelo completo; hay que interpretar ese campo con cuidado al estimar tamanos.
- Un despliegue de 214-249 GB exige almacenamiento NVMe rapido y ancho de banda de disco alto; la latencia derivada de la lectura dispersa de Engram desde disco no se cuantifica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kigimues/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Codigo GSQ: https://github.com/IST-DASLab/GSQ
- Codigo RCO: https://github.com/IST-DASLab/RCO
- Organizacion IST-DASLab: https://github.com/IST-DASLab
- Runtime Strata: https://github.com/Niko1221/Strata
