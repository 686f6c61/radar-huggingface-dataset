# guibibeau/Inkling-2-Mini-Systems-v5

## Resumen

Inkling-2-Mini-Systems-v5 es un ajuste fino (post-entrenamiento) del modelo base Inkling-2-Mini, desarrollado por el usuario guibibeau. Se trata de un modelo de generación de texto orientado al razonamiento y a la ingeniería de sistemas, específicamente al desarrollo de kernels CUDA y Triton para arquitecturas Blackwell (SM120). El modelo parte de una arquitectura recurrente con bucle (`Inkling2LoopForConditionalGeneration`) cuantizada en NVFP4 + MXFP8 + BF16, y aplica un post-entrenamiento con LoRA sobre las capas de atención en BF16 sin pérdida (lossless), preservando los expertos MoE y los controladores de bucle originales.

El entrenamiento se realizó sobre 303 trayectorias de cadena de pensamiento larga (long-CoT) verificadas por hardware en Blackwell SM120, empleando una combinación de Guided-STaR y RFT on-policy. El resultado es una mejora en la generación de kernels CUDA correctos y rápidos (KernelBench-Verified niveles L1, L2 y L3) sin degradar de forma significativa las evaluaciones generales de código y matemáticas. El checkpoint v5 está marcado como superado por versiones posteriores (v8 y v10) del mismo autor, pero se conserva por reproducibilidad.

El modelo tiene 26.388.646.440 parámetros totales según los pesos en safetensors, un repositorio de 20,2 GB y se distribuye bajo licencia Apache 2.0. Está pensado para un único GPU de gama alta (NVIDIA RTX PRO 6000 Blackwell SM120 con 98 GB), lo que lo sitúa en el segmento de modelos de razonamiento especializados en sistemas y código de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con bucle (`Inkling2LoopForConditionalGeneration`), mezcla de expertos (MoE) cuantizada en NVFP4 + MXFP8 + BF16 |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8, BF16; el ajuste fino aplica LoRA BF16 sin pérdida sobre atención (20,5 M de parámetros nativos BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 20,2 GB) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer recurrente con bucle, en la que un controlador de bucle itera sobre un bloque de capas, combinada con una mezcla de expertos (MoE). Los pesos del modelo base están cuantizados en NVFP4 para los expertos y en MXFP8/BF16 para otras partes. El post-entrenamiento de la versión v5 se realizó con LoRA únicamente sobre las capas de atención en BF16 (20,5 M de parámetros), sin re-cuantizar los expertos MoE ni perturbar los controladores de bucle, una decisión derivada del estudio de ablación v1→v5 que documenta el autor: re-cuantizar NVFP4 y perturbar los controladores de bucle provocaba regresiones severas de bucle y respuestas vacías.

El entrenamiento combinó Guided-STaR con RFT (Rejection Fine-Tuning) on-policy sobre 303 trayectorias long-CoT verificadas por hardware en Blackwell SM120, extraídas de los datasets `guibibeau/blackwell-m5-verified-kernels` y `guibibeau/verified-swe-cyber-code`. El objetivo era mejorar la generación de kernels CUDA/Triton correctos y con speedup real, manteniendo la cadena de pensamiento nativa (etiquetas think) sin forzarla: el modelo conserva `0/200` CoT omitidas en la evaluación. El entrenamiento se ejecutó en un único GPU RTX PRO 6000 Blackwell SM120 de 98 GB.

## Capacidades

- Generación de kernels CUDA C++ y Triton para arquitecturas Blackwell SM120, con foco en fusión de operaciones y optimización de speedup.
- Razonamiento con cadena de pensamiento larga (long-CoT) nativa, con esfuerzo de razonamiento configurable (`reasoning_effort`).
- Generación de código general y resolución de problemas de matemáticas competitivas (AIME 2025).
- Ingeniería de software de horizonte largo multi-fichero (3-File Long-Horizon SWE).
- Auditoría de ciberseguridad defensiva multi-fichero (Defensive Cyber).
- Capacidad de escribir kernels mediante `load_inline` de CUDA C++.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, vía cadenas de pensamiento largas y tareas multi-fichero.
- Capacidades multilingües: no disponible.
- Modo thinking nativo con etiquetas think.

## Casos de uso

- Optimización de kernels CUDA en producción: el modelo genera kernels CUDA C++ y Triton con speedup geométrico de 1,065x en KernelBench-Verified L1 y 0,952x en L2, adecuado para sustituir implementaciones de referencia en pipelines de entrenamiento e inferencia sobre GPUs Blackwell.
- Fusión de operadores para inferencia de bajo nivel: con un 34% de kernels `fast_1` en L3 (arquitecturas completas), puede emplearse para proponer fusiones de epílogo y reducciones en bloques de atención, una capacidad aprendida durante el ajuste BF16.
- Auditoría de seguridad defensiva de código multi-fichero: alcanza 60,0% / 80,0% / 88,0% en pass@1/2/3 en auditoría cyber de 3 ficheros, útil para revisión automatizada de parches en Python, C++20 y Node.
- Resolución de tareas SWE de horizonte largo: con 60,0% pass@1 en tareas de 3 ficheros, puede integrarse en flujos de corrección automática de bugs que requieren editar varios archivos de forma coherente.
- Razonamiento matemático asistido: 76,7% en AIME 2025 con cadenas de pensamiento de mediana 14,6k caracteres, adecuado para tutoría o verificación de soluciones paso a paso.
- Generación de código competitivo: 54,9% en LiveCodeBench v6 (23,8% en problemas Hard), útil para asistentes de programación orientados a entrevistas técnicas y retos algorítmicos.
- Investigación en post-entrenamiento de modelos cuantizados: el checkpoint y su ablación v1→v5 sirven como referencia reproducible para estudiar LoRA BF16 sin pérdida sobre modelos MoE recurrentes cuantizados.

