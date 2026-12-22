# Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE

## Resumen

AitherZeal-35B-v2.1-PTQ1_0-MoTE es un checkpoint de investigación de 35B parámetros (arquitectura Mixture-of-Ternary-Experts, MoTE) publicado por Aitherium y construido a partir de Qwen/Qwen4-35B-A3B. El modelo aplica una cuantización ternaria PTQ1_0 (tipo 143, 1,75 bits por peso) con Hadamard-512 y KL-QAT, seguida de 11 pasos de destilación on-policy GKD con reverse-KL sobre rollouts del propio estudiante.

La relevancia del checkpoint reside en su enfoque: es una build "clean-base" sin LoRA de SFT en la etapa 1B, pensada para que LoRAs modulares se apilen sin interferencias y para servir como base de investigación con la puntuación más alta de la familia en el benchmark interno AitherBench de 65 ítems (0,8894 con k=16 y la fórmula Eq. 4 del router). No es la build recomendada para producción: el propio autor redirige a AitherZeal-35B-Orchestrator-v2 para tool calling, visión y contexto de 1M.

El modelo se distribuye en formato GGUF, requiere el runtime awzeal-core (no es compatible con llama.cpp estándar ni con Ollama) y está orientado a ejecución local en GPU de consumo, con 128,53 tok/s a batch=1 en una RTX 5090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Ternary-Experts (MoTE), transformer disperso derivado de Qwen/Qwen4-35B-A3B |
| Parametros totales | 55.518.065.792 (metadatos del Hub); nomenclatura comercial "35B" |
| Parametros activos | 3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada (la build Orchestrator de la misma familia declara 1M) |
| Tipos de cuantizacion | PTQ1_0 ternario (tipo 143 GGUF, 1,75 bpw), con Hadamard-512 y KL-QAT; imatrix |
| Idiomas soportados | Inglés (en) |
| Licencia | orrl-1.0 (licencia propia de Aitherium, categoría "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (licencia Apache-2.0) y lo convierte en un Mixture-of-Ternary-Experts: los pesos se cuantizan a valores ternarios mediante PTQ1_0 con transformada de Hadamard de tamaño 512 y secuencia de 2048, aplicando KL-QAT para minimizar la divergencia respecto al modelo original. El autor reporta una reducción de la KL forward de validación de 1,4627 a 0,5816 (factor 2,51×). Sobre esa base cuantizada se ejecutan 11 pasos de destilación GKD on-policy con reverse-KL usando rollouts del estudiante (max_new_tokens=768, presupuesto de 65 minutos en 4× H100).

No se aplicó LoRA de SFT en la etapa 1B, lo que convierte a este checkpoint en una base limpia para apilar LoRAs modulares. El rendimiento declarado depende de un mecanismo de reescalado del router por petición (fórmula Eq. 4 de EMNLP 2026, con k=16) implementado en awzeal-core v1.5.0. Adicionalmente, el runtime incluye un mecanismo de "loop steer" (AWZEAL_LOOP_STEER=1) que corrige bucles en modo thinking mediante pivotes de reflexión sincronizados con la KV cache y sesgos de logit decrecientes; con pesos crudos (loop_steer desactivado) el modelo mantiene la paridad exacta con los benchmarks publicados.

## Capacidades

- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Razonamiento agéntico de un solo bit: el autor reporta 9 de 15 dimensiones de AitherBench a 1,0000, incluyendo knowledge, logic_traps y repl.
- Modo thinking con etiquetas think, con corrección de bucles mediante loop steer en awzeal-core.
- Decodificación especulativa (tag speculative-decoding) y soporte MTP mencionado en la documentación de la familia.
- Búsqueda web evaluada en el benchmark interno (dimensión search, 0,50 → 0,8333).
- Tool calling: no verificado en esta build; el autor indica que la build Orchestrator-v2 es la que alcanza 5/5 en herramientas OpenAI tool_calls.
- Visión: no soportada en esta build; la build Orchestrator-v2 la incluye.
- Multilingüe: solo inglés declarado.

## Casos de uso

- Investigación sobre cuantización ternaria: el checkpoint sirve como referencia reproducible para estudiar el impacto de PTQ1_0 + KL-QAT + GKD on-policy en modelos MoE, con métricas de KL y AitherBench publicadas por el autor.
- Base para apilamiento de LoRAs: al no incluir LoRA de SFT en la etapa 1B, permite entrenar adaptadores modulares (dominio, estilo, herramientas) sin interferencias entre ellos.
- Evaluación de técnicas de router rescaling: útil para reproducir y comparar la fórmula Eq. 4 con distintos valores de k (k=8 reporta 142,71 tok/s; k=16 reporta 0,8894 en AitherBench).
- Desarrollo de runtimes de inferencia: al requerir awzeal-core, es un caso de prueba para integración de loop steer, protección de JSON estructurado (DetectMode::Structured) y recolección de trayectorias para destilación posterior.
- Despliegue local en GPU de consumo para experimentación: cabe en 8,81 GiB de VRAM según la documentación de la familia, lo que permite probar modelos MoE ternarios en RTX 5090 o similares.
- Generación de trayectorias de razonamiento para destilación: con AWZEAL_LOOP_STEER_LOG se pueden recolectar trayectorias limpias (10/10 sin bucles en el gate de 5 canarios) para entrenar la versión v2.2 a nivel de pesos.
- Investigación en razonamiento simbólico y trampas lógicas: las dimensiones logic_traps y repl a 1,0000 en AitherBench lo hacen adecuado para estudios de razonamiento de bajo bit.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| AitherBench (65 ítems) | 0,8894 | k=16, Eq. 4, comparable: True |
| AitherBench dimensiones a 1,0000 | 9 de 15 | incluye knowledge, logic_traps, repl |
| AitherBench search | 0,8333 | mejora desde 0,50 |
| KL forward de validación | 1,4627 → 0,5816 | reducción 2,51× tras PTQ1_0 + KL-QAT |
| Throughput batch=1 | 128,53 tok/s | RTX 5090, k=16 |
| Throughput batch=1 | 142,71 tok/s | RTX 5090, k=8 |
| Throughput con loop steer | 138,7–145,4 tok/s | RTX 5090 y DGX Spark, 10/10 sin bucles |
| Gate de 5 canarios (pesos crudos) | 4/5 bucles más allá de 1.536 tokens | max_tokens=8192, greedy |
| Gate de 5 canarios (loop steer activo) | 0/5 bucles | AWZEAL_LOOP_STEER=1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras de AitherBench son un benchmark interno del autor y no son comparables directamente con benchmarks públicos.

## Requisitos de hardware

- VRAM estimada: 8,81 GiB de GPU según la documentación de la familia para la build Orchestrator con la misma cuantización PTQ1_0; el repositorio ocupa 23,9 GB en disco (incluye múltiples artefactos).
- GPU recomendadas: RTX 5090 (referencia del autor para throughput), DGX Spark (aarch64, validado con loop steer).
- Cabe en GPU de consumo: sí, en el rango de 8–12 GB de VRAM con la cuantización ternaria.
- Opciones de despliegue: exclusivamente awzeal-core (awzeal-d) con endpoints compatibles; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 128,53 tok/s a batch=1 en RTX 5090 con k=16; 142,71 tok/s con k=8; 138,7–145,4 tok/s con loop steer activo.
- Entrenamiento/fine-tuning: el autor reporta 65 minutos en 4× H100 para los 11 pasos de GKD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherZeal-35B-v2.1 (este) | 55,5B totales / 3B activos | No disponible | AitherBench 0,8894 (k=16); 128,53 tok/s RTX 5090 | orrl-1.0 | GGUF + awzeal-core |
| AitherZeal-35B-Orchestrator-v2 | Familia 35B-A3B | 1M | 148–179 tok/s; 5/5 tools; visión | orrl-1.0 (presumible) | GGUF + awzeal-core |
| AitherZeal-35B-Engineer-v1-Mixed | Familia 35B-A3B | No disponible | 75,42% coding | orrl-1.0 (presumible) | GGUF |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | No disponible | Apache-2.0 | safetensors/GGUF estándar |

La comparativa con modelos de otros fabricantes (Llama, Mistral, DeepSeek) no está disponible porque no hay datos de benchmarks públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia orrl-1.0: licencia propia de Aitherium, no estándar; revisar términos antes de uso comercial.
- Solo inglés: no hay soporte multilingüe declarado.
- Bucles en modo thinking: con pesos crudos el modelo entra en bucle en 4 de 5 canarios más allá de 1.536 tokens con max_tokens=8192 y decodificación greedy; requiere AWZEAL_LOOP_STEER=1 para uso práctico.
- Dependencia de runtime propietario: no funciona con llama.cpp, Ollama, vLLM ni TGI; requiere awzeal-core, lo que limita portabilidad y despliegue en infraestructura estándar.
- Benchmark interno: las cifras de AitherBench (0,8894) no son comparables con MMLU, HumanEval o GSM8K; no hay evaluación independiente.
- Sin tool calling ni visión verificados en esta build: el autor recomienda la build Orchestrator-v2 para esos casos.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización ternaria de 1,75 bpw implica pérdida de precisión frente al modelo base.
- Contexto no especificado: no se declara la longitud de contexto de esta build concreta.
- Estado de investigación: el propio autor la etiqueta como "Verified Research Build (Tier 2)" y no como build de producción.
- Sesgos: no se documentan sesgos específicos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherZeal-35B-v2.1-PTQ1_0-MoTE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime awzeal-core: https://github.com/Aitherium/awzeal-core
- Release awzeal-core v1.5.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.5.0
- Release awzeal-core v1.4.0: https://github.com/Aitherium/awzeal-core/releases/tag/v1.4.0
- Commit d8c11aec (Eq. 4 router rescaling): https://github.com/Aitherium/awzeal-core/commit/d8c11aecc99daa1a9fdd99ebb0d2eb1fc79d6490
- Commit cba53c30 (fix de bucles en thinking): https://github.com/Aitherium/awzeal-core/commit/cba53c30a7882b94773730af4c63f62d8da46e5a
- Issue aitherkvcache#2: https://github.com/Aitherium/aitherkvcache/issues/2
- Build Orchestrator-v2: https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Build Engineer-v1-Mixed: https://huggingface.co/Aitherium/AitherZeal-35B-Engineer-v1-Mixed
- Aither-AudioProj-v3-WhisperSmall: https://huggingface.co/Aitherium/Aither-AudioProj-v3-WhisperSmall
- Aither Model Forge: https://app.aitherium.com/forge/models
- Blog de Aitherium (Anima): https://blog.aitherium.com/blog/sleep-wake-spine-consolidation-and-world-model-halting/
