# Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-31B-it-Pascal-sm61-GGUF es una conversión cuantizada en formato GGUF del modelo google/gemma-4-31B-it, publicada por el usuario Beer-Gut-Boomer. No se trata de un modelo nuevo ni de un fine-tuning: los pesos del modelo base se mantienen intactos (sin LoRA ni actualizaciones por RL) y el trabajo se centra en producir cuantizaciones K-quant lineales (Q4_K, Q6_K, Q8_0) calibradas específicamente para GPUs NVIDIA Pascal (sm_61, GP108 a GP102) y hosts antiguos con AVX1.

El modelo base tiene 30.697.345.596 parámetros (aproximadamente 31B) y está orientado a generación de texto conversacional. La relevancia de esta release radica en que las GGUF comunitarias habituales se optimizan para Tensor Cores de Ampere/Hopper y CPUs AVX2/AVX-512, lo que deja sin opciones eficientes a estaciones de trabajo con GTX 1050 Ti, GTX 1070/1080, Quadro P5000/P6000 o Tesla P40, que carecen de Tensor Cores y tienen una tasa FP16 nativa muy baja (1:64) pero sí soportan INT8 mediante `__dp4a`.

La cuantización se ha calibrado con `llama-imatrix` sobre un corpus de unos 630K tokens con énfasis en código (40% Python/C++17/CUDA), tool calling y JSON (25%), matemáticas y razonamiento (20%) y prosa (15%), con el objetivo de preservar los pesos sensibles a sintaxis y esquemas de herramientas. El repositorio ocupa 75,5 GB e incluye varios ficheros GGUF auditados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura del modelo base google/gemma-4-31B-it; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 30.697.345.596 (~31B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (se menciona un KV de 131K en las recetas de despliegue, sin confirmar como contexto oficial) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (K-quants lineales de ancho de bits par; normas y routers en F32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / ik_llama.cpp) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-31B-it es un transformer de aproximadamente 31B parámetros orientado a generación de texto conversacional. Esta release no modifica los pesos: el autor indica explícitamente `do_lora = False`, es decir, cero entrenamiento por gradiente, sin LoRA ni RL, para evitar olvido catastrófico y deriva de comportamiento respecto al modelo original. El trabajo consiste en convertir los checkpoints nativos (incluido MXFP4 cuando está presente) y cuantizarlos a K-quants lineales.

La innovación técnica de esta release es la calibración con `llama-imatrix` sobre un corpus de ~630K tokens (40% Python/C++17/CUDA sm_61, 25% tool call/JSON, 20% matemáticas y razonamiento, 15% prosa) para que el redondeo de Q4_K y Q6_K preserve los pesos de alta energía asociados a código y tool calling. La cuantización se restringe a Q4_K, Q6_K y Q8_0 con normas y routers en F32, y se audita con `pascal_gguf_audit.py` para garantizar cero tensores BF16, F16, IQ*, Q3_K, Q5_K o MXFP4, acompañado de sumas SHA256. La justificación es de hardware: Pascal sm_61 no tiene Tensor Cores, tiene una tasa FP16 nativa de 1:64 y sí dispone de INT8 vía `__dp4a`; el bloque `block_q4_K` (144 B, `qs[128]`) se alinea con líneas de caché GPU de 128 B y desempaqueta nibbles de 4 bits en 2 operaciones ALU antes de `__dp4a`, frente a las tablas de búsqueda de 9 operaciones de IQ4_XS.

No se dispone de información sobre el dataset de preentrenamiento del modelo base, el número total de tokens de entrenamiento ni si se aplicó RLHF o DPO en su construcción.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline text-generation, etiqueta conversational).
- Razonamiento y matemáticas: la calibración imatrix incluye un 20% de matemáticas y razonamiento.
- Generación de código: el corpus de calibración dedica un 40% a Python, C++17 y CUDA sm_61.
- Tool calling / function calling: el 25% del corpus de calibración cubre tool call y JSON, con refuerzo del formato JSON estricto de llamadas a herramientas.
- Salida estructurada en JSON orientada a esquemas de herramientas.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información proporcionada).
- Modo thinking: la model card menciona etiquetas think en el contexto de RL para tool calling, pero no se detalla su comportamiento en esta release.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con salida estructurada y tool calling, gracias a la calibración específica sobre JSON y esquemas de herramientas que reduce el riesgo de romper el formato en cuantizaciones Q4_K.
- Generación de código en producción: la calibración imatrix con 40% de Python/C++17/CUDA preserva los pesos sensibles a sintaxis, lo que permite integrar el modelo en pipelines de CI/CD para revisión de código, generación de tests o parches sobre GPUs Pascal ya existentes en la infraestructura.
- Asistentes de desarrollo en estaciones de trabajo antiguas: equipos con Quadro P6000 24 GB, Tesla P40 o GTX 1080 Ti pueden ejecutar el modelo en local con Q4_K (~16,44 GiB) sin necesidad de migrar a Ampere o Hopper, usando llama.cpp o ik_llama.cpp con soporte sm_61.
- Agentes con tool calling sobre hardware legado: el formato JSON reforzado y el soporte de `__dp4a` en Pascal permiten desplegar agentes multi-paso en flotas de GPUs sin Tensor Cores, con el motor PolyStrata cuando los pesos exceden la VRAM de una sola tarjeta.
- Razonamiento matemático asistido en entornos educativos o de investigación con presupuesto limitado: la cuantización Q6_K (~25 GiB) o Q8_0 (~33 GiB) en configuraciones dual-GPU P6000 48 GB permite ejecutar el modelo con mayor fidelidad numérica que Q4_K.
- Procesamiento de documentos y extracción de datos estructurados: la combinación de tool calling y salida JSON calibrada permite generar extracciones con esquema fijo en servidores con GPUs Pascal y CPUs AVX1.
- Evaluación comparativa de cuantizaciones: el repositorio incluye varios ficheros GGUF auditados (Q4_K, Q6_K, Q8_0) con sumas SHA256, lo que facilita estudios de degradación por cuantización en tareas de código y tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas equivalentes para esta release ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K ~16,44 GiB; Q6_K ~25 GiB; Q8_0 ~33 GiB (según la tabla de ficheros y las notas de la model card).
- GPU recomendadas para esta release: Quadro P6000 24 GB (Q4_K en una sola tarjeta), dual Quadro P6000 48 GB (Q6_K y Q8_0), Tesla P40, GTX 1080 Ti, GTX 1070/1080, Quadro P5000, Quadro P2000/P2200, GTX 1050 Ti y GT 1030 (estas últimas solo con offload a RAM del host).
- Cabe en GPU consumer: sí, en GPUs Pascal consumer como GTX 1080 Ti (11 GB) únicamente con offload parcial mediante PolyStrata; en GPUs Ampere o superiores con 24 GB o más, Q4_K cabe íntegramente.
- Opciones de despliegue: llama.cpp, ik_llama.cpp con soporte sm_61, Pascal-GP102-sFNX-Port, PolyStrata (strata-poly) para configuraciones out-of-VRAM, y motores multi-GPU tipo Q4R sFNX Race o Qwen3.8-27B sFNX para TP=2. No se menciona soporte de vLLM, TGI ni Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponible. La model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-31B-it-Pascal-sm61-GGUF | ~31B | no disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face (GGUF) |
| google/gemma-4-31B-it (base) | ~31B | no disponible | Sin datos en la informacion proporcionada | apache-2.0 | Hugging Face |
| Otras GGUF comunitarias de Gemma-4-31B-it | ~31B | no disponible | Sin datos en la informacion proporcionada | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a otras cuantizaciones comunitarias del mismo modelo, ya que la información proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan comparar con alternativas de otros fabricantes. La diferencia principal de esta release frente a otras GGUF es la restricción a K-quants lineales pares (Q4_K, Q6_K, Q8_0) con auditoría de tensores prohibidos y calibración imatrix orientada a código y tool calling para Pascal sm_61.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al no haberse modificado los pesos del modelo base, los sesgos de google/gemma-4-31B-it se heredan íntegramente.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta cuantización; la cuantización Q4_K introduce degradación numérica adicional respecto a los pesos originales, mitigada pero no eliminada por la calibración imatrix.
- Limitaciones de contexto o idioma: los idiomas soportados no están declarados en la información proporcionada. La longitud de contexto oficial del modelo base no se detalla; la model card menciona un KV de 131K en las recetas de despliegue, pero no confirma que sea el contexto máximo del modelo.
- Restricciones de licencia: la licencia declarada es apache-2.0, pero conviene verificar la licencia del modelo base google/gemma-4-31B-it antes de uso comercial, ya que la model card de esta release no detalla términos adicionales.
- Caveats para producción: la release está optimizada para Pascal sm_61 y hosts AVX1; en GPUs Ampere o superiores puede no aprovechar Tensor Cores y rendir por debajo de otras GGUF. El despliegue out-of-VRAM requiere PolyStrata, un motor no estándar. La ausencia de benchmarks publicados impide garantizar el rendimiento en tareas concretas sin evaluación propia.
- La calibración imatrix está sesgada hacia código, tool calling, matemáticas y prosa en proporciones fijas (40/25/20/15), lo que puede penalizar ligeramente dominios no representados en ese corpus.

## Enlaces

- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-31B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de la factoría de cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- Motor PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Motor Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Motor Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
