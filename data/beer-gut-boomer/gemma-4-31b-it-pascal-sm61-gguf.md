# Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-31B-it-Pascal-sm61-GGUF es una redistribución en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario Beer-Gut-Boomer a través de un pipeline denominado "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". No se trata de un modelo nuevo ni de un ajuste fino: el autor declara explícitamente que no se aplicó entrenamiento con gradientes (do_lora = False), por lo que los pesos subyacentes son los del modelo base de Google. La aportación consiste en una cuantización K-quant estricta orientada a GPUs NVIDIA Pascal (sm_61, sin Tensor Cores) y a hosts con AVX1.

El objetivo declarado es cubrir un hueco de rendimiento y precisión en hardware antiguo: las GPUs Pascal (GTX 1050 Ti, GTX 1070/1080, Tesla P40, Quadro P6000) y CPUs Ivy Bridge carecen de Tensor Cores y de AVX2, mientras que la mayoría de GGUFs de la comunidad están optimizados para Ampere/Hopper. Para ello se emplea una matriz de importancia (imatrix) calibrada con un corpus de unos 630.000 tokens orientado a código y tool calling, y se restringe la cuantización a K-quants lineales de ancho de bits par (Q4_K, Q6_K, Q8_0) con normas y routers en F32.

El repositorio ocupa 75,5 GB y contiene múltiples ficheros GGUF correspondientes a distintos niveles de cuantización. Los metadatos del Hub indican 30.697.345.596 parámetros de pesos. La licencia declarada es Apache 2.0, heredada del modelo base. Es relevante ahora porque permite ejecutar un modelo de clase 31B en equipos con GPUs de 24 GB o incluso de 4 GB mediante offload a RAM, un escenario habitual en laboratorios, universidades y estaciones de trabajo heredadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base google/gemma-4-31B-it (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una reserva de KV de 131K en las recetas de despliegue, pero no se confirma como contexto maximo oficial) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho par; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base google/gemma-4-31B-it, un transformer de aproximadamente 30,7B parámetros. La model card de esta redistribución no describe la arquitectura interna del modelo original (número de capas, dimensiones, mecanismo de atención, si es denso o MoE) ni los datos de entrenamiento de Google, por lo que esos datos deben consultarse en la ficha oficial del modelo base y no están disponibles aquí.

Lo que sí documenta el autor es el proceso de conversión y cuantización. Primero, no se aplicó LoRA ni RL sobre los pesos: el ajuste fino con gradientes está desactivado (do_lora = False) para evitar olvido catastrófico y deriva de comportamiento. Segundo, se calibró una imatrix con llama-imatrix sobre un corpus de unos 630.000 tokens con la siguiente composición: 40 % Python/C++17/CUDA para sm_61, 25 % tool calling y JSON, 20 % matemáticas y razonamiento, y 15 % prosa. Esta calibración guía el redondeo de Q4_K y Q6_K para preservar los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas. Tercero, se cuantizó exclusivamente a Q4_K, Q6_K y Q8_0, con normas y routers en F32, y se auditó el resultado con el script pascal_gguf_audit.py, que verifica la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4, acompañado de sumas SHA256.

La justificación técnica del perfil de cuantización es concreta: Pascal sm_61 no tiene Tensor Cores y su tasa nativa de FP16 es 1:64, pero sí dispone de INT8 __dp4a. El bloque block_q4_K (144 bytes, qs[128]) se alinea con líneas de caché de 128 bytes y desempaqueta nibbles lineales de 4 bits en dos operaciones ALU antes de __dp4a, evitando las tablas de búsqueda de 9 operaciones de IQ4_XS y el tráfico extra de máscaras de Q5_K.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas del modelo base (idiomas exactos no disponibles).
- Razonamiento y matemáticas, reforzados en la calibración de la imatrix (20 % del corpus).
- Generación de código en Python, C++17 y CUDA sm_61, área prioritaria de la calibración (40 % del corpus).
- Soporte de tool calling y function calling con salida JSON estructurada (25 % del corpus de calibración).
- Modo de razonamiento con etiquetas think, mencionado en la model card como parte del formato de entrenamiento del modelo base.
- Capacidades de agente y razonamiento multi-paso, inferidas del soporte de tool calling y del formato de conversación.
- Compatibilidad con endpoints (tag endpoints_compatible) y pipeline text-generation.

## Casos de uso

