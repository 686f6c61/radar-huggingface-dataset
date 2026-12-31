# Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF

## Resumen
Repositorio de cuantizaciones GGUF de `ibm-granite/granite-4.1-3b`, un modelo de lenguaje de 3B parámetros desarrollado por IBM, redistribuido y adaptado por el usuario Beer-Gut-Boomer bajo la iniciativa Pascal Factory. El objetivo no es crear un modelo nuevo, sino producir pesos GGUF que funcionen de forma fiable en GPU NVIDIA Pascal (`sm_61`, GP108-GP102 como GT 1030, GTX 1050 Ti, GTX 1060, P2200, GTX 1080 Ti o Tesla P40), hardware sin Tensor Cores ni soporte nativo de BF16/F16 en ciertos formatos, mediante cuantización K-quant lineal pura (`Q4_K`, `Q6_K`, `Q8_0`) y auditoría estricta.

La release incluye cuatro variantes: `Q4_K_M` (1,85 GiB), `Q6_K` (2,60 GiB), `q8_0` (3,37 GiB) y una versión `Q8_0` de 4,07 GiB con optimización Tier-3, que combina calibración I-Matrix en FP64 con un adaptador DoRA/LoRA entrenado sobre código y tool calling (`250` pasos, r=16, alpha=32, merge en FP64). El modelo base ofrece una ventana de contexto oficial de 32.768 tokens (con 8.192 reservados para razonamiento según la model card), licencia Apache 2.0 y formato GGUF v3 para llama.cpp.

