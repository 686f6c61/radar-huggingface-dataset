# guibibeau/Inkling-2-Mini-Systems-v5

## Resumen

Inkling-2-Mini-Systems-v5 es un ajuste fino (post-entrenamiento) del modelo base Inkling-2-Mini, desarrollado por el usuario guibibeau y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de la arquitectura `Inkling2LoopForConditionalGeneration`, un transformer con mecanismo de bucle recurrente (loop) y cuantización mixta NVFP4 + MXFP8 + BF16, y incorpora un entrenamiento específico orientado a la generación de kernels CUDA/Triton para GPUs Blackwell SM120.

El objetivo del ajuste es mejorar la calidad y la velocidad del código de kernels generado (medido con KernelBench-Verified en niveles L1, L2 y L3), así como el razonamiento de cadena larga (long-CoT) en tareas de ingeniería de sistemas, auditoría de ciberseguridad y resolución de problemas de código, sin degradar las capacidades generales de programación y matemáticas del modelo base.

La relevancia de esta versión radica en su receta de entrenamiento documentada de forma inusualmente detallada: el autor publica un estudio de ablación completo de cinco iteraciones (v1 a v5) que aísla los fallos típicos al ajustar modelos con bucle recurrente y cuantización agresiva en una sola GPU. El modelo tiene 26.388.646.440 parámetros totales (datos reales de safetensors) y un repositorio de 20,2 GB, con tan solo 20,5 millones de parámetros de atención ajustados en BF16 nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (Inkling2LoopForConditionalGeneration), cuantización mixta NVFP4 + MXFP8 + BF16 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | No disponible (no se especifica si es MoE; la model card menciona "expertos NVFP4/MXFP8" y "controladores de bucle", lo que sugiere componentes tipo MoE, pero sin cifra de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16 (pesos base); LoRA BF16 sin pérdida (lossless BF16 LoRA); etiqueta 8-bit y modelopt en Hugging Face |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `Inkling-2-Mini`, una arquitectura de transformer con bucle recurrente (`Inkling2LoopForConditionalGeneration`) cuyos pesos base combinan NVFP4, MXFP8 y BF16. El ajuste v5 aplica una LoRA "sin pérdida" (lossless BF16) exclusivamente sobre los parámetros de atención (`r_attn=32`, con `r_moe=0` y `r_ctrl=0`), es decir, 20,5 millones de parámetros de atención en BF16 nativo, sin tocar los expertos cuantizados ni los controladores del bucle. Esta decisión se deriva directamente del estudio de ablación: las versiones v1 y v2, que re-cuantizaban el MoE o perturbaban los controladores del bucle, provocaron regresiones severas (colapso de la cadena de razonamiento de 17k a 1,4k caracteres y aumento de respuestas vacías).

El entrenamiento combina Guided On-Policy STaR con RFT (Rejection Fine-Tuning) sobre cadenas de razonamiento largas verificadas por hardware: 152 trayectorias del conjunto TC300 y 124 del conjunto R1K, todas verificadas en Blackwell SM120 y sin fugas de datos. La supervisión mantiene la "voz" nativa de CoT del modelo base (etiquetas think, con 0 de 200 cadenas omitidas en la evaluación). Los conjuntos de datos empleados son `guibibeau/blackwell-m5-verified-kernels` y `guibibeau/verified-swe-cyber-code`.

## Capacidades

- Generación de kernels CUDA C++ y Triton optimizados para GPUs Blackwell SM120, con foco en fusión de epílogos y speedups medibles frente a implementaciones de referencia.
- Razonamiento de cadena larga (long-CoT) nativo, con cadenas de 10k a 17k caracteres en el modelo base y sin colapso tras el ajuste.
- Generación de código general: Python 3.14, C++20 y Node 24, evaluado en LiveCodeBench v6 y en tareas SWE de múltiples ficheros.
- Razonamiento matemático (AIME 2025) con `reasoning_effort=0.9`.
- Auditoría de ciberseguridad defensiva sobre código Python, C++20 (con ASan+UBSan) y Node.
- Capacidad de razonamiento multi-paso en horizonte largo (tareas de 3 ficheros con pass@1/pass@2/pass@3).
- Parámetro `reasoning_effort` ajustable (valores documentados: 0.0, 0.3, 0.6, 0.9) que controla la profundidad del razonamiento.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modelo se evalúa en tareas multi-paso, pero no se documenta un marco de agentes.
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible (pipeline text-generation).

## Casos de uso

- Generación de kernels CUDA para GPUs Blackwell: el modelo escribe kernels con `load_inline` y fusión de epílogos verificados por ejecución; encaja en flujos de optimización de operadores donde se mide el speedup geométrico frente a una referencia (1,065x en L1, 0,952x en L2, 0,799x en L3 en la evaluación del autor).
- Optimización de kernels Triton: la etiqueta `triton` y el entrenamiento sobre trayectorias verificadas SM120 lo hacen adecuado para traducir operaciones de PyTorch a Triton con validación numérica de 4 distancias.
- Revisión y auditoría de seguridad de código: los resultados en auditoría cyber defensiva (51,7% pass@1 sobre 60 tareas en Python, C++20 y Node) permiten usarlo como primer filtro en pipelines de revisión de seguridad.
- Resolución de tareas SWE de varios ficheros: con pass@1 del 60% en tareas de 3 ficheros, sirve para prototipar parches multi-fichero que luego revisa un humano.
- Razonamiento matemático asistido: con `reasoning_effort=0.9` alcanza 23/30 en AIME 2025, útil para tutoría o verificación de demostraciones paso a paso.
- Generación de código en producción con verificación por ejecución: dado su entrenamiento en trayectorias verificadas por hardware, encaja en pipelines de CI/CD donde el código generado se compila y ejecuta automáticamente antes de aceptarse.
- Investigación sobre post-entrenamiento de modelos cuantizados: la receta y la ablación publicadas (v1 a v5) sirven como referencia reproducible para ajustar modelos con bucle recurrente y cuantización NVFP4/MXFP8 en una sola GPU.

## Benchmarks y rendimiento

Resultados de evaluación de un solo seed (held-out, verificados por ejecución), comparados con el modelo base Inkling-2-Mini:

| Benchmark | Base Inkling-2-Mini | Systems-v5 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (100, TF32, 4-dist, to=240s) | 95% comp \| 70% 4-dist \| 36% fast_1 \| 0,998x geo | 95% comp \| 68% 4-dist \| 40% fast_1 \| 1,065x geo | +4,0% fast_1, +0,067x geo |
| KernelBench-Verified L2 (100) | 88% comp \| 65% 4-dist \| 40% fast_1 \| 0,938x geo | 94% comp \| 68% 4-dist \| 48% fast_1 \| 0,952x geo | +8,0% fast_1, +6,0% comp |
| KernelBench-Verified L3 (50, arquitecturas completas) | 76% comp \| 58% 4-dist \| 20% fast_1 \| 0,652x geo | 86% comp \| 68% 4-dist \| 34% fast_1 \| 0,799x geo | +14,0% fast_1, +10,0% 4-dist |
| AIME 2025 (30, eff=0,9) | 21/30 (70,0%, mediana 19,8k CoT) | 23/30 (76,7%, mediana 14,6k CoT) | +6,7% |
| LiveCodeBench v6 (175) | 94/175 (53,7%, Hard 20,0%) | 96/175 (54,9%, Hard 23,8%) | +1,2% global, +3,8% Hard |
| SWE 3 ficheros (25, pass@1/2/3) | 52,0% / 68,0% / 72,0% | 60,0% / 72,0% / 76,0% | +8,0% pass@1, +4,0% pass@3 |
| Cyber audit 3 ficheros (25, pass@1/2/3) | 56,0% / 72,0% / 80,0% | 60,0% / 80,0% / 88,0% | +8,0% pass@2 y pass@3 |
| SWE held-out (84, Py 3.14 / C++20 / Node 24) | 45,2% pass@1 \| 56,0% pass@2 | 44,0% pass@1 \| 58,3% pass@2 | -1,2% pass@1, +2,3% pass@2 |
| Cyber defensivo held-out (60) | 50,0% pass@1 \| 61,7% pass@2 | 51,7% pass@1 \| 60,0% pass@2 | +1,7% pass@1, -1,7% pass@2 |

Advertencia del autor: son evaluaciones de un solo seed; los subconjuntos pequeños (AIME n=30, 3 ficheros n=25, KBV L3 n=50) tienen varianza de muestreo sustancial. En L1, con `workers=6` y `timeout=120s`, la contención de compilación `nvcc` produjo timeouts espurios (5 en Base, 15 en v5); los números limpios se obtuvieron con `workers=3` y `timeout=240s`.

## Requisitos de hardware

- VRAM estimada: el modelo base se describe como de 19 GB en NVFP4 + MXFP8 + BF16, pero el repositorio de safetensors ocupa 20,2 GB; se requiere una GPU con al menos 24 GB de VRAM para inferencia en la configuración cuantizada, y más margen para contexto largo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120, 98 GB) es el hardware de entrenamiento y referencia; H100 y A100 son compatibles a nivel de CUDA, pero los kernels generados están optimizados para SM120.
- GPU de consumo: no hay confirmación explícita; los kernels objetivo son SM120 (Blackwell), por lo que una RTX 5090 (si es SM120) sería la opción consumer más alineada; en RTX 4090 (Ada, SM89) los kernels generados no serían óptimos.
- Opciones de despliegue: no se documentan en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI); al ser safetensors con arquitectura personalizada `Inkling2LoopForConditionalGeneration`, requiere el código de modelado del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v5 | 26,4B totales | No disponible | Kernels CUDA/Triton Blackwell, long-CoT | Apache 2.0 | Hugging Face (302 descargas) |
| Inkling-2-Mini (base) | 26,4B (misma arquitectura) | No disponible | Modelo generalista con bucle recurrente | Apache 2.0 (presumible) | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada; la única comparación directa disponible es contra el modelo base, incluida en la tabla de benchmarks.

