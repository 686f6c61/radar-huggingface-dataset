# cogcore/CogCore-2.0-3.5B-Qwen3

## Resumen

CogCore-2.0-3.5B-Qwen3 es un modelo de lenguaje de 3,46B de parámetros desarrollado por cogcore, derivado de Qwen/Qwen3-4B mediante una compactación uniforme de la anchura del MLP SwiGLU (de 9728 a 8192, alineada a 128), lo que reduce el 15,8% de los parámetros del MLP y el 13,5% del total. Mantiene la arquitectura Qwen3ForCausalLM de 36 capas con atención GQA pura, por lo que funciona como reemplazo directo en transformers, llama.cpp, Ollama y vLLM.

Su propuesta diferencial no es solo el modelo, sino un runtime modular INT4 basado en ficheros `.kvcart` que comprime la caché KV en disco y VRAM un factor de 3,88× y acelera el TTFT hasta 11,43× en contextos de 8K. El modelo se entrega junto con dos sondas lineales portables (en capas L32 y L25) para abstención y precedencia en conflictos entre fragmentos, orientadas a pipelines RAG con verificación factual y honestidad epistémica. La licencia Apache-2.0 y el tamaño contenido lo hacen relevante para despliegue en producción sobre GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, Qwen3ForCausalLM (GQA pura, 36 capas) |
| Parametros totales | 3.597.794.816 (≈3,60B segun metadatos del Hub; 3,46B declarados en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los benchmarks evalúan hasta 12K tokens) |
| Tipos de cuantizacion | INT4 en shards `.kvcart` (nibble-packed) y Q4_K_M en GGUF; BF16 como referencia |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M, 2,09 GiB, sha256 d5a1a6caf882) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (36 capas, GQA pura) y aplica una reducción uniforme de la anchura del MLP SwiGLU de 9728 a 8192 unidades, alineada a múltiplos de 128 para favorecer kernels optimizados. La reducción supone un 15,8% menos de parámetros en el MLP y un 13,5% del total. Se conserva la interfaz de pesos de Qwen3ForCausalLM, lo que garantiza compatibilidad nativa con transformers, llama.cpp, Ollama, vLLM y el runtime propietario `cogcore[kv]`.

La model card no detalla datos de entrenamiento previos (volumen de tokens, composición del dataset ni etapas de RLHF o DPO), ya que el modelo es una compactación del backbone base. La innovación técnica se concentra en el runtime: caché KV persistida en ficheros `.kvcart` con cuantización INT4 (compresión de 581,9 a 150,0 MB en 4K tokens), y dos sondas lineales portables de menos de 1 ms (sufficiency_probe en L32 y precedence_probe_joint en L25) que permiten abstención y resolución causal de conflictos entre fragmentos sin re-preprocesar la petición completa.

## Capacidades

- Generación de texto en inglés con razonamiento multi-hop sobre contexto recuperado.
- Razonamiento matemático (GSM8K 83-85%, MATH-500 42-48% según partición).
- Generación de código (MBPP pass@1 55-56%).
- Abstención explícita ante ausencia de contexto (99,5% en el test de no-context abstention, 0,5% de fuga).
- Verificación factual y override paramétrico controlado en pipelines RAG.
- Resolución de conflictos entre fragmentos de distinta versión o procedencia mediante Selective Joint Re-Prefill.
- Sondas lineales integradas para clasificar suficiencia de contexto y precedencia en menos de 1 ms.
- Compatibilidad con tooling y despliegue estándar: transformers, llama.cpp, Ollama, vLLM, TGI.
- No se declara soporte multilingüe más allá del inglés ni soporte de visión o audio.

## Casos de uso

- Atención al cliente sobre base documental versionada: el runtime `.kvcart` permite mantener fragmentos de política residentes en cache con 75% de hit rate en un presupuesto de 480 MB y resolver conflictos entre versiones con la sonda de precedencia, evitando respuestas basadas en una versión obsoleta del procedimiento.
- RAG con verificación factual y control de override: la métrica de ConFiQA muestra 68,7% de fidelidad con 3,0% de override en INT4, lo que sitúa al modelo como alternativa viable a un 4B denso cuando se prioriza no alucinar datos del prompt.
- Sistemas de abstención en búsqueda empresarial: la sonda de suficiencia en L32 da AUROC 0,8866 sobre AbstentionBench-OOD, utilizable como filtro previo para decidir si lanzar una petición o devolver "sin información suficiente".
- Despliegue en hardware modesto: el GGUF Q4_K_M de 2,09 GiB y las cifras de 232-237 tok/s de generación en llama.cpp permiten servir el modelo en una GPU de consumo o en CPU con memoria limitada.
- Procesamiento de documentos largos con caché KV reutilizada: en 8K tokens el TTFT baja de 690,0 ms a 60,4 ms con INT4, adecuado para chats multi-turno sobre manuales extensos.
- Evaluación comparativa y baselines de honestidad epistémica: la publicación de sondas de precedencia y conflicto a 100% de precisión con gate ofrece un artefacto reproducible para investigar abstención y resolución de conflictos en modelos pequeños.
- Agentes con estado y memoria a corto plazo: los archivos `.kvcart` serializados permiten reanudar sesiones sin recomputar la caché, útil en asistentes con contexto persistente entre peticiones.

