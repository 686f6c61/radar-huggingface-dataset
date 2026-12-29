# cipherxsnier/ocean-blue-coder-3b-rft5

## Resumen

Ocean Blue Coder 3B (round 5) es un adaptador LoRA publicado por cipherxsnier (Thomas Lee Harvey, AgentProof) sobre el modelo base Qwen/Qwen2.5-Coder-3B-Instruct. No se trata de un modelo generalista, sino de una especialización muy acotada: predecir qué devuelve una función de Python a partir de su código, con trazas de razonamiento. El adaptador se ha entrenado en Colab con una GPU L4 mediante destilación en cadena desde un "ancestro" Qwen2.5-Coder-14B-Instruct-AWQ y un "docente" Qwen2.5-Coder-7B-Instruct ajustado con QLoRA.

La publicación es inusual por su transparencia metodológica: el autor la etiqueta explícitamente como "alternate release", rechazada por su propia regla predefinida porque perdió el examen congelado por un ítem (90 frente a 91 del round 1), aunque mejoró notablemente en el examen de práctica (129 frente a 118). El modelo base tiene 3.000 millones de parámetros y una ventana de contexto no detallada en la información disponible; el adaptador pesa aproximadamente 0,1 GB.

Es relevante ahora por su enfoque reproducible y verificable: incluye hashes SHA-256 de exámenes, scorer y pesos, una cadena firmada en AgentProof y scripts de verificación (`rft5.py`, `exam_chain.jsonl`). Para desarrolladores e investigadores, sirve como ejemplo de evaluación disciplinada y de destilación con verificación de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | ~3.000 millones (modelo base); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se publica como safetensors; el base admite AWQ segun su ficha, no confirmado aqui) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el adaptador; Qwen Research License (no comercial) para el modelo base, aplicable al uso conjunto |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-Coder-3B-Instruct, un transformer causal preentrenado para generación de código. El pipeline de entrenamiento sigue una cadena de destilación documentada: primero, Qwen2.5-Coder-14B-Instruct-AWQ generó 3.200 trazas de razonamiento verificadas por ejecución (se descartó el 32B-AWQ por no caber su caché KV en una L4); después, un docente Qwen2.5-Coder-7B-Instruct se ajustó con QLoRA durante 200 pasos sobre esas trazas y respondió dos veces 5.000 problemas frescos, conservando solo las respuestas cuyo resultado coincidía con la ejecución (3.997 problemas resueltos); finalmente, el estudiante de 3B se entrenó con LoRA sobre 3.200 trazas del docente más 1.600 trazas propias verificadas, durante 2 épocas con learning rate 1e-4 en una Colab L4.

Las innovaciones destacables son de proceso más que de arquitectura: no se empleó ningún ítem de evaluación en el entrenamiento, cada respuesta de entrenamiento se validó ejecutando el código, y se fijó una regla de victoria antes de la ejecución (mejora ≥ 4 ítems en práctica y no retroceso en congelado). No se reporta RLHF ni DPO. El docente de 7B obtuvo 110 en el examen congelado antes del ajuste y 109 después, lo que sugiere que el ajuste del docente no mejoró su propio rendimiento en ese examen.

## Capacidades

- Generación de texto y de código Python, orientada a razonamiento sobre funciones.
- Predicción del valor devuelto por una función de Python con formato de salida obligatorio: razonamiento paso a paso y línea final `ANSWER: <literal de Python>`.
- Razonamiento multi-paso limitado al trazado de ejecución de código.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente.
- Capacidades multilingües no disponibles; la tarea es específicamente Python.
- No es un asistente general: el autor indica explícitamente que hace una sola tarea.

## Casos de uso

- Evaluación automática de ejercicios de programación: el modelo puede corregir respuestas de alumnos a preguntas del tipo "¿qué devuelve esta función?", aprovechando su formato de salida estructurado (`ANSWER:`) para extraer y comparar el resultado frente a la ejecución real.
- Generación de datos sintéticos para entrenamiento de correctores de código: sirve como profesor estudiante para producir pares (función, resultado esperado) que luego se validan por ejecución.
- Testing diferencial de modelos pequeños: se puede usar como referencia barata frente a modelos mayores para medir la caída de precisión en una tarea concreta y cuantificable.
- Integración en pipelines de verificación de código predictivo: en entornos donde interesa predecir el comportamiento de una función antes de ejecutarla en un sandbox, el adapter aporta una estimación con razonamiento intermedio auditable.
- Investigación sobre destilación con verificación de ejecución: el repositorio incluye el pipeline exacto (`rft5.py`) y los resultados en bruto, lo que permite replicar el experimento o sustituir el modelo base.
- Benchmarking de esquemas de evaluación anti-leakage: gracias a los hashes y a la cadena firmada, es un caso útil para estudiar cómo diseñar exámenes congelados en modelos abiertos.

## Benchmarks y rendimiento

| Modelo | Examen congelado (de 150) | Examen de práctica (de 200) |
|---|---|---|
| Qwen2.5-Coder-3B-Instruct (base) | 86 | 109 |
| Round 1 (oficial) | 91 | 118 |
| Este adaptador (round 5) | 90 | 129 |