- Asistente de código en estaciones de trabajo antiguas: el modelo puede generar y revisar código Python, C++17 y CUDA en equipos con Quadro P6000 o Tesla P40, gracias a una cuantización Q4_K de 16,44 GiB que cabe en 24 GB de VRAM y a una imatrix calibrada específicamente con código.
- Agente con tool calling en producción: la calibración con un 25 % de tokens de tool calling y JSON busca preservar la fiabilidad del formato de llamadas a herramientas, lo que permite integrarlo en pipelines que invocan APIs externas.
- Despliegue en hardware heredado con offload a RAM: mediante PolyStrata (PeerExpertCache) o llama.cpp con offload, el modelo puede ejecutarse en GPUs de 4 a 16 GB (por ejemplo, GTX 1050 Ti) descargando pesos a memoria del host.
- Inferencia multi-GPU en clústeres pequeños: con dos Quadro P6000 o dos Tesla P40 (44,5 GiB útiles) se pueden usar Q6_K (unos 25 GiB) o Q8_0 (unos 33 GiB) con tensor parallelism TP=2, adecuado para laboratorios con hardware de segunda mano.
- Razonamiento matemático y resolución de problemas: el 20 % del corpus de calibración en matemáticas y razonamiento, junto con el modo think del modelo base, lo hace apto para tareas de análisis y cálculo asistido.
- Evaluación comparativa de cuantizaciones: al ofrecer Q4_K, Q6_K y Q8_0 en un mismo repositorio, sirve para medir la degradación de calidad frente a VRAM en un mismo modelo y hardware.
- Sustitución de API en entornos con requisitos de privacidad: al ejecutarse localmente con licencia Apache 2.0, permite procesar código y documentos internos sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes, ni comparaciones numéricas con otras cuantizaciones del mismo modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K ocupa 16,44 GiB, Q6_K aproximadamente 25 GiB y Q8_0 aproximadamente 33 GiB, según las cifras de la model card.
- GPU recomendadas: Quadro P6000 (24 GB) para Q4_K en una sola tarjeta; dos Quadro P6000 o dos Tesla P40 (48 GB totales, 44,5 GiB utilizables) para Q6_K y Q8_0. El perfil objetivo declarado es Tier 4 (GP102, 24-48 GB).
- Cabe en GPU de consumo: el autor cita GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000 y GTX 1080 Ti como hardware objetivo, pero en tarjetas de menos de 24 GB requiere offload a RAM del host mediante PolyStrata o llama.cpp.
- Opciones de despliegue: llama.cpp (versión personalizada sm_61), ik_llama.cpp, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly), sFNX Race y sm61-fnx-moe para configuraciones multi-GPU.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de tokens por segundo.
- CPU: el pipeline apunta también a hosts Ivy Bridge (AVX1 + F16C, sin AVX2, FMA ni BMI2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Pascal-sm61-GGUF (este) | 30,7B | no disponible | GGUF Q4_K / Q6_K / Q8_0 auditado | apache-2.0 | Inferencia en Pascal sm_61 y AVX1 |
| google/gemma-4-31B-it (modelo base) | 30,7B | no disponible | pesos nativos del Hub | apache-2.0 | Modelo original de Google, sin cuantizacion para Pascal |
| GGUFs comunitarios estándar del mismo base | 30,7B | no disponible | GGUF con perfiles IQ*, Q3_K, Q5_K, MXFP4 | apache-2.0 (heredada) | Optimizados para Ampere/Hopper y AVX2/AVX-512 |

La diferencia frente al modelo base y frente a otras cuantizaciones comunitarias no está en los pesos ni en la arquitectura, sino en el perfil de cuantización y en la auditoría: ausencia de formatos problemáticos en Pascal (BF16, F16, IQ*, Q3_K, Q5_K, MXFP4), imatrix orientada a código y tool calling, y verificación mediante SHA256SUMS. No hay datos de rendimiento que permitan comparar la calidad resultante frente a esas alternativas.

## Limitaciones y advertencias

- No es un modelo nuevo: la calidad y los sesgos son los del modelo base google/gemma-4-31B-it; esta redistribución no corrige ni mitiga sesgos del original.
- Riesgo de alucinación: inherente al modelo base; la cuantización no lo reduce y la imatrix solo protege la fidelidad numérica de ciertos pesos.
- La cuantización Q4_K introduce pérdida de precisión frente a los pesos originales, aunque la calibración busca minimizarla en código y tool calling; Q8_0 es la opción más fiel del repositorio.
- Idiomas soportados no documentados en esta ficha; conviene verificar el soporte multilingüe en la ficha del modelo base antes de usarlo en producción en castellano.
- Longitud de contexto no confirmada: la mención a 131K aparece en recetas de despliegue, no como especificación oficial del modelo.
- Requiere motores de inferencia específicos o parcheados para sm_61 (ik_llama.cpp personalizado, PolyStrata, sFNX) si se quiere el rendimiento declarado; con llama.cpp estándar el rendimiento en Pascal puede ser inferior.
- El repositorio ocupa 75,5 GB, por lo que la descarga completa exige espacio en disco considerable; conviene descargar solo el fichero de cuantización necesario.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse también la licencia y los términos del modelo base de Google, de los que esta redistribución hereda condiciones.
- El autor del repositorio no es Google; la auditoría y el pipeline son de terceros, por lo que la fiabilidad del proceso depende de la revisión del código publicado en GitHub.
- No hay descargas ni likes registrados en el Hub en el momento de la consulta, lo que implica ausencia de validación comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Pipeline de entrenamiento y cuantización (GitHub): https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
