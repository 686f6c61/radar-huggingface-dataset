# Navaneeth123456789/NavCoder-4B-v3

## Resumen

NavCoder-4B-v3 (también referido en la model card como NavCoder-4B-Think) es un ajuste fino de Qwen/Qwen3-4B-Thinking-2507 orientado a generación de código en Python, C++20 y CUDA C++, desarrollado por el usuario Navaneeth123456789. Parte de un modelo denso de 4.022.468.096 parámetros con arquitectura Qwen3 y ventana de contexto heredada del modelo base (no especificada en la información disponible), y aplica un pipeline de refinamiento RLVR (DAPO) en tres etapas consecutivas en FP16 sobre dos NVIDIA Tesla T4.

Su problema principal es el gasto excesivo de tokens dentro de las etiquetas think del modelo base: según la model card, Qwen3-4B-Thinking-2507 agota presupuestos prácticos de generación en GPU de consumo (0,378 en HumanEval+ con 2.560 tokens). NavCoder-4B-v3 comprime las trazas de razonamiento aproximadamente un 45 % y eleva HumanEval+ a 2.560 tokens de 0,378 a 0,829 (+45,1 puntos), además de incorporar entrenamiento verificado con compilación C++20 bajo ASan/UBSan y compilación CUDA con nvcc para sm_75.

Es relevante porque demuestra que un modelo de 4B puede obtener rendimiento competitivo en tareas de código con presupuestos de tokens realistas para GPU de consumo, empleando recompensas verificadas por ejecución en lugar de datos sintéticos sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer causal, modelo denso; detalles internos de capas y cabezas no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen3-4B-Thinking-2507; no se indica cifra) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, entrenamiento y fusión en FP16) |
| Idiomas soportados | No disponibles en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers; pipeline text-generation, compatible con Text Generation Inference) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino denso de Qwen3-4B-Thinking-2507 con un pipeline RLVR basado en DAPO en tres etapas secuenciales en FP16, entrenado en dos NVIDIA Tesla T4. La etapa 1 (compresión de razonamiento Python) usa tests unitarios ejecutados como recompensa con modelado de longitud suave y adaptadores rsLoRA de rango r=32, fusionados posteriormente en FP16. La etapa 2 añade C++20 compilado y ejecutado con `g++ -std=c++20 -O2 -fsanitize=address,undefined` y mezcla con replay de Python duro (KodCode-Light-RL-10K). La etapa 3A es un SFT de arranque en CUDA con kernels concisos `ModelNew` + `load_inline` derivados de SakanaAI/AI-CUDA-Engineer-Archive, excluyendo por identificador de tarea y hash normalizado de código las 20 tareas de evaluación de KernelBench Level-1. La etapa 3B aplica DAPO RLVR con calificación aislada por proceso hijo con `nvcc` (sm_75), verificación de paridad `torch.allclose` con tres ensayos aleatorizados y recompensas acotadas por speedup sobre tareas KernelBench L1+L2 compatibles con T4.

La innovación destacable es el uso de recompensas de ejecución verificadas (compilación, ejecución con sanitizers y comprobación numérica) para reducir la longitud de las trazas de razonamiento y aumentar la tasa de código ejecutable, en lugar de introducir capas o mecanismos de atención nuevos. No se menciona entrenamiento con RLHF/DPO general ni visión.

## Capacidades

- Generación de código en Python, C++20 y CUDA C++ (kernels con `nvcc` para arquitectura sm_75).
- Razonamiento explícito en modo thinking mediante etiquetas think, con trazas comprimidas en longitud respecto al modelo base.
- Verificación y autocorrección por compilador: reparación en múltiples turnos (`repair@3` en KernelBench, reparación de compilador a 2 turnos en LiveCodeBench).
- Generación de código competitivo C++20 con ejecución bajo ASan/UBSan.
- Soporte de búsqueda de ejecución (ExecSearch@8 con consenso entre tests públicos y propios).
- Conversacional y formato de chat mediante plantilla de Qwen3 (tokens de sistema, usuario y asistente).
- Generación de texto general como modelo de lenguaje causal (pipeline text-generation).
- Compatibilidad con Text Generation Inference y endpoints compatibles del Hub.
- Tool calling, function calling, visión y audio: no documentados en la información disponible.

## Casos de uso