Su relevancia actual es práctica: permite desplegar un modelo de 3B en equipos domésticos antiguos o estaciones de trabajo con CPU Ivy Bridge (AVX1), evitando tensores BF16/F16, IQ*, Q3_K, Q5_K y MXFP4 que degradan o rompen la ejecución en esa clase de hardware. La auditoría `pascal_gguf_audit.py` verifica 0 tensores prohibidos y se acompaña de sumas SHA256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base granite-4.1-3b; la model card cita routers, normas y SSM en la política de cuantización) |
| Parametros totales | 3B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (8.192 asignados a think según la model card) |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (K-quants lineales, F32 en normas/routers/SSM; sin BF16/F16/IQ*/Q3_K/Q5_K/MXFP4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (v3) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna del modelo base `ibm-granite/granite-4.1-3b`; sí describe el pipeline de adaptación aplicado en este repositorio. El proceso consta de tres fases documentadas: (1) SFT con LoRA sobre proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`, r=16, lora_alpha=32, lr=2e-5, scheduler coseno, 100 pasos) usando 3.783 ejemplos verificados de código y etiquetas tool_call, sin solapamiento con el conjunto de evaluación `coding_eval_v1`; (2) calibración `llama-imatrix` sobre un corpus de aproximadamente 630.000 tokens (40% Python/C++17/CUDA, 25% tool calling/JSON, 20% matemáticas y razonamiento, 15% prosa); y (3) cuantización lineal K-quant estricta para Pascal `sm_61` con auditoría de tensores prohibidos.

El repositorio clasifica sus variantes por tiers: la Tier-1 (Q4_K_M, Q6_K y q8_0 estándar) solo aplica requantización directa; la Tier-3 (`granite-4.1-3b-PF-Q8_0.gguf`, 4,07 GiB) añade I-Matrix en FP64 y adaptador DoRA con merge en FP64. La model card también describe tiers 2 y 4 (REAP, KL-DoRA) como parte de la metodología general de Pascal Factory, aunque no se asocian a archivos concretos de este repositorio.

## Capacidades
- Generación de texto conversacional en formato GGUF, compatible con pipeline `text-generation` y con el tag `conversational`.
- Razonamiento y modo think con un presupuesto de 8.192 tokens dentro de la ventana total de 32.768.
- Tool calling y function calling: el adaptador LoRA se entrenó específicamente sobre ejemplos con etiquetas tool_call y JSON.
- Generación de código, reforzada por SFT y por el corpus de calibración (Python, C++17 y CUDA `sm_61`).
- Matemáticas y razonamiento de varios pasos, presentes en un 20% del corpus de imatrix.
- Compatibilidad con endpoints, según el tag `endpoints_compatible`.
- Capacidades multimodales: no disponibles (no se documentan visión, audio ni entrada de imágenes).

## Casos de uso
- Asistente de código en estaciones de trabajo con GPU Pascal: el adaptador Tier-3 y la calibración imatrix están orientados a preservar pesos críticos de programación tras cuantización 4-bit, útil en equipos con GTX 1050 Ti o P2000.
- Automatización de tool calling en pipelines locales: los modelos GGUF son compatibles con llama.cpp, por lo que pueden invocar herramientas desde un servidor local sin GPU moderna.
- Generación de código CUDA `sm_61`: el 40% del corpus de calibración son ejemplos Python/C++17/CUDA, lo que hace la variante Q8_0 especialmente adecuada para consultas sobre kernels y optimizaciones en Pascal.
- Chat de soporte técnico en contexto largo: los 32.768 tokens permiten mantener conversaciones extensas con documentación técnica en un solo prompt.
- Razonamiento matemático asistido en laboratorio: el modo think con 8.192 tokens permite descomponer problemas y mostrar pasos intermedios en entornos con hardware limitado.
- Prototipado de agentes multi-paso en homelab: la combinación de tool calling, JSON estructurado y tamaño reducido (1,85-4,07 GiB) permite ejecutar el modelo íntegramente en VRAM de 4-6 GB.
- Generación de documentación y resúmenes en hardware legado: la variante Q4_K_M (1,85 GiB) cabe en tarjetas de 4 GB y es apta para tareas de texto general.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta únicamente verificaciones de auditoría (0 tensores BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) y sumas SHA256 de integridad, sin métricas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia (según tamaños publicados):
  - Q4_K_M: 1,85 GiB de pesos; aproximadamente 2,5-3 GB con overhead de KV cache para contextos moderados.
  - Q6_K: 2,60 GiB; aproximadamente 3,5-4 GB.
  - q8_0 estándar: 3,37 GiB; aproximadamente 4,5-5 GB.
  - Q8_0 Tier-3: 4,07 GiB; aproximadamente 5-6 GB.
- GPU recomendadas por el autor: GT 1030, GTX 1050 Ti, GTX 1060, Quadro P2000/P2200 (tier Starter HomeLab, 2-6 GB); también se mencionan GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40 y Quadro P6000 como destino general de `sm_61`.
- Compatibilidad con GPU de consumo: sí, en tarjetas Pascal de 4 GB o más; la variante Q4_K_M es la opción realista para 4 GB.
- Stack requerido: driver 580 LTS (o `nvdriver` P2P), CUDA 12.6-12.9 (estrictamente inferior a 13.0) y GGUF v3 estándar.
- Opciones de despliegue: llama.cpp (el tag y la librería apuntan a este runtime); no se documentan despliegues con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Destino hardware |
|---|---|---|---|---|---|
| Granite-4.1-3B-Pascal-sm61-GGUF | 3B (sin verificar) | 32.768 | GGUF (Q4_K_M, Q6_K, Q8_0) | Apache 2.0 | Pascal `sm_61` y CPU AVX1 |
| ibm-granite/granite-4.1-3b (upstream) | 3B | 32.768 | Safetensors | Apache 2.0 | Ampere/Hopper y CPU modernas |
| Otras cuantizaciones comunitarias GGUF de Granite 4.1 3B | 3B | 32.768 | GGUF | Apache 2.0 | Ampere/Hopper, AVX2/AVX-512 |

No se dispone de datos de benchmarks comparativos que permitan establecer diferencias de calidad entre estas variantes.

## Limitaciones y advertencias
- Alucinación: es un modelo de 3B, con la tasa esperable de imprecisión en tareas complejas; los datos de código y tool calling provienen de un conjunto reducido (3.783 ejemplos) y pueden no generalizar a dominios ajenos.
- Idiomas: la model card no especifica la cobertura lingüística; se desconoce el rendimiento fuera del inglés.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez.
- Contexto: los 8.192 tokens de presupuesto think quedan dentro de la ventana de 32.768; en contextos muy largos puede degradarse la coherencia.
- Restricciones de hardware: requiere driver 580 LTS y CUDA inferior a 13.0; no se garantiza funcionamiento en otros stacks.
- Licencia: Apache 2.0 permite uso comercial; las limitaciones aplicables son las del modelo base `ibm-granite/granite-4.1-3b`.
- Recuento de parámetros: la ficha del repositorio indica explícitamente que el recuento no está verificado; no deben inferirse tamaños de pesos o VRAM a partir de ese dato.
- Producción: las variantes Q4_K_M, Q6_K y q8_0 estándar no incluyen el adaptador Tier-3; la calidad diferencial de la versión `granite-4.1-3b-PF-Q8_0.gguf` no está cuantificada con benchmarks.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Granite-4.1-3B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- Guía de arquitectura Pascal `sm_61` y auditoría: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Hub visual de GPU `sm_61`: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/index.html
- Pipeline FP64: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/training.html
- Colección Tier 26 GB Starter HomeLab: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-starter-homelab-tier-26-gb-6b28a1ba8bb41edf8ce0929f
- Colección completa de la suite `sm_61`: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
