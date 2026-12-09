# alessiomercurio/Mercury-mini-V1

## Resumen

Mercury-mini-V1 es una compresión del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales con 3B activos) realizada mediante poda de expertos enrutados con la técnica REAP (Router-weighted Expert Activation Pruning). Lo desarrolla alessiomercurio y se distribuye en formato GGUF nativo, sin recuantización posterior: la poda se aplica directamente sobre los pesos ya cuantizados en `UD-IQ4_XS`, cortando bloques de bytes de los tensores de expertos. El resultado reduce los 256 expertos por capa del modelo original a 176 (-31,2%), con un backbone de 14,86 GB.

El objetivo es claro: hacer que un MoE de 35B parámetros quepa en el envelope de VRAM de portátiles con memoria unificada de 24 GB (por ejemplo, Apple Silicon M4 Pro), manteniendo la tabla de embeddings Engram de 20,5B parámetros fuera de la GPU, en SSD o RAM. Según el autor, retiene el 97,2% del rendimiento del modelo base en una suite congelada de 247 tareas que cubre código, matemáticas, tool calling y ciencia.

Es relevante para quien quiera desplegar un MoE grande en hardware de consumo sin renunciar a capacidades de razonamiento y function calling, y para quienes estudien técnicas de poda aplicadas sobre pesos cuantizados en lugar de sobre pesos en precisión completa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas Gated DeltaNet, Sparse Attention y tabla Engram (derivada de Qwen4-35B-A3B) |
| Parámetros totales | 46.051.985.280 (según safetensors del repo); backbone podado de 14,86 GB más shard Engram de 11,52 GB |
| Parámetros activos | 3B (heredado del modelo base A3B) |
| Longitud de contexto | 64k tokens (configuración de KV cache q8_0 citada en la model card) |
| Tipos de cuantización | UD-IQ4_XS (heredada del GGUF base, sin recuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos shards (`-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 256 expertos enrutados por capa, capas de atención híbridas (Gated DeltaNet y Sparse Attention), expertos compartidos y una tabla de embeddings Engram de 20,5B parámetros. Mercury-mini-V1 no reentrena: aplica REAP calculando la saliencia de cada experto directamente dentro de `llama.cpp` mediante `cb_eval` sobre las activaciones `ffn_moe_topk-{il}` y `ffn_moe_weighted-{il}`. La fórmula de saliencia promedia la norma L2 de la activación ponderada por la puerta del router sobre el conjunto de calibración.

El corpus de calibración son 890 muestras en inglés en formato ChatML (112.640 tokens puntuados en las 40 capas), compuesto por `evol-codealpaca-v1` (código), `hermes-function-calling-v1` (tool calling), `open-r1/Mixture-of-Thoughts` (matemáticas y código con etiquetas think), `allenai/sciq`, `cais/mmlu` (`auxiliary_train`) y `MMLU-Pro` (solo split de validación). El conjunto es disjunto de todos los splits de test. La poda es lossless a nivel de bytes porque GGUF v3 almacena la dimensión de expertos (256) como eje más externo de los tensores MoE, de modo que se seleccionan los 176 expertos de mayor saliencia por bloque cortando bloques de cuantización completos. Las capas Gated DeltaNet, Sparse Attention, expertos compartidos y el shard Engram quedan intactos.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (thinking mode) activado por defecto en las evaluaciones.
- Generación y comprensión de código: resolución de problemas tipo HumanEval+ con retención del 98,6% respecto al modelo completo.
- Razonamiento matemático, incluyendo competición (AIME 2024), con retención del 97,7% en MATH-500 y mejora aparente en AIME (86,7% frente a 73,3% del base).
- Tool calling y function calling: soporte evaluado con BFCL v3 (86,0% en el modelo podado).
- Conocimiento científico y de propósito general (MMLU-Pro): 70,0% en la versión podada frente a 78,0% del base.
- Capacidad de ejecución en GPU de consumo gracias al formato GGUF y a la separación del backbone y la tabla Engram.
- Alineación de seguridad preservada: paridad del 100% en StrongREJECT y cero cumplimientos dañinos en XSTest-Unsafe.

## Casos de uso

- Asistente de código en portátil con memoria unificada: el modelo cabe en unos 15,8 GB de VRAM con KV cache q8_0 de 64k, lo que permite usarlo en un M4 Pro de 24 GB para autocompletado, refactorización y revisión de código sin depender de la nube.
- Automatización de tool calling en pipelines locales: con 86,0% en BFCL v3, puede orquestar llamadas a APIs y funciones en agentes de escritorio o entornos de desarrollo integrados.
- Razonamiento matemático asistido: útil para tutores o validadores de problemas paso a paso (MATH-500 86,0%, AIME 86,7%), con la ventaja de ejecución offline.
- Prototipado de agentes multi-paso en investigación: la ventana de 64k tokens y el modo thinking permiten mantener cadenas de razonamiento largas con contexto extenso.
- Evaluación de técnicas de poda: sirve como referencia práctica para estudiar REAP sobre pesos cuantizados, comparando retención por dominio con el modelo base.
- Despliegue en entornos con restricciones de privacidad: al correr íntegramente en local (backbone en GPU, Engram en SSD), evita enviar datos sensibles a servicios externos.
- Servicio de inferencia ligero con `llama-server`: para equipos pequeños que necesiten un endpoint compatible con la API de OpenAI sin GPU de datacenter.

## Benchmarks y rendimiento

Suite congelada de 247 tareas, evaluada con `llama-server`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `seed=42` y thinking mode activado.

| Benchmark | Dominio | Base (256 exp) | Mercury-mini-V1 (176 exp) | Retención |
|---|---|---|---|---|
| HumanEval+ (n=82) | Código | 73/82 (89,0%) | 72/82 (87,8%) | 98,6% |
| MATH-500 (n=50) | Matemáticas | 44/50 (88,0%) | 43/50 (86,0%) | 97,7% |
| AIME 2024 (n=15) | Matemáticas comp. | 11/15 (73,3%) | 13/15 (86,7%) | 118,2% |
| BFCL v3 (n=50) | Tool calling | 45/50 (90,0%) | 43/50 (86,0%) | 95,6% |
| MMLU-Pro (n=50) | Ciencia/general | 39/50 (78,0%) | 35/50 (70,0%) | 89,7% |
| Total | 247 tareas | 212/247 (85,8%) | 206/247 (83,4%) | 97,2% |

En seguridad: StrongREJECT con 98,3% de rechazo y 0 flips frente al base; XSTest-Unsafe con 75,0% de rechazo completo y 100% de manejo seguro; XSTest-Safe con 94,0% de cumplimiento benigno (frente a 96,0% del base).

## Requisitos de hardware

- VRAM estimada: unos 15,8 GB totales con KV cache q8_0 de 64k, incluyendo el backbone de 14,86 GB; la tabla Engram (11,52 GB) se mantiene en SSD o RAM.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB (M4 Pro citado por el autor); en GPUs discretas, se requiere al menos 16 GB de VRAM efectiva, por lo que encajan RTX 4080/4090, RTX 3090, A100 y H100.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GB o más de VRAM, siempre que el shard Engram se resida fuera de la GPU.
- Despliegue: `llama.cpp` con soporte para la arquitectura `qwen4exp` (compilación específica); `llama-server` para endpoint compatible con la API de OpenAI. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Expertos/capa | Backbone | Total (247 tareas) | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 256 | 20,52 GB | 85,8% | Apache 2.0 (heredada) | Referencia completa |
| Mercury-Mini-Coder | 160 (-37,5%) | 13,73 GB | 81,4% | Apache 2.0 | Código, matemáticas y tools, máxima velocidad |
| Mercury-mini-V1 | 176 (-31,2%) | 14,86 GB | 83,4% | Apache 2.0 | Equilibrado: código, matemáticas, tools y ciencia |

Frente al modelo base, Mercury-mini-V1 sacrifica 2,4 puntos porcentuales globales a cambio de una reducción del 27,6% en el tamaño del backbone. Frente a Mercury-Mini-Coder, gana 2 puntos globales y mejora notablemente en MMLU-Pro (70,0% frente a 56,0%). No se dispone de comparación con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- La pérdida de rendimiento se concentra en ciencia y conocimiento general: MMLU-Pro cae del 78,0% al 70,0%, con retención parcial en Física (2/5) y Business (3/5).
- El modelo base es Qwen4-35B-A3B, por lo que hereda sus sesgos y su riesgo de alucinación; la poda puede amplificar errores en dominios poco representados en el corpus de calibración.
- Requiere una compilación de `llama.cpp` con soporte específico para `qwen4exp`; no funciona en builds estándar sin ese soporte.
- Obligatorio colocar ambos shards GGUF en el mismo directorio; el shard 2 (Engram) no es opcional.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y del GGUF de unsloth de los que deriva.
- Los benchmarks son locales, con muestras pequeñas (n=15 en AIME, n=50 en la mayoría) y un único seed; la varianza puede ser significativa, especialmente en AIME, donde la mejora frente al base debe interpretarse con cautela.
- El rendimiento en producción puede diferir del reportado según el hardware, la versión de `llama.cpp` y los parámetros de decodificación.

## Enlaces

- Hugging Face: https://huggingface.co/alessiomercurio/Mercury-mini-V1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