- Generación de código Python en producción: el modelo mantiene 0,878 en HumanEval y 0,829 en HumanEval+ con 2.560 tokens, lo que permite integrarlo en pipelines de generación de utilidades o pruebas dentro de CI/CD con presupuestos de contexto acotados.
- Reparación automática de errores de compilación C++: la componente C++20 logra una tasa de compilación del 100 % en tareas Codeforces desconocidas con ejecución más reparación en dos turnos, adecuada para bucles de compilación correctiva en IDE o en servicios de revisión de código.
- Generación de kernels CUDA para GPU de gama baja y media: el modelo produce kernels compilables con `nvcc` (9/20 en una pasada y 11/20 con tres turnos de reparación en KernelBench Level-1), útil como asistente de autoría de kernels con comprobación posterior en un entorno con T4.
- Pruebas y comprobaciones de seguridad de memoria: al haber sido entrenado con ejecución bajo AddressSanitizer y UndefinedBehaviorSanitizer, puede generar utilidades y pequeños módulos C++20 con pruebas unitarias, reduciendo casos de uso indebido de memoria en prototipos.
- Tutor o asistente de código competitivo: con LiveCodeBench v6 (43,3 % en una pasada y 60,0 % con búsqueda de ejecución y reparación), sirve para explicar y depurar soluciones paso a paso con razonamiento breve.
- Despliegue en entornos de bajo presupuesto de VRAM: el tamaño de 4B en FP16 (unos 8 GB de pesos) cabe en GPU de consumo y servidores pequeños, permitiendo ejecutar razonamiento sobre código sin infraestructura de clase A100/H100.
- Evaluación y filtrado de código generado: el patrón ExecSearch@8 (generar varias candidatas, ejecutar pruebas y elegir por consenso) puede reutilizarse como base para un pipeline de filtrado de código en herramientas internas.

## Benchmarks y rendimiento

Resultados de la model card, con `max_new_tokens=2560`, `temp=0.6`, `top_p=0.95` y `top_k=20`:

| Etapa | HumanEval pass@1 | HumanEval+ pass@1 | Codeforces C++20 no visto (n=50) | Errores C++20 compilación / ASan | KernelBench L1 cerrado (n=20) | KernelBench L1 compilación nvcc | KernelBench L1 correcto |
|---|---|---|---|---|---|---|---|
| Base Qwen3-4B-Thinking-2507 | 0,390 | 0,378 | — | — | — | — | — |
| Etapa 1 (Python DAPO) | 0,854 | 0,823 | 0,080 | 0,100 / 0 | — | — | — |
| Etapa 2 (C++20 + Python DAPO) | 0,854 | 0,817 | 0,100 | 0,120 / 0 | 4/20 | 2/20 | 0/20 |
| Etapa 3A (CUDA SFT) | 0,890 | 0,817 | — | — | 20/20 | — | — |
| Etapa 3B (NavCoder-4B-Think, pass@1) | 0,878 | 0,829 | — | — | 20/20 | 9/20 (45 %) | 1/20 |
| Etapa 3B (NavCoder-4B-Think, repair@3) | 0,878 | 0,829 | — | — | 20/20 | 11/20 (55 %) | 1/20 |

Detalle adicional de la model card: en las 50 tareas C++20 no vistas, de las soluciones compiladas el 83,3 % (5/6) pasó todos los tests ocultos con 0 violaciones de ASan/UBSan; 43/50 no cerraron con presupuesto de 2.560 tokens.

LiveCodeBench v6 (test6.jsonl, n=60, `max_new_tokens=3584`):

| Configuración | Global (n=60) | Fácil (n=20) | Medio (n=20) | Difícil (n=20) |
|---|---|---|---|---|
| Single-shot pass@1 | 43,3 % (26/60) | 90,0 % | 35,0 % | 5,0 % |
| ExecSearch@8 | 58,3 % (35/60) | — | — | — |
| ExecSearch@8 + 2 turnos de reparación | 60,0 % (36/60) | 100,0 % | 70,0 % | 10,0 % |

En tareas Codeforces C++20 disjuntas (n=54) con `g++ -std=c++20 -O2 -fsanitize=address,undefined`: 100,0 % de compilación y 61,1 % de aprobación con ExecSearch + Repair (44,4 % en una pasada).

## Requisitos de hardware

