# karwin7664/VX-Llama-3.3-70B-Instruct-VTQ

## Resumen

VX-Llama-3.3-70B-Instruct-VTQ es una conversión cuantizada en formato GGUF del modelo Llama-3.3-70B-Instruct, publicada por el usuario karwin7664 bajo la librería propietaria VoltaXceed-Dense (`vxd`). El modelo mantiene la arquitectura y los pesos del Llama-3.3-70B-Instruct original (procedente de unsloth/Llama-3.3-70B-Instruct) pero reempaquetados en cuantizaciones nativas VTQ (VoltaXceed Tensor Quantization) pensadas para ejecutarse en GPUs de 32 GB o superiores con decodificación especulativa.

La propuesta principal es reducir el peso del modelo de 70B parámetros a 26,63 GiB (VTQ_T3) o 33,89 GiB (VTQ_T4), permitiendo ejecución 100 % en VRAM en tarjetas como V100 32GB o RTX 5090 32GB, y acelerar la generación mediante un drafter Llama-3.2-1B-Instruct incluido en el repositorio. El repositorio reporta benchmarks en hardware real con velocidades de hasta 63,35 tok/s en modo especulativo, lo que representa una mejora de 4x sobre la generación autorregresiva pura (15,46 tok/s).

Es relevante porque demuestra una vía práctica para servir modelos de 70B en GPUs de gama alta para consumidores o en nodos con VRAM limitada, aunque el ecosistema de despliegue es propietario (`vxd`) y no está integrado en los runtimes estándar como llama.cpp, vLLM u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.3), cuantización VTQ (VoltaXceed Tensor Quantization) |
| Parametros totales | 70B (heredados del modelo base Llama-3.3-70B-Instruct) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (según el ejemplo de arranque `--ctx 16384`; el modelo base Llama 3.3 soporta 128K, pero no se confirma en la model card) |
| Tipos de cuantizacion | VTQ_T3 (FFN T3 + Attn T3P5 + Head T4), VTQ_T4 (uniforme ~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | Inglés y coreano verificados en benchmarks; el modelo base Llama 3.3 soporta 8 idiomas oficiales, pero la card solo confirma EN y KO |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | GGUF (cuantización nativa VTQ) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Llama-3.3-70B-Instruct original, que es un transformer denso de 70.000 millones de parámetros con atención por grupos (GQA), RoPE y activación SwiGLU. La innovación principal de esta publicación no está en el entrenamiento (que es el del modelo base de Meta, sin modificaciones conocidas) sino en el esquema de cuantización VTQ: cuantización mixta por bloques con precisión diferenciada por tipo de capa (T3 para FFN, T3P5 para atención, T4 para la cabeza de salida) y una variante uniforme T4 a ~4,13 bits por peso con SQNR de 22,3 dB.

El repositorio incluye además un drafter companion Llama-3.2-1B-Instruct cuantizado en VTQ_T4 (615 MiB) para decodificación especulativa. La model card afirma que la verificación especulativa es sin pérdida (lossless) respecto a la generación autorregresiva pura y que todos los artefactos han sido verificados con sumas SHA256 en hardware físico (V100 32GB). No se dispone de información sobre datos de entrenamiento, número de tokens, ni si hubo RLHF o DPO, más allá de lo que corresponde al Llama-3.3-70B-Instruct original.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados de Llama-3.3-70B-Instruct.
- Generación de código y matemáticas (el modelo base rinde bien en HumanEval y GSM8K, aunque no se publican números en esta ficha).
- Soporte de tool calling y function calling (capacidad del modelo base Llama 3.3 Instruct).
- Capacidades multilingües: inglés y coreano verificados en benchmarks; el modelo base soporta 8 idiomas oficiales.
- Decodificación especulativa sin pérdida mediante el drafter Llama-3.2-1B-Instruct incluido.
- Ejecución 100 % en VRAM en GPUs de 32 GB con la variante VTQ_T3.
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Servicio de inferencia en GPUs de 32 GB: la variante VTQ_T3 (26,63 GiB) permite cargar el modelo completo en una V100 32GB o RTX 5090 32GB, habilitando despliegues de un 70B en hardware que normalmente requeriría 48-80 GB.
- Generación de código asistida en producción: con tool calling y decodificación especulativa (43 tok/s en tareas de código), puede integrarse en asistentes IDE o pipelines de revisión de código con latencias interactivas.
- Atención al cliente multi-turno: el modelo base soporta conversaciones largas y el contexto configurado de 16.384 tokens permite mantener historiales extensos en un único forward pass.
- Generación estructurada de JSON: el benchmark "Free JSON" reporta 62,39 tok/s con E[τ]=7,08, adecuado para extracción de datos y pipelines de agentes que requieren salidas estructuradas.
- Procesamiento de documentos en coreano: los benchmarks sparkDash-KO confirman coherencia y rendimiento (24-52 tok/s según tarea), útil para aplicaciones en mercados coreanoparlantes.
- Investigación en cuantización y decodificación especulativa: el repositorio sirve como referencia reproducible para estudiar cuantización mixta VTQ y verificación lossless con drafter companion.
- Despliegue en nodos con VRAM limitada mediante particionado 3-Way Hybrid con la variante T4 en GPUs de 32 GB (según la model card).

## Benchmarks y rendimiento

Los benchmarks publicados en la model card son de rendimiento (throughput y factor de aceptación especulativa), no de calidad de tareas (MMLU, HumanEval, GSM8K). Se ejecutaron en una V100 32GB con suites propias `sparkDash` (EN) y `sparkDash-KO` (coreano), best-of-3.

| Configuración | Suite | Temp | Throughput (tok/s) | E[τ] / Notas |
|---|---|---:|---:|---|
| V100 32GB · VTQ_T3 (AR puro) | sparkDash EN Code | 0,0 | 15,46 | 1,00 (baseline) |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash EN Structured (1→200) | 0,0 | 63,35 | E[τ]=6,89, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash EN Code (binary_search) | 0,0 | 43,02 | E[τ]=4,86, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash EN Prose (hash-map) | 0,0 | 29,46 | E[τ]=3,36, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash EN Free JSON | 0,0 | 62,39 | E[τ]=7,08, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash-KO Structured | 0,0 | 50,54 | E[τ]=5,67, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash-KO Code | 0,0 | 51,99 | E[τ]=5,94, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash-KO Prose | 0,0 | 24,38 | E[τ]=2,80, lossless |
| V100 32GB · VTQ_T3 + drafter 1B | sparkDash EN Code | 0,7 | 48,50 | E[τ]=5,88, lossless |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para VTQ_T3: 26,63 GiB de pesos; con overhead de contexto y KV cache, encaja en GPUs de 32 GB (V100 32GB, RTX 5090 32GB) al 100 % en VRAM según la card.
- VRAM para VTQ_T4: 33,89 GiB de pesos; requiere GPU de 48 GB (A6000) o 80 GB (A100) para carga completa, o particionado 3-Way Hybrid en 32 GB.
- Drafter companion: 615 MiB adicionales (Llama-3.2-1B-Instruct VTQ_T4).
- GPUs recomendadas por la card: V100 32GB, RTX 5090 32GB, A6000 48GB, A100 80GB.
- No se confirma compatibilidad con GPUs de consumo de 24 GB (RTX 4090) para la variante T3; el tamaño de pesos (26,63 GiB) excede esa VRAM.
- Opciones de despliegue: exclusivamente el runtime propietario `vxd` (VoltaXceed-Dense). No se menciona soporte en llama.cpp, vLLM, TGI, Ollama ni otros runtimes estándar.
- Throughput estimado en V100 32GB: 15,46 tok/s en AR puro; 24-63 tok/s con decodificación especulativa según tarea y temperatura.
- Latencia no reportada de forma explícita; puede inferirse del throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Llama-3.3-70B-Instruct-VTQ | 70B denso | 16K (configurado; base 128K) | GGUF VTQ (T3 ~26,6 GiB, T4 ~33,9 GiB) | llama3.3 | Hugging Face, runtime `vxd` |
| Llama-3.3-70B-Instruct (original) | 70B denso | 128K | safetensors BF16 (~140 GB) | llama3.3 | Hugging Face, vLLM/llama.cpp/TGI |
| Llama-3.3-70B-Instruct GGUF Q4_K_M (p. ej. bartowski) | 70B denso | 128K | GGUF Q4_K_M (~42,5 GiB) | llama3.3 | Hugging Face, llama.cpp/Ollama |
| Llama-3.1-70B-Instruct | 70B denso | 128K | safetensors BF16 | llama3.1 | Hugging Face |

La ventaja de esta publicación es el menor tamaño en disco y VRAM (26,63 GiB frente a ~42,5 GiB de un Q4_K_M estándar) y el drafter especulativo incluido; la desventaja es la dependencia de un runtime propietario y la ausencia de benchmarks de calidad publicados.

## Limitaciones y advertencias

- Ecosistema cerrado: solo se menciona el runtime `vxd`; no hay soporte confirmado en llama.cpp, vLLM, TGI, Ollama ni transformers, lo que limita la portabilidad a producción.
- Benchmarks de calidad ausentes: no se publican MMLU, HumanEval ni GSM8K; la degradación por cuantización T3/T4 no está cuantificada frente al BF16 original.
- Contexto efectivo: la card usa `--ctx 16384` en el ejemplo de arranque; no se confirma que el contexto de 128K del modelo base esté disponible tras la cuantización.
- Idiomas verificados limitados a inglés y coreano; el rendimiento en castellano no está validado.
- Repositorio de autor individual con 0 likes y 792 descargas; no hay revisión comunitaria ni mantenimiento garantizado.
- Licencia Llama 3.3: uso comercial permitido con condiciones (atribución, política de uso aceptable, límite de 700M usuarios mensuales para licencia automática).
- Riesgo de alucinación heredado del modelo base Llama-3.3-70B-Instruct; no se han publicado evaluaciones de seguridad o sesgo específicas para esta cuantización.
- La verificación "lossless" de la decodificación especulativa se refiere a la equivalencia con la generación AR del mismo modelo cuantizado, no a equivalencia con el modelo BF16 original.
- Tamaño del repo (65,6 GB) incluye todas las variantes; descargar solo el archivo necesario.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/VX-Llama-3.3-70B-Instruct-VTQ
- Modelo base: https://huggingface.co/unsloth/Llama-3.3-70B-Instruct
- Drafter companion: https://huggingface.co/unsloth/Llama-3.2-1B-Instruct
- Repositorio VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
