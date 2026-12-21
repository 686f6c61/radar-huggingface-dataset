# Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF

## Resumen

Qwen3.5-0.8B-Pascal-sm61-GGUF es una cuantización GGUF del modelo base Qwen/Qwen3.5-0.8B, publicada por el usuario Beer-Gut-Boomer dentro de su proyecto "Pascal sm_61 18-Model LLM Training & Audited K-Quant Factory". No es un modelo nuevo ni un fine-tuning: los pesos del modelo original se mantienen sin cambios (el autor indica explícitamente `do_lora = False`) y el trabajo se limita a la conversión y cuantización para hardware NVIDIA Pascal (`sm_61`).

El objetivo es cubrir un nicho concreto: equipos con GPU Pascal sin Tensor Cores y con tasa nativa FP16 muy baja (1:64), como GT 1030, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080 o Tesla P40, además de hosts con CPU AVX1 sin AVX2. Para ello se fuerza un perfil estricto de cuantización K-quant lineal de ancho de bits par (Q4_K, Q6_K, Q8_0) con normas y routers en F32, calibrado con una matriz de importancia (`imatrix`) orientada a código y tool calling.

El repositorio ocupa 0,8 GB y contiene un único archivo GGUF en Q8_0 de 0,78 GiB, pensado para caber en GPUs de 2 GB. Con 772.845.888 parámetros (aproximadamente 0,8B) y licencia Apache 2.0, es relevante para quienes despliegan LLMs pequeños en infraestructura antigua o de gama baja donde las cuantizaciones comunitarias estándar (optimizadas para Ampere/Hopper y AVX2) rinden peor o no son compatibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-0.8B; el repositorio solo documenta la cuantización GGUF) |
| Parametros totales | 772.845.888 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (archivo publicado); el pipeline del autor restringe el perfil a Q4_K, Q6_K y Q8_0 con normas/routers en F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B en la documentación proporcionada (tipo de transformer, número de capas, mecanismo de atención, contexto máximo). El repositorio no incluye datos de entrenamiento del modelo base ni detalles sobre su dataset, RLHF o DPO.

Lo que sí documenta el autor es el proceso de cuantización aplicado sobre los pesos originales, sin entrenamiento por gradiente (`do_lora = False`), para evitar olvido catastrófico y deriva de comportamiento:

- Calibración con `llama-imatrix` sobre un corpus de aproximadamente 630K tokens (`imatrix_pascal_coding.txt`), con la siguiente composición: 40% Python/C++17/CUDA `sm_61`, 25% tool calls y JSON, 20% matemáticas y razonamiento, 15% prosa. El objetivo es preservar los pesos sensibles a sintaxis, esquemas de herramientas y salidas estructuradas durante el redondeo de Q4_K/Q6_K.
- Cuantización exclusivamente a K-quants lineales de ancho de bits par (Q4_K, Q6_K, Q8_0) con normas y routers en F32, evitando BF16, F16, IQ*, Q3_K, Q5_K y MXFP4. La justificación técnica es que `block_q4_K` (144 B, `qs[128]`) se alinea con líneas de caché GPU de 128 B y desempaqueta nibbles de 4 bits en dos operaciones ALU antes de `__dp4a`, frente a las tablas de búsqueda de 9 operaciones de IQ4_XS.
- Auditoría mediante `pascal_gguf_audit.py`, que verifica cero tensores prohibidos, más sumas SHA256.

El autor menciona además que su pipeline general incluye LoRA SFT y QAT-LoRA para otros modelos, pero que en este caso se omitió intencionalmente para priorizar una conversión sin deriva.

## Capacidades

