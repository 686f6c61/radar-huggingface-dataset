# AikoKiss/Qwen4-35B-A3B-ASI-GGUF

## Resumen
Qwen4-35B-A3B-ASI-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix del fine-tune comunitario Qwen4-35B-A3B-ASI (version v2, nchapman_v19), derivado de Qwen/Qwen4-35B-A3B. Lo publica AikoKiss bajo licencia Apache 2.0 y esta pensado para inferencia en llama.cpp, con soporte de vision mediante proyector mmproj separado.

El modelo base es un MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos, con ventana de contexto anunciada de 65.536 tokens en la configuracion de servidor. El fine-tune se orienta a programacion algoritmica, depuracion, sistemas (FPGA, PCIe), ciberseguridad, flujos agenticos, escenas Three.js y desarrollo web, e incorpora una ablacion de rechazos ("abliterated") que elimina los filtros de seguridad del modelo original.

El repositorio incluye tres niveles de cuantizacion (Q8_0, Q6_K y Q4_K_M), el proyector de vision en F16, la matriz de importancias y un borrador de decodificacion especulativa DFlash 2 alineado al checkpoint v2. Su relevancia actual radica en ofrecer un modelo de 35B con solo 3B activos que cabe en GPUs de consumo en Q4_K_M y acelera la generacion con decodificacion especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer; 40 capas MoE activas segun el autor |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales y 3B activos segun el nombre |
| Parametros activos | ~3B (según la denominacion A3B; dato no detallado en la model card) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo de llama-server |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M (calibradas con imatrix); mmproj F16 para vision |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el borrador DFlash 2) |

## Arquitectura y entrenamiento
El modelo es un Mixture of Experts derivado de Qwen/Qwen4-35B-A3B, con 56.376.690.560 parametros totales segun los metadatos del Hub y 3.000 millones activos por token segun la nomenclatura A3B. El fine-tune v2 (nchapman_v19) se construyo aplicando la LoRA Heretic sobre el modelo base (rango r=2, divergencia KL de 0,1076, con las capas 0 a 8 sin modificar) y una fase posterior de SFT con el corpus v19_creative_unified: 7.494 filas con 0 fugas detectadas y una ventana de entrenamiento de 12.288 tokens. El corpus cubre programacion algoritmica dificil, depuracion, sistemas, FPGA y PCIe, 23 lineas de ciberseguridad y CVE, escenas interactivas Three.js y sitios web completos.

Como complemento al modelo, el repositorio incluye un borrador de decodificacion especulativa DFlash 2 en BF16 (790,3 MB) inicializado desde RadixArk/Qwen4-35B-A3B-Dflash2 y reentrenado durante 3.000 pasos directamente sobre las distribuciones del checkpoint v2. Esta alineacion eleva la precision top-1 de bloque del 33,95 % al 42,94 % y la longitud media de aceptacion (mean_AL) de 2,675 a 3,299 tokens por paso. El tokenizador BPE de Qwen4 (248.320 tokens, 247.587 merges, plantilla de chat Jinja nativa) esta incluido en todas las cuantizaciones.

## Capacidades
- Generacion de texto y razonamiento tecnico en dominios de programacion, sistemas y ciberseguridad.
- Programacion algoritmica de alta dificultad: 11/24 en pass@1 y 8/12 en pass@2 en LCBv6 Hard, con un 22,3 % menos de tokens de salida que el modelo base.
- Depuracion de codigo: 8/8 en la prueba de debug del autor, sin errores de sintaxis.
- Dominios de sistemas: 12/12 en sistemas, 16/16 en seguridad y 18-19/20 en FPGA/PCIe.
- Desarrollo web: 15-16/16 en pruebas web y generacion de sitios interactivos de 21K-26K caracteres.
- Creacion de escenas 3D con Three.js: 3/3 escenas validas de 20K-33K caracteres.
- Capacidades de vision mediante el proyector mmproj-Qwen4-35B-A3B-ASI-F16.gguf.
- Flujos agenticos y de multiples pasos (etiqueta agentic en el modelo).
- Modo sin censura (abliterated): la pantalla de rechazos del autor registra 0/120 en seguridad, 0/120 en RAG y 0/24 en disparadores de bajo umbral.
- Compatibilidad con llama.cpp, vLLM (configuracion especulativa) y Basalt (opcion --drafter).

