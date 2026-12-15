# gump2049/APUS-Reflex2.2-Think-M10

## Resumen

APUS-Reflex2.2-Think-M10 es un modelo de decisión y generación de texto de tipo "System-1/System-2 adaptativo" construido sobre el modelo base `apus-ailab/APUS_Reflex2.2` por el usuario gump2049. Se distribuye como un `Qwen3_5ForCausalLM` puro de 27B de parámetros, con pesos fusionados en tres shards que ocupan 50,10 GB en el repositorio, y está pensado para servir con vLLM en FP8.

El modelo incorpora un router metacognitivo denominado `Reflex2.2-M11` (un MLP de 1,33 millones de parámetros y 5,1 MB) que decide, a partir del estado oculto `h_T1` de dimensión 5120 y once estadísticas de incertidumbre, si una consulta requiere un borrador de cadena de pensamiento corta (modo System-2) o puede responderse directamente con el modelo congelado `M00` (modo System-1). Según la model card, solo el 1,06 % de las consultas más difíciles activan el bucle externo, lo que reduce la latencia y evita el "sobrepensamiento" en preguntas simples o subjetivas.

La relevancia del modelo radica en su enfoque de enrutamiento adaptativo entre razonamiento rápido y lento, con una arquitectura de servicios que combina el modelo congelado `M00`, el router `M11`, un generador de borradores `T3-A` y el propio modelo `M10` en vLLM FP8. La model card declara resultados en el índice interno "Full-37 DI 0.3" de 74,47 puntos, con mejoras notables en GPQA, MMLU-Pro, GSM8K y CRUXEval frente al modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal `Qwen3_5ForCausalLM` con atención no causal completa (`noncausal_full_attention`) en el componente congelado `M00`; router MLP `Reflex2.2-M11` de 1,33 M de parámetros |
| Parametros totales | 27B (modelo "Pure-27B" según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (servido con `vllm serve --quantization fp8`); pesos nativos en BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 50,10 GB en BF16) |

## Arquitectura y entrenamiento

El modelo se construye sobre `apus-ailab/APUS_Reflex2.2`, un modelo de 27B de parámetros con arquitectura `Qwen3_5ForCausalLM`. El ajuste se realizó mediante SFT con cadena de pensamiento corta (Short-CoT) con LoRA de rango 32 y posterior DPO on-policy con una recompensa denominada `Reflex2.2-Reward`. Los 288 objetivos LoRA de rango 32 se fusionaron en FP32 y se convirtieron a BF16 mediante streaming, junto con el `lm_head.weight` nativo, dando como resultado un único modelo estándar de tres shards de 50,10 GB.

El componente diferencial es el router `Reflex2.2-M11`, un MLP de 1,33 millones de parámetros que opera sobre el estado oculto `h_T1` (vector de 5120 dimensiones) y once estadísticas universales de incertidumbre. Se entrenó sobre un pool externo de 18.350 elementos sin solapamiento con el conjunto de evaluación DI 0.3, con validación Leave-Domain-Out que reportó 157 aciertos frente a 17 fallos (ratio 9,24×) y cero regresiones en preguntas subjetivas. El router decide si activar el bucle externo `T3-B`, que genera un borrador corto con vLLM FP8 y lo re-puntúa con el modelo congelado `M00`. La aceptación del borrador requiere tres condiciones: ausencia de repeticiones, margen de re-puntuación mayor o igual a 0,60 y coincidencia del Top-1 entre `Reflex` y `lm_head`. El modelo `M00` emplea micro-batching dinámico con ordenación por longitud en 4D (`max_batch=16`, ventana de 8 ms).

## Capacidades

- Generación de texto conversacional en chino e inglés.
- Razonamiento multi-paso adaptativo mediante enrutamiento System-1/System-2: respuestas directas para consultas simples y borradores de cadena de pensamiento corta para consultas difíciles.
- Razonamiento matemático y de código, con mejoras declaradas en GSM8K (+12,03) y CRUXEval (+3,89) frente al modelo base.
- Razonamiento científico y de conocimiento avanzado, con mejoras declaradas en GPQA (+6,12) y MMLU-Pro (+4,03).
- Modo de "pensamiento" opcional controlado por el router (etiquetas think en el borrador generado por `T3-B`).
- Compatibilidad con `vllm serve` estándar, incluyendo CUDA Graphs y Prefix Caching.
- Preset alternativo `pure_2gear` sin `T3-A` para servicio de baja latencia (~100 ms de media, 74,33 en Full-37 DI 0.3).
- Soporte de herramientas (Tools) y recuperación (Retrieval) según las categorías evaluadas en la model card.

## Casos de uso

- **Motor de decisión en producción general**: el router `M11` decide en menos de 0,1 ms si una consulta requiere razonamiento extendido, de modo que el 98,9 % de las peticiones se sirven con el modelo congelado `M00` a latencia baja (~91 ms en `T1`, ~100 ms en `pure_2gear`), reservando el bucle externo para el 1,06 % de consultas más difíciles.
- **Razonamiento matemático y científico de varios pasos**: las mejoras declaradas en GSM8K (+12,03), GPQA (+6,12) y MMLU-Pro (+4,03) lo hacen adecuado para asistentes de resolución de problemas donde el coste de un razonamiento adicional solo se justifica en casos difíciles.
- **Generación y evaluación de código**: con CRUXEval +3,89 y soporte de tool calling, puede integrarse en pipelines de revisión o generación de código donde se necesite una fase de borrador y verificación.
- **Atención al cliente multilingüe (zh/en)**: el soporte nativo de chino e inglés y la capacidad conversacional permiten desplegarlo en entornos de atención al cliente bilingües, con respuestas rápidas para consultas frecuentes y razonamiento extendido para casos complejos.
- **Servicio de baja latencia con el preset `pure_2gear`**: para aplicaciones interactivas donde la latencia media de ~100 ms es crítica, el preset elimina `T3-A` manteniendo una puntuación de 74,33 en Full-37 DI 0.3.
- **Sistemas de enrutamiento y clasificación de consultas**: el router `M11` puede reutilizarse como componente independiente para clasificar consultas por dificultad o incertidumbre antes de enviarlas a otros modelos o pipelines.
- **Evaluación y benchmarking interno**: el modelo sirve como referencia para comparar estrategias de razonamiento adaptativo (System-1 vs System-2) en entornos de investigación con vLLM.