- Entrenado en dos NVIDIA Tesla T4 (14,56 GiB de VRAM según la model card); la propia model card documenta OOM en cuatro tareas KernelBench Level-1 (Sigmoid 12 GiB, GELU 12 GiB, RMSNorm 14 GiB, Cumsum 8 GiB) por el techo de memoria de la T4.
- Inferencia en FP16: 4.022.468.096 parámetros equivalen a unos 8,0 GB de pesos; se necesita aproximadamente 9-10 GB de VRAM incluyendo caché KV y activaciones (estimación a partir de los pesos, no cifra publicada).
- En cuantización no se proporcionan variantes; no hay datos de cuantización oficiales.
- Cabe en GPU de consumo: una T4 (16 GB) ejecutó el pipeline completo; también es viable en tarjetas de 12-16 GB en FP16, y en tarjetas de 8-12 GB con cuantización de terceros (no publicada por el autor).
- Opciones de despliegue: transformers (código de ejemplo proporcionado), Text Generation Inference y endpoints compatibles, según las etiquetas del Hub.
- Latencia y throughput: no disponibles.
- Para las evaluaciones CUDA se requiere toolchain con `nvcc` (objetivo sm_75 documentado) y compilador C++20 con ASan/UBSan (`g++`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Código | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NavCoder-4B-v3 | 4,022 B (denso) | No disponible (heredada de Qwen3-4B-Thinking-2507) | HumanEval 0,878, HumanEval+ 0,829; LCB v6 43,3 %/60,0 % | Apache 2.0 | Hugging Face (142 descargas, 2 likes) |
| Qwen/Qwen3-4B-Thinking-2507 | ~4 B | No disponible en el material (modelo base) | HumanEval 0,390, HumanEval+ 0,378 a 2.560 tokens | Apache 2.0 | Hugging Face |
| Modelos alternativos de código 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

El único comparable con datos en la información proporcionada es el modelo base. No hay cifras de otros modelos de código de tamaño similar (por ejemplo, series Qwen2.5-Coder o Granite Code) en el material disponible, por lo que la comparación con alternativas queda sin datos.

## Limitaciones y advertencias

- Presupuesto de tokens: 43 de las 50 tareas Codeforces C++20 no cerraron con 2.560 tokens; la precisión depende del límite de generación, y el rendimiento en una pasada es bajo en tareas competitivas (0,080-0,100 en C++20, 5 % en LiveCodeBench difícil).
- Corrección funcional CUDA: aunque KernelBench L1 cierra el 20/20 con SFT, la corrección funcional en una pasada es solo 1/20; las convoluciones 2D/3D complejas siguen siendo un área abierta reconocida por el autor.
- Compilación CUDA: 9/20 en una pasada y 11/20 con tres turnos de reparación; requiere un bucle de compilación correctiva para ser útil.
- Dependencia de ejecución: los resultados principales de C++ y CUDA se obtienen con reparación y verificación de compilador; no se garantiza la corrección sin ese bucle.
- Sesgos: no se documentan sesgos conocidos; los datos de entrenamiento se centran en Python, C++20 y CUDA, lo que puede reducir la calidad en otros lenguajes.
- Idiomas: no se indican capacidades multilingües; se dispone de etiquetas de código y conversación, pero no de lista de idiomas.
- Alucinación: no hay una evaluación general de alucinación; el énfasis en verificación por ejecución mitiga los errores de código, no los de afirmaciones sin comprobar.
- Licencia Apache 2.0: en principio permite uso comercial, pero el modelo base y los datos de entrenamiento (KodCode-Light-RL-10K, SakanaAI/AI-CUDA-Engineer-Archive) tienen sus propias condiciones que hay que revisar antes de producción.
- Modelo pequeño y de nicho: 142 descargas y 2 likes indican una validación comunitaria muy baja; los números proceden del autor.
- La model card usa el nombre NavCoder-4B-Think; el identificador del Hub es NavCoder-4B-v3.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Navaneeth123456789/NavCoder-4B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Dataset de replay mencionado: KodCode-Light-RL-10K (referencia en la model card; no se proporciona URL)
- Fuente SFT de CUDA mencionada: SakanaAI/AI-CUDA-Engineer-Archive (referencia en la model card; no se proporciona URL)
- Paper, blog, repositorio y demo: no disponibles en la información proporcionada.
