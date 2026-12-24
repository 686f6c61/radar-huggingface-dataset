# Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E4B-it-Pascal-sm61-GGUF es una conversion y ajuste fino del modelo google/gemma-4-E4B-it, publicado por el usuario Beer-Gut-Boomer bajo el paraguas de su proyecto "Pascal Factory". Se trata de una distribucion GGUF orientada especificamente a GPU NVIDIA Pascal (arquitectura sm_61, desde GP108 hasta GP102) y a CPU antiguas con AVX1 sin AVX2, un nicho que las cuantizaciones comunitarias habituales (pensadas para Tensor Cores y AVX2/AVX-512) suelen desatender.

El modelo conserva la arquitectura y el conocimiento del modelo base de Google, pero anade un LoRA de ajuste supervisado enfocado en generacion de codigo y tool calling (3.783 ejemplos verificados por ejecucion), calibracion con llama-imatrix sobre un corpus de codigo, y una cuantizacion estricta limitada a Q4_K, Q6_K y Q8_0 con normas y routers en F32, auditada para excluir formatos que penalizan a Pascal (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4). El repositorio ocupa 19,5 GB y ofrece tres variantes GGUF de 4,85, 5,80 y 7,48 GiB.

Su relevancia actual es practica: permite ejecutar un modelo instructivo de calidad en hardware de 4 a 6 GB de VRAM (GTX 1050 Ti, Quadro P2000/P2200) mediante decodificacion RNE optimizada con la instruccion __dp4a de enteros de 8 bits. La ficha recoge unicamente los datos publicados por el autor; no se dispone de informacion sobre benchmarks, idiomas o parametros declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base google/gemma-4-E4B-it (arquitectura no detallada en la documentacion); pesos en formato GGUF para inferencia |
| Parametros totales | No disponible (el recuento de parametros del Hub figura sin verificar y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K (pesos) + Q6_K (embeddings/output) + F32 en normas y routers; Q6_K + Q8_0 output; Q8_0 en todas las capas. Excluidos: BF16, F16, IQ*, Q3_K, Q5_K, MXFP4 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama-cpp), tres ficheros: 4,85 GiB (Q4_K), 5,80 GiB (Q6_K), 7,48 GiB (Q8_0) |

## Arquitectura y entrenamiento

El autor parte del modelo instructivo google/gemma-4-E4B-it y lo somete a un ajuste fino LoRA-targeted sobre las proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), con r=16, lora_alpha=32, learning rate 2e-5 y planificacion coseno, durante 120 pasos. El conjunto de entrenamiento son 3.783 ejemplos de codigo y tool calling verificados por ejecucion (formato JSONL), sin solapamiento con los conjuntos de evaluacion coding_eval_v1, y el adaptador se fusiona posteriormente en BF16 sobre el modelo base.

Tras la fusion, se aplica calibracion con llama-imatrix sobre un corpus de aproximadamente 630K tokens denominado imatrix_pascal_coding.txt, compuesto por un 40% de Python, C++17 y CUDA orientado a sm_61, un 25% de llamadas a herramientas y JSON, un 20% de matematicas y razonamiento y un 15% de prosa. El objetivo de la calibracion es proteger los pesos mas sensibles a la sintaxis y a los esquemas de herramientas durante el redondeo a 4 bits. Por ultimo, se cuantiza a K-quants lineales (Q4_K, Q6_K, Q8_0) con normas y routers en F32, y se audita de forma binaria con pascal_gguf_audit.py mas sumas SHA256 para garantizar la ausencia de formatos prohibidos. La motivacion de esta restriccion es tecnica: Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa FP16 de 1:64 y su mejor rendimiento de enteros llega con __dp4a, que funciona con cuantizacion lineal; block_q4_K (144 bytes, 128 elementos) se alinea con lineas de cache de 128 bytes y desempaqueta nibbles en dos operaciones antes de __dp4a, frente a las tablas de busqueda de IQ4_XS o los bitmasks adicionales de Q5_K. El autor menciona tambien tecnicas de QAT-LoRA con STE y GRPO/DFlash2 en otras variantes de su coleccion, pero no las atribuye a este modelo concreto; en la tabla de ficheros solo describe esta version como ajuste LoRA fusionado.

## Capacidades