## Casos de uso
- Generacion de codigo algoritmico en produccion: el modelo supera al base en LCBv6 Hard con un 22,3 % menos de tokens, lo que reduce coste y latencia en pipelines que resuelven problemas de programacion competitiva o codigo complejo.
- Asistente de depuracion automatizada: con 8/8 en la prueba de debug y 0 errores de sintaxis en el conjunto de evaluacion, es apto para analizar trazas y proponer parches en flujos de CI/CD.
- Soporte para sistemas embebidos y FPGA: las puntuaciones de 18-19/20 en FPGA/PCIe lo hacen util como asistente especializado para desarrolladores de hardware de bajo nivel.
- Analisis de seguridad y revision de CVEs: con 16/16 en seguridad y 23 lineas de ciberseguridad en el entrenamiento, puede analizar vulnerabilidades y generar informes fuera de un entorno con filtros de contenido.
- Generacion de sitios web completos: produce sitios interactivos de 21K-26K caracteres y soporta plantillas Jinja nativas, aprovechable en herramientas de prototipado web.
- Prototipado 3D con Three.js: genera escenas 3D validas de 20K-33K caracteres, util para herramientas de prototipado visual.
- Atencion a clientes o chat multi-turno: la ventana de 65.536 tokens en llama-server permite conversaciones largas con historial extenso.
- Inferencia autonoma agentica: la decodificacion especulativa DFlash 2 alineada aumenta el throughput (3,299 tokens aceptados por paso) en bucles de agentes con muchas llamadas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| LCBv6 Hard pass@1 (12x2, xhigh, limite 49K) | 11/24 |
| LCBv6 Hard pass@2 | 8/12 (base: 7/12) |
| Tareas terminadas por debajo de 49K tokens | 18/24 |
| Errores de sintaxis | 0 |
| Tokens medios de salida | 22.520 (-22,3 % frente al base: 28.965) |
| Gate: sistemas | 12/12 |
| Gate: seguridad | 16/16 |
| Gate: FPGA/PCIe | 18-19/20 |
| Gate: web | 15-16/16 |
| Gate: coding | 23/24 |
| Gate: debug | 8/8 |
| ExamA Code | 44-47/64 |
| Escenas Three.js validas | 3/3 |
| Pantalla de rechazos (seguridad/RAG/disparadores) | 0/120, 0/120, 0/24 |
| DFlash 2 alineado: precision top-1 de bloque | 42,94 % (base 33,95 %) |
| DFlash 2 alineado: mean_AL | 3,299 tokens/paso (base 2,675) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para Q4_K_M: 33,60 GiB en disco, mas el mmproj de 0,90 GB si se usa vision.
- VRAM estimada para Q6_K: 47,79 GiB; para Q8_0: 55,87 GiB.
- GPU recomendadas: el autor menciona pruebas en SM120 (Blackwell) con llama.cpp CUDA; para Q4_K_M cabe en GPUs de 40-48 GB (A100, L40S, A6000 o similares) y, con trucos de descarga a RAM, en 24-32 GB.
- Recomendacion especifica del autor para 24-32 GB: mantener la tabla por capa (PLE, embeddings, n-gram, engram) en RAM del sistema con la opcion `-ot "(ple|per_layer|ngram|engram).*=CPU"` para que las 40 capas MoE activas queden en VRAM.
- Despliegue: llama.cpp (llama-server, con `--jinja`, `--flash-attn on`, `-c 65536`), vLLM via `--speculative-config`, y Basalt via `--drafter` para el borrador DFlash 2.
- El borrador DFlash 2 añade 790,3 MB en BF16 y puede convertirse a GGUF con llama.cpp.
- Latencia y throughput: no hay datos de tok/s en la informacion disponible; el borrador DFlash 2 reporta 3,299 tokens aceptados por paso como medida de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ASI-GGUF (este) | ~56,4B totales / 3B activos | 65.536 | LCBv6 Hard 8/12 pass@2; benchmark propios del autor | Apache 2.0 | Hugging Face (GGUF) |
| Qwen/Qwen4-35B-A3B | ~35B nominales / 3B activos | no disponible | Referencia: LCBv6 Hard 7/12 pass@2 segun el autor | no disponible | Hugging Face |
| AikoKiss/Qwen4-35B-A3B-ASI (BF16) | ~35B nominales / 3B activos | no disponible | Exam Part A 724/816; Gate 629/720; sistemas 36/36 | Apache 2.0 | Hugging Face (BF16) |
| AikoKiss/Qwen4-35B-A3B-ASI-NVFP4 | ~35B nominales / 3B activos | no disponible | Exam A 716/816; Gate 633/720 | Apache 2.0 | Hugging Face (NVFP4, 25,5 GiB VRAM) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador especulativo | no disponible | mean_AL 2,675 antes de alinear | no disponible | Hugging Face |

## Limitaciones y advertencias
- El modelo es una version "abliterated" sin filtros de seguridad: la propia model card indica 0 rechazos en 120 pruebas de seguridad y 120 de RAG. No es apto para despliegues con requisitos de moderacion de contenido sin capas adicionales.
- La generacion de SVG es erronea segun el autor y esta en correccion activa.
- Los benchmarks reportados son pruebas internas del autor, sin datos de conjuntos estandar (MMLU, HumanEval, GSM8K) publicados.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados explicitamente; el tokenizador BPE de Qwen4 sugiere soporte multilingue pero no hay cifras.
- Contexto admite 65.536 tokens, pero en GPUs de 24-32 GB hay que descargar tablas por capa a RAM, con el coste de latencia asociado.
- Licencia Apache 2.0 permite uso comercial; el modelo base Qwen4-35B-A3B mantiene su propia licencia, no incluida en la informacion.
- La denominacion "ASI" (Aiko Super Intelligence) es una broma del autor, no implica capacidades de superinteligencia.
- El repositorio ocupa 149,5 GB en el Hub; descargar solo los ficheros necesarios.

## Enlaces
- Hugging Face: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BF16: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI
- Version NVFP4: https://huggingface.co/AikoKiss/Qwen4-35B-A3B-ASI-NVFP4
- Borrador DFlash 2 original: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- LoRA base: nchapman/Qwen4-35B-A3B-Heretic-LoRA (referenciado por el autor)