## Benchmarks y rendimiento

Comparativa declarada por el autor contra un control Qwen3-4B denso emparejado por presupuesto (3 semillas: 42, 123, 777, INT4 cosido):

| Metrica (n) | CogCore-2.0-3.5B (3,46B) | Dense-4B Control (4,02B) |
|---|---|---|
| Grounded Multi-Hop (99) | 40,7% ± 3,2% | 41,4% ± 2,0% |
| Counterfactual Swap (99) | 40,7% ± 2,1% | 38,4% ± 1,0% |
| Missing-Hop Abstain (100) | 55,0% ± 2,0% | 50,0% ± 6,1% |
| Policy Versioned 2-Shard (40) | 79,2% ± 8,8% | 80,8% ± 7,6% |
| Equal-Conflict 2-Shard ungated (20) | 30,0% ± 8,7% (100,0% con gate) | 55,0% ± 22,9% |
| Policy Single-Shard (20) | 100,0% ± 0,0% | 98,3% ± 2,9% |
| GSM8K (100) | 85,3% ± 1,1% | 83,3% ± 3,2% |
| MATH-500 (100) | 42,3% ± 1,1% | 41,3% ± 2,9% |
| MBPP pass@1 (100) | 55,3% ± 0,6% | 59,0% ± 1,0% |
| CF-150 INT4 Override / Leak | 74,7% ± 1,8% / 11,3% ± 2,0% | 75,3% ± 2,0% / 10,9% ± 0,4% |

Parte confirmatoria y de fidelidad:

| Metrica (n) | CogCore-2.0-3.5B | Dense-4B Control |
|---|---|---|
| GSM8K (200) / MATH-500 (200) | 83,0% / 48,5% | 86,0% / 45,0% |
| MBPP (200) / ConFiQA-600 p_s (p_o) | 56,0% / 65,0% (3,8%) | 58,0% / 67,5% (3,8%) |
| Closed-Book Recall (200) | 60,0% | 87,0% |
| No-Context Abstain / Halluc. (200) | 99,5% / 0,5% | 99,0% / 1,0% |
| ConFiQA-300 BF16 vs .kvcart INT4 (p_s / p_o) | 67,7% (3,3%) vs 68,7% (3,0%), p=0,678 | 70,3% (4,7%) vs 73,0% (3,3%), p=0,039 |

Escalado `.kvcart` (100% de exactitud de recuperación):

| Contexto | TTFT texto completo | TTFT BF16 (tamano) | TTFT INT4 (tamano) | Compresion |
|---|---|---|---|---|
| 4K tokens | 349,1 ms | 74,2 ms (4,70×, 581,9 MB) | 43,8 ms (7,97×, 150,0 MB) | 3,88× |
| 8K tokens | 690,0 ms | 110,7 ms (6,23×, 1160,1 MB) | 60,4 ms (11,43×, 299,1 MB) | 3,88× |
| 12K tokens | 1080,4 ms | 154,8 ms (6,98×, 1732,9 MB) | 229,9 ms (4,70×, 446,8 MB) | 3,88× |

Sondas lineales incluidas:

| Fichero | Capa | Evaluacion | Resultado |
|---|---|---|---|
| probes/sufficiency_probe.npz | L32 | AbstentionBench-OOD (n=300, INT4) | AUROC 0,8866, 79,0% acc (63,3% rec @ 4,7% FA) |
| probes/precedence_probe_joint.npz | L25 | Dev-40 / Pol-50 / Imp-80 / ms60 | 100,0% de precision con gate (dato declarado en la model card) |

## Requisitos de hardware

