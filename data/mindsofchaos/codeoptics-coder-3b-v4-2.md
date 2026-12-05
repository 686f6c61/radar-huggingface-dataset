# mindsofchaos/codeoptics-coder-3b-v4-2

## Resumen

CodeOptics-Coder-3B-v4.2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct, desarrollado por el usuario mindsofchaos, orientado a la generación de código en Python con énfasis en síntesis de clases orientadas a objetos, concurrencia y resolución de especificaciones complejas. El modelo parte de una arquitectura transformer densa de 3.085.938.688 parámetros (aproximadamente 3B) y se distribuye bajo licencia Apache 2.0, tanto en formato safetensors como en GGUF cuantizado a 4 bits.

La propuesta diferencial del autor es un paradigma de entrenamiento denominado "Single-Stage Unified SFT", que evita el apilamiento de adaptadores LoRA en múltiples etapas para reducir la deriva (drift) en el seguimiento de estado en clases con múltiples métodos. Incorpora además un "Calibrated Auto-Router" que alterna entre una vía rápida para problemas algorítmicos puros y un modo deliberativo con scratchpad para contratos de especificación complejos.

El modelo es relevante por su relación tamaño/rendimiento: con solo 3B parámetros reporta resultados en ClassEval (26,67%) que el autor sitúa en el rango de modelos de 7B como CodeLlama-7B, y resuelve 5 de 5 desafíos de concurrencia en Pass@1. No obstante, el corpus de entrenamiento es muy reducido (391 ejemplos) y los benchmarks son internos, por lo que conviene tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-Coder-3B soporta 32.768 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); adapter en 16 bits (safetensors) |
| Idiomas soportados | Inglés (en) y Python (py) según la model card; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA 16 bits, 114,3 MB) y GGUF (Q4_K_M, 1,84 GB) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen2.5-Coder-3B-Instruct, un transformer denso con atención estándar. El ajuste se realiza mediante un único estadio de SFT (Single-Stage Unified SFT) directamente sobre el modelo base limpio, con un corpus armonizado de 391 ejemplos durante 3 épocas y una tasa de aprendizaje de 2e-4. El autor justifica este enfoque frente al encadenamiento de adaptadores LoRA, que según su model card degrada el seguimiento de estado en clases con múltiples métodos en modelos pequeños.

