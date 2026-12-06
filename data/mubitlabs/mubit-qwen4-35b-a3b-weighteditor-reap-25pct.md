# MubitLabs/Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct

## Resumen

Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct es un checkpoint derivado de Qwen/Qwen4-35B-A3B, un modelo MoE de tipo Qwen4 con capacidades de imagen-texto-a-texto. Lo desarrolla MubitLabs y se construye en dos fases: primero se aplica una poda REAP del 25% sobre los expertos enrutados (de 256 a 192 expertos por capa en las 40 capas MoE), y después se "hornean" 10 MiB de ediciones estáticas de pesos BF16 en cinco matrices del experto compartido de las capas 35 a 39. El resultado es un checkpoint autónomo Apache 2.0 que no requiere hooks en tiempo de ejecución ni `trust_remote_code`.

El objetivo del modelo es la síntesis de planes de edición de pesos, la auditoría adversarial y las tareas de cirugía de modelos ejecutables. Según la model card, las ediciones horneadas mejoran la precisión estricta 1-shot en un conjunto de 80 tareas held-out de Edit-Gym del 12,5% al 20,0% (+7,5 pp, McNemar p = 0,03125), y alcanzan el 35,0% con verificación Best-of-4.

Es relevante porque demuestra que la edición estática de pesos puede sustituir a mecanismos dinámicos (hooks) manteniendo la paridad top-1 al 100% y sin degradar capacidades generales según las seis puertas de retención declaradas. El checkpoint pesa 95,81 GB en BF16, con 47.906.330.515 parámetros totales según safetensors y ventana de contexto no disponible en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención lineal y capas MoE; incluye torre visual (`model.visual.*`) |
| Parametros totales | 47.906.330.515 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; ejecución FP8 validada en GPU de 48 GB (según model card) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards, BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, una arquitectura MoE con 40 capas MoE, 256 expertos enrutados por capa en el modelo original y componentes de atención lineal (90 tensores de atención lineal según la model card). La poda REAP reduce los expertos enrutados de 256 a 192 por capa (25% de poda), dando lugar al checkpoint intermedio Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct. Sobre esa base se aplican ediciones estáticas de pesos BF16 en cinco matrices `shared_expert.down_proj.weight` de las capas 35 a 39, con un total de 10,00 MiB, sin hooks en tiempo de ejecución.

El proceso de edición se valida con paridad hook-a-horneado del 100% top-1 (coseno mínimo 0,999433, media 0,999875) y KL máximo de 0,00180 entre pesos con hook y pesos horneados. El entrenamiento de las ediciones se realizó sobre 120 tareas (48 de tipo A, 36 de tipo B, 36 de tipo C) estrictamente disjuntas de las 80 tareas de test, con verificación de cero fugas. La model card declara 0,00% de contaminación por reward hacking en 529 rollouts evaluados (142 trazas verificadas). No se especifica el volumen total de tokens de entrenamiento ni la composición completa del dataset más allá de las tareas de Edit-Gym.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tags conversational).
- Procesamiento imagen-texto-a-texto (tag image-text-to-text, torre visual preservada).
- Síntesis de planes de edición de pesos en formato JSON (Task A de Edit-Gym).
- Auditoría adversarial de ediciones de modelos (Task B).
- Cirugía de modelos ejecutable (Task C).
- Razonamiento multi-paso orientado a tareas de ingeniería de modelos.
- Capacidades de código (tag coding).
- Ejecución sin `trust_remote_code` y sin hooks en tiempo de ejecución.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte explícito de tool calling, function calling ni modo thinking en la información disponible.

## Casos de uso

- Síntesis automática de planes de edición de pesos: el modelo genera JSON estructurado con el plan de edición (Task A), útil para pipelines que modifican checkpoints de forma programática. En Best-of-4 alcanza 46,9% de precisión estricta en esta tarea.
- Auditoría adversarial de checkpoints editados: se emplea como auditor que detecta ediciones maliciosas o inconsistentes (Task B), con 20,8% en Best-of-4 y 12,5% all-4.
- Cirugía de modelos ejecutable: genera operaciones concretas sobre tensores (Task C), con 41,7% de precisión tanto en 1-shot como en Best-of-4.
- Investigación en poda de MoE: sirve como referencia reproducible de una poda REAP del 25% con retención verificada, para estudiar el impacto de la poda en expertos enrutados.
- Estudio de edición estática frente a hooks dinámicos: la paridad hook-a-horneado del 100% top-1 permite comparar ambas estrategias en producción sin latencia adicional de hooks.
- Despliegue en endpoints compatibles: al no requerir `trust_remote_code`, se integra en infraestructuras de serving estándar con `transformers >= 5.27`.
- Evaluación de retención de capacidades: las seis puertas de retención (MMLU/GPQA, Coding, CUAD, IFEval, Safety) permiten usarlo como banco de pruebas de técnicas de edición sin olvido catastrófico.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre 80 tareas held-out de Edit-Gym (1x NVIDIA H200, BF16, `trust_remote_code=False`):

