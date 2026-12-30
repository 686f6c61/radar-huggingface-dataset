# ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF

## Resumen

Qwen4-27B-A3B-Coder-Ternary-GGUF es una coleccion de cuantizaciones ternarias en formato GGUF del modelo ManniX-ITA/Qwen4-27B-A3B-Coder, un derivado de Qwen4-35B-A3B en el que se han eliminado 64 de los 256 expertos enrutados de cada capa. La publica ManniX-ITA y emplea una arquitectura MoE con atencion hibrida (atencion clasica mas atencion lineal tipo SSM) y una tabla de embeddings n-gram de 20,48B de pesos.

La innovacion principal es que los 24,8B de pesos de los expertos enrutados no se cuantizan a ciegas: se redondean a ternario {-1, 0, +1} con una escala por cada 128 pesos mediante redondeo K-FAC y despues se entrenan con destilacion consciente de cuantizacion (QAD) contra el modelo BF16. El resultado son ficheros de 13,78 GB a 2,29 bits por peso, aproximadamente dos tercios del tamano de un IQ2_XXS de 20,6 GB, con calidad comparable en tareas de respuesta directa.

La relevancia practica es que permite ejecutar un modelo MoE de 48,12B parametros totales con contexto de hasta 64k en GPUs de consumo (una GTX 1070 de 8 GB a 20-21 tok/s, una RTX 3090 a 76 tok/s), aunque con una restriccion dura: los tipos de bloque PTQ1_0 y PQ2_0 solo los cargan opencoti (c14 r35 o superior) y xOllama (0.40.25 o superior), no llama.cpp ni Ollama estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atencion hibrida (atencion clasica + atencion lineal/SSM), tabla de embeddings n-gram y cabeza de borrador MTP |
| Parametros totales | 48.116.926.336 (48,12B) |
| Parametros activos | ~3B (nomenclatura A3B); no disponible el desglose exacto por token |
| Longitud de contexto | Hasta 64.000 tokens (segun medidas del autor con opencoti) |
| Tipos de cuantizacion | Ternario entrenado en expertos enrutados (PTQ1_0 1,75 bpw o PQ2_0 2,125 bpw); atencion y atencion lineal Q6_K; expertos compartidos, proyecciones hc_*, ssm_alpha/ssm_beta y clave/valor n-gram en Q8_0; `ple_conv1d` y `eh_proj` del MTP en F16; tabla n-gram en Q2_0 o IQ4_NL; proyector de vision Q8_0 o BF16 |
| Idiomas soportados | Ingles (en) y chino (zh) declarados en la model card; el corpus de entrenamiento incluye texto multilingue y codigo en 8 lenguajes |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con los tipos de bloque PTQ1_0, PQ2_0 y Q2_0) |

Variantes publicadas en el repositorio:

| Fichero | Tamano | Bits por peso | Expertos enrutados | Tabla n-gram |
|---|---:|---:|---|---|
| `Qwen4-27B-A3B-Coder-Ternary-PTQ1_0.gguf` | 13,78 GB | 2,29 | PTQ1_0 (1,75 bpw) | Q2_0 |
| `Qwen4-27B-A3B-Coder-Ternary-PTQ1_0-IQ4NL.gguf` | 19,54 GB | 3,25 | PTQ1_0 (1,75 bpw) | IQ4_NL |
| `Qwen4-27B-A3B-Coder-Ternary-PQ2_0.gguf` | 14,94 GB | 2,48 | PQ2_0 (2,125 bpw) | Q2_0 |
| `Qwen4-27B-A3B-Coder-Ternary-PQ2_0-IQ4NL.gguf` | 20,70 GB | 3,44 | PQ2_0 (2,125 bpw) | IQ4_NL |
| `mmproj-Qwen4-27B-A3B-Coder-Q8_0.gguf` | 0,61 GB | — | — | Proyector de vision |
| `mmproj-Qwen4-27B-A3B-Coder-BF16.gguf` | 0,90 GB | — | — | Proyector de vision |
| `Qwen4-27B-A3B-Coder-Ternary.imatrix.gguf` | 0,15 GB | — | — | Matriz de importancia |

## Arquitectura y entrenamiento

El modelo base es un MoE derivado de Qwen4-35B-A3B al que se han quitado 64 de los 256 expertos enrutados en cada capa, lo que deja 123 tensores de expertos enrutados con 24,8B de pesos. La arquitectura combina atencion clasica, atencion lineal con parametros `ssm_alpha`/`ssm_beta`, proyecciones de mezcla de flujos `hc_*`, una tabla de embeddings n-gram de 20,48B de pesos y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El proceso de ternarizacion tiene tres fases. Primero, cada experto enrutado se redondea a ternario capa por capa usando curvatura K-FAC secuencial, con activaciones tomadas de las capas ya ternarias inferiores; ese punto de partida obtiene por si solo KL 0,536 y top-1 de 76,96 % frente al modelo BF16. Segundo, se aplica QAD: solo se entrenan los expertos enrutados y la cabeza MTP (24,8B parametros entrenables, 2,8B congelados en sus tipos de exportacion), con perdida KL contra la distribucion top-k del profesor BF16 precalculada. El corpus es Razor, formado por sesiones de programacion agentica, codigo en 8 lenguajes, chat de instrucciones, matematicas, ciencia y texto multilingue, en ventanas de 16.384 tokens, durante 5.318 pasos (dos epocas) con lr 1e-5 en coseno hasta 1e-7 sobre dos RTX PRO 6000. Tercero, se exportan los latentes entrenados en su formato exacto, con verificacion tensor a tensor sin discrepancias y comprobacion del layout frente al fichero del paso 0.