## Benchmarks y rendimiento

Evaluaciones single-seed contra el modelo base Inkling-2-Mini, con los mismos prompts y arneses de verificación. `reasoning_effort` de 0,6 para kernels/código/SWE/cyber y 0,9 para AIME 2025.

| Benchmark | Base Inkling-2-Mini | Inkling-2-Mini-Systems-v5 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (100, TF32, 4-dist, to=240s) | 95% comp \| 70% 4-dist \| 36% fast_1 \| 0,998x geo | 95% comp \| 68% 4-dist \| 40% fast_1 \| 1,065x geo | +4,0% fast_1, +0,067x geo (-2% 4-dist) |
| KernelBench-Verified L2 (100, TF32, 4-dist) | 88% comp \| 65% 4-dist \| 40% fast_1 \| 0,938x geo | 94% comp \| 68% 4-dist \| 48% fast_1 \| 0,952x geo | +8,0% fast_1, +6,0% comp, +3,0% 4-dist |
| KernelBench-Verified L3 (50, Full Archs, TF32, 4-dist) | 76% comp \| 58% 4-dist \| 20% fast_1 \| 0,652x geo | 86% comp \| 68% 4-dist \| 34% fast_1 \| 0,799x geo | +14,0% fast_1, +10,0% 4-dist, +0,147x geo |
| AIME 2025 (30, eff=0,9) | 21/30 (70,0%, med 19,8k CoT) | 23/30 (76,7%, med 14,6k CoT) | +6,7% (+2/30) |
| LiveCodeBench v6 (175) | 94/175 (53,7%, Hard 20,0%) | 96/175 (54,9%, Hard 23,8%) | +1,2% overall, +3,8% Hard |
| 3-File Long-Horizon SWE (25, p@1/2/3) | 52,0% / 68,0% / 72,0% | 60,0% / 72,0% / 76,0% | +8,0% pass@1, +4,0% pass@3 |
| 3-File Long-Horizon Cyber Audit (25, p@1/2/3) | 56,0% / 72,0% / 80,0% | 60,0% / 80,0% / 88,0% | +8,0% pass@2 y pass@3 |
| Held-Out SWE (84, Py 3.14 / C++20 ASan+UBSan / Node 24) | 45,2% p@1 \| 56,0% p@2 | 44,0% p@1 \| 58,3% p@2 | -1,2% p@1, +2,3% p@2 |
| Held-Out Defensive Cyber (60, Py / C++20 ASan+UBSan / Node) | 50,0% p@1 \| 61,7% p@2 | 51,7% p@1 \| 60,0% p@2 | +1,7% p@1, -1,7% p@2 |

Advertencia del autor: son evaluaciones single-seed; los subconjuntos pequeños (AIME 2025 n=30, 3-File n=25, KBV L3 n=50) tienen varianza de muestreo sustancial y los deltas deben interpretarse con cautela hasta disponer de ejecuciones multi-seed.

## Requisitos de hardware

- VRAM estimada: el modelo base se distribuye en 19 GB (NVFP4 + MXFP8 + BF16) y el repo pesa 20,2 GB; se entrenó y evaluó en un único GPU de 98 GB de VRAM.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell SM120 (98 GB), entorno para el que fue entrenado. Para otras GPUs no se proporcionan datos de compatibilidad.
- Cabe en GPU consumer: no hay confirmación en la información disponible; el requisito de 98 GB supera la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: no disponibles en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v5 | 26,4 B | no disponible | KBV L1 1,065x geo; LCB v6 54,9%; AIME 2025 76,7% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Systems-v10 (mismo autor) | no disponible | no disponible | KBV L3 1,111x; KBV L4 1,550x; SWE 60/80/84%; Cyber 68/84/92%; AIME 2025 80,0% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini-Systems-v8 (mismo autor) | no disponible | no disponible | KBV L1/L2 1,012x/1,250x; LCB v6 57,1% | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | KBV L1 0,998x geo; LCB v6 53,7%; AIME 2025 70,0% | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint superado: el autor indica que v5 está reemplazado por v10 (y v8 como release Pareto alternativo); se conserva solo por reproducibilidad.
- Evaluaciones single-seed: los resultados no están confirmados con múltiples semillas; los subconjuntos pequeños tienen varianza alta.
- Regresión en L1 4-dist: baja del 70% al 68% en el criterio de 4 distribuciones de KernelBench-Verified L1.
- Regresión en Held-Out SWE: pass@1 cae del 45,2% al 44,0%; en Defensive Cyber pass@2 baja del 61,7% al 60,0%.
- Sensibilidad a compilación concurrente: con `workers=6` y `timeout=120s` se produjeron timeouts espurios de `nvcc` (15 en v5 frente a 5 en Base), porque v5 genera más kernels `load_inline`; requiere configuración de compilación con holgura.
- Dependencia de hardware: entrenado específicamente para Blackwell SM120; el rendimiento en otras arquitecturas no está documentado.
- Idiomas soportados no documentados: no hay información sobre capacidades multilingües.
- Riesgo de alucinación: no cuantificado en la información disponible; como modelo de razonamiento long-CoT, puede generar cadenas de pensamiento largas con pasos incorrectos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base del que deriva no documenta su licencia en la información disponible, lo que conviene verificar antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Release posterior v10: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Release Pareto v8: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Dataset de kernels verificados: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de código SWE/cyber verificado: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