## Limitaciones y advertencias

- Los benchmarks son de un solo seed; los subconjuntos pequeños (AIME n=30, 3 ficheros n=25, KBV L3 n=50) tienen varianza de muestreo que puede invalidar deltas de pocos puntos porcentuales.
- En SWE held-out, pass@1 baja ligeramente (-1,2%) y en cyber defensivo held-out pass@2 baja (-1,7%): el ajuste no mejora de forma uniforme todas las tareas.
- El ajuste solo modifica 20,5M de parámetros de atención; las capacidades fuera del dominio de kernels dependen casi por completo del modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor reporta 7 respuestas vacías en KBV L1 y 3 en v4, lo que indica que el modo de fallo existe.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no documentados; la evaluación es exclusivamente en inglés técnico (código y matemáticas).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Inkling-2-Mini, no incluida en la información.
- Arquitectura personalizada: requiere el código de `Inkling2LoopForConditionalGeneration`; no es un transformer estándar y puede no ser compatible con herramientas de inferencia genéricas.
- Los kernels generados están optimizados para SM120 (Blackwell); su rendimiento en otras arquitecturas no está garantizado.
- Los conjuntos de datos de entrenamiento son verificados por hardware, pero el proceso de verificación no es auditable de forma independiente a partir de la información pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de código SWE/cyber verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
- Perfil del autor: https://huggingface.co/guibibeau
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
