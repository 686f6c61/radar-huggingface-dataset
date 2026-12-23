# ahrazzle/SiliGoedel-V3.1

## Resumen

SiliGoedel-V3.1 es un checkpoint de investigación publicado por ahrazzle (Moissanite Labs / Foundation-0) que parte de PrincetonPLI/Goedel-Prover-V3, un demostrador de teoremas para Lean 4. El modelo escribe pasos de demostración en Lean 4 para enunciados ya formalizados y está optimizado para ejecutarse en GPU de consumo con 8 GiB de VRAM. La versión 3.1 añade el Schmitt Proof-Loop Stabilizer, un filtro de estado entero integrado en el bucle de generación que detecta repeticiones periódicas exactas de tácticas y penaliza su continuación.

La relevancia de este checkpoint es doble: por un lado demuestra una pila de cuantización por retículos (D4/E8) que comprime los pesos a 2,5299 bits por peso con un archivo de 7,9215 GiB más un sidecar de recuperación de 97,07 MiB; por otro, cuantifica con rigor el efecto del estabilizador sobre un conjunto de 80 teoremas retenidos. El resultado es honesto y acotado: reduce un 28,57 % los bucles de tácticas rechazados por el compilador (de 21 a 15 sobre 320 intentos) sin alterar Pass@1 (8/80) ni Pass@4 (20/80).

No es un modelo de chat general: solo prueba enunciados formalizados en Lean 4 y requiere GPU CUDA junto con la librería de runtime C11/CUDA incluida. La licencia es Apache 2.0 heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base PrincetonPLI/Goedel-Prover-V3; pesos cuantizados con empaquetado por retículos D4/E8) |
| Parámetros totales | No disponible (851 tensores de texto en el archivo `.slqw`; el tamaño del archivo es 7,9215 GiB a 2,5299 bpw) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantización por retículos D4/E8 a 2,5299 bits por peso, más sidecar de recuperación de rango 16 en BF16 (`lora_k1_recovery.safetensors`, 97,07 MiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de PrincetonPLI/Goedel-Prover-V3) |
| Formato de pesos | Archivo `.slqw` v4 (851 tensores de texto) más `lora_k1_recovery.safetensors` en BF16 |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es la pila de compresión: los pesos se empaquetan mediante cuantización por retículos D4/E8 hasta 2,5299 bits por peso, con un error de ida y vuelta de Voronoi de 0,0 y un sidecar de recuperación de rango 16 en BF16 que se usa para reconstruir la precisión. El archivo `.slqw` v4 y el sidecar son idénticos byte a byte a los de la versión V3, sin recuantización.

La innovación técnica de la versión 3.1 es el Schmitt Proof-Loop Stabilizer, un filtro de estado entero en el bucle de generación. Detecta sufijos periódicos exactos con periodo de 3 a 64 tokens que coinciden durante al menos 12 tokens, de modo que las demostraciones Lean normales, que reutilizan `rw`, `simp` y nombres de binder de forma deliberada, no se ven afectadas. Aplica histéresis de dos umbrales: un contador sube 2 mientras persiste el bucle y baja 1 en caso contrario, activándose en 8 y desactivándose solo por debajo de 4. Mientras está activo penaliza como máximo 4 tokens exactos de continuación con 10,0, nunca bloquea el token de fin de secuencia y se limpia por completo cuando el bucle se rompe.

## Capacidades

- Generación de pasos de demostración en Lean 4 para enunciados matemáticos ya formalizados.
- Búsqueda de demostraciones con múltiples intentos (evaluado con k = 4, es decir, 320 candidatos sobre 80 teoremas).
- Verificación offline mediante `lean 4.36.0` y `leanchecker --fresh` con axiomas estrictamente vacíos (`[]`).
- Estabilización de bucles de tácticas: reduce un 28,57 % los bucles rechazados por el compilador (de 21 a 15 sobre 320 intentos) con 0 de 30 intervenciones falsas sobre demostraciones correctas.
- Ejecución en GPU de consumo con 8 GiB de VRAM (7,2335 GiB de pico medidos en una RTX 3080 Laptop).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso fuera del bucle de prueba, visión, audio ni modo thinking.

## Casos de uso