La atencion, la atencion lineal y los demas componentes no ternarios se congela­ron durante el entrenamiento en su tipo de exportacion (Q6_K, Q8_0, F16), de modo que el estudiante vio exactamente los valores que se despliegan. La tabla n-gram Q2_0 (5,76 GB) o IQ4_NL (11,5 GB) se copia sin cambios de los cuants clasicos y no se entrena; es la mayor parte individual de cada fichero. El tokenizador usa `tokenizer.ggml.pre` = `qwen35`, con IDs identicos al tokenizador de Qwen4 verificados sobre 142k tokens de codigo, JSON, Markdown y ocho idiomas.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones.
- Programacion y programacion agentica: el modelo base esta orientado a codigo y a sesiones de agentes.
- Razonamiento de varios pasos y ejecucion de tareas encadenadas.
- Capacidades de codigo propias de un coder: generacion, completado y edicion en multiples lenguajes (corpus con 8 lenguajes).
- Vision por entrada de imagen mediante ficheros `mmproj` (Q8_0 o BF16), aunque la torre de vision no se entreno y los proyectores son los mismos del repositorio GGUF clasico.
- Decodificacion especulativa integrada: la cabeza MTP viene incluida en todos los ficheros y aumenta el rendimiento medido (30-38 frente a 20-21 tok/s en GTX 1070; 104-124 frente a 76 tok/s en RTX 3090).
- Multilingue limitado a ingles y chino segun los metadatos, con cobertura adicional en el corpus de entrenamiento.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con uso conversacional.

## Casos de uso

- Asistencia de programacion en local con GPU de consumo: con el fichero PTQ1_0 de 13,78 GB y una GTX 1070 de 8 GB, el autor mide 20-21 tok/s a 64k de contexto, suficiente para autocompletado y edicion interactiva sin salir de la maquina.
- Agentes de codigo de multiples pasos: el modelo se entreno sobre sesiones de programacion agentica del corpus Razor y conserva la cabeza MTP, lo que acelera la generacion encadenada de llamadas a herramientas y ediciones.
- Servidor de inferencia en una RTX 3090 con el modelo completo en la tarjeta: 76 tok/s sin MTP y 104-124 tok/s con la cabeza de borrador, util para atender varios desarrolladores en un equipo pequeno.
- Generacion asistida con contexto largo: ventanas de hasta 64k permiten pasar repositorios o ficheros extensos sin trocear, aprovechando la atencion lineal para reducir el coste del contexto.
- Despliegue en estaciones de trabajo sin GPU de datacenter: el formato ternario y la tabla n-gram en Q2_0 hacen viable un MoE de 48,12B en 13,78 GB, algo que los cuants clasicos de 20,6 GB no permiten en tarjetas de gama media.
- Analisis de capturas o diagramas acompanados de codigo: los ficheros `mmproj` habilitan entrada de imagen en cualquiera de las cuantizaciones, con un coste adicional de 0,61 a 0,90 GB.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio publica curva de entrenamiento, corpus, receta e imatrix, lo que lo convierte en una referencia reproducible para investigar QAD sobre expertos enrutados.

## Benchmarks y rendimiento

El autor no publica tablas numericas de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible. Si publica una curva de entrenamiento sobre evaluacion retenida (305 ventanas, 1.202.514 posiciones puntuadas, nunca vistas en entrenamiento), con KL y top-1 del propio entrenador:

| Paso | 0 | 2000 | 3000 | 4000 | 5318 (final) |
|---|---|---|---|---|---|
| KL | 0,4148 | 0,2353 | 0,2321 | 0,2292 | 0,2283 |
| top-1 | 80,24 % | 85,48 % | 85,70 % | 85,84 % | 85,92 % |

Punto de partida ternario con redondeo K-FAC antes de QAD: KL 0,536 y top-1 de 76,96 %.

El autor afirma, sin cifras en la informacion disponible, que el modelo esta a la par del IQ2_XXS de 20,6 GB en tareas de respuesta directa (MBPP+, MultiPL-E, IFEval, ciber) con dos tercios del tamano, y claramente por debajo en razonamiento largo (LiveCodeBench, AIME, MATH).

Rendimiento medido por opencoti r35:

| Entorno | Configuracion | Tokens por segundo |
|---|---|---:|
| GTX 1070 8 GB (Windows, CUDA 12) | PTQ1_0, contexto 64k | 20-21 |
| GTX 1070 8 GB | PTQ1_0, contexto 64k, con cabeza MTP | 30-38 |
| RTX 3090 | Modelo completo en la tarjeta | 76 |
| RTX 3090 | Modelo completo en la tarjeta, con cabeza MTP | 104-124 |
| RTX 3090 limitada a 7,25 GB | opencoti anterior a r35 | 8-10 |
| RTX 3090 limitada a 7,25 GB | opencoti r35 o superior | 56-62 |

