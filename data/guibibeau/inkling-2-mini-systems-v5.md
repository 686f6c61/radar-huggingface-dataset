# guibibeau/Inkling-2-Mini-Systems-v5

## Resumen

Inkling-2-Mini-Systems-v5 es un ajuste fino de tipo post-train sobre el modelo base thinkingmachines/Inkling-2-Mini, publicado por el usuario guibibeau en Hugging Face. Se trata de un modelo de generación de texto orientado al razonamiento ("reasoning") y especializado en ingeniería de sistemas: generación de kernels CUDA/Triton para arquitecturas Blackwell SM120, tareas de software engineering de largo horizonte y auditoría defensiva de ciberseguridad. El modelo conserva la arquitectura original del base, identificada como Inkling2LoopForConditionalGeneration, un transformer con bucle recurrente (loop) y componentes cuantizados en NVFP4/MXFP8 junto con atención en BF16.

El post-train se realizó sobre una sola GPU NVIDIA RTX PRO 6000 Blackwell (SM120, 98 GB), usando 303 trayectorias long-CoT verificadas contra hardware, con un pipeline que el autor denomina "Lossless BF16 Guided-STaR + On-Policy Long-CoT RFT". Según la model card, solo se entrenaron 20,5 millones de parámetros nativos de atención en BF16, sin modificar los expertos NVFP4/MXFP8 ni los controladores del bucle. La relevancia actual del checkpoint radica en que documenta un ablation completo (v1 a v5) de los modos de fallo al hacer post-train de modelos cuantizados con bucle recurrente, y en que el propio autor lo marca como sustituido por versiones posteriores (v10 y v8) conservadas aquí por reproducibilidad.

El repositorio ocupa 20,2 GB, tiene licencia Apache 2.0, 595 descargas y 7 likes en el momento de la consulta, y se actualizó el 24 de diciembre de 2026. No se dispone de información sobre el número total de parámetros del modelo base ni sobre su longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (transformer con bucle recurrente y componentes cuantizados NVFP4 + MXFP8; atención en BF16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE; se mencionan "expertos NVFP4/MXFP8", pero sin cifras) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, MXFP8 y BF16 (modelo base en 8-bit; pipeline modelopt); LoRA de post-train en BF16 sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos del repositorio: tamaño 20,2 GB; pipeline text-generation; etiquetas que incluyen reasoning, cuda, triton, blackwell, sm120, gpu-kernels, systems-engineering, rft, star y lossless-bf16-lora; conjuntos de datos de entrenamiento guibibeau/blackwell-m5-verified-kernels y guibibeau/verified-swe-cyber-code; modelo base thinkingmachines/Inkling-2-Mini.

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, cuya clase de arquitectura es Inkling2LoopForConditionalGeneration. La model card describe un modelo con bucle recurrente ("recurrent-loop reasoning model") cuyos pesos están cuantizados en NVFP4 + MXFP8, salvo un subconjunto de parámetros de atención que permanecen en BF16 nativo (20,5 millones de parámetros en esa precisión). El post-train es un ajuste fino tipo LoRA acotado exclusivamente a esos parámetros de atención, de modo que los expertos cuantizados y los controladores del bucle no se modifican: de ahí la denominación "lossless BF16 LoRA".

El entrenamiento se realizó sobre 303 trayectorias long-CoT verificadas en hardware Blackwell SM120, combinando Guided-STaR (selección guiada de cadenas de razonamiento autogeneradas) con RFT on-policy de cadena larga. El ablation de v1 a v5 documenta los hallazgos clave: recuantizar los expertos NVFP4 y perturbar los controladores del bucle (v1) provocó regresiones severas de bucle y salidas vacías; supervisar con resúmenes de 250 tokens (v2) colapsó la cadena de pensamiento de 17k a 1,4k caracteres; supervisar sin cadena de pensamiento (v3) enseñó al modelo a saltársela en el 80-95 % de los prompts de kernels; y forzar un prefill de 2 tokens con la etiqueta think mejoró parcialmente el resultado. En v5 se mantiene el comportamiento nativo de etiquetas think sin prefills forzados (0/200 CoT omitidas).

