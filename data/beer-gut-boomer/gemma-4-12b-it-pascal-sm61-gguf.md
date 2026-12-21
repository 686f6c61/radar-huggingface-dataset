# Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF

## Resumen

Gemma-4-12B-it-Pascal-sm61-GGUF es una redistribucion cuantizada en formato GGUF del modelo google/gemma-4-12B-it, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". El objetivo no es mejorar el modelo base, sino producir una conversion auditable y optimizada especificamente para GPUs NVIDIA Pascal (compute capability sm_61, familias GP108 a GP102) y CPUs antiguas con AVX1, entornos donde las cuantizaciones comunitarias habituales rinden peor o directamente fallan por depender de Tensor Cores, BF16 o kernels AVX2/AVX-512.

El modelo base tiene 11.907.350.576 parametros (aproximadamente 12B, arquitectura densa) y se distribuye bajo licencia Apache 2.0. Esta release se centra en tres decisiones tecnicas: cero entrenamiento por gradiente (sin LoRA ni RL, para evitar deriva de comportamiento), calibracion con llama-imatrix sobre un corpus propio de unos 630K tokens orientado a codigo y tool calling, y cuantizacion restringida a K-quants lineales de ancho par (Q4_K, Q6_K, Q8_0) con normas y routers en F32. El resultado es un repositorio de 29,4 GB con varios ficheros GGUF y verificacion SHA256.

Su relevancia actual es de nicho pero muy concreta: permite ejecutar un modelo conversacional de 12B en tarjetas como GTX 1070/1080, Quadro P5000 o Tesla P40 con un perfil de cuantizacion disenado para el hardware real de esas GPUs, algo que las releases estandar no garantizan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-12B-it; detalles de capas no disponibles) |
| Parametros totales | 11.907.350.576 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la model card menciona KV de 131K en recetas de despliegue) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo K-quants lineales de ancho par; normas y routers en F32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, ejecutable con llama.cpp y derivados) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 12B parametros de Google. Esta release no aplica ningun tipo de entrenamiento adicional: la model card indica explicitamente `do_lora = False`, es decir, cero gradiente, cero LoRA y cero RL sobre los pesos originales. La razon declarada es evitar olvido catastrofico y deriva de comportamiento durante la conversion, incluyendo checkpoints nativos en MXFP4 cuando existen.

