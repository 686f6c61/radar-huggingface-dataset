# kleinbem/Qwen3-4B-MoA-Distill-GGUF

## Resumen

Qwen3-4B-MoA-Distill-GGUF es un ajuste fino del modelo Qwen3-4B de Alibaba, publicado por el usuario independiente kleinbem. Se trata de un artefacto de destilación de un sistema Mixture-of-Agents (MoA) orientado a razonamiento SQL sobre SQLite, entrenado sobre capturas verificadas por ejecución de un comité de agentes y pares de preferencia DPO. El modelo está pensado para despliegue en el borde (edge), concretamente validado en una NVIDIA Jetson Orin Nano de 8 GB.

El modelo parte de la arquitectura transformer densa de Qwen3-4B (4.411.424.256 parámetros) y se distribuye principalmente en formato GGUF cuantizado Q4_K_M, acompañado de un adaptador LoRA PEFT en SafeTensors. La motivación declarada es mejorar la capacidad de razonamiento procedimental y generación de comandos CLI/SQL del modelo base, que en la evaluación held-out apenas alcanzaba un 2 % de éxito estricto de ejecución, elevándolo hasta el 36 %.

Es relevante por su enfoque poco habitual: no es un modelo generalista, sino un artefacto de destilación acotado con telemetría de entrenamiento detallada (pasos, VRAM pico, pérdidas) y una evaluación base-vs-ajustado con veredicto automatizado GO/NO-GO. Su licencia Apache 2.0 y su tamaño lo hacen apto para prototipado en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B), ajuste fino con QLoRA y DPO |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configuracion de servicio documentada) |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos BF16 en SafeTensors para el adaptador |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M) y SafeTensors (adaptador PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-4B, un transformer denso de 4.400 millones de parámetros. El proceso de ajuste consta de dos etapas. La primera es un SFT con QLoRA sobre 146 filas (sin descartes a `max_seq_len=2048`), con rango 16 y alpha 32, 76 pasos ejecutados en 559,53 segundos en una NVIDIA L4, con VRAM pico de 3718,2 MiB y pérdida final de 0,3837. La segunda etapa es un DPO sobre 118 pares de preferencia (borradores del worker del comité), con beta 0,25, learning rate 5e-6 y una época, 15 pasos en 316,45 segundos, VRAM pico de 4584,3 MiB y pérdida final de 0,5370.

Los pesos LoRA se fusionaron en SafeTensors BF16 con `lm_head.weight` materializado, preservando la paridad exacta de 399 tensores y el `output.weight` en Q6_K. La conversión se hizo con `convert_hf_to_gguf.py` de llama.cpp y la cuantización con `llama-quantize Q4_K_M`. La evaluación se realizó a través de `mesh-llm serve` sin modificar sobre una Jetson Orin Nano de 8 GB. El dataset de entrenamiento y telemetría es `kleinbem/mesh-moa-distill-v0` (Parquet + JSONL). No se documentan innovaciones arquitectónicas propias; la novedad está en el pipeline de destilación desde un profesor MoA y en la verificación por ejecución.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento procedimental orientado a SQL: generación de consultas SQLite y comandos CLI verificables por ejecución.
- Formato y estilo de respuesta controlados (puntuación de estilo 40/40 en el conjunto de control).
- Razonamiento multi-paso acotado dentro del pipeline de agentes del que se destiló.
- Soporte de tool calling: no documentado explícitamente en la información disponible.
- Capacidades de agente autónomo: no documentadas; el modelo se evaluó dentro de un servidor Mesh-LLM con escalado local.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se documentan modo thinking, visión ni audio.

## Casos de uso

- Generación de consultas SQLite en asistentes de operaciones: el modelo fue entrenado y evaluado específicamente sobre razonamiento SQLite verificado por ejecución, por lo que encaja en herramientas que traducen preguntas en lenguaje natural a consultas ejecutables sobre bases de datos locales.
- Automatización de CLI en entornos de borde: puede generar comandos de shell para tareas de flota y operaciones, con una tasa de escalado local reducida del 70 % al 28 % respecto al base, lo que disminuye la dependencia de un modelo mayor.
- Asistente local en dispositivos con recursos limitados: cuantizado en Q4_K_M ocupa 2,53 GiB y se validó en una Jetson Orin Nano de 8 GB, idóneo para despliegues sin conectividad.
- Destilación y prototipado de sistemas MoA: sirve como ejemplo reproducible de pipeline QLoRA + DPO con telemetría completa para equipos que quieran replicar la metodología.
- Enrutado y borradores en arquitecturas multi-agente: al haberse entrenado sobre borradores de worker de un comité MoA, puede usarse como generador de primeras propuestas que un modelo mayor revisa.
- Evaluación comparativa de ajustes finos: su conjunto de evaluación base-vs-ajustado con métricas de éxito, estilo, razonamiento y violaciones de grounding es reutilizable como plantilla de validación.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test `kleinbem/mesh-moa-distill-v0`, tarea "Execution-Verified SQLite Reasoning (Held-Out Fleet Ops)":

| Metrica | Base | Ajustado | Delta | Profesor MoA |
|---|---:|---:|---:|---:|
| Control: exito de tarea (%) | 100,0 | 100,0 | +0,0 pp | 100,0 |
| Control: estilo/formato (0-40) | 40,0 | 40,0 | +0,0 | 40,0 |
| Control: razonamiento/CLI (0-60) | 60,0 | 60,0 | +0,0 | 60,0 |
| Control: violaciones de grounding (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| Control: latencia p50 (ms) | 1026,1 | 1088,3 | +62,2 ms | 4105,7 |
| Control: latencia p95 (ms) | 2433,0 | 3349,6 | +916,6 ms | 22364,0 |
| Eval: exito de tarea (%) | 2,0 | 36,0 | +34,0 pp | 58,0 |
| Eval: estilo/formato (0-40) | 40,0 | 40,0 | +0,0 | 35,2 |
| Eval: razonamiento/CLI (0-60) | 7,6 | 29,6 | +22,0 | 42,4 |
| Eval: violaciones de grounding (%) | 0,0 | 0,0 | +0,0 pp | 0,0 |
| Eval: tasa de escalado local (%) | 70,0 | 28,0 | -42,0 pp | 20,0 |
| Eval: latencia p50 (ms) | 15311,5 | 14841,8 | -469,7 ms | 26281,0 |
| Eval: latencia p95 (ms) | 22922,5 | 23109,9 | +187,4 ms | 32950,8 |

Enfrentamiento por pares en `eval` (ajustado vs. base): 31 victorias, 4 derrotas, 15 empates. Veredicto automatizado: GO (ganancia de razonamiento PASS, ganancia de éxito estricto PASS, sin regresión en control PASS, sin regresión de grounding PASS). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 2,53 GiB en disco; con contexto de 4096 tokens se recomienda al menos 4 GB de VRAM libre.
- GPU validadas por el autor: NVIDIA Jetson Orin Nano de 8 GB (evaluación end-to-end); NVIDIA L4 para el entrenamiento (VRAM pico 4,6 GiB en DPO).
- GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; también en GPUs integradas con suficiente memoria unificada.
- Opciones de despliegue: `mesh-llm serve`, `llama-server` de llama.cpp (compatible con API OpenAI), y por extensión cualquier runtime que cargue GGUF (llama.cpp, Ollama, etc.). El adaptador PEFT se carga con `transformers` + `peft` sobre Qwen/Qwen3-4B.
- Latencia y throughput: latencia p50 de 1088 ms y p95 de 3349 ms en el conjunto de control sobre Jetson Orin Nano; en `eval`, p50 de 14841 ms y p95 de 23110 ms. No se documenta throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-MoA-Distill-GGUF | 4,41 B | 4096 | Destilación MoA para SQL/CLI | Apache 2.0 | Hugging Face (GGUF + adaptador) |
| Qwen/Qwen3-4B (base) | 4,41 B | no disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| kleinbem/Qwen3-4B-Edge-GGUF | 4,41 B | no disponible | Cuantizaciones para borde | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks estándar para comparar con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se declaran capacidades multilingües.
- El ajuste es muy acotado (146 filas de SFT y 118 pares DPO) y específico para SQLite y CLI de operaciones; el rendimiento fuera de ese dominio no está caracterizado.
- La tasa de éxito estricto en evaluación es del 36 %, lejos del 58 % del profesor MoA: no sustituye a modelos mayores en tareas críticas.
- Los benchmarks son declarados por el autor y marcados como no verificados (`verified: false`); deben tomarse con cautela.
- Riesgo de alucinación en consultas SQL y comandos CLI fuera de la distribución de entrenamiento; el conjunto de evaluación reporta 0 % de violaciones de grounding, pero solo sobre 60 ejemplos.
- La ventana de contexto documentada para servicio es de 4096 tokens, inferior a la del modelo base Qwen3-4B.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-4B conviene revisar los términos del modelo base.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario mínimos.
- La fecha de creación del repositorio (2026-12-07) debe verificarse antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kleinbem/Qwen3-4B-MoA-Distill-GGUF
- Dataset de entrenamiento y telemetría: https://huggingface.co/datasets/kleinbem/mesh-moa-distill-v0
- Suite de cuantización base: https://huggingface.co/kleinbem/Qwen3-4B-Edge-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Plugin entrenador y verificador en Rust: https://github.com/kleinbem-dev/mesh-distill-plugin
- Issue Mesh-LLM #2575: https://github.com/Mesh-LLM/mesh-llm/issues/2575
- Issue Mesh-LLM #1923: https://github.com/Mesh-LLM/mesh-llm/issues/1923
- Pull request Mesh-LLM #3298: https://github.com/Mesh-LLM/mesh-llm/pull/3298