- Generación de texto conversacional (el repositorio está etiquetado como `conversational` y `text-generation`).
- Razonamiento y matemáticas: el corpus de calibración incluye un 20% de matemáticas y razonamiento, lo que sugiere que el modelo base trabaja estas áreas, aunque no hay benchmarks que lo confirmen.
- Generación de código: el 40% del corpus de calibración es Python/C++17/CUDA, orientado a preservar pesos relevantes para programación.
- Tool calling y salidas JSON estructuradas: el 25% del corpus de calibración cubre tool calls y JSON; la model card menciona etiquetas think y formato JSON de tool call como parte del ecosistema del modelo base.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (thinking): la model card del pipeline menciona etiquetas think, pero no se detalla su funcionamiento en este modelo concreto.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Despliegue en GPUs Pascal de 2 GB: el archivo Q8_0 de 0,78 GiB está dimensionado para caber íntegro en VRAM en tarjetas como GT 1030, P400 o P620, permitiendo inferencia local sin offload a RAM del host.
- Asistente de código en estaciones de trabajo antiguas: gracias a la calibración imatrix con 40% de Python/C++17/CUDA, el modelo es adecuado para autocompletado y generación de fragmentos de código en equipos con GTX 1050 Ti o Quadro P2000 donde no es viable ejecutar modelos mayores.
- Automatización con tool calling en entornos legacy: el 25% del corpus de calibración cubre tool calls y JSON, lo que lo hace utilizable como planificador de llamadas a funciones en pipelines internos que corren sobre hardware sin Tensor Cores.
- Chat conversacional de bajo consumo: con menos de 1 GB de pesos en Q8_0, puede servir como chatbot local en portátiles o servidores con CPU AVX1 y GPU Pascal, sin depender de servicios en la nube.
- Prototipado y evaluación de cuantizaciones: el repositorio incluye auditoría automática (`pascal_gguf_audit.py`) y sumas SHA256, lo que lo convierte en una referencia reproducible para comparar el impacto de Q8_0 frente a Q4_K/Q6_K en hardware Pascal.
- Generación de documentación y resúmenes en entornos con restricciones de memoria: el tamaño reducido permite mantener el modelo residente en VRAM junto con otras herramientas de desarrollo.
- Inferencia con motores específicos para Pascal: el autor documenta recetas para `ik_llama.cpp` (sm_61), `llama.cpp` personalizado y `Pascal-GP102-sFNX-Port`, lo que facilita integrarlo en despliegues existentes sobre esa arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otras cuantizaciones del mismo modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 0,78 GiB; con overhead de contexto y KV cache, el autor lo sitúa en el tier de 2 GB (GP108 GT 1030, P400 o sidecar).
- GPU recomendadas por el autor: GT 1030 2 GB, P400/P620 2 GB, GTX 1050 Ti, Quadro P2000/P2200, GTX 1070/1080, Quadro P5000, GTX 1080 Ti, Tesla P40, Quadro P6000.
- Cabe en GPU consumer: sí, en tarjetas Pascal de 2 GB o más con el archivo Q8_0.
- Opciones de despliegue: `ik_llama.cpp` personalizado para `sm_61`, `llama.cpp` personalizado, `Pascal-GP102-sFNX-Port`, y `PolyStrata` (`strata-poly`) cuando los pesos exceden la VRAM de una sola tarjeta. El repositorio está etiquetado como `llama-cpp` y `endpoints_compatible`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Pascal-sm61-GGUF (este) | 772.845.888 | no disponible | GGUF Q8_0 | apache-2.0 | Cuantización auditada para Pascal `sm_61`, sin fine-tuning |
| Qwen/Qwen3.5-0.8B (base) | 772.845.888 | no disponible | safetensors (no confirmado en la información) | apache-2.0 | Modelo original del que deriva esta cuantización |
| Otras cuantizaciones GGUF comunitarias de Qwen3.5-0.8B | 772.845.888 | no disponible | GGUF (Q4_K, Q6_K, Q8_0, IQ*) | apache-2.0 (heredada) | Según el autor, orientadas a Ampere/Hopper y AVX2, con peor ajuste en Pascal |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al no haberse modificado los pesos del modelo base, los sesgos del original se heredan íntegramente.
- Riesgo de alucinación: no cuantificado; es un modelo de 0,8B parámetros, por lo que la fiabilidad factual es limitada y requiere validación en producción.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; el modelo base es de Qwen, pero no hay confirmación en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen/Qwen3.5-0.8B, ya que la cuantización hereda sus términos.
- El autor advierte que la verificación se limita al alcance descrito ("Honest Verification Scope"): la auditoría cubre el formato de tensores y las sumas SHA256, no la calidad de las salidas.
- Solo se publica un archivo Q8_0; no hay variantes Q4_K ni Q6_K en este repositorio, pese a que el pipeline las contempla.
- El repositorio tiene 418 descargas y 0 likes en el momento de la consulta, con una única versión publicada en diciembre de 2026; el soporte y mantenimiento por parte del autor no están garantizados.
- La cuantización está optimizada para Pascal `sm_61`; en GPUs Ampere/Hopper o CPUs con AVX2/AVX-512 puede no ofrecer ventajas frente a cuantizaciones estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Beer-Gut-Boomer/Qwen3.5-0.8B-Pascal-sm61-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto de cuantización (GitHub): https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory
- Script de auditoría: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/scripts/pascal_gguf_audit.py
- Matriz de motores de inferencia: https://github.com/Hypo30285/Pascal-sm61-LLM-Training-Factory/blob/main/ENGINE_MODEL_MATRIX.md
- Motor Pascal-GP102-sFNX-Port: https://github.com/Hypo30285/Pascal-GP102-sFNX-Port
- PolyStrata: https://github.com/Hypo30285/PolyStrata-on-13-year-old-Z420-with-RTX-1050Ti-4GB