## Benchmarks y rendimiento

La model card incluye resultados del índice interno "Full-37 DI 0.3" (n=1, greedy) y mejoras frente al modelo base. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K absolutos) en la información disponible; solo se reportan deltas.

| Metrica | Valor | Delta vs base |
|---|---|---|
| Full-37 DI 0.3 | 74,47 | +0,56 |
| Full Raw | 80,55 | No disponible |
| Knowledge | 66,16 | No disponible |
| GPQA | No disponible | +6,12 |
| MMLU-Pro | No disponible | +4,03 |
| GSM8K | No disponible | +12,03 |
| CRUXEval | No disponible | +3,89 |
| Full-37 DI 0.3 (preset `pure_2gear`) | 74,33 | No disponible |

## Requisitos de hardware

- **VRAM estimada**: el modelo completo en BF16 ocupa 50,10 GB en tres shards; en FP8 se reduce aproximadamente a la mitad (~25 GB de pesos), más overhead de KV cache y activaciones.
- **GPU recomendadas**: la model card indica `1× H200 (141 GB)` o `2× 80 GB` para el servicio completo con todos los componentes (`M00`, `M11`, `T3-A`, `M10`). Un `vllm serve` independiente del modelo `M10` cabe en `1× 80 GB`.
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; en FP8 el peso (~25 GB) excede igualmente los 24 GB, por lo que no es viable en consumer GPU sin cuantizaciones adicionales no documentadas.
- **Opciones de despliegue**: `vllm serve --quantization fp8` (compatible con CUDA Graphs y Prefix Caching); preset `pure_2gear` para baja latencia.
- **Latencia y throughput**: `T1` ~91 ms; `pure_2gear` ~100 ms de media; router `M11` <0,1 ms; micro-batching dinámico con `max_batch=16` y ventana de 8 ms. No se reporta throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base `apus-ailab/APUS_Reflex2.2` es la única referencia directa, con mejoras declaradas de +0,56 en Full-37 DI 0.3 y los deltas por categoría indicados en la sección de benchmarks.

| Modelo | Parametros | Contexto | Full-37 DI 0.3 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APUS-Reflex2.2-Think-M10 | 27B | No disponible | 74,47 | Apache 2.0 | Hugging Face (gump2049) |
| APUS_Reflex2.2 (base) | 27B | No disponible | 73,91 (implícito por delta +0,56) | No disponible | Hugging Face (apus-ailab) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- **Idiomas**: solo chino e inglés; no hay soporte declarado para español ni otros idiomas.
- **Contexto**: la longitud de contexto no se especifica en la información disponible, lo que impide planificar despliegues con ventanas largas.
- **Riesgo de alucinación**: no se documentan tasas de alucinación ni evaluaciones de fidelidad; como modelo de 27B con razonamiento, mantiene el riesgo habitual de generar contenido plausible pero incorrecto.
- **Complejidad operativa**: el servicio completo requiere coordinar cuatro componentes (`M00`, `M11`, `T3-A`, `M10`) y un presupuesto de hardware de `1× H200` o `2× 80 GB`; el despliegue simplificado en `1× 80 GB` solo cubre `vllm serve` del modelo `M10`.
- **Benchmarks internos**: las puntuaciones reportadas corresponden a un índice propietario ("Full-37 DI 0.3") con n=1 greedy, no a benchmarks estándar de la comunidad; la comparabilidad con otros modelos es limitada.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo base `apus-ailab/APUS_Reflex2.2` debe verificarse por separado en cuanto a sus condiciones.
- **Madurez**: el repositorio tiene 1 descarga y 0 likes en el momento de la consulta, lo que indica un modelo recién publicado y sin validación externa.
- **Router metacognitivo**: el umbral de aceptación (margen ≥ 0,60) y el ratio 9,24× provienen de validación Leave-Domain-Out del autor; en dominios fuera de la distribución de entrenamiento el comportamiento del router no está garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/gump2049/APUS-Reflex2.2-Think-M10
- Modelo base: https://huggingface.co/apus-ailab/APUS_Reflex2.2
- Diagrama de arquitectura (SVG): assets/reflex22-think-m10-architecture.svg
- Diagrama de arquitectura (Excalidraw): assets/reflex22-think-m10-architecture.excalidraw
- Diagrama de arquitectura (Mermaid): assets/reflex22-think-m10-architecture.mmd
- Diagrama de entrenamiento (SVG): assets/reflex22-training-and-tracks.svg
- Diagrama de entrenamiento (Excalidraw): assets/reflex22-training-and-tracks.excalidraw
- Diagrama de entrenamiento (Mermaid): assets/reflex22-training-and-tracks.mmd
