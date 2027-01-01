# keptn/ripple-65b-preview-exl3

## Resumen
Ripple-65B-Preview EXL3 es una cuantización de tercera generación del modelo base `ricursiveAI/Ripple-65B-Preview`, publicada por el usuario `keptn` en Hugging Face bajo el identificador `keptn/ripple-65b-preview-exl3`. El modelo base es un transformer denso de 65.000 millones de parámetros con 80 capas y una ventana de contexto nativa de 2 millones de tokens, orientado a generación de texto de gran contexto.

Esta versión aplica cuantización EXL3 (versión 3 del formato, etiqueta `exl3-v3`) mediante la librería Radiance y el plugin radiance-ktq, con el objetivo de reducir el tamaño de pesos desde el formato BF16 original hasta un repositorio de 228,3 GB, facilitando su despliegue en GPUs AMD RDNA 4 (RX 9070 de 16 GiB y Radeon AI PRO R9700 de 32 GiB) bajo ROCm. Incorpora también el drafter especulativo DFlash2 del proyecto Ricursive (profundidad 15), pensado para acelerar la decodificación.

Su relevancia radica en que permite ejecutar un modelo denso de 65.000 millones de parámetros contra modelos de contexto extenso en hardware AMD de consumo y estaciones de trabajo, un nicho donde la oferta de cuantizaciones optimizadas es todavía limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso, 80 capas, atención híbrida deslizante/global deslizante 4:1 con NoPE |
| Parámetros totales | ~65.000 millones (denominación del modelo base) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 2 millones de tokens nativos |
| Tipos de cuantización | EXL3 v3 (KTQ-v1, «Knapsack Trellis Quant»), asignación de bits por tallo con Fisher bidireccional H_out, base K2.5–K6.0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` de Radiance, con drafter DFlash2 empaquetado (también están publicados varios `.rad` de distintos niveles de precisión) |
| Librería | radiance (radiance-ktq) |
| Modelo base | ricursiveAI/Ripple-65B-Preview |
| Repositorio | 228,3 GB |

## Arquitectura y entrenamiento
El modelo base `ricursiveAI/Ripple-65B-Preview` es un transformer denso con 80 capas y atención híbrida que alterna capas de atención deslizante y global deslizante en proporción 4:1, con posición NoPE (sin codificación posicional explícita). Su contexto nativo alcanza los 2 millones de tokens.

La versión EXL3 es una cuantización post-entrenamiento: no se ha reentrenado el modelo, sino que se han recomprimido los pesos con el método KTQ-v1, que asigna bits por tallo mediante Fisher bidireccional H_out y base K2.5–K6.0. Esta cuantización se acompaña de un drafter especulativo DFlash2 (profundidad 15) que se empaqueta en el mismo contenedor `.rad` para acelerar la decodificación. Los datos de entrenamiento del modelo base (composición del dataset, número de tokens, uso de RLHF o DPO) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto autoregresiva con ventana de contexto nativa de 2 millones de tokens, adecuada para documentos extensos y conversaciones muy largas.
- Decodificación especulativa integrada mediante DFlash2, con factor de aceleración declarado de 2,8× a 3,7× en decodificación (según la model card del repositorio relacionado del mismo autor).
- Ejecución en hardware AMD RDNA 4 con ROCm, incluyendo GPUs de consumo.
- Compatibilidad con despliegue en paralelo de tensores (TP1, TP2).
- No se ha documentado en la información disponible el soporte de function calling, agentes, visión, audio o modo de razonamiento («thinking»).

## Casos de uso
- Atención al cliente con memoria a largo plazo: la ventana de 2 millones de tokens permite mantener el historial completo de una conversación o de múltiples sesiones sin truncar, lo que resulta útil en soporte técnico de productos complejos.
- Análisis de documentos legales y normativos: el modelo puede recibir contratos completos o conjuntos de normativa extensa en una sola pasada de inferencia y responder preguntas sobre su contenido sin necesidad de recuperación externa.
- Resumen de repositorios de código y documentación técnica: al tratarse de un modelo denso de 65.000 millones de parámetros, es aplicable a tareas de extracción de información y resumen sobre ficheros de gran tamaño, aunque la información disponible no detalla sus resultados en benchmarks de código.
- Generación asistida de textos largos con coherencia global: informes, memorias o libros técnicos donde el modelo debe mantener consistencia entre capítulos separados por decenas de miles de tokens.
- Procesamiento de registros o trazas extensas: análisis de logs de servidores o trazas de ejecución concatenadas dentro del contexto disponible.
- Despliegue en infraestructura AMD: escenarios donde se dispone de GPUs RDNA 4 (RX 9070 o Radeon AI PRO R9700) y no de NVIDIA, con soporte de ROCm.
- Investigación en cuantización y decodificación especulativa: el repositorio publica recetas, mediciones de KLD y configuraciones de servido, lo que lo hace útil como referencia reproducible para investigar KTQ y DFlash2.

## Benchmarks y rendimiento
El repositorio publica mediciones de divergencia KL (KLD) frente al modelo base en BF16 sobre MT-Bench (160 documentos, 40.638 posiciones, vocabulario completo de 100.352 tokens), junto con la perplejidad (PPL) de referencia BF16 = 1,8793. Estas cifras corresponden a los contenedores publicados en el repositorio del mismo autor y son la referencia más cercana a la cuantización EXL3 descrita. En la información disponible no hay tablas de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) para esta versión EXL3.

| Tier | Tamaño `.rad` | KV | TP | KL medio | Delta vs BF16 | KL p99 | KL p99.9 | Top-1 | PPL |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `m600` | 48,28 GiB | i8 | 2 | 0,000330 | +0,000330 | 0,00634 | 0,00634 | 99,34 % | 1,8780 |
| `m500` | 40,86 GiB | i8 | 2 | 0,000660 | +0,000660 | 0,00634 | 0,01392 | 99,07 % | 1,8785 |
| `m450` | 37,14 GiB | i8 | 2 | 0,001110 | +0,001110 | no disponible | no disponible | 98,93 % | no disponible |
| `m312` | 26,94 GiB | i8 | 1 | 0,006562 | +0,006562 | no disponible | no disponible | 97,14 % | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia (pesos en VRAM más KV en `i8`, DFlash2 activado):
  - Tier `m312` (26,94 GiB): 25,97 GiB estáticos por tarjeta en TP1 sobre una Radeon AI PRO R9700 de 32 GiB; pool KV `i8` de 105.984 tokens con DFlash2 activado y 131.000 con DFlash2 desactivado.
  - Tier `m450` (37,14 GiB): 18,30 GiB estáticos por tarjeta en TP2; KV de 524.288 tokens con concurrencia 8 (máximo superior a 715.000) sobre 2×32 GiB.
  - Tier `m500` (40,86 GiB): 20,16 GiB por tarjeta en TP2; KV superior a 600.000 tokens sobre 2×32 GiB.
  - Tier `m600` (48,28 GiB): 23,87 GiB por tarjeta en TP2; KV superior a 380.000 tokens sobre 2×32 GiB y 1,9 millones sobre 4×32 GiB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GiB, RDNA 4) y AMD RX 9070 (16 GiB, RDNA 4) en configuraciones de 2× o 4× GPU; no consta compatibilidad con NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en RX 9070 con múltiples tarjetas (por ejemplo, tier `m287` de 25,08 GiB para 2×16 GiB en TP2 o 1×32 GiB para contexto largo).
- Opciones de despliegue: servidor Radiance 2.7.0 o superior con el plugin radiance-ktq (ktq-2.9.0-r0.6.10 o posterior para los contenedores nuevos), sobre ROCm. No constan configuraciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados (DTO de la model card, BetterBench a 300 W salvo indicación): `m312` a 50,1 t/s; `m450` a 78,1 t/s; `m500` a 83,2 t/s (paridad a 230 W); `m600` a 78,3 t/s (paridad a 230 W). El drafter DFlash2 ofrece un factor de aceleración declarado de 2,8× a 3,7× en decodificación.

## Comparativa con modelos similares
La información disponible no incluye comparativas con otros modelos de la misma categoría (modelos densos de 65.000 millones de parámetros con contexto de 2 millones o cuantizaciones EXL3 de otros autores). Tabla comparativa con los niveles de cuantización del propio proyecto, que sí están documentados:

| Modelo | Tamaño | Contexto | Accuracy (Top-1 vs BF16) | Velocidad decodificación | Licencia |
|---|---:|---:|---:|---:|---|
| `ripple-65b-preview-ktq-v1-m312-dflash2` | 26,94 GiB | 2M (nativo) | 97,14 % | 50,1 t/s | Apache 2.0 |
| `ripple-65b-preview-ktq-v1-m450-dflash2` | 37,14 GiB | 2M (nativo) | 98,93 % | 78,1 t/s | Apache 2.0 |
| `ripple-65b-preview-ktq-v1-m500-dflash2` | 40,86 GiB | 2M (nativo) | 99,07 % | 83,2 t/s | Apache 2.0 |
| `ripple-65b-preview-ktq-v1-m600-dflash2` | 48,28 GiB | 2M (nativo) | 99,34 % | 78,3 t/s | Apache 2.0 |

## Limitaciones y advertencias
- Modelo cuantizado: la degradación frente a BF16 depende del tier; en `m312` la Top-1 cae un 2,86 % respecto al modelo base, con un KL medio de 0,006562, frente a un 0,66 % de caída en `m600`.
- No hay validación de benchmarks de tareas estándar publicada en la información disponible; la evaluación se limita a KLD sobre MT-Bench.
- La documentación no detalla los idiomas soportados ni la composición del dataset de entrenamiento, por lo que el comportamiento en idiomas distintos del inglés no se puede garantizar.
- Riesgo de alucinación propio de modelos generativos de este tamaño; no se han publicado tasas de alucinación medidas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas de cuantización y ejecución (Radiance, radiance-ktq).
- Dependencia de hardware: pensado y medido para ROCm y AMD RDNA 4; no consta compatibilidad con CUDA ni con GPUs NVIDIA en la información disponible.
- El contenedor `.rad` requiere la biblioteca Radiance y un plugin específico, sin formato estándar (safetensors o GGUF) disponible para consumidores convencionales.
- El modelo base se etiqueta como «Preview», por lo que su estado puede no ser definitivo.

## Enlaces
- Hugging Face: https://huggingface.co/keptn/ripple-65b-preview-exl3
- Repositorio de contenedores KTQ del mismo autor: https://huggingface.co/keptn/ripple-65b-preview-ktq
- Modelo base: https://huggingface.co/ricursiveAI/Ripple-65B-Preview
- Drafter DFlash2: https://huggingface.co/ricursiveAI/Ripple-65B-Preview-DFlash2
- Librería Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Releases del plugin: https://codeberg.org/keptn42/radiance-ktq/releases
- Configuración de servido de ejemplo: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/ripple-65b-tp2.yaml
- Mediciones KLD (CSV): https://huggingface.co/keptn/ripple-65b-preview-ktq/blob/main/measurements/kl.csv
