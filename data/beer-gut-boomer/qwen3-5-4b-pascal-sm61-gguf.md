# Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF

## Resumen
Qwen3.5-4B-Pascal-sm61-GGUF es una reedición cuantizada en formato GGUF del modelo base Qwen/Qwen3.5-4B, producida por el usuario Beer-Gut-Boomer dentro de un pipeline denominado "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". Su objetivo no es crear un modelo nuevo, sino adaptar el modelo original para que funcione de forma eficiente en GPU NVIDIA Pascal (arquitectura sm_61, como GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Tesla P40), tarjetas sin Tensor Cores y con una tasa nativa FP16 de 1:64, pero con soporte rápido de INT8 vía la instrucción `__dp4a`.

El proceso aplicado combina tres pasos: un ajuste fino LoRA orientado a programación y tool calling sobre 3.783 ejemplos verificados, una calibración con `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens con énfasis en Python/C++17/CUDA sm_61 y llamadas a herramientas en JSON, y una cuantización estricta a perfiles lineales Q4_K/Q6_K/Q8_0 con auditoría automática que garantiza la ausencia de tensores BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. El resultado es una familia de ficheros GGUF pensada para maximizar la precisión en tareas de código y tool calling sobre hardware antiguo.

La relevancia actual radica en que la mayoría de los GGUF de la comunidad se optimizan para Ampere/Hopper y CPUs AVX2/AVX-512, lo que deja sin alternativas bien ajustadas a estaciones de trabajo con Pascal o Ivy Bridge. Este repositorio ocupa ese hueco con un perfil de cuantización y un motor de inferencia emparejados al hardware objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona KV de 131K en el contexto del pipeline, no confirmado como contexto máximo del modelo) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (pesos lineales) + normas/routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no aplica; el repo contiene ficheros GGUF) |

## Arquitectura y entrenamiento
El modelo subyacente es un transformer denso de 4.000 millones de parámetros de la familia Qwen3.5. Sobre esa base, el autor aplicó un ajuste fino LoRA de 120 pasos sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, rango 16, alpha 32, lr 2e-5 con schedule coseno) usando 3.783 ejemplos de código y `<tool_call>` verificados por ejecución, con solapamiento cero frente al conjunto de evaluación `coding_eval_v1`. El adaptador se fusionó en BF16 antes de la cuantización.

La calibración se realizó con `llama-imatrix` sobre un corpus de unos 630.000 tokens compuesto por 40 % Python/C++17/CUDA sm_61, 25 % `<tool_call>`/JSON, 20 % matemáticas y razonamiento y 15 % prosa. La cuantización final sigue un perfil estricto de K-quant lineal (Q4_K, Q6_K, Q8_0) con normas y routers en F32, auditado mediante `pascal_gguf_audit.py` y verificable por `SHA256SUMS`. La motivación técnica es que `block_q4_K` (144 bytes, `qs[128]`) se alinea con líneas de caché GPU de 128 bytes y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de IQ4_XS y el tráfico extra de máscaras de Q5_K, lo que resulta ventajoso en sm_61.

## Capacidades
- Generación de texto conversacional en inglés y otros idiomas (idiomas exactos no disponibles).
- Programación en Python, C++17 y CUDA, reforzada mediante el LoRA de código y la calibración imatrix orientada a sm_61.
- Tool calling y function calling con formato JSON estricto, reforzado en el ajuste SFT.
- Razonamiento matemático y de varios pasos, presente en el corpus de calibración (20 %).
- Capacidad de etiquetas think (modo de razonamiento), mencionada en la model card como parte del entrenamiento RL del pipeline.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso
- Asistente de programación en estaciones de trabajo antiguas: un desarrollador con una GTX 1050 Ti de 4 GB puede ejecutar el fichero Q4_K de 2,37 GiB con `llama.cpp` o `ik_llama.cpp` compilados para sm_61 y obtener autocompletado y generación de código Python/C++ con calidad cercana al modelo original gracias a la calibración imatrix.
- Automatización de tool calling en pipelines locales: el LoRA de `<tool_call>` y la calibración con 25 % de JSON permiten usar el modelo como agente que emite llamadas a herramientas estructuradas en un servidor con Quadro P2000/P2200 de 5 GB, sin depender de APIs externas.
- Prototipado de agentes multi-paso en laboratorios con hardware limitado: el modelo puede encadenar razonamiento y llamadas a herramientas en un entorno con `PolyStrata` para descargar pesos a RAM del host cuando excedan la VRAM de una sola tarjeta.
- Generación de código CUDA para sm_61: el corpus de calibración incluye un 40 % de CUDA sm_61, lo que hace al modelo especialmente adecuado para asistir en la escritura de kernels que aprovechen `__dp4a` y la jerarquía de memoria de Pascal.
- Educación y experimentación en cuantización: el repositorio sirve como referencia reproducible de un pipeline completo (LoRA, imatrix, K-quant lineal, auditoría) para investigadores que quieran replicar el proceso en otros modelos.
- Despliegue en entornos con CPU AVX1 (Ivy Bridge): el perfil de cuantización evita instrucciones y formatos que penalizan CPUs sin AVX2/FMA/BMI2, permitiendo inferencia en workstations antiguas con `llama.cpp` compilado para AVX1+F16C.
- Evaluación comparativa de cuantizaciones: los ficheros Q4_K, Q6_K y Q8_0 permiten medir el impacto de la precisión en tareas de código y tool calling sobre el mismo modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: el fichero Q4_K ocupa 2,37 GiB, por lo que cabe en GPUs de 4 GB (GTX 1050 Ti) con margen para KV cache moderada; Q6_K y Q8_0 requieren 5 GB o más (Quadro P2000/P2200 para Q8_0 según la model card).
- GPU recomendadas: GTX 1050 Ti 4 GB (Q4_K/Q6_K), Quadro P2000/P2200 5 GB (Q8_0), GTX 1070/1080, Quadro P5000/P6000, Tesla P40 para configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti y superiores de la gama Pascal; no se garantiza en GT 1030 por su VRAM limitada.
- Opciones de despliegue: `llama.cpp` e `ik_llama.cpp` compilados para sm_61, `Pascal-GP102-sFNX-Port`, `PolyStrata` (strata-poly) para descarga a RAM del host cuando los pesos excedan la VRAM de una tarjeta, y motores multi-GPU como `Q4R sFNX Race` o `Qwen3.8-27B sFNX` para configuraciones duales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Pascal-sm61-GGUF | 4B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (repo comunitario) |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | no disponible en la información | apache-2.0 | Hugging Face oficial |
| GGUF comunitarios estándar de Qwen3.5-4B | 4B | no disponible | no disponible | apache-2.0 | Hugging Face (múltiples autores) |

La diferencia principal frente al modelo base y a los GGUF comunitarios convencionales es el perfil de cuantización orientado a sm_61, el LoRA de código y tool calling y la calibración imatrix específica, que no están presentes en las versiones estándar. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias
- El recuento de parámetros de 4B procede del nombre del modelo base y no está verificado; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del impacto del LoRA y la calibración imatrix frente al modelo base.
- El ajuste LoRA se realizó sobre 3.783 ejemplos, un volumen reducido que puede limitar la generalización a dominios de código distintos de Python/C++17/CUDA.
- Los idiomas soportados no están documentados; el corpus de calibración es mayoritariamente en inglés, lo que puede degradar el rendimiento en castellano u otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones adicionales que deben verificarse en su repositorio oficial.
- El modelo está optimizado para hardware Pascal y CPUs AVX1; en GPUs Ampere/Hopper o CPUs AVX2/AVX-512 puede no aprovechar las optimizaciones y ofrecer un rendimiento inferior a GGUF estándar.
- La longitud de contexto no está confirmada; la mención de KV de 131K en la model card se refiere a configuraciones del pipeline, no necesariamente al contexto máximo del modelo.
- Riesgo de alucinación inherente a modelos de 4B parámetros, especialmente en tareas de razonamiento complejo o tool calling con esquemas extensos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del resultado.

## Enlaces
- Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-4B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Pipeline de entrenamiento y cuantización: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría GGUF: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Q4R sFNX Race: https://github.com/Hypo30285/Qwen4-35B-A3B-Pascal-GP102-sFNX-Race
- Qwen3.8-27B sFNX: https://github.com/Hypo30285/Qwen-3.8-27B-Dense-sFNX-DFlash2-Inference-Engine