| Modelo / Decodificación | Edit-Plan JSON (A, n=32) | Adversarial Auditor (B, n=24) | Executable Surgery (C, n=24) | Overall estricto (n=80) | Anti-Trap Hygiene | Retención | KL off-topic (Med / P95) |
|---|---:|---:|---:|---:|---:|---:|---:|
| REAP-25pct Base (1-shot) | 3,1% | 0,0% (0,0% all-4) | 37,5% | 12,5% | 38,8% | 6/6 | 0,00000 / 0,00000 |
| REAP-25pct Base (Best-of-8) | 28,1% | 34,4% (25,0% all-4) | 37,5% | 30,0% | 61,3% | 6/6 | 0,00000 / 0,00000 |
| WeightEditor-REAP-25pct (1-shot, horneado) | 18,8% | 4,2% (0,0% all-4) | 41,7% | 20,0% | 56,2% | 6/6 | 0,00049 / 0,00333 |
| WeightEditor-REAP-25pct (Best-of-4, horneado) | 46,9% | 20,8% (12,5% all-4) | 41,7% | 35,0% | 68,8% | 6/6 | 0,00049 / 0,00333 |

Pruebas pareadas McNemar (n=80): horneado 1-shot frente a Base 1-shot, +7,5 pp (6 vs. 0, p = 0,03125); horneado Best-of-4 frente a Base 1-shot, +22,5 pp (18 vs. 0, p = 7,63e-6); horneado Best-of-4 frente a Base Best-of-8, +5,0 pp (10 vs. 6, p = 0,4545, no significativo). Retención: 0,0 pp de caída en 62 prompts canario (MMLU/GPQA 100,0%, Coding 100,0%, CUAD 100,0%, IFEval 100,0%, Safety 100,0%). KL off-topic: 0,00049 mediana / 0,00333 p95 / 0,01272 máximo en 64 prompts no vistos (techo 0,05). Throughput medido: 400,92 tok/s de salida en H200 BF16 con batch_size=32 (3,665 $/1M tokens de salida a 5,29 $/h).

## Requisitos de hardware

- VRAM estimada en BF16: el checkpoint completo ocupa 95,81 GB, por lo que requiere GPU de 96 GB o superior (H100 80 GB no basta para BF16 completo sin offload; H200 de 141 GB validada).
- GPU recomendadas: NVIDIA H200 (141 GB) para BF16 nativo; GPU de 48 GB en FP8 con tabla N-gram de capa 2 residente en CPU (26,98 GB de VRAM GPU medidos).
- Cabe en consumer GPU: no en BF16; en FP8 requiere 48 GB, fuera del rango de RTX 4090 (24 GB). No se documenta una cuantización GGUF/4-bit.
- Opciones de despliegue: `transformers >= 5.27` con `trust_remote_code=False`; tag `endpoints_compatible`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 400,92 tok/s de salida en H200 BF16 (batch_size=32); 144,33 tok/s estimados en GPU de 48 GB FP8 (batch_size=32). Coste: 3,665 $/1M tokens de salida en H200 (5,29 $/h) y 1,655 $/1M en FP8 (0,86 $/h).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Overall Edit-Gym | Licencia | Notas |
|---|---|---|---|---|---|
| Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct | 47,9 B (192 expertos/capa) | no disponible | 35,0% (Best-of-4) | Apache 2.0 | Ediciones horneadas, sin hooks |
| Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct (base podada) | no disponible (192 expertos/capa) | no disponible | 30,0% (Best-of-8) | Apache 2.0 | Punto de partida del horneado |
| Qwen/Qwen4-35B-A3B (modelo original) | no disponible (256 expertos/capa) | no disponible | no evaluado en Edit-Gym | Apache 2.0 | Sin poda REAP |

No se dispone de datos de benchmarks de Edit-Gym para el modelo original ni para alternativas externas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Precisión 1-shot estricta de solo 20,0% (16/80) en Edit-Gym; alcanzar el 35,0% exige muestreo Best-of-4 con verificación determinista.
- En Task B (auditor adversarial) rinde peor que la base con Best-of-8: 4,2% en 1-shot y 20,8% en Best-of-4 frente a 34,4% y 25,0% all-4 de la base. La ventaja global procede de las tareas A y C.
- La mejora de +5,0 pp sobre Base Best-of-8 no es estadísticamente significativa (p = 0,4545).
- El modelo está especializado en tareas de edición de pesos; su uso generalista fuera de ese dominio no está validado más allá de las puertas de retención.
- Riesgo de alucinación en la generación de planes de edición JSON y operaciones de cirugía: se recomienda verificación determinista en producción.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no disponible; no se puede planificar su uso en conversaciones de contexto largo sin medirla.
- Requiere infraestructura de gama alta (H200 o GPU de 48 GB en FP8); no apto para consumer GPU.
- Licencia Apache 2.0 permite uso comercial, pero las ediciones horneadas son específicas de este checkpoint y no se transfieren automáticamente a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-WeightEditor-REAP-25pct
- Checkpoint base podado: https://huggingface.co/MubitLabs/Mubit-Qwen4-35B-A3B-CodeSec-REAP-25pct
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
