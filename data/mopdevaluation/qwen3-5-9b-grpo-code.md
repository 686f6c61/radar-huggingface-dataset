# mopdEvaluation/Qwen3.5-9B-GRPO-code

## Resumen

`Qwen3.5-9B-GRPO-code` es un modelo de generacion de codigo especializado, obtenido mediante ajuste fino con Group Relative Policy Optimization (GRPO) sobre la base `Qwen/Qwen3.5-9B`. Lo publica la organizacion `mopdEvaluation` como artefacto oficial del proyecto MOPD-Bench (Benchmarking Multi-Teacher On-Policy Distillation for Practical Capability Consolidation), asociado al preprint arXiv:2612.36522.

Su funcion principal dentro de ese proyecto es actuar como "profesor" congelado (teacher) de generacion de codigo en razonamiento de un solo turno, que despues se destila junto a otros cinco profesores de dominio (matematicas, seguimiento de instrucciones, ALFWorld, WebShop y Search-QA) en un unico estudiante `Qwen3.5-9B`. El modelo tiene 9.653.104.368 parametros en pesos completos, un repositorio de 19,3 GB y se distribuye en formato Safetensors compatible con `transformers` y `vLLM`.

Es relevante ahora porque forma parte de una suite de 18 profesores GRPO (escalas 2B, 4B y 9B por seis dominios) que sirve de referencia reproducible para investigacion en destilacion on-policy multi-profesor, un area activa en la consolidacion de capacidades en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-9B); detalles de capas no disponibles |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en Safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato Hugging Face `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se ajusta con GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo que optimiza respuestas agrupadas mediante ventajas relativas dentro de un grupo, sin necesidad de un modelo critico separado. El entrenamiento se centra en generacion de codigo con razonamiento de un solo turno.

El dataset de entrenamiento declarado es "JustGRPO ACECode Hard", con 20.822 problemas. Los benchmarks en dominio reportados por el autor son HumanEval+, MBPP+, LiveCodeBench v5 y LiveCodeBench v6. La innovacion principal del artefacto no esta en la arquitectura sino en su papel metodologico: es uno de los seis profesores de dominio congelados que MOPD-Bench utiliza para consolidar capacidades en un estudiante unico mediante destilacion on-policy multi-profesor. No se detallan hiperparametros de GRPO, numero de tokens de entrenamiento ni composicion completa del dataset.

## Capacidades

- Generacion de codigo en un solo turno con razonamiento intermedio (categorias HumanEval+, MBPP+, LiveCodeBench v5 y v6).
- Razonamiento paso a paso orientado a problemas de programacion.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Capacidad multimodal declarada por el tag `image-text-to-text` (heredada del modelo base), aunque el entrenamiento especifico es de codigo.
- Compatible con endpoints (tag `endpoints_compatible`) y carga directa en `transformers` y `vLLM`.
- Soporte de tool calling, agentes multi-paso, modo thinking o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de destilacion multi-profesor: usar el modelo como profesor de codigo congelado en MOPD-Bench para generar trayectorias on-policy que alimenten el entrenamiento de un estudiante `Qwen3.5-9B` unico. Es su proposito declarado.
- Generacion de funciones y pruebas unitarias: el ajuste GRPO sobre 20.822 problemas de codigo lo hace adecuado como generador de soluciones en pipelines de evaluacion tipo HumanEval+/MBPP+.
- Benchmarking de codigo reproducible: ejecutar los scripts `eval_gpu.sh --teacher code --size 9b --benchmarks code` del repositorio para obtener lineas base de LiveCodeBench v5/v6.
- Asistente de programacion en IDE o CLI: integrado via `vLLM` o `transformers` para autocompletado y resolucion de problemas acotados de un solo turno.
- Generacion de datos sinteticos de codigo: producir soluciones y razonamientos para ampliar datasets de entrenamiento o destilacion.
- Comparativa de algoritmos de RL: servir como referencia GRPO frente a otros metodos de ajuste en estudios de ablacion sobre Qwen3.5-9B.
- Investigacion en consolidacion de capacidades: analizar como se comporta el profesor de codigo al destilarse junto a profesores de matematicas, instrucciones y agentes.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. El autor solo enumera los benchmarks en dominio utilizados (HumanEval+, MBPP+, LiveCodeBench v5 y LiveCodeBench v6) sin incluir puntuaciones.

## Requisitos de hardware

- VRAM estimada en BF16/FP16: aproximadamente 19,3 GB solo de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 24 GB para inferencia comoda.
- VRAM en cuantizacion de 8 bits: en torno a 10-11 GB de pesos; en 4 bits, en torno a 5-6 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o multiples RTX 4090 para BF16; una RTX 4090 (24 GB) es suficiente en BF16 con contexto moderado o en cuantizacion.
- Cabe en GPU de consumo (RTX 3090/4090) en cuantizacion 8 o 4 bits.
- Despliegue: `transformers` y `vLLM` soportados explicitamente; llama.cpp u Ollama no estan confirmados por el autor (no hay GGUF publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-code | 9,65B | no disponible | GRPO sobre codigo | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-GRPO-math | 9,65B (misma base) | no disponible | GRPO sobre matematicas | Apache 2.0 | Hugging Face |
| Qwen3.5-9B-GRPO-instruction_following | 9,65B (misma base) | no disponible | GRPO sobre instrucciones | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,65B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |

Los tres primeros son profesores de dominio de la misma suite MOPD-Bench y comparten base y escala; la diferencia esta en el dominio de ajuste. Frente al modelo base, este checkpoint sacrifica generalidad a cambio de especializacion en codigo de un solo turno.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado solo para generacion de codigo de un solo turno; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del modelo base.
- No es un modelo de proposito general: en MOPD-Bench su rol es ser profesor congelado, no asistente final.
- Riesgo de alucinacion en APIs, librerias y fragmentos de codigo no verificados; no hay datos de evaluacion fuera de los benchmarks de codigo.
- Idiomas soportados no documentados; el dataset de entrenamiento (ACECode) apunta a problemas predominantemente en ingles.
- Longitud de contexto no disponible; no se garantiza el comportamiento en contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-9B y conviene revisar las condiciones de la base.
- Sin cuantizaciones oficiales publicadas; el despliegue en hardware limitado requiere cuantizar por cuenta propia.
- Poca adopcion comunitaria (37 descargas, 0 likes) y metadatos incompletos (idiomas no disponibles).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper (arXiv): https://arxiv.org/abs/2612.36522
- Pagina del proyecto: https://aim-uofa.github.io/MOPD-Bench
- Repositorio GitHub: https://github.com/aim-uofa/MOPD-Bench
- Dataset y activos: https://huggingface.co/datasets/mopdEvaluation/mopd-data
- Organizacion en Hugging Face: https://huggingface.co/mopdEvaluation