## Capacidades

- Generación de texto con razonamiento explícito mediante etiquetas think nativas, con cadenas de pensamiento largas (mediana de 14,6k caracteres en AIME 2025 según la model card).
- Generación de kernels CUDA/Triton optimizados para GPUs Blackwell SM120, evaluados con ejecución real contra KernelBench-Verified (niveles L1, L2 y L3; compilación con TF32 y planes de estilo CUDA C++ con load_inline).
- Ingeniería de software de largo horizonte sobre varios ficheros (evaluada con tareas de 3 ficheros y un conjunto held-out de 84 problemas en Python 3.14, C++20 con ASan+UBSan y Node 24).
- Auditoría defensiva de ciberseguridad multi-fichero (evaluada con 60 casos held-out en Python, C++20 y Node).
- Resolución de problemas matemáticos competitivos (AIME 2025) y de programación competitiva (LiveCodeBench v6).
- Parámetro de "reasoning_effort" que controla la profundidad de la cadena de razonamiento; la model card usa 0.6 para kernels/código/SWE/ciber y 0.9 para matemáticas.
- No hay evidencia de soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües en la información disponible.

## Casos de uso

- Generación de kernels CUDA optimizados para Blackwell SM120: el modelo está entrenado específicamente con trayectorias verificadas en hardware SM120 y produce kernels compilables y funcionalmente correctos (95 % de compilación y 68 % de corrección en 4 distancias en L1 de KernelBench-Verified), lo que lo hace adecuado para industrias que portan operadores propietarios a arquitecturas Blackwell.
- Mejora de kernels Triton en pipelines de compilación con load_inline: el modelo genera código CUDA C++ con carga inline y el ablation muestra mejoras de fast_1 (+4 a +14 puntos) en L1-L3 respecto al base, ideal para autotuning asistido de operadores.
- Resolución de bugs en repositorios multi-fichero: en tareas SWE de 3 ficheros alcanza 60 % pass@1 y 76 % pass@3 frente a 52 % y 72 % del base, útil como asistente de parcheo en CI/CD acotado a cambios de código con verificación automática.
- Auditoría defensiva de código (ASan/UBSan en C++20 y análisis en Python/Node): obtiene 60 % pass@1 y 88 % pass@3 en tareas de seguridad multi-fichero, adecuado para revisiones de pull requests en pipelines de seguridad.
- Matemáticas competitivas con cadena de razonamiento larga: obtiene 76,7 % en AIME 2025 con medianas de 14,6k caracteres de CoT, útil como módulo de razonamiento en sistemas que resuelven problemas de competición o de análisis formal con presupuesto de tokens elevado.
- Programación competitiva y resolución de problemas algorítmicos: 54,9 % de acierto en LiveCodeBench v6 (23,8 % en problemas difíciles), aplicable a entornos de entrenamiento y evaluación de modelos de código.
- Experimentación en post-train de modelos cuantizados con bucle recurrente: el ablation v1-v5 y la receta lossless BF16 LoRA sirven de referencia para investigadores que entrenen sobre checkpoints NVFP4/MXFP8 sin degradar el comportamiento del bucle.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluación de una única semilla y verificados por ejecución. Comparación frente al base thinkingmachines/Inkling-2-Mini bajo los mismos prompts, harness y reasoning_effort (0,6 para kernels/código/SWE/ciber, 0,9 para AIME 2025).