- Búsqueda local de demostraciones Lean 4 en portátil: el modelo cabe en 7,2335 GiB de VRAM y permite iterar sobre enunciados formalizados sin depender de un clúster, a 5,11-5,45 tok/s en una RTX 3080 Laptop.
- Generación masiva de candidatos en servidor: en una A100 alcanza 112,82 tok/s, lo que permite lanzar k = 4 o más candidatos por teorema y filtrar con `leanchecker` en pipelines por lotes.
- Integración en pipelines de verificación formal: el modelo produce tácticas que se validan offline con `lean 4.36.0` y `leanchecker --fresh` con axiomas vacíos, encajando en un flujo de CI que solo acepta demostraciones que compilan.
- Mitigación de bucles de tácticas en presupuestos de tokens ajustados: el estabilizador Schmitt evita que el modelo consuma el resto del presupuesto repitiendo `rw [...]` o `simp [...]`, lo que reduce el gasto en generaciones fallidas.
- Reproducibilidad de investigación: el checkpoint conserva los pesos byte a byte respecto a V3, de modo que cualquier comparación entre ambas versiones aísla el efecto del filtro de generación sin confundirlo con cambios de cuantización.
- Evaluación de técnicas de cuantización de bajo bit: el par `.slqw` v4 a 2,5299 bpw más sidecar de rango 16 sirve como referencia para medir la pérdida de calidad de una pila de retículos D4/E8 frente a pesos completos.
- Docencia y experimentación con asistentes de demostración: al ejecutarse en hardware modesto, permite montar entornos de práctica de Lean 4 con verificación automática de los intentos del estudiante.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Pass@1 (k = 1, 80 teoremas retenidos) | 8/80 |
| Pass@4 (k = 4, 80 teoremas retenidos) | 20/80 |
| Bucles de tácticas rechazados por el compilador | 15 de 320 intentos (frente a 21 de 320 en V3; reducción del 28,57 %) |
| Intervenciones falsas sobre demostraciones correctas | 0 de 30 |
| Throughput en RTX 3080 Laptop | 5,11-5,45 tok/s |
| Throughput en A100 | 112,82 tok/s |
| VRAM pico en RTX 3080 Laptop | 7,2335 GiB |
| Error de ida y vuelta de Voronoi | 0,0 |

La evaluación se realizó sobre 80 teoremas Lean 4 retenidos de Pure-`Init`, con k = 4 (320 candidatos por brazo), RNG acoplado por secuencia y calificación offline con `lean 4.36.0` más `leanchecker --fresh` con axiomas `[]`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,2335 GiB de pico medidos en una RTX 3080 Laptop; el archivo de pesos ocupa 7,9215 GiB más 97,07 MiB de sidecar, por lo que se necesita una GPU con al menos 8 GiB.
- GPU recomendadas: RTX 3080 Laptop (medido), A100 (medido a 112,82 tok/s). No se documentan mediciones en otras GPU.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GiB o más, según la medición en RTX 3080 Laptop.
- Opciones de despliegue: runtime CUDA propio incluido en el repositorio (librería C11/CUDA, librería `custom-cuda`, scripts `*_verify.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5,11-5,45 tok/s en RTX 3080 Laptop y 112,82 tok/s en A100.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 / Pass@4 (80 teoremas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.1 | No disponible (851 tensores, 2,5299 bpw, 7,9215 GiB) | No disponible | 8/80 y 20/80 | Apache 2.0 | Hugging Face, 156 descargas |
| Goedel-Prover-V3-D4-E8-8GB-v3-mlabs (V3) | No disponible (mismos pesos byte a byte) | No disponible | 8/80 y 20/80 | Apache 2.0 | Hugging Face |
| PrincetonPLI/Goedel-Prover-V3 (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La única comparación cuantitativa publicada es frente a la versión V3 del mismo autor, con pesos idénticos y resultados de prueba idénticos, diferenciándose solo en la reducción de bucles de tácticas (21 a 15 de 320 intentos). No se dispone de datos de rendimiento del modelo base sin cuantizar ni de otros demostradores Lean 4 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: solo genera demostraciones para enunciados ya formalizados en Lean 4.
- El estabilizador Schmitt no mejora la tasa de éxito: Pass@1 (8/80) y Pass@4 (20/80) son idénticos a los de V3, por lo que solo ahorra tokens en intentos fallidos.
- Requiere GPU CUDA y la librería de runtime C11/CUDA incluida; no se documenta ejecución en CPU ni en otros backends.
- Solo soporta inglés como idioma declarado.
- La evaluación se limita a 80 teoremas retenidos de Pure-`Init` con k = 4; no hay datos sobre otros dominios matemáticos ni sobre conjuntos de mayor tamaño.
- Checkpoint de investigación: el propio autor lo marca como iteración de investigación conservada para reproducibilidad, distinta o superada por sus lanzamientos de consumo principales.
- Riesgo de alucinación en tácticas: el modelo puede producir pasos que no compilan, motivo por el que la verificación con `leanchecker` es obligatoria en producción.
- La licencia Apache 2.0 se hereda del modelo base; conviene revisar el archivo LICENSE del repositorio de PrincetonPLI para confirmar las condiciones aplicables.
- No se documentan sesgos conocidos ni limitaciones de contexto más allá de la ausencia de datos.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.1
- Checkpoint relacionado (SchmittTrigger v3.1): https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-SchmittTrigger-v3.1-mlabs
- Versión padre (V3): https://huggingface.co/ahrazzle/Goedel-Prover-V3-D4-E8-8GB-v3-mlabs
- Colección Flagship: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Moissanite Quant (código de cuantización): https://github.com/Moissanite-Labs/quant
- Licencia Apache 2.0 del modelo base: https://github.com/princeton-pli/Goedel-Prover-V3/blob/main/LICENSE