- Examen congelado: 150 ítems CRUXEval test, sha256 `bcf7768ff8eb25ae9071e52fd11250be7c06088df96d9f167f9ff9a4174a12a7`.
- Examen de práctica: 200 ítems held-out, sha256 `d1af5c66764646f0b9f4959bd84f212909206c4b33c99d4a337e22b92120c253`.
- Scorer: sha256 `cf72d035a1be2088dbaaaeb93d2acb3a44f8985f8df3c34df73015cbe8534104`.
- Regla predefinida: práctica ≥ round 1 + 4 y congelado ≥ round 1, en la misma sesión. Práctica superada (+11), congelado no superado (−1). El autor indica que variaciones de ±2 son ruido en corridas a temperatura 0.
- Docente Qwen2.5-Coder-7B-Instruct (referencia): 110 en el congelado antes del ajuste, 109 después.

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: el base es de ~3 B. En fp16 ronda 6-7 GB de pesos más overhead; en cuantización de 8 bits ~3,5 GB; en 4 bits ~2 GB. Además hay que cargar el adaptador LoRA (~0,1 GB).
- GPU recomendadas: el propio autor entrenó en una NVIDIA L4 (24 GB), por lo que una L4, A10G, RTX 3090/4090 o A100 permiten carga e inferencia sin problemas.
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥ 6-8 GB si se usa fp16, y en GPUs de 4-6 GB si se cuantiza el base a 4 u 8 bits.
- Opciones de despliegue: carga directa con `peft` + `transformers` (ejemplo en la model card); no se documenta soporte específico con vLLM, llama.cpp, Ollama o TGI. Para llama.cpp habría que fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Aviso importante: el adaptador depende del base Qwen2.5-Coder-3B-Instruct y de una plantilla de prompt concreta; el rendimiento fuera de esa tarea no está garantizado.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Exam congelado (de 150) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ocean Blue Coder 3B round 5 (este) | ~3 B + LoRA | Adaptador sobre Qwen2.5-Coder-3B | no disponible | 90 | MIT adaptador; base Qwen Research License (no comercial) | HF: `cipherxsnier/ocean-blue-coder-3b-rft5` |
| Ocean Blue Coder 3B round 1 | ~3 B + LoRA | Adaptador sobre Qwen2.5-Coder-3B | no disponible | 91 | MIT adaptador; base no comercial | HF: `cipherxsnier/ocean-blue-coder-3b-rft` |
| Qwen2.5-Coder-3B-Instruct (base) | ~3 B | Modelo completo | no disponible | 86 | Qwen Research License (no comercial) | HF: `Qwen/Qwen2.5-Coder-3B-Instruct` |
| Qwen2.5-Coder-7B-Instruct (docente) | ~7 B | Modelo completo | no disponible | 110 (antes del ajuste) | Qwen License (verificar términos) | HF: `Qwen/Qwen2.5-Coder-7B-Instruct` |

Los tres modelos de la familia Ocean Blue comparten base y tarea. El round 5 es mejor en práctica pero ligeramente peor en congelado que el round 1. Frente al base, gana +4 en congelado y +20 en práctica. El docente de 7B supera al estudiante en el congelado (110 frente a 90), lo cual es coherente con su mayor tamaño; el valor del 3B está en el coste y despliegue, no en alcanzar al 7B.

## Limitaciones y advertencias

- Tarea única: predice qué devuelve una función Python. No es un asistente general y su uso fuera de ese dominio no está evaluado.
- Sesgos conocidos: no disponibles; no se documenta análisis de sesgo.
- Riesgo de alucinación: el modelo razona en texto libre antes de dar la respuesta, por lo que puede producir trazas plausibles pero incorrectas, especialmente en funciones con efectos laterales o entradas no deterministas.
- Restricción de licencia: aunque el adaptador es MIT, el modelo base lleva Qwen Research License (no comercial). Al usarlos juntos, aplicar la restricción no comercial del base.
- Evaluación no exenta de ruido: el propio autor señala ±2 ítems de variación a temperatura 0 entre sesiones; diferencias de 1 ítem no son concluyentes.
- Estado no oficial: la publicación está marcada como "alternate release" rechazada por su propia regla; el repo oficial es el round 1.
- Repositorio muy reciente (0 descargas, 0 likes) y generado el 29 de diciembre de 2026; la trazabilidad de terceros no está validada.
- Requiere prompt concreto para obtener el formato `ANSWER:`; fuera de ese formato la evaluación no es directamente comparable.
- No se documentan context length, cuantizaciones soportadas ni idiomas del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cipherxsnier/ocean-blue-coder-3b-rft5
- Repo oficial (round 1): https://huggingface.co/cipherxsnier/ocean-blue-coder-3b-rft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Verificación AgentProof: https://agentproofchain.com/verify-model/?repo=cipherxsnier/ocean-blue-coder-3b-rft5
- Página de evaluaciones AgentProof: https://agentproofchain.com/evals/