La innovación declarada es el "Calibrated Auto-Router", un mecanismo de enrutamiento de dos modos: una vía rápida (Fast-Path) para síntesis directa en problemas algorítmicos tipo HumanEval, y un modo deliberativo con scratchpad y refinamiento auto-curativo (self-healing) para especificaciones con contratos densos como CS50 o ClassEval. El GGUF Q4_K_M se publica con RoPE `freq_base = 1.000.000`. No se especifica el volumen total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de código en Python, con especial énfasis en síntesis de clases orientadas a objetos con múltiples métodos y grafos de estado internos.
- Resolución de problemas algorítmicos (HumanEval) mediante vía rápida.
- Razonamiento deliberativo con scratchpad para especificaciones y contratos complejos.
- Refinamiento auto-curativo (self-healing) del código generado.
- Programación concurrente y sistemas: rate limiters tipo token bucket, transferencias sin deadlock, secuencias monótonas, colas asíncronas con backpressure y almacenes KV con bloqueo lectura/escritura.
- Generación conversacional de texto (pipeline text-generation) con plantilla de chat Qwen2.5 parcheada.
- Soporte de tool calling / function calling: no disponible (no se menciona en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita.
- Capacidades multilingües: limitadas a inglés y Python según los tags; resto no disponible.
- Modo thinking: no se menciona; el autor habla de "deliberative scratchpad" sin detallar etiquetas think.

## Casos de uso

- Generación de clases Python con estado interno: el modelo está ajustado específicamente para sintetizar clases de 5 a 10 métodos con grafos de estado, lo que lo hace adecuado para scaffolding de módulos OOP en proyectos nuevos.
- Implementación de primitivas de concurrencia: dado su rendimiento reportado en CEB-15, puede emplearse para generar token buckets, colas con backpressure o almacenes KV con bloqueo RW como punto de partida revisable.
- Asistente de resolución de katas y ejercicios algorítmicos: la vía rápida permite respuestas directas en problemas tipo HumanEval con baja latencia gracias a su tamaño de 3B.
- Generación de tests y refinamiento iterativo: el modo self-healing puede usarse en bucles de test-driven development donde el modelo corrige su propia salida a partir de fallos de test.
- Prototipado rápido en entornos con recursos limitados: al caber en GPU de consumo y en formato GGUF Q4_K_M de 1,84 GB, sirve para experimentación local con Ollama.
- Educación y revisión de especificaciones: su entrenamiento en CS50 lo orienta a interpretar enunciados con reglas y restricciones y producir implementaciones que las respeten.
- Generación de código en pipelines de CI/CD: no recomendable como generador autónomo sin validación, pero sí como sugeridor en herramientas de revisión con tests automáticos.

## Benchmarks y rendimiento

Datos reportados por el autor en su model card (evaluación interna sobre Tesla T4, ejecución única):

| Benchmark | Foco | Base 3B | CodeLlama-7B | CodeOptics-3B-v4.2 | Delta |
|---|---|---|---|---|---|
| Harvard CS50-10 | Especificación y reglas | 50,0% | 60,0% | 80,0% (8/10) | +30,0% |
| CEB-15 Systems | Concurrencia y thread-safety | 66,7% | 66,7% | 80,0% (12/15) | +13,3% |
| HumanEval-164 | Python algorítmico | 78,66% | 68,30% | 77,44% (127/164) | -1,2% |
| ClassEval-30 | Clases OOP multi-método | 14,0% | 22,0%-26,0% | 26,67% (8/30) | +90,5% relativo |

Advertencia: estos resultados proceden exclusivamente de la model card del autor, con corpus de evaluación reducidos (10, 15, 30 y 164 problemas) y sin replicación independiente publicada.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica entre 7 y 9 GB.
- VRAM estimada en GGUF Q4_K_M: alrededor de 2,5-3,5 GB en total, incluyendo contexto.
- GPU recomendadas: Tesla T4 (usada por el autor para evaluar), RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más en FP16, y en GPUs de 4-6 GB usando la cuantización Q4_K_M.
- Opciones de despliegue: Ollama (con Modelfile proporcionado por el autor), llama.cpp para GGUF, transformers con safetensors, vLLM y TGI son compatibles con la arquitectura Qwen2.5, aunque no se documentan explícitamente en la model card.
- Latencia y throughput: no disponibles; el autor solo menciona "blazing-fast direct synthesis" sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | ClassEval | HumanEval | Disponibilidad |
|---|---|---|---|---|---|---|
| CodeOptics-Coder-3B-v4.2 | ~3B | No disponible | Apache 2.0 | 26,67% | 77,44% | HF (safetensors + GGUF) |
| Qwen2.5-Coder-3B-Instruct (base) | ~3B | 32.768 tokens | Apache 2.0 | 14,0% | 78,66% | HF |
| CodeLlama-7B | 7B | 16.384 tokens | Llama 2 custom | 22,0%-26,0% | 68,30% | HF, Meta |
| Qwen2.5-Coder-7B-Instruct | ~7B | 32.768 tokens | Apache 2.0 | No disponible | No disponible | HF |

La comparativa se limita a los datos que el autor incluye en su propia model card; no hay evaluaciones independientes que confirmen las cifras de CodeOptics frente a los modelos de referencia.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido (391 ejemplos), lo que aumenta el riesgo de sobreajuste a los benchmarks reportados y limita la generalización a dominios no cubiertos.
- Benchmarks internos y de pequeño tamaño (CS50-10, CEB-15, ClassEval-30): los porcentajes tienen alta varianza y no han sido replicados de forma independiente.
- Idiomas limitados a inglés y Python; no se garantiza un rendimiento correcto en castellano ni en otros lenguajes de programación.
- Riesgo de alucinación en APIs, librerías y firmas de funciones, especialmente fuera de Python y de los dominios de entrenamiento.
- El "Calibrated Auto-Router" y el modo self-healing no están documentados técnicamente; no se especifica cómo se activa ni su fiabilidad en producción.
- Longitud de contexto no confirmada en la model card; aunque el base soporta 32K, el ajuste podría degradar el uso de contextos largos.
- Sin datos sobre sesgos, filtrado de seguridad ni evaluación de toxicidad.
- Uso comercial permitido por la licencia Apache 2.0, pero sin garantías del autor; conviene validar con tests propios antes de desplegar.
- No se documenta soporte de tool calling ni de agentes multi-paso, por lo que no debe asumirse en integraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mindsofchaos/codeoptics-coder-3b-v4-2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- GGUF Q4_K_M: https://huggingface.co/mindsofchaos/codeoptics-coder-3b-v4-2/resolve/main/codeoptic-coder-v4.2-q4_k_m.gguf
- Suite de evaluación: codeoptics_benchmark_suite.tar.gz incluido en el repositorio del modelo
- Paper, blog o demo adicionales: no disponibles