- Generacion de texto conversacional e instructiva en la linea del modelo base Gemma-4-E4B-it.
- Generacion de codigo reforzada por el ajuste fino LoRA sobre Python, C++17 y CUDA (3.783 ejemplos verificados por ejecucion).
- Soporte de tool calling y formatos JSON estructurados, reforzado tanto con el LoRA como con la calibracion imatrix especifica de llamadas a herramientas.
- Razonamiento y matematicas (cubierto en el 20% del corpus de calibracion, aunque sin datos de evaluacion publicados).
- Capacidades multilingues: no disponibles en la documentacion; no se declara lista de idiomas.
- Capa de deprecacion RNE compatible con llama-cpp en GPU Pascal y CPU AVX1.
- El autor menciona etiquetas think en la descripcion de su pipeline de RL y DFlash2, pero no esta confirmado que esta variante concreta las exponga en ejecucion.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: desarrollo o edicion asistida de codigo en equipos con GTX 1050 Ti, Quadro P2000 o incluso CPU AVX1 sin GPU, usando el fichero Q4_K de 4,85 GiB. El ajuste LoRA y la calibracion imatrix protegen sintaxis y llamadas a herramientas en escenarios de VRAM limitada.
- Generacion de scripts CUDA/Python en entornos de laboratorio con GPUs Pascal: util para escribir kernels o herramientas de automatizacion en maquinas con Tesla P40, GTX 1080 Ti o P2200, donde otras cuantizaciones modernas (IQ*, Q5_K) no ofrecen buen rendimiento.
- Integracion de tool calling en pipelines locales: el ajuste LoRA sobre JSON de herramientas permite llamadas estructuradas a funciones en flujos deterministicos dentro de miniaplicaciones en llama-cpp.
- Prototipado offline y pruebas de privacidad: despliegue en portatiles u home-labs sin conectividad externa, usando el formato Q6_K (5,80 GiB) o Q8_0 (7,48 GiB) para mayor precision, con licencia Apache 2.0 sin restricciones comerciales conocidas.
- Autocompletado y refactorizacion asistida en editores locales: el modelo puede servir de servidor local (llama-cpp con API compatible con endpoints) para integrarse con extensiones de IDE.
- Benchmarking y educacion en hardware legacy: el autor documenta auditorias de cuantizacion y guias de arquitectura sm_61; este GGUF sirve como referencia para estudiar el impacto de Q4_K/Q6_K/Q8_0 en precision y throughput sobre GPUs sin Tensor Cores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente una auditoria automatica de formato de tensores (ausencia de BF16, F16, IQ*, Q3_K, Q5_K y MXFP4) y sumas SHA256, sin cifras de MMLU, HumanEval, GSM8K ni similares, ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: la documentacion indica colocacion orientada por fichero: Q4_K (4,85 GiB) como opcion minima para GTX 1050 Ti 4 GB; Q6_K (5,80 GiB) para GPU Pascal de 8-24 GB; Q8_0 (7,48 GiB) para maxima precision y velocidad con __dp4a.
- GPU objetivo: familia Pascal sm_61, desde GP108 hasta GP102: GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000. No se mencionan requisitos recomendados para A100, H100 o RTX 4090.
- CPU: tambien dirigido a hosts antiguos Intel Ivy Bridge (AVX1 + F16C, sin AVX2, FMA ni BMI2), pensando para ejecuciones sin GPU.
- Opciones de despliegue: llama-cpp (libreria declarada gguf); el repositorio lleva el tag endpoints_compatible, lo que sugiere integracion con servidores locales compatibles. No se documenta soporte para vLLM, TGI, Ollama u otros frameworks.
- Latencia y throughput: no disponibles. No se publican numeros de tokens/s ni p50/p99 de latencia.
- Nota importante: el Hub advierte que el recuento de parametros del modelo esta sin verificar; no deben inferirse tamanos adicionales a partir de el. Los tamanos indicados corresponden a los ficheros GGUF publicados.

## Comparativa con modelos similares

No se dispone de comparativas publicadas por el autor. Como referencias externas, las variantes comunitarias de cuantizacion del mismo modelo base (google/gemma-4-E4B-it en GGUF) comparten arquitectura pero no estan optimizadas para sm_61 ni incluyen el ajuste LoRA de codigo/tool calling; los datos de parametros y contexto no estan disponibles en la informacion proporcionada, por lo que no se puede construir una tabla comparativa numerica fiable.

| Criterio | Gemma-4-E4B-it-Pascal-sm61-GGUF | Otras GGUF de Gemma-4-E4B-it | Modelos comparables de otro proveedor |
|---|---|---|---|
| Parametros | No disponible | No disponible | No disponible |
| Contexto | No disponible | No disponible | No disponible |
| Publico objetivo | Pascal sm_61 + CPU AVX1 | Ampere/Hopper + AVX2/AVX-512 | No disponible |
| Cuantizaciones | Q4_K, Q6_K, Q8_0 estricto | Tipicamente IQ*, Q3_K, Q5_K, MXFP4 | No disponible |
| Ajuste especifico | LoRA codigo + tool calling | Ausente | No disponible |
| Licencia | Apache 2.0 | Modelo base subyacente | No disponible |
| Benchmark publicado | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se ha publicado informacion sobre sesgos, tasas de alucinacion ni idiomas soportados; el modelo se hereda del base Gemma-4-E4B-it sin evaluaciones independientes documentadas.
- La auditoria del autor es estrica en cuanto al formato (cero BF16/F16/IQ*/Q3_K/Q5_K/MXFP4) y las sumas SHA256, pero no incluye evaluaciones de calidad frente a las cuantizaciones estandar del mismo modelo.
- El ajuste LoRA esta orientado principalmente a codigo y tool calling; otros dominios (prosa creativa, idiomas no ingleses, vision si el modelo base la tuviera) pueden verse afectados de forma no documentada.
- El repositorio ocupa 19,5 GB porque incluye los tres ficheros; para un despliegue real basta descargar uno solo (4,85, 5,80 o 7,48 GiB).
- La ponderacion "Tier 1/Tier 2 (4-6 GB)" corresponde al autor y es una guia orientativa; no se cuantifica con mediciones reales de VRAM en cada tarjeta.
- El recuento de parametros del Hub figura sin verificar; la licencia Apache 2.0 se aplica al repositorio de introspeccion, no necesariamente al modelo base google/gemma-4-E4B-it, cuyos terminos de uso deberian consultarse por separado.
- En produccion, la dependencia de llama-cpp limita la compatibilidad con ecosistemas de servidores (vLLM, TGI, Triton) que no se mencionan como soportados.
- No hay evidencia publicada de que esta variante exponga modo de pensamiento por etiquetas think; el autor lo describe en otras variantes de su coleccion.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E4B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Space de la guia de arquitectura sm_61 y auditoria pascal_gguf_audit.py: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa de la suite sm_61: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2-6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo filosofico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor en la nube: https://hypo30285.github.io/pascal-factory-monitor/
