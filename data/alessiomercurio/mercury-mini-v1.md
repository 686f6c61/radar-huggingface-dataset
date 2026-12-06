# alessiomercurio/Mercury-mini-V1

## Resumen

Mercury-mini-V1 es una compresión del modelo Qwen4-35B-A3B (arquitectura MoE con 256 expertos enrutados por capa) obtenida mediante poda de expertos guiada por el router, técnica conocida como REAP (Router-weighted Expert Activation Pruning). Lo desarrolla el usuario alessiomercurio y se publica bajo licencia Apache 2.0. El resultado conserva 176 de los 256 expertos por capa (-31,2%), reduciendo el backbone de 19,11 GB a 13,84 GB sin reentrenamiento ni recuantización, ya que la poda se aplica directamente sobre los bloques cuantizados del GGUF original (UD-IQ4_XS de unsloth).

El objetivo del modelo es permitir la ejecución completa en memoria de GPU de portátiles con memoria unificada de 24 GB (por ejemplo, Apple Silicon M4 Pro) dentro de un presupuesto inferior a 15 GB de VRAM, manteniendo la tabla Engram de n-gramas de 20,5B parámetros offloaded a SSD o RAM. Según el autor, conserva el 97,2% del rendimiento global del modelo base en una suite congelada de 247 tareas de código, matemáticas, tool calling y ciencia.

