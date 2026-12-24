# Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-E2B-it-Pascal-sm61-GGUF es una distribucion cuantizada en formato GGUF del modelo google/gemma-4-E2B-it, publicada por el usuario Beer-Gut-Boomer dentro de su iniciativa "Pascal Factory". El objetivo no es entrenar un modelo nuevo, sino ofrecer una conversion auditable y optimizada para GPU NVIDIA con arquitectura Pascal (compute capability sm_61, del GP108 al GP102) y hosts antiguos con AVX1, donde las cuantizaciones GGUF habituales, pensadas para Ampere/Hopper y AVX2/AVX-512, presentan deficiencias de rendimiento y precision.

El modelo base es instructivo y conversacional, con 4.647.450.147 parametros segun los metadatos del Hub, y esta optimizado para generacion de codigo y llamadas a herramientas mediante una calibracion imatrix especifica. La publicacion incluye dos ficheros GGUF estrictamente lineales (Q4_K y Q8_0), sin tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4, verificados automaticamente y acompanados de SHA256SUMS. La licencia declarada es apache-2.0 y el repositorio acumula 3.552 descargas desde su creacion el 14 de diciembre de 2026.

La relevancia inmediata radica en su nicho: permite ejecutar un modelo de 4,6 B de parametros en tarjetas consumer antiguas como GT 1030 o GTX 1050 Ti, alineando los bloques Q4_K a lineas de cache de 128 B y explotando las instrucciones INT8 `__dp4a` que Pascal si soporta, aunque carezca de Tensor Cores y de FP16 nativo eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base google/gemma-4-E2B-it; cuantizacion GGUF lineal K-quant) |
| Parametros totales | 4.647.450.147 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (q4k, 3,16 GiB), Q8_0 (4,64 GiB); normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp; endpoint compatible) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base google/gemma-4-E2B-it: no se especifica si es transformer denso o MoE, ni numero de capas, dimension de atencion o ventana de contexto. Si se detalla el proceso de cuantizacion, que parte de los checkpoints nativos del modelo base (incluido MXFP4 donde estuviera presente) y aplica una conversion sin ajuste fino de pesos (`do_lora = False`, sin LoRA ni RL sobre los pesos base) para evitar olvido catastrofico y deriva de comportamiento.

La calibracion se realizo con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens, verificado para evitar fugas, con la composicion siguiente: 40% Python/C++17/CUDA orientado a sm_61, 25% `<tool_call>` y JSON, 20% matematicas y razonamiento, y 15% prosa. Las importancias de activacion guian el redondeo de Q4_K y Q6_K para preservar los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. La cuantizacion se restringe a K-quants lineales de anchura par (Q4_K, Q6_K, Q8_0) con normas y routers en F32, y cada shard se audita con `pascal_gguf_audit.py`, que confirma cero tensores prohibidos, junto a un fichero SHA256SUMS.

La racionalidad tecnica del perfil es concreta: Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa de FP16 de 1:64 y si dispone de `__dp4a` INT8 rapido. El bloque `block_q4_K` (144 B, con `qs[128]`) se alinea a lineas de cache de 128 B y desempaqueta nibbles lineales de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de busqueda de IQ4_XS y el trafico extra de mascaras de Q5_K. La model card menciona tambien tecnicas de take-targeted LoRA y QAT-LoRA, asi como recompensas GRPO y destilacion de draft `DFlash2`, pero acotadas a otros modelos de la coleccion; en este repositorio se aplica la conversion sin deriva.

## Capacidades

- Generacion de texto conversacional en un unico turno y en multi-turno, segun el pipeline de la libreria base (text-generation, conversacional).
- Generacion de codigo en Python, C++17 y CUDA sm_61, favorecida por la calibracion imatrix orientada a esos lenguajes.
- Llamadas a herramientas y function calling con formato `<tool_call>` y salidas JSON, reforzadas en el corpus de calibracion.
- Razonamiento matematico y de proposito general, con un 20% del corpus de calibracion dedicado a matematicas y razonamiento.
- Modo de razonamiento con etiquetas think, segun se menciona en la model card al referirse a las recompensas de RL del pipeline general.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponible en la informacion proporcionada.
- Compatibilidad con llama.cpp y con inferencia mediante backend INT8 `__dp4a` en GPU Pascal; ejecucion en hosts AVX1 sin AVX2, FMA ni BMI2.

## Casos de uso