Las innovaciones de esta release son de proceso de cuantizacion, no de arquitectura. Primero, una calibracion con `llama-imatrix` sobre un corpus propio de aproximadamente 630K tokens con esta composicion: 40% Python/C++17/CUDA orientado a sm_61, 25% tool calling y JSON, 20% matematicas y razonamiento, y 15% prosa. Segundo, una restriccion estricta del perfil de cuantizacion a Q4_K, Q6_K y Q8_0 con normas y routers en F32, prohibiendo BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. La justificacion tecnica es que Pascal sm_61 carece de Tensor Cores, tiene una tasa nativa de FP16 de 1:64 y si dispone de INT8 via `__dp4a`; el bloque `block_q4_K` (144 bytes, `qs[128]`) se alinea con lineas de cache de 128 bytes y desempaqueta nibbles de 4 bits en dos operaciones ALU antes del `__dp4a`, frente a las tablas de lookup de 9 operaciones de IQ4_XS o el trafico extra de mascaras de Q5_K. Tercero, una auditoria automatizada con `pascal_gguf_audit.py` que verifica cero tensores prohibidos, acompanada de ficheros SHA256SUMS.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matematicas, reforzados en la calibracion imatrix con un 20% del corpus.
- Generacion de codigo en Python, C++17 y CUDA, con un 40% del corpus de calibracion dedicado a estos lenguajes.
- Tool calling y function calling en formato JSON, con un 25% del corpus orientado a `<tool_call>` y JSON; la model card menciona etiquetas think para el modo de razonamiento.
- Salidas estructuradas en JSON, beneficiadas por la calibracion especifica de tool schemas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision, audio u otras modalidades: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estaciones de trabajo antiguas: un desarrollador con una GTX 1080 Ti (11 GB) puede cargar el fichero Q6_K y usar el modelo para autocompletado, explicacion de codigo y generacion de funciones Python o C++17, aprovechando la calibracion imatrix orientada a codigo que preserva pesos sensibles a sintaxis.
- Automatizacion de tool calling en pipelines internos: el modelo puede generar llamadas JSON a APIs con esquemas estrictos gracias al 25% del corpus de calibracion dedicado a `<tool_call>` y JSON, integrándose en scripts de orquestacion que ejecutan herramientas locales.
- Atencion al cliente o chat multi-turno en entornos con hardware legacy: el formato conversacional del modelo base y su ventana de contexto (131K segun las recetas de despliegue de la model card) permiten mantener conversaciones largas en servidores con Tesla P40 o Quadro P6000.
- Generacion asistida de codigo CUDA para sm_61: el corpus de calibracion incluye CUDA orientado a sm_61, por lo que el modelo es especialmente adecuado para escribir kernels `__dp4a` o codigo de bajo nivel para GPUs Pascal.
- Razonamiento matematico en entornos educativos o de investigacion sin GPU moderna: con Q4_K (6,50 GiB) cabe en GPUs de 8 GB como GTX 1070/1080, permitiendo desplegar un modelo de 12B en laboratorios con hardware de hace una decada.
- Despliegue con offload en GPUs de 4 GB: mediante PolyStrata (`PeerExpertCache`), el modelo puede ejecutarse en tarjetas como RTX 1050 Ti 4 GB con apoyo de RAM del host, util para prototipado en equipos Z420 o similares.
- Evaluacion comparativa de cuantizaciones: investigadores que estudian el impacto de K-quants en modelos de 12B pueden usar este repo como referencia auditable con SHA256SUMS y perfil de cuantizacion documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero Q4_K ocupa 6,50 GiB y es el de menor huella; el repo completo pesa 29,4 GB, por lo que existen variantes Q6_K y Q8_0 de mayor tamano (tamanos exactos por fichero no disponibles en el extracto).
- GPU recomendadas segun la model card: Tier 3 (8-16 GB, GP104) con GTX 1070/1080, Quadro P4 y Quadro P5000; tambien menciona GTX 1080 Ti 11 GB para Q6_K, P5000 16 GB para Q8_0, y GPUs de 4 GB como GT 1030, GTX 1050 Ti y Quadro P2000/P2200 con offload.
- Cabe en GPU consumer: si, en GTX 1070/1080 8 GB con Q4_K, GTX 1080 Ti 11 GB con Q6_K y Quadro P5000 16 GB con Q8_0. En GPUs de 4 GB requiere PolyStrata u offload a RAM.
- Opciones de despliegue: llama.cpp (custom y estandar), ik_llama.cpp con soporte sm_61, Pascal-GP102-sFNX-Port, PolyStrata (`strata-poly`) para offload, y motores multi-GPU con TP=2 y BAR1 P2P Ring para dual P6000/P40.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de hardware: la release esta pensada para GPUs sin Tensor Cores y hosts con AVX1 sin AVX2/FMA/BMI2 (por ejemplo, Ivy Bridge), por lo que los kernels emplean `__dp4a` y K-quants lineales en lugar de rutas BF16 o IQ*.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-Pascal-sm61-GGUF (esta release) | 11,9B | No disponible | Benchmarks no disponibles | Apache 2.0 | Hugging Face, 1724 descargas, 1 like |
| google/gemma-4-12B-it (modelo base) | 11,9B | No disponible | Benchmarks no disponibles en esta ficha | Apache 2.0 | Hugging Face (modelo oficial) |
| GGUFs comunitarios estandar de Gemma-4-12B-it | 11,9B | No disponible | No disponible | Apache 2.0 | Hugging Face (multitud de repos) |
| Gemma-4-26B-A4B (mencionado en la model card como MoE) | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado por el autor) |

La diferencia clave frente al modelo base y a los GGUFs comunitarios es el publico objetivo: esta release aplica cuantizacion lineal de ancho par con auditoria y calibracion imatrix orientada a codigo y tool calling, mientras que las conversiones estandar se optimizan para Ampere/Hopper y CPUs AVX2/AVX-512.

## Limitaciones y advertencias

- La release no anade entrenamiento ni fine-tuning: cualquier sesgo, alucinacion o limitacion del modelo base google/gemma-4-12B-it se conserva intacta.
- La cuantizacion Q4_K introduce perdida de precision respecto a los pesos originales; aunque la calibracion imatrix mitiga el impacto en codigo y tool calling, no lo elimina.
- Los idiomas soportados no estan documentados en la informacion disponible; el modelo base de Google suele ser multilingue, pero no hay confirmacion en esta ficha.
- La longitud de contexto no esta confirmada en la informacion proporcionada; la model card menciona KV de 131K en recetas de despliegue, pero no es una especificacion oficial del modelo.
- El perfil de cuantizacion esta restringido deliberadamente a Q4_K, Q6_K y Q8_0: no hay variantes Q2_K, Q3_K, Q5_K ni IQ* para usuarios que necesiten menor huella o mayor calidad que Q8_0.
- El modelo esta optimizado para Pascal sm_61 y AVX1; en GPUs Ampere/Hopper o CPUs AVX-512 puede no aprovechar las rutas rapidas de cuantizacion y no es la opcion mas eficiente.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base google/gemma-4-12B-it, ya que esta release es una redistribucion.
- El repositorio tiene 1 like y 1724 descargas: es una release de nicho con poca validacion comunitaria; conviene ejecutar la auditoria SHA256SUMS antes de usarla en produccion.
- El autor recomienda PolyStrata para pesos que excedan la VRAM de una sola tarjeta; sin ese motor, los ficheros Q6_K y Q8_0 pueden no caber en GPUs de 8 GB.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Gemma-4-12B-it-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Proyecto Pascal sm_61 LLM Training Factory: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoria pascal_gguf_audit.py: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores y modelos: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (offload en Z420 con RTX 1050 Ti 4 GB): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race (multi-GPU dual P6000/P40): https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX (motor de inferencia denso): https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
