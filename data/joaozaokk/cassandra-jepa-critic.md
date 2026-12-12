# JoaoZaokk/cassandra-jepa-critic

## Resumen

Cassandra JEPA Critic es una familia de críticos latentes de trayectoria (trajectory critics) desarrollada por Joao Zao (usuario JoaoZaokk) como material complementario de un artículo técnico sobre seguridad de agentes. El modelo principal, `jepa_critic_v2_best.pt`, es una red de 31,6 millones de parámetros que predice la probabilidad de error (`p_err`) y de bucle (`p_loop`) en trayectorias de agentes, sin utilizar cabeza de vocabulario ni softmax léxico (zero-softmax). Se distribuye junto con variantes de contexto largo (v3-Long, hasta 16K tokens) y un módulo de compresión de saliencia cronológica denominado PLSS (Pyramid Long Story Short).

El repositorio incluye además adaptadores LoRA de cascada entrenados sobre el modelo base congelado LFM3-1.7B, orientados a la fase 2B de un pipeline de seguridad de agentes con GRPO anti-bucle. La propuesta técnica central es sustituir la supervisión léxica por representaciones latentes continuas (estilo JEPA) para detectar fallos en trayectorias de agentes, reduciendo el coste de memoria frente a una KV cache convencional.

El modelo es relevante para investigación en seguridad de agentes y evaluación de trayectorias, no como modelo generativo de propósito general. Su licencia Apache 2.0 y su reducido tamaño (0,5 GB de repositorio) lo hacen desplegable en hardware modesto, aunque su naturaleza experimental y la ausencia de benchmarks externos independientes limitan su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo JEPA (crítico latente de trayectoria), sin cabeza de vocabulario; variante PLSS con pirámide de saliencia cronológica |
| Parametros totales | 31,6M (v2); 34,0M (v3-Long); 15,5M (PLSS); 32,2M por adaptador LoRA (1,86% sobre LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (v2); 512–16K tokens (v3-Long, RoPE base 100K); 4K–8K efectivos en PLSS |
| Tipos de cuantizacion | no disponible (pesos en `.pt`; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (modelo latente sin vocabulario; no procesa texto directamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (checkpoints); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se describe como un crítico JEPA (Joint Embedding Predictive Architecture) que opera sobre representaciones latentes de trayectorias de agente en lugar de sobre tokens de texto. El modelo v2 usa ventanas de 512 tokens con `R=8` y cero parámetros de softmax de vocabulario, lo que implica que no genera texto: emite puntuaciones continuas de error y de bucle. La variante v3-Long extiende el contexto hasta 16K tokens mediante RoPE con base 100K. El módulo PLSS implementa una pirámide de saliencia cronológica que comprime la historia de la trayectoria con ratios medidos de 20:1 a 37:1, con el objetivo de evitar el colapso de rendimiento observado en ventanas muy largas (descrito como "cliff" de 512:1 con una pérdida de 15,4 puntos).

Los adaptadores LoRA de cascada se entrenan sobre LFM3-1.7B congelado (0% de mutación de los pesos base): un primer adaptador de SFT (`r=32`, 32,2M de parámetros) entrenado sobre trazas sanitizadas de Claude 5.5 de los proyectos PRJ1–PRJ4, y un segundo adaptador de fase A con GRPO anti-bucle y `KL=0`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO más allá del GRPO mencionado. Las trazas crudas de desarrollo no se redistribuyen y los sidecars TF-IDF léxicos se omiten deliberadamente del repositorio público.

## Capacidades

- Predicción de probabilidad de error (`p_err`) y de bucle (`p_loop`) en trayectorias de agentes, con salida latente continua.
- Detección de fallos en sesiones cronológicamente futuras (AUROC reportado de 0,917 en v2 sobre sesiones futuras).
- Compresión de contexto de trayectoria mediante PLSS, con ratios de 20:1 a 37:1.
- Soporte de contexto largo hasta 16K tokens en la variante v3-Long.
- Adaptadores LoRA para generación de código Rust en el modelo base LFM3-1.7B (cascada SFT + GRPO).
- Calibración automática anti-spoofing (mencionada en el título del paper, sin detalles en la model card).
- No soporta tool calling, function calling ni generación de texto de forma nativa: es un crítico, no un generador.
- Capacidades multilingües: no disponibles (modelo sin vocabulario).

## Casos de uso

- Monitorización de agentes autónomos en producción: el crítico v2 puede puntuar cada trayectoria de un agente y disparar alertas cuando `p_loop` supera un umbral, gracias a su latencia de 5,2 ms con `B=1`.
- Detección temprana de bucles infinitos en pipelines de agentes: el adaptador GRPO anti-bucle reporta una reducción de truncamientos de 19 a 2 y de tokens en un 51%, lo que permite integrarlo como guardarraíl en orquestadores.
- Evaluación de trayectorias en investigación de seguridad: el modelo v3-Long permite analizar sesiones de hasta 16K tokens con un coste de memoria de 1,56 MiB a 10K tokens (78,6 veces menor que una KV cache equivalente).
- Compresión de historial para sistemas con ventana limitada: PLSS reduce la historia de una trayectoria a 210–225 KiB en 4K–8K tokens, útil para alimentar críticos en entornos con restricciones de memoria.
- Generación de código Rust asistida: los adaptadores LoRA sobre LFM3-1.7B logran 10/10 en tareas Rust de PRJ1+PRJ2, lo que permite desplegar un asistente de código especializado en ese lenguaje sobre una base de 1,7B.
- Filtrado de trazas para entrenamiento: las trazas sanitizadas del dataset `eigen-claude55-clean-traces` pueden usarse para entrenar o validar críticos de seguridad en pipelines de RL.
- Análisis forense de sesiones de agente: la combinación de v3-Long y PLSS permite revisar sesiones largas y detectar errores en la cola limpia de la trayectoria (AUROC 0,9197 en `mid10k`).

## Benchmarks y rendimiento

| Metrica | Modelo | Resultado |
|---|---|---|
| AUROC `p_err` (held-out) | v2 | 0,840 |
| AUROC `p_loop` (held-out) | v2 | 0,859 |
| AUROC `p_loop` (sesiones futuras) | v2 | 0,917 |
| Latencia `B=1` | v2 | 5,2 ms |
| AUROC `p_err` en cola limpia `mid10k` | v3-Long | 0,9197 |
| Mejora 512→10K | v3-Long | +4,28 puntos |
| Memoria a 10K tokens | v3-Long | 1,56 MiB (78,6× < KV) |
| Ratio de compresión | PLSS | 20–37:1 (210–225 KiB en 4K–8K) |
| Reducción de truncamientos | LoRA GRPO fase A | 19 → 2 |
| Reducción de tokens | LoRA GRPO fase A | -51% |
| Tareas resueltas (train) | LoRA fase A | 31/66 (73,8%) |
| Rust PRJ1+PRJ2 | LoRA SFT | 10/10 |
| PRJ3 (antes/después) | LoRA fase A | 0/11 → 11/11 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el crítico v2 (31,6M de parámetros en fp32 ≈ 126 MB; en fp16 ≈ 63 MB), más overhead de activaciones.
- VRAM para adaptadores LoRA: requieren cargar LFM3-1.7B congelado, aproximadamente 3,4 GB en fp16 o 1,7 GB en int8, más 32,2M de parámetros del adaptador.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para el crítico; para la cascada LoRA se recomienda al menos 8 GB (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, tanto el crítico como la cascada LoRA.
- Opciones de despliegue: los checkpoints son `.pt` de PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El código de referencia está en github.com/JoaoZaokk/eigen (beta).
- Latencia y throughput: 5,2 ms por batch de 1 en v2; no se documentan cifras de throughput para el resto de variantes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cassandra JEPA Critic v2 | 31,6M | 512 | Crítico de trayectoria latente | Apache 2.0 | Hugging Face |
| Cassandra v3-Long | 34,0M | 16K | Crítico de trayectoria latente | Apache 2.0 | Hugging Face |
| PLSS | 15,5M | 4K–8K efectivos | Compresión de saliencia | Apache 2.0 | Hugging Face |
| Críticos basados en LLM (p. ej. GPT-4 como juez) | no disponible | variable | Evaluación de trayectoria | propietaria | API |
| Guardarraíles basados en clasificadores léxicos | no disponible | variable | Detección de fallos | variable | variable |

No se dispone de comparativas publicadas con críticos de trayectoria de la misma categoría en la información proporcionada; las alternativas citadas son cualitativas y no se han medido con los mismos benchmarks.

## Limitaciones y advertencias

- Modelo experimental asociado a un paper de diciembre de 2026; no hay validación independiente de los resultados reportados.
- No es un modelo generativo: no produce texto, no soporta tool calling y no puede usarse como chatbot ni como asistente general.
- Los resultados de AUROC y de tareas se midieron sobre conjuntos internos (PRJ1–PRJ4, `mid10k`); la generalización a otros dominios no está demostrada.
- Las trazas crudas de entrenamiento no se redistribuyen y los sidecars TF-IDF se omiten, lo que dificulta la reproducibilidad completa.
- Riesgo de alucinación no aplica en el sentido habitual, pero el crítico puede producir falsos positivos o negativos en la detección de errores; no se documentan tasas de calibración fuera de los conjuntos de prueba.
- Sin soporte multilingüe declarado; el modelo opera sobre representaciones latentes, no sobre texto en ningún idioma.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el código está en fase beta.
- Los adaptadores LoRA dependen de LFM3-1.7B, cuyas condiciones de uso deben verificarse por separado.
- No se documentan cuantizaciones ni formatos de despliegue estándar (GGUF, safetensors), lo que limita la integración con herramientas habituales.

## Enlaces

- Hugging Face: https://huggingface.co/JoaoZaokk/cassandra-jepa-critic
- Paper PDF: `paper_eigen_cassandra_plss.pdf` (referenciado en la model card, sin URL absoluta disponible)
- Código (Eigen Beta): https://github.com/JoaoZaokk/eigen
- Dataset de trazas sanitizadas: https://huggingface.co/datasets/JoaoZaokk/eigen-claude55-clean-traces
- Figura de arquitectura: `fig1_eigen_cassandra_plss.png` (en el repositorio)
- Figura del cliff de compresión PLSS: `fig2_plss_compression_cliff.png` (en el repositorio)