- Inferencia local en hardware antiguo: ejecutar un modelo instructivo de 4,6 B en tarjetas como GT 1030 (2 GB) con Q4_K o GTX 1050 Ti (4 GB) con Q8_0, sin necesidad de comprar GPU moderna, manteniendo precisión aceptable gracias a la calibracion imatrix.
- Asistente de programacion offline: generar codigo Python, C++17 o CUDA en un puesto de trabajo con Quadro P2000/P2200 o GTX 1070, aprovechando la calibracion específica en esos lenguajes y la cuantizacion Q4_K con bloques alineados a cache.
- Automatizacion con tool calling en entornos JSON: construir asistentes que generen llamadas a funciones en formato `<tool_call>` con un 25% del corpus de calibracion dedicado a esquemas JSON, reduciendo el fallo de formato en produccion.
- Despliegue en servidores legacy con query en streaming: usar llama.cpp sobre una Tesla P40 o GTX 1080 Ti para servir respuestas de un chatbot interno, aprovechando los 4,64 GiB de Q8_0 como version de mayor precision.
- Reproducibilidad de cuantizaciones: validar conversiones GGUF en pipelines propios mediante los scripts `pascal_gguf_audit.py`, SHA256SUMS y el estandar estricto de K-quants sin tensores prohibidos, útil para auditoria de la cadena de suministro de pesos.
- Experimentacion docente en infraestructura de bajo presupuesto: usar el Q4_K de 3,16 GiB en un HP Z420 o similar con GPU GP102/GP106/GP107/GP108 para demonstrations de inferencia LLM en alumnos, con tiempos de prefilling/decoding que la model card verifica en hardware real.
- Evaluacion de agentes multi-paso con razonamiento: emplear el modo con etiquetas think en tareas de matemáticas y razonamiento donde el coste por token en Pascal obliga a modelos pequeños cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay tablas con MMLU, HumanEval, GSM8K ni evaluaciones comparativas del modelo base o de las cuantizaciones en la ficha proporcionada; la model card se limita a describir la metodologia de cuantizacion, la auditoria de tensores y la verificacion de ficheros SHA256SUMS.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,16 GiB para `gemma4_e2b-pascal_q4k.gguf` y 4,64 GiB para `gemma4_e2b-pascal_q8_0.gguf`, sin incluir el overhead del contexto KV.
- GPU recomendadas por la model card: tier 0 (2–4 GB Pascal) con GT 1030, GTX 1050 Ti; Cubre tambien Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000.
- Cabe en GPU consumer: si, en GT 1030 2 GB con Q4_K (bajo overhead) y GTX 1050 Ti 4 GB con Q8_0; tambien en GP106/GP107/GP108 de gamas medias.
- Opciones de despliegue: llama.cpp (formato GGUF, con backend INT8 `__dp4a`), y cualquier entorno basado en llama-cpp, incluido Ollama si admite GGUF local; no se documenta vLLM ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card menciona verificaciones de prefill/decoding en HP Z420 con GP102, GP106, GP107 y GP108, pero los datos quedan truncados en el extracto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-it-Pascal-sm61-GGUF (Q4_K) | 4.647.450.147 | no disponible | no disponible | apache-2.0 | Hugging Face, 3.552 descargas, GGUF |
| google/gemma-4-E2B-it (modelo base) | no disponible | no disponible | no disponible | apache-2.0 (heredada) | Hugging Face (repositorio oficial) |
| Q4_K de la coleccion Pascal Factory (por ejemplo `Q4R 35B`) | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma coleccion) |
| GGUF comunitario estandar de Gemma-4-E2B-it | ~4,6 B | no disponible | no disponible | apache-2.0 | Hugging Face (repositorios comunitarios) |

No hay datos cuantitativos de benchmarks para establecer una comparativa de rendimiento; la diferencia observable se limita a la compatibilidad con sm_61, la auditoria de tensores y la calibracion imatrix de codigo y tool calling.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto a los pesos nativos del modelo base, aunque se mitiga con imatrix; el Q8_0 de 4,64 GiB debe usarse si la memoria lo permite.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion no lo elimina, y los datos sobre calidad post-cuantizacion no se proporcionan.
- Los idiomas soportados no estan declarados en la informacion disponible; no se garantiza un rendimiento multi-idioma especifico.
- El modo con etiquetas think y el tool calling `<tool_call>` dependen del formato del prompt y del plantilla conversacional; el extracto de la model card esta truncado y no detalla el template exacto.
- La licencia apache-2.0 debe aplicarse respetando la del modelo base y sus condiciones de uso (Gemma), comprobando los terminos del repositorio google/gemma-4-E2B-it antes de distribuir derivados.
- La auditoria cubre los tensores del GGUF y sumas SHA256, pero no la semantica del modelo ni la calidad de respuestas en produccion.
- La model card esta truncada en el bloque de verificacion en hardware HP Z420, por lo que no se dispone de metricas de throughput reales para dimensionar servidores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-E2B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Pascal sm61 Architecture Guide (Space): https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Coleccion completa Pascal Factory: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Coleccion Starter HomeLab (2–6 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Estudio economico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Articulo de filosofia: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor cloud en vivo: https://hypo30285.github.io/pascal-factory-monitor/