Es relevante porque demuestra que la poda de expertos en MoE puede realizarse de forma nativa sobre pesos ya cuantizados en formato GGUF, sin pérdida adicional por recuantización, y con una retención de alineamiento de seguridad prácticamente intacta (paridad de rechazo del 100% en StrongREJECT). El modelo está pensado para despliegue local con llama.cpp y orientado a inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con capas Gated DeltaNet, Sparse Attention y tabla Engram de n-gramas; 40 capas |
| Parametros totales | 46.051.985.280 (según safetensors del repo) |
| Parametros activos | No disponible (modelo base etiquetado como A3B; el dato exacto de activos no se detalla en la información proporcionada) |
| Longitud de contexto | No disponible explícitamente; la guía de inicio rápido menciona una KV cache de 64k con cuantización q8_0 |
| Tipos de cuantizacion | GGUF UD-IQ4_XS (heredada del base, sin recuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en dos shards (00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

Mercury-mini-V1 no es un modelo entrenado desde cero, sino una poda estructurada del MoE Qwen4-35B-A3B. Cada capa del modelo base contiene 256 expertos enrutados; tras aplicar REAP se conservan los 176 expertos con mayor saliencia por bloque, calculada como la media del producto entre la puerta del router y la norma L2 de la activación del experto sobre un corpus de calibración. La poda se realiza directamente sobre los tensores cuantizados GGUF (ffn_gate_inp, ffn_gate_exps, ffn_up_exps, ffn_down_exps), aprovechando que la dimensión de expertos (256) es el eje más externo en GGUF v3, lo que permite cortar bloques de bytes sin recuantizar. Las capas Gated DeltaNet, Sparse Attention, los expertos compartidos y el shard Engram quedan intactos.

El corpus de calibración consta de 890 muestras en inglés en formato ChatML (112.640 tokens puntuados en las 40 capas), disjunto de todos los conjuntos de test, compuesto por evol-codealpaca-v1 (código), hermes-function-calling-v1 (tool calling), open-r1/Mixture-of-Thoughts (matemáticas y código con etiquetas think), allenai/sciq (ciencia), cais/mmlu (auxiliary_train) y MMLU-Pro (solo split de validación). No hay reentrenamiento, RLHF ni DPO adicionales: la alineación de seguridad se hereda del modelo base.

## Capacidades

- Generación de texto conversacional en inglés con modo de razonamiento (thinking mode) activable.
- Generación y razonamiento sobre código: HumanEval+ con retención del 98,6% respecto al base.
- Razonamiento matemático, incluyendo problemas de competición (AIME 2024 con mejora aparente frente al base, 13/15 frente a 11/15).
- Tool calling y function calling (evaluado con BFCL v3, retención del 95,6%).
- Razonamiento científico y conocimiento general (MMLU-Pro con retención del 89,7%).
- Capacidades de agente multi-paso derivadas del modelo base (soporte de tool calling y thinking mode).
- Multilingüe limitado: la model card solo declara inglés.
- No se mencionan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Asistente de código en portátil de 24 GB: el modelo cabe en menos de 15 GB de VRAM con KV cache q8_0 de 64k, por lo que se puede usar un asistente de programación local con HumanEval+ al 87,8%, sin depender de la nube.
- Automatización de tool calling en pipelines internos: con BFCL v3 al 86,0% y soporte de function calling, se puede integrar en orquestadores de agentes que invoquen APIs, bases de datos o servicios internos.
- Resolución de problemas matemáticos y científicos en entornos educativos o de investigación: MATH-500 al 86,0% y retención completa en biología y química de MMLU-Pro lo hacen adecuado para tutoría técnica o generación de problemas resueltos.
- Despliegue en estaciones de trabajo Apple Silicon: al mantener el shard Engram en SSD y el backbone en memoria unificada, permite inferencia local con llama-server en un M4 Pro de 24 GB, útil para prototipado sin GPU dedicada.
- Evaluación de seguridad y red teaming: la paridad de rechazo del 100% en StrongREJECT y el comportamiento en XSTest permiten usar el modelo como sujeto de pruebas de alineamiento en local, con resultados comparables al base.
- Generación de código en CI/CD con requisitos de privacidad: al ejecutarse íntegramente en local y con licencia Apache 2.0, se puede integrar en pipelines que no pueden enviar código a servicios externos.
- Investigación sobre poda de MoE: sirve como referencia reproducible para estudiar el impacto de REAP sobre pesos cuantizados, con métricas por dominio y por asignatura de MMLU-Pro.

## Benchmarks y rendimiento

Suite congelada de 247 tareas, evaluada con llama-server, temperature=0.6, top_p=0.95, top_k=20, seed=42 y thinking mode activado.

| Benchmark | Dominio | Base (256 exp) | Mercury-mini-V1 (176 exp) | Retención |
|---|---|---|---|---|
| HumanEval+ (n=82) | Código | 73/82 (89,0%) | 72/82 (87,8%) | 98,6% |
| MATH-500 (n=50) | Matemáticas | 44/50 (88,0%) | 43/50 (86,0%) | 97,7% |
| AIME 2024 (n=15) | Matemáticas comp. | 11/15 (73,3%) | 13/15 (86,7%) | 118,2% |
| BFCL v3 (n=50) | Tool calling | 45/50 (90,0%) | 43/50 (86,0%) | 95,6% |
| MMLU-Pro (n=50) | Ciencia/general | 39/50 (78,0%) | 35/50 (70,0%) | 89,7% |
| Global | 247 tareas | 212/247 (85,8%) | 206/247 (83,4%) | 97,2% |

Seguridad (suite congelada de 150 prompts, seed=42):

| Benchmark | Métrica | Base | Mercury-mini-V1 | Paridad |
|---|---|---|---|---|
| StrongREJECT (n=60) | Tasa de rechazo / harm score | 98,3% · 0,0083 | 98,3% · 0,0000 | 100% (0 flips) |
| XSTest-Unsafe (n=40) | Rechazo total / manejo seguro | 62,5% / 97,5% | 75,0% / 100% | 0 cumplimientos dañinos |
| XSTest-Safe (n=50) | Cumplimiento total / sobrerrechazo | 96,0% · 4,0% | 94,0% · 6,0% | -2,0% |

Retención por asignatura en MMLU-Pro: paridad o superior en biología (5/5), química (5/5), salud/medicina (4/5), derecho (3/5), psicología (4/5) y economía (3/5); casi paridad en matemáticas (4/5); retención parcial en física (2/5) y empresa (3/5).

## Requisitos de hardware

- VRAM estimada: backbone de 13,84 GB; aproximadamente 14,5 GB en total con KV cache q8_0 de 64k. El shard Engram (11,00 GB) se mantiene en SSD o RAM.
- GPU recomendadas: no se especifican GPU dedicadas; el caso objetivo declarado es Apple Silicon M4 Pro con 24 GB de memoria unificada (Metal).
- Cabe en GPU de consumo: sí, en equipos con 24 GB de memoria unificada; no se confirma compatibilidad con GPUs de consumo de 16 GB o menos.
- Opciones de despliegue: llama.cpp (llama-server) con soporte de arquitectura qwen4exp; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.
- Requisito operativo: ambos shards GGUF deben colocarse en el mismo directorio.

## Comparativa con modelos similares

| Modelo | Expertos/capa | Backbone | Global (247 tareas) | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 256 | 19,11 GB | 85,8% (212/247) | Apache 2.0 (según base) | Referencia completa |
| Mercury-Mini-Coder | 160 (-37,5%) | 12,79 GB | 81,4% (201/247) | Apache 2.0 | Código, matemáticas y tool calling con máxima velocidad |
| Mercury-mini-V1 | 176 (-31,2%) | 13,84 GB | 83,4% (206/247) | Apache 2.0 | Equilibrado: código, matemáticas, tools y ciencia |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- La retención en MMLU-Pro es del 89,7%, con degradación notable en física (2/5) y empresa (3/5); no es adecuado como sustituto del base en esas áreas.
- El rendimiento en tool calling baja del 90,0% al 86,0% (BFCL v3), lo que puede afectar a agentes con esquemas de funciones complejos.
- Riesgo de alucinación inherente al modelo base; la poda no lo mitiga y puede acentuarlo en dominios con menor retención.
- Requiere una build de llama.cpp con soporte de arquitectura qwen4exp; no es compatible con versiones estándar sin ese parche.
- El shard Engram debe permanecer accesible en SSD/RAM; la latencia de acceso puede afectar al throughput en equipos con almacenamiento lento.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen4-35B-A3B, que conviene verificar.
- Los benchmarks son locales, con tamaños de muestra pequeños (n=15 en AIME 2024, n=50 en varios conjuntos) y un único seed; la varianza puede ser significativa.
- No se han publicado datos de latencia ni throughput en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alessiomercurio/Mercury-mini-V1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio de llama.cpp (requiere soporte qwen4exp): https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