| Benchmark | Base Inkling-2-Mini | Systems-v5 | Delta |
|---|---|---|---|
| KernelBench-Verified L1 (n=100, TF32, 4-dist, to=240s) | 95 % comp \| 70 % 4-dist \| 36 % fast_1 \| 0,998x geo | 95 % comp \| 68 % 4-dist \| 40 % fast_1 \| 1,065x geo | +4,0 % fast_1, +0,067x geo |
| KernelBench-Verified L2 (n=100, TF32, 4-dist) | 88 % comp \| 65 % 4-dist \| 40 % fast_1 \| 0,938x geo | 94 % comp \| 68 % 4-dist \| 48 % fast_1 \| 0,952x geo | +8,0 % fast_1, +6,0 % comp, +3,0 % 4-dist |
| KernelBench-Verified L3 (n=50, Full Archs) | 76 % comp \| 58 % 4-dist \| 20 % fast_1 \| 0,652x geo | 86 % comp \| 68 % 4-dist \| 34 % fast_1 \| 0,799x geo | +14,0 % fast_1, +10,0 % 4-dist, +0,147x geo |
| AIME 2025 (n=30) | 21/30 (70,0 %, med 19,8k CoT) | 23/30 (76,7 %, med 14,6k CoT) | +6,7 % (+2/30, dentro de la varianza de una semilla) |
| LiveCodeBench v6 (n=175) | 94/175 (53,7 %, Hard 20,0 %) | 96/175 (54,9 %, Hard 23,8 %) | +1,2 % global, +3,8 % Hard |
| 3-File Long-Horizon SWE (n=25, p@1/2/3) | 52,0 % / 68,0 % / 72,0 % | 60,0 % / 72,0 % / 76,0 % | +8,0 % pass@1, +4,0 % pass@3 |
| 3-File Long-Horizon Cyber Audit (n=25, p@1/2/3) | 56,0 % / 72,0 % / 80,0 % | 60,0 % / 80,0 % / 88,0 % | +8,0 % pass@2 y pass@3 |
| Held-Out SWE (n=84, Py 3.14 / C++20 ASan+UBSan / Node 24) | 45,2 % p@1 \| 56,0 % p@2 | 44,0 % p@1 \| 58,3 % p@2 | -1,2 % p@1, +2,3 % p@2 |
| Held-Out Defensive Cyber (n=60, Py / C++20 ASan+UBSan / Node) | 50,0 % p@1 \| 61,7 % p@2 | 51,7 % p@1 \| 60,0 % p@2 | +1,7 % p@1, -1,7 % p@2 |

Notas de protocolo de la model card: en L1, con workers=6 y timeout=120s la compilación concurrente de nvcc generó timeouts espurios (5 en Base, 15 en v5); re-evaluando con workers=3 y timeout=240s se obtuvieron los números limpios arriba. Los subconjuntos AIME 2025 (n=30), 3-File (n=25) y KBV L3 (n=50) tienen varianza de muestreo considerable por ser de una sola semilla. No se publican resultados de MMLU, HumanEval ni GSM8K. El autor remite a v10 (KernelBench-Verified L3 1,111x; L4 1,550x; SWE multi-fichero 60/80/84 %; Cyber defensivo 68/84/92 %; AIME 2025 80,0 %) y a v8 (KBV L1/L2 1,012x / 1,250x; LiveCodeBench v6 57,1 %) para resultados superiores.

## Requisitos de hardware