## Requisitos de hardware

- VRAM estimada: 13,78 GB para PTQ1_0, 14,94 GB para PQ2_0, 19,54 GB para PTQ1_0-IQ4NL y 20,70 GB para PQ2_0-IQ4NL, mas 0,61-0,90 GB si se usa entrada de imagen y una cantidad variable de cache KV para contexto largo.
- GPU verificadas por el autor: GTX 1070 de 8 GB (con expertos en parte fuera de la GPU) y RTX 3090; el entrenamiento se hizo en dos RTX PRO 6000.
- GPU de consumo: cabe en GPUs consumer de 16 GB o mas con el fichero PTQ1_0 sin desbordar; en 8 GB funciona con descarga parcial de expertos a 20-21 tok/s. La variante PQ2_0 de 14,94 GB requiere al menos 16 GB para residir completa.
- Entornos de datacenter (A100, H100) son compatibles a nivel de VRAM, pero no hay medidas publicadas por el autor.
- Opciones de despliegue: exclusivamente opencoti (c14 r35 o superior, recomendado) y xOllama (0.40.25 o superior). llama.cpp estandar, Ollama estandar y, segun el autor, el fork de llama.cpp de PrismML no pueden cargar los ficheros. Para runtimes estandar hay que usar los cuants clasicos de Qwen4-27B-A3B-Coder-GGUF.
- Latencia y throughput: ver tabla de benchmarks (20-21 tok/s en GTX 1070 sin MTP, 76 tok/s en RTX 3090 sin MTP). Con opencoti anterior a r35 el rendimiento cae a 8-10 tok/s cuando los expertos no caben en GPU y la ejecucion sobre NVIDIA por Vulkan se aborta.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-27B-A3B-Coder-Ternary (PTQ1_0) | 48,12B (MoE, ~3B activos) | 64k | KL 0,2283 y top-1 85,92 % en eval retenida; 20-124 tok/s segun GPU | Apache 2.0 | GGUF solo para opencoti/xOllama |
| Qwen4-27B-A3B-Coder-GGUF (cuants clasicos) | 48,12B (MoE) | no disponible en la informacion | no disponible | Apache 2.0 | GGUF para runtimes estandar |
| IQ2_XXS de 20,6 GB (mismo modelo base) | 48,12B (MoE) | no disponible en la informacion | A la par en tareas de respuesta directa segun el autor; cifras no disponibles | Apache 2.0 | GGUF estandar |
| Qwen4-35B-A3B (modelo original) | ~35B (MoE) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion |

No hay datos numericos publicados que permitan comparar directamente con otros modelos de codigo de tamano similar.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de bloque PTQ1_0, PQ2_0 y Q2_0 no los cargan llama.cpp ni Ollama estandar; el despliegue queda ligado a opencoti y xOllama.
- Caida de rendimiento con opencoti anterior a c14 r35 cuando los expertos no caben en la GPU (8-10 tok/s frente a 56-62) y abortos en NVIDIA a traves de Vulkan.
- Razonamiento largo degradado: el autor advierte de un rendimiento claramente inferior en LiveCodeBench, AIME y MATH frente a los cuants de mayor precision.
- Los expertos enrutados estan a precision ternaria (1,75 o 2,125 bits por peso), lo que implica perdida de informacion irreducible en tareas sensibles a precision numerica.
- Idiomas: solo ingles y chino declarados; el castellano no figura entre los idiomas soportados.
- Vision limitada: la torre de vision no se entreno; los proyectores son los mismos del repositorio GGUF clasico y la calidad multimodal no se evalua en la model card.
- Riesgo de alucinacion: no hay evaluaciones de seguridad, toxicidad ni alucinacion publicadas en la informacion disponible.
- La tabla n-gram de 20,48B de pesos no se entrena; cualquier limitacion de la tabla original de Qwen4-27B-A3B-Coder se hereda intacta.
- Licencia Apache 2.0 en este repositorio, con link a la licencia en la model card; el modelo base es un derivado recortado de Qwen4-35B-A3B, por lo que conviene revisar tambien las condiciones del modelo original antes de uso comercial.
- El repositorio pesa 167,8 GB por incluir todas las variantes; descargar solo el fichero GGUF y el proyector necesarios.
- Ficha elaborada con datos de la model card; no hay paper ni informe tecnico independiente que respalde las cifras del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-Ternary-GGUF
- Modelo base: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Cuants clasicos GGUF: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- Runtime xOllama: https://github.com/mann1x/xollama
- Corpus Razor (QAD): https://github.com/mann1x/omnimergekit/tree/main/recipes/qwen4_35b_a3b_prune/qad_corpus_27b_razor
- Receta QAD: https://github.com/mann1x/omk-model-optimizer/tree/omk-main/omk_qad/recipes/qwen4_27b_ternary_qad
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
