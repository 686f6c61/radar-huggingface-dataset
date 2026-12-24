# Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF

## Resumen

Ornith-1.5-9B-Pascal-sm61-GGUF es una redistribución cuantizada del modelo base `ornith-ai/Ornith-1.5-9B`, publicada por el usuario Beer-Gut-Boomer dentro del proyecto "Pascal Factory". Su rasgo diferencial no es el modelo en sí, sino el pipeline de conversión: está orientado explícitamente a GPU NVIDIA Pascal (`sm_61`: GTX 1050 Ti, 1070/1080, Quadro P2000/P5000, Tesla P40) y a hosts antiguos con AVX1, arquitecturas que carecen de Tensor Cores y tienen una tasa FP16 nativa de 1:64, pero sí disponen de INT8 `__dp4a`.

La release aplica un perfil de cuantización K-quant estrictamente lineal (solo `Q4_K`, `Q6_K` y `Q8_0`, con normas y routers en F32), calibración con `llama-imatrix` sobre un corpus de unos 630 000 tokens sesgado hacia código y tool calling, y un LoRA SFT de 120 pasos sobre 3 783 ejemplos verificados de código y `<tool_call>`. Todo ello con el objetivo de preservar la precisión en tareas de programación tras la pérdida de 4 bits.

Es relevante porque demuestra una vía práctica de reutilizar hardware de 2016 en inferencia local de un modelo de 9B, y porque publica verificación automatizada de los tensores prohibidos junto con sumas SHA256, algo poco habitual en las cuantizaciones comunitarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atención no disponibles; derivada del base `ornith-ai/Ornith-1.5-9B`) |
| Parametros totales | 9B segun el nombre del modelo y del base; dato no verificado en la model card |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (solo K-quant lineales; normas y routers en F32; sin BF16, F16, IQ*, Q3_K, Q5_K ni MXFP4) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (librería `gguf`, compatible con `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es una conversión GGUF del base `ornith-ai/Ornith-1.5-9B` (formato de pesos abierto, sin parámetros de arquitectura detallados en la información disponible). Sobre ese base el autor aplica tres capas de procesamiento: un LoRA SFT de atención sobre `q_proj`, `k_proj`, `v_proj` y `o_proj` con `r=16`, `lora_alpha=32`, `lr=2e-5` y schedule coseno durante 120 pasos, entrenado con 3 783 ejemplos de código y tool calling verificados por ejecución (`train_sft.jsonl`, sin solapamiento con el conjunto de validación `coding_eval_v1`), posteriormente fusionado en BF16.

La segunda etapa es la calibración `llama-imatrix` sobre aproximadamente 630 000 tokens compuestos por un 40 % de Python/C++17/CUDA orientado a `sm_61`, un 25 % de JSON y `<tool_call>`, un 20 % de matemáticas y razonamiento y un 15 % de prosa. El objetivo es desplazar el redondeo de `Q4_K`/`Q6_K` lejos de los pesos sensibles a sintaxis y esquemas de herramientas. La tercera etapa es la cuantización lineal con auditoría `pascal_gguf_audit.py` (resultado PASS, 0 tensores prohibidos) y `SHA256SUMS`. La justificación técnica es que `block_q4_K` ocupa 144 bytes con `qs[128]`, lo que alinea con líneas de caché de 128 bytes y desempaqueta los nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, evitando las tablas de búsqueda de `IQ4_XS` y el tráfico extra de máscaras de `Q5_K`. No se reporta RLHF, DPO ni GRPO para este modelo concreto (el GRPO se menciona solo para los flagships MoE del proyecto).

## Capacidades

- Generación de texto conversacional en modo multi-turno (el tag `conversational` está presente en la ficha).
- Generación y reparación de código: Python, C++17 y CUDA `sm_61` son las categorías dominantes del LoRA y del corpus `imatrix`.
- Tool calling / function calling con formato `<tool_call>` y salida JSON estructurada, reforzado explícitamente mediante SFT y calibración.
- Razonamiento matemático y de propósito general, presente en un 20 % del corpus de calibración.
- Capacidades multilingües: no disponibles; el tag de idiomas de la ficha está vacío.
- No se documentan visión, audio, ni modo de pensamiento extendido (la model card menciona etiquetas think únicamente como parte del RL de los modelos MoE del proyecto).

## Casos de uso

- Asistente de programación en equipos con GPU Pascal: el sesgo del `imatrix` hacia Python/C++17/CUDA y la conservación de `q_proj`/`k_proj`/`v_proj`/`o_proj` tras el LoRA lo hacen adecuado para autocompletado y generación de funciones en un puesto de trabajo con una GTX 1070 u 8 GB de VRAM.
- Agentes con tool calling en local: el entrenamiento específico sobre `<tool_call>` y JSON reduce la tasa de esquemas mal formados, útil para orquestar llamadas a APIs y funciones desde un entorno sin conexión.
- Generación de kernels CUDA y código de bajo nivel: el corpus `imatrix` incluye un 40 % de CUDA `sm_61`, lo que alinea la cuantización con la sintaxis y las construcciones propias de estas GPU.
- Refactorización y migración de código en lotes: el modelo puede procesar archivos completos en una workstation antigua sin necesidad de mover código a la nube, manteniendo la confidencialidad del repositorio.
- Despliegue en entornos aislados o industriales: la licencia MIT y el formato GGUF con `llama.cpp` permiten ejecución 100 % local en máquinas con P40 o P5000 fuera de red.
- Prototipado de pipelines de CI/CD económico: la cuantización `Q4_K` reduce el requisito de VRAM hasta niveles de GP104 de gama media, lo que permite correr comprobaciones asistidas por LLM en runners de bajo coste.
- Docencia e investigación sobre cuantización: el pipeline completo (LoRA + `imatrix` + auditoría con `SHA256SUMS`) es un caso reproducible para estudiar el efecto del redondeo K-quant en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: tomando el tamaño del repositorio (22,7 GB) como referencia de la suma de todas las variantes publicadas, la inferencia con `Q4_K` (la opción recomendada por el autor para 8 GB) se sitúa en el entorno de los 5-6 GB de pesos, `Q6_K` en torno a 7-8 GB y `Q8_0` cerca de 9-10 GB; son estimaciones, no valores publicados.
- GPUs objetivo declaradas: Tier 3 `8-16 GB` GP104, es decir GTX 1070, GTX 1080, Quadro P4 y Quadro P5000. El autor también lista GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1080 Ti, Tesla P40 y Quadro P6000 como hardware cubierto por el proyecto.
- Asignación recomendada por el autor: 8 GB con `Q4_K`, 11 GB (GTX 1080 Ti) con `Q6_K` y 16 GB (P5000) con `Q8_0`.
- Cabe en GPU de consumo: sí, en GTX 1050 Ti (4 GB) solo con descarga parcial a RAM del host; en GTX 1070/1080 (8 GB) con `Q4_K` completamente en VRAM.
- Opciones de despliegue: `llama.cpp` personalizado para `sm_61`, la bifurcación `ik_llama.cpp`, `Pascal-GP102-sFNX-Port` para el camino sin offload, y `PolyStrata` (`strata-poly`) obligatorio cuando el modelo no cabe en VRAM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-Pascal-sm61-GGUF | 9B (segun nombre) | No disponible | No disponible | MIT | GGUF en Hugging Face |
| `ornith-ai/Ornith-1.5-9B` (base) | 9B | No disponible | No disponible | No disponible | Hugging Face |
| Cuantizaciones GGUF comunitarias estándar de 9B | ~9B | Variable | No disponible | Segun base | Hugging Face |
| `Ornith-1.5-35B` (flagship del mismo proyecto) | 35B | No disponible | No disponible | No disponible | GGUF en Hugging Face |

No se dispone de datos de rendimiento para establecer comparaciones numéricas entre estas opciones. La diferencia funcional de esta release frente a una cuantización estándar es el perfil K-quant lineal, la calibración `imatrix` orientada a código y la auditoría automática de tensores.

## Limitaciones y advertencias

- Los idiomas soportados no están declarados en la ficha; la distribución del corpus de calibración es mayoritariamente en inglés técnico, por lo que el rendimiento en castellano no está garantizado ni medido.
- Riesgo de alucinación: inherente a un modelo de 9B y no evaluado; no hay benchmarks que lo acoten.
- La cuantización a 4 bits introduce pérdida de precisión frente al BF16 original, solo parcialmente compensada por el `imatrix`.
- El LoRA SFT se entrenó sobre 3 783 ejemplos, un volumen reducido que puede sesgar el modelo hacia los estilos de código y los esquemas de herramientas concretos de ese conjunto.
- No se han verificado parámetros totales ni longitud de contexto en la model card; el dato de 9B procede únicamente del nombre del modelo.
- Licencia MIT declarada en la ficha, pero la licencia del modelo base no se detalla en la información disponible y conviene confirmarla antes de un uso comercial.
- El rendimiento en `sm_61` depende de usar los motores recomendados; con builds estándar de `llama.cpp` orientados a Ampere puede perderse la ventaja de esta cuantización.
- Se requiere `PolyStrata` u otro mecanismo de offload cuando el conjunto de pesos excede la VRAM disponible, con la penalización de latencia correspondiente.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Ornith-1.5-9B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Guía de arquitectura Pascal `sm_61`: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide
- Colección completa del proyecto: https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-by-beer-gut-boomer-complete-sm-61-suite-6b201cb3437f5c528d392120
- Colección GP104 (8-16 GB): https://huggingface.co/collections/Beer-Gut-Boomer/pascal-factory-gp104-mid-range-tier-816-gb-6b28a1b99c724b64abd44f47
- Matriz de motores y modelos: https://huggingface.co/spaces/Beer-Gut-Boomer/Pascal-sm61-Architecture-Guide/blob/main/ENGINE_MODEL_MATRIX.md
- Port sFNX para GP102: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata (offload en Z420 con RTX 1050 Ti): https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
- Estudio económico: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/economics.html
- Documento de filosofía: https://beer-gut-boomer-pascal-sm61-architecture-guide.static.hf.space/philosophy.html
- Monitor de nube en vivo: https://hypo30285.github.io/pascal-factory-monitor/