- VRAM en BF16: aproximadamente 7,2 GB solo de pesos (3,60B parámetros × 2 bytes) más caché KV y activaciones; requiere una GPU de 12-16 GB o superior.
- VRAM en INT4 (`.kvcart`): los pesos caben en torno a 2 GB; la caché KV para 4K tokens ocupa 150,0 MB y para 8K tokens 299,1 MB.
- GGUF Q4_K_M: 2,09 GiB en disco, apto para GPUs de consumo de 6-8 GB (RTX 3060, RTX 4060) y para ejecución en CPU con llama.cpp.
- GPU recomendadas: RTX 4090 o L40S para BF16 con contexto largo; A100 40/80 GB y H100 para cargas concurrentes; RTX 3090/4090 para servir en INT4 con múltiples sesiones.
- Cabe en GPU de consumo: sí, especialmente en Q4_K_M o `.kvcart INT4`; en BF16 se recomienda al menos 16 GB.
- Opciones de despliegue: transformers, llama.cpp, Ollama, vLLM, TGI, endpoints compatibles y el runtime `cogcore[kv]`.
- Rendimiento declarado en llama.cpp (Q4_K_M, prueba de humo): 1.064-1.792 tok/s de evaluación de prompt y 232-237 tok/s de generación.
- Simulación LRU con presupuesto de 480 MB y tres ventanas de 4K: 75,0% de hit rate y cero evicciones con `.kvcart INT4`, frente a 0,0% y 11 evicciones en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CogCore-2.0-3.5B-Qwen3 | 3,46-3,60B | no disponible (evaluado hasta 12K) | GSM8K 83-85%, MATH-500 42-48%, MBPP 55-56%, no-context abstain 99,5% | apache-2.0 | Hugging Face (cogcore), GGUF y safetensors |
| Qwen/Qwen3-4B (control Dense-4B) | 4,02B | no disponible | GSM8K 86,0%, MATH-500 45,0%, MBPP 58-59%, closed-book recall 87,0% | apache-2.0 (modelo base) | Hugging Face |
| Llama 3.2 3B Instruct | ~3,2B | 128K tokens | no disponible en la informacion proporcionada | Llama 3.2 Community License | Hugging Face, Ollama |
| Gemma 3 4B | ~4B | 128K tokens | no disponible en la informacion proporcionada | Gemma Terms of Use | Hugging Face, Ollama |

La diferencia de CogCore frente al control Qwen3-4B se concentra en la capa de runtime (`.kvcart` y sondas de abstención/precedencia) más que en métricas puras de conocimiento, donde Qwen3-4B mantiene ventaja en recuperación closed-book y MBPP.

## Limitaciones y advertencias

- El modelo solo soporta inglés según la model card; no se declara cobertura multilingüe.
- La recuperación closed-book cae 27 puntos frente al Qwen3-4B de referencia (60,0% vs 87,0%) porque el autor declara haber eliminado conocimiento paramétrico tipo trivia para favorecer la honestidad epistémica; esto lo hace inadecuado como base para preguntas abiertas sin contexto.
- Sin gate, el modelo rinde claramente peor en conflictos de dos fragmentos (30,0% vs 55,0% del control); el 100% anunciado depende de activar la sonda de precedencia en L25, por lo que no debe citarse esa cifra sin ese componente.
- En contextos de 12K tokens la ventaja INT4 se invierte (229,9 ms frente a 154,8 ms en BF16), señal de que la caché cuantizada no escala igual de bien en ventanas muy largas.
- Los benchmarks son internos, con n entre 20 y 300, y los intervalos de confianza son amplios en varias categorías (por ejemplo, ±8,8 puntos en Policy Versioned 2-Shard); las comparaciones frente a otros modelos no han sido replicadas de forma independiente.
- Riesgo de alucinación residual: la model card reporta 0,5% de fuga en el test de no-context abstention, por lo que no es un sistema determinista.
- La longitud máxima de contexto soportada oficialmente no está declarada en la información disponible.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero deben revisarse las condiciones del modelo base Qwen3-4B por si hubiera cláusulas añadidas.
- El ecosistema `.kvcart` y el paquete `cogcore[kv]` son propietarios del autor; integrar las sondas de precedencia y suficiencia requiere depender de ese runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-2.0-3.5B-Qwen3
- Modelos del autor: https://huggingface.co/cogcore
- Web del proyecto: https://cogcore-org.github.io
- Repositorio GitHub: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF, 8 páginas): https://github.com/cogcore-org/cognitive-core/blob/main/docs/Cognitive_Core_v2.0_Technical_Report.pdf
- Benchmarks: https://github.com/cogcore-org/cognitive-core/tree/main/benchmarks
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