- Inferencia en una sola GPU: el autor indica 1x NVIDIA RTX PRO 6000 Blackwell SM120 con 98 GB de VRAM como entorno de entrenamiento y evaluación; no se proporciona una cifra independiente de VRAM de inferencia.
- Peso bruto en disco: repositorio de 20,2 GB en safetensors, lo que da una referencia aproximada del tamaño de los pesos, pero no garantiza el pico de memoria en inferencia.
- GPU recomendadas: las evaluaciones son en Blackwell SM120 (RTX PRO 6000 Blackwell). No hay datos de ejecución en A100, H100 o RTX 4090, ni de si el modelo cabe en GPUs de consumo.
- Opciones de despliegue: la model card no indica soporte de vLLM, llama.cpp, Ollama ni TGI; la etiqueta modelopt y la cuantización 8-bit sugieren un pipeline propietario de NVIDIA sin ficheros GGUF publicados.
- Latencia y throughput: no disponibles. Solo se documentan tiempos de compilación de kernels (timeout de 120s o 240s según configuración) y longitudes de cadena de pensamiento (mediana de 14,6k caracteres en AIME 2025).
- Para reproducir los benchmarks de kernels se requiere una GPU Blackwell SM120 con NVCC y TF32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Systems-v5 | no disponible | no disponible | KBV L1 40 % fast_1 / 1,065x geo; AIME 2025 76,7 % | Apache 2.0 | HF, 20,2 GB, 595 descargas |
| Inkling-2-Mini (base) | no disponible | no disponible | KBV L1 36 % fast_1 / 0,998x geo; AIME 2025 70,0 % | no disponible en la ficha | HF (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-Systems-v10 | no disponible | no disponible | KBV L3 1,111x; SWE 60/80/84 %; AIME 2025 80,0 % | Apache 2.0 | HF, release posterior recomendado |
| Inkling-2-Mini-Systems-v8 | no disponible | no disponible | KBV L1/L2 1,012x / 1,250x; LiveCodeBench v6 57,1 % | Apache 2.0 | HF, release Pareto |

No se dispone de modelos comparables de otras familias (mismo tamaño, misma tarea de kernels Blackwell o SWE multi-fichero) en la información proporcionada. Las alternativas más directas son las propias versiones v8 y v10 del mismo autor, que superan a v5 en la mayoría de las métricas publicadas.

## Limitaciones y advertencias

- Checkpoint sustituido: la model card indica explícitamente que v5 ha sido reemplazado por v10 (y v8 como alternativa Pareto). Se conserva solo por reproducibilidad; no debería usarse en producción sin evaluar v10 o v8.
- Protocolo estadístico débil: todos los resultados son de una sola semilla con subconjuntos pequeños (AIME n=30, 3-File n=25, KBV L3 n=50), por lo que deltas de pocos puntos no son fiables.
- Sensibilidad a la receta de entrenamiento: el ablation muestra que supervisar con cadenas de pensamiento cortas o sin cadenas colapsa el rendimiento (-25 a -30 % en L1 y L2) y que forzar prefills de etiquetas think no lo recupera; los usuarios que re-entrenen o destilen sobre este modelo deben supervisar cadenas largas nativas.
- Dependencia de hardware Blackwell SM120: los kernels generados y los benchmarks están orientados a sm120 y TF32; el rendimiento y la corrección en otras arquitecturas (Hopper, Ampere) no están documentados.
- Riesgo de alucinación y errores de compilación: aunque el 95 % de kernels L1 compilan, solo el 68 % son correctos a 4 distancias y el 40 % son más rápidos que la referencia (fast_1); sin ejecución verificada el código generado no debe desplegarse.
- Idiomas: no hay información sobre soporte multilingüe; los benchmarks son en inglés/código.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se detallan los términos del modelo base ni de los datasets de entrenamiento; conviene verificar las licencias de thinkingmachines/Inkling-2-Mini y de los datasets guibibeau/blackwell-m5-verified-kernels y guibibeau/verified-swe-cyber-code antes de producción.
- Tareas de ciberseguridad: el modelo está entrenado para auditoría defensiva, pero puede generar código de doble uso; requiere revisión humana y políticas internas.
- Compatibilidad de despliegue: no hay ficheros GGUF ni soporte documentado en vLLM, Ollama o llama.cpp, y la cuantización NVFP4/MXFP8 limita la portabilidad.
- Sesgos: no se publica ningún análisis de sesgos ni de seguridad del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v5
- Versión recomendada (v10): https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v10
- Versión Pareto (v8): https://huggingface.co/guibibeau/Inkling-2-Mini-Systems-v8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de kernels: https://huggingface.co/datasets/guibibeau/blackwell-m5-verified-kernels
- Dataset de código: https://huggingface.co/datasets/guibibeau/verified-swe-cyber-code
