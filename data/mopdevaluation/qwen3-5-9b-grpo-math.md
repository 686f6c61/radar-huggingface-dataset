# mopdEvaluation/Qwen3.5-9B-GRPO-math

## Resumen

Qwen3.5-9B-GRPO-math es un ajuste fino del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario mopdEvaluation. El sufijo "GRPO-math" indica que se ha aplicado un entrenamiento con Group Relative Policy Optimization (GRPO) orientado a tareas matematicas sobre el checkpoint base. El modelo conserva la arquitectura multimodal del Qwen3.5-9B original y la licencia Apache 2.0.

El modelo base Qwen3.5-9B es un modelo de lenguaje causal con codificador de vision, desarrollado por el equipo Qwen (Alibaba). Combina una arquitectura hibrida de Gated DeltaNet (atencion lineal) y Gated Attention con una red feed-forward, e incorpora un entrenamiento multimodal de fusion temprana. Cuenta con 9.653.104.368 parametros reales segun los pesos en safetensors, 32 capas y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000.

La relevancia de este checkpoint concreto reside en su especializacion en razonamiento matematico mediante RL, manteniendo las capacidades multimodales y de contexto largo del modelo original. Al estar publicado bajo Apache 2.0, es apto para uso comercial e investigacion, aunque el autor del ajuste no documenta detalles del proceso de entrenamiento ni resultados de evaluacion propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet (atencion lineal) + Gated Attention, con FFN |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantizacion via vLLM, SGLang, KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension oculta | 4096 |
| Capas | 32 |
| Layout | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Cabezas Gated DeltaNet | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas Gated Attention | 16 para Q, 4 para KV; dimension de cabeza 256; RoPE dim 64 |
| FFN intermedio | 12288 |
| Embedding / salida | 248.320 (padded) |
| MTP | entrenado con multi-steps |
| Tamano del repo | 19,3 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura hibrida que intercala bloques de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y bloques de Gated Attention clasica con RoPE. El layout repite ocho veces el patron de tres capas Gated DeltaNet seguidas de una capa Gated Attention, todas con su correspondiente FFN de dimension intermedia 12288. Esta combinacion busca alto throughput y baja latencia en inferencia manteniendo capacidad de modelado. El modelo incluye un modulo MTP (multi-token prediction) entrenado con multiples pasos, util para decodificacion especulativa.

El entrenamiento del base consta de pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales (vision y texto) y cobertura de 201 idiomas. La model card del base menciona escalado de RL en entornos multiagente y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100% respecto al entrenamiento solo de texto. Sobre este checkpoint, el autor mopdEvaluation aplica un ajuste con GRPO orientado a matematicas; no se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de RL ni los hiperparametros utilizados.

## Capacidades

- Generacion de texto y razonamiento general, con especializacion declarada en matematicas por el ajuste GRPO.
- Comprension de imagenes y texto (pipeline image-text-to-text), gracias al codificador de vision del base.
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y razonamiento sobre codigo, heredado del base.
- Capacidades de agente y razonamiento multi-paso (el base fue entrenado con RL en entornos multiagente).
- Soporte multilingue amplio: 201 idiomas y dialectos segun el base.
- Manejo de contexto largo: hasta 262.144 tokens nativos, extensible a 1.010.000.
- Soporte de tool calling / function calling: no confirmado explicitamente para este checkpoint en la informacion disponible.
- Modo thinking: no confirmado para este ajuste concreto en la informacion disponible.

## Casos de uso

- Tutoria y resolucion de problemas matematicos: el ajuste GRPO sobre matematicas permite generar cadenas de razonamiento paso a paso para problemas de algebra, calculo o estadistica, aprovechando el entrenamiento con refuerzo para mejorar la consistencia de la solucion final.
- Verificacion de soluciones matematicas en pipelines educativos: el modelo puede recibir un enunciado y una solucion propuesta y razonar sobre su correccion, integrandose en plataformas de evaluacion automatica.
- Analisis de documentos cientificos con figuras: al ser multimodal, puede procesar articulos con graficos y tablas junto al texto, extrayendo y razonando sobre datos numericos.
- Asistencia a investigacion con contexto largo: sus 262.144 tokens nativos permiten cargar articulos completos, libros tecnicos o repositorios de codigo extensos en una sola ventana para resumen y preguntas.
- Generacion de codigo con componente matematico: util en cuadernos de analisis de datos, simulaciones numericas o implementacion de algoritmos donde se combinan codigo y derivaciones matematicas.
- Despliegue multilingue en atencion tecnica: la cobertura de 201 idiomas del base permite atender consultas tecnicas en distintos idiomas manteniendo el razonamiento cuantitativo.
- Prototipado de agentes que resuelven tareas cuantitativas: el modelo puede encadenar pasos de calculo y consulta de herramientas en flujos multi-paso, aunque el soporte de tool calling debe validarse empiricamente.

## Benchmarks y rendimiento

Los datos de benchmark disponibles corresponden al modelo base Qwen3.5-9B, no al ajuste GRPO-math. Se presentan a continuacion los valores publicados en la model card del base para comparacion.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados de benchmarks especificos del checkpoint Qwen3.5-9B-GRPO-math en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: en torno a 10 GB de pesos; a 4 bits: en torno a 5-6 GB, permitiendo despliegue en GPUs de consumo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion con contexto largo; RTX 4090 (24 GB) viable en BF16 con contexto limitado o en cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizacion, y en GPUs de 16 GB con cuantizacion agresiva a 4 bits y contexto reducido.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (segun la model card del base). Compatibilidad con llama.cpp/Ollama no confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. La arquitectura hibrida con Gated DeltaNet esta disenada para alto throughput y baja latencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-GRPO-math (este) | 9,65 B | 262.144 (ext. 1,01 M) | no disponible (base: 82,5) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9 B | 262.144 (ext. 1,01 M) | 82,5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4 B (aprox.) | no disponible | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30 B (MoE) | no disponible | 80,9 | Apache 2.0 | Hugging Face |

El ajuste GRPO-math comparte arquitectura, contexto y licencia con el base Qwen3.5-9B; la diferencia principal es el entrenamiento con refuerzo en matematicas, cuyos efectos cuantitativos no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- No se documentan resultados de evaluacion propios del ajuste GRPO-math; el rendimiento en matematicas no esta verificado con benchmarks publicados por el autor.
- El proceso de entrenamiento GRPO (datos, hiperparametros, numero de pasos) no esta descrito en la informacion disponible, lo que dificulta reproducir o auditar el ajuste.
- El ajuste especializado en matematicas puede degradar capacidades generales o multimodales respecto al base; requiere validacion empirica.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en derivaciones matematicas largas y contextos de baja calidad.
- Sesgos conocidos del modelo base no documentados en la informacion disponible; la cobertura de 201 idiomas no garantiza calidad uniforme en todos ellos.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del base (Apache 2.0 segun la model card) y las condiciones de los datos de RL empleados en el ajuste.
- El soporte de tool calling y el modo thinking no estan confirmados para este checkpoint concreto; deben probarse antes de usarlos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mopdEvaluation/Qwen3.5-9B-GRPO-math
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
